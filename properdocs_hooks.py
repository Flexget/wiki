"""Build the plugin sidebar, and resolve wiki.js style links."""

import logging
import re
from pathlib import Path

from properdocs.utils import get_relative_url

log = logging.getLogger("properdocs.hooks")
HREF = re.compile(r'(<a\b[^>]*?\bhref=")/(?!/)([^"#]*)')
ROW = re.compile(r"\| *\[([^\]]+)\]\((Plugins/[^)#]+\.md)\)")

# Shown under the Requirements heading of plugin pages that have `library`, and `extra` if FlexGet has one for it, in
# their front matter
CARD = """
<div class="fg-deps" markdown>

<div class="fg-deps-head" markdown>
:material-package-variant-closed-plus:
**Install the {title}**
[{library}](https://pypi.org/project/{library}/)
</div>

=== "uv"

    ```bash
    uv tool install {uv}
    ```

    {uv_note}

=== "pip"

    ```bash
    pip install {pip}
    ```

    Run this with FlexGet's [virtual environment](/Install/pip) activated. Extras you already have are kept.

=== "Docker"

    {docker}

Restart the daemon afterwards if it is running. [More about extras](/Install#extras-for-some-plugins)
{{ .fg-deps-foot }}

</div>
"""


def install_card(library, extra=None):
    if extra:
        other = "telegram" if extra != "telegram" else "transmission"
        return CARD.format(
            title=f"`{extra}` extra",
            library=library,
            uv=f'"flexget[locked,{extra}]"',
            uv_note=f"This replaces the extras you have now. Add the others you use to the list, such as `[locked,{extra},{other}]`.",
            pip=f'"flexget[locked,{extra}]"',
            docker="Nothing to install. The [official image](/Install/Docker) includes this extra.",
        )
    return CARD.format(
        title=f"`{library}` library",
        library=library,
        uv=f'"flexget[locked]" --with {library}',
        uv_note="This replaces the extras and libraries you have now. Add the others you use, such as `[locked,telegram]` or another `--with`.",
        pip=library,
        docker=f"The official image doesn't include this library. [Build your own image](/Install/Docker#additional-packages) with `{library}` as the package.",
    )


def on_config(config):
    """Group plugin pages in the sidebar the same way as the tables in Plugins.md."""
    docs = Path(config["docs_dir"])
    groups, listed = {}, {"Plugins/List.md", "Plugins/Notifiers.md"}
    for line in (docs / "Plugins.md").read_text().splitlines():
        if line.startswith("## "):
            group = groups.setdefault(line[3:], [])
        elif (m := ROW.match(line)) and m[2] not in listed:
            listed.add(m[2])
            group.append({m[1].strip(): m[2]})

    series, other = ["Plugins/series.md"], []
    for path in sorted((docs / "Plugins").rglob("*.md")):
        src = path.relative_to(docs).as_posix()
        if src in listed:
            continue
        target = series if src.startswith("Plugins/series/") else other
        target.append({path.stem: src})
    for group in groups.values():
        for item in group:
            if "series" in item:
                item["series"] = series

    # The pages of the sites, in the order of the tables in Searches.md
    search = ["Searches.md", *dict.fromkeys(re.findall(r"^\| \[.*?\]\((Searches/\w+\.md)", (docs / "Searches.md").read_text(), re.M))]
    children = [{"Managed lists": "Plugins/List.md"}, {"Notifiers": "Plugins/Notifiers.md"}, {"Search": search}]
    children += [{"Built-in plugins": "Builtin.md"}, {"URL rewriters": "URLRewriters.md"}]
    children += [{name: items} for name, items in groups.items() if items]
    children += [{"Not in the index": other}]
    for item in config["nav"]:
        if "Plugins" in item:
            item["Plugins"] = ["Plugins.md", *children]
    return config


def on_page_markdown(markdown, page, config, files):
    """Add the install card of plugins that need a library, and keep the changelog out of the search."""
    if library := page.meta.get("library"):
        heading = "## Requirements\n"
        if heading not in markdown:
            log.warning(f"Doc file '{page.file.src_uri}' has a library, but no Requirements heading to show it under")
        return markdown.replace(heading, heading + install_card(library, page.meta.get("extra")), 1)
    # The thousands of lines of the changelog would drown everything else in the search
    if page.file.src_uri == "ChangeLog.md":
        page.meta["search"] = {"exclude": True}
        # The introduction is a note to those who edit the file
        return re.sub(r"^This changelog is in progress.*\n", "", markdown, count=1, flags=re.M)


def on_page_content(html, page, config, files):
    """Links to /Page, as in ChangeLog.md, work like on the old wiki. Unknown pages are a warning, which fails the build."""
    local = {f.src_uri.removesuffix(".md"): f.url for f in files.documentation_pages()}
    local[""] = local["index"]
    for old, new in config["plugins"]["redirects"].config["redirect_maps"].items():
        local[old.removesuffix(".md")] = local[new.removesuffix(".md")]

    def replace(match):
        path = match[2].strip("/")
        if path not in local:
            log.warning(f"Doc file '{page.file.src_uri}' links to '/{path}', which does not exist")
            return match[0]
        return match[1] + get_relative_url(local[path], page.url)

    return HREF.sub(replace, html)
