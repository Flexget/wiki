"""Merge the pull requests that document a FlexGet change, once that change has been released.

    python merge_released.py VERSION [--dry-run]

A pull request takes part with this line in its description, one for each change it waits for:

    Depends-on: Flexget/Flexget#1234

Drafts are left alone. Pull requests from forks also need an approval of their latest commit from
someone who can write to this repository.
"""

import json
import re
import subprocess
import sys

WIKI = "Flexget/wiki"
FLEXGET = "Flexget/Flexget"
DEPENDS = re.compile(rf"^Depends-on:\s*(?:{FLEXGET}#|https://github\.com/{FLEXGET}/pull/)(\d+)\s*$", re.I | re.M)


def gh(*args):
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout


def api(path):
    return json.loads(gh("api", path))


def released(number, version):
    """Whether a pull request of FlexGet is included in the version."""
    pull = api(f"repos/{FLEXGET}/pulls/{number}")
    if not pull["merged"]:
        return False
    return api(f"repos/{FLEXGET}/compare/v{version}...{pull['merge_commit_sha']}")["status"] in ("behind", "identical")


def approved(number, commit):
    """Whether someone with write access has approved the commit, and nobody with it objects."""
    latest = {}
    for review in api(f"repos/{WIKI}/pulls/{number}/reviews?per_page=100"):
        if review["user"] and review["state"] != "COMMENTED":
            latest[review["user"]["login"]] = review
    states = {
        (r["state"], r["commit_id"] == commit)
        for user, r in latest.items()
        if api(f"repos/{WIKI}/collaborators/{user}/permission")["permission"] in ("admin", "write")
    }
    return ("APPROVED", True) in states and not any(state == "CHANGES_REQUESTED" for state, _ in states)


def main(version, dry_run=False):
    failed = False
    fields = "number,title,body,isDraft,isCrossRepository,headRefOid"
    pulls = json.loads(gh("pr", "list", "-R", WIKI, "--base", "main", "--limit", "200", "--json", fields))
    for pull in pulls:
        number, commit = pull["number"], pull["headRefOid"]
        depends = DEPENDS.findall(pull["body"].replace("\r", ""))
        if not depends:
            continue
        name = f"#{number} {pull['title']}"
        try:
            if pull["isDraft"]:
                print(f"{name}: draft")
            elif waiting := [d for d in depends if not released(d, version)]:
                print(f"{name}: waiting for the release of {', '.join(waiting)}")
            elif pull["isCrossRepository"] and not approved(number, commit):
                print(f"{name}: released, but needs an approval")
            elif dry_run:
                print(f"{name}: would be merged")
            else:
                gh("pr", "merge", str(number), "-R", WIKI, "--merge", "--match-head-commit", commit)
                print(f"{name}: merged")
        except subprocess.CalledProcessError as e:  # such as a conflict, the others can still be merged
            print(f"{name}: failed, {e.stderr.strip()}")
            failed = True
    return failed


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], "--dry-run" in sys.argv))
