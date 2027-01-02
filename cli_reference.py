"""Update the command line and search plugin references in docs/ from FlexGet itself.

    task docs:cli        # after changing FLEXGET in taskfile.yml to a new version

Everything between <!-- options: COMMAND --> and <!-- /options --> is replaced, the rest of
the page is written by hand. In tables between <!-- plugin: NAME --> and <!-- /plugin -->
only the descriptions are written by hand. NAME -OTHER leaves out the options of OTHER.
Also checks that commands have a page, and that every
`flexget ...` example in a bash block is accepted by the parser, and that the configurations
on the Examples and Searches pages pass `flexget check`.
"""

import argparse
import contextlib
import io
import re
import shlex
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

import flexget
from flexget import options, plugin

DOCS = Path(__file__).parent / "docs"
BLOCK = re.compile(r"(<!-- options: ([\w-]+) -->\n).*?(<!-- /options -->)", re.S)
PLUGIN = re.compile(r"(<!-- plugin: (\w+)(?: -(\w+))? -->\n)(.*?)(<!-- /plugin -->)", re.S)
CONFIGS = re.compile(r"^( *)```yaml[^\n]*\n(.*?)^\1```", re.S | re.M)
EXAMPLES = re.compile(r"^( *)```bash[^\n]*\n(.*?)^\1```", re.S | re.M)
# Only useful when developing FlexGet
NO_PAGE = {"perf-test", "wiki-qualities"}
# Options whose description was lost. Fails the first run, so that automation doesn't commit it: the option may also
# be documented too early. Run again to confirm that it is gone.
REMOVED = set()
# Where FlexGet's own help is missing or wrong
HELP = {
    "--test": "Show what would happen, without changing anything.",
    "--fields": "Set fields of the entry.",
    "forget_value": "Title or URL to forget.",
    "search_term": "Title or URL to search for.",
}


def subcommands(parser):
    """Yield (name, help, parser) of each subcommand."""
    for action in parser._actions:
        if isinstance(action, argparse._SubParsersAction):
            helps = {c.dest: c.help for c in action._choices_actions}
            for name, sub in action.choices.items():
                yield name, helps.get(name), sub


def sentence(text):
    text = " ".join((text or "").split()).replace("<", "&lt;").replace("|", "\\|")
    if not text:
        return ""
    return text[0].upper() + text[1:] + ("" if text[-1] in ".!?" else ".")


def signature(action):
    if action.option_strings:
        name = action.metavar or action.dest.upper()
        if action.choices and not action.metavar:
            name = "{" + ",".join(map(str, action.choices)) + "}"
    else:
        name = (action.metavar or action.dest).strip("<>").lower().replace("_", " ")
        name = f"<{name}>"
        if action.choices and len(action.choices) < 5:
            name = "{" + ",".join(map(str, action.choices)) + "}"
    values = {0: "", "?": f"[{name}]", "*": f"[{name} ...]", "+": f"{name} [{name} ...]"}.get(action.nargs, name)
    flags = ", ".join(sorted(action.option_strings, key=len))
    return f"{flags} {values}".strip()


def table(parser, exclude=()):
    rows, styles = [], False
    for action in sorted(parser._actions, key=lambda a: bool(a.option_strings)):
        styles |= action.dest == "table_type"
        if (
            action.help == argparse.SUPPRESS
            or "--help" in action.option_strings
            or action.dest in {"table_type", "porcelain", *exclude}
            or isinstance(action, (argparse._SubParsersAction, argparse._HelpAction))
            or action.nargs == argparse.REMAINDER
        ):
            continue
        help_ = next((HELP[k] for k in [*action.option_strings, action.dest] if k in HELP), action.help or "")
        params = {**vars(action), "prog": parser.prog, "choices": ", ".join(map(str, action.choices or []))}
        rows.append(f"| `{signature(action)}` | {sentence((help_ % params).replace('(default: None)', '').replace('taskmatching', 'task, matching'))} |")
    text = "| Argument | Description |\n| --- | --- |\n" + "\n".join(rows) + "\n" if rows else ""
    if styles:
        text += "\nSupports [output styles](../CLI.md#output-styles).\n"
    return text


def reference(parser, command):
    if command == "flexget":
        return table(parser)
    commands = {name: sub for name, _, sub in subcommands(parser)}
    parser = commands[command]
    # inject takes all arguments of execute too, the page links to those
    exclude = {a.dest for a in commands["execute"]._actions} if command == "inject" else ()
    text = table(parser, exclude)
    for name, help_, sub in subcommands(parser):
        text += f"\n### {command} {name}\n\n{sentence(help_)}\n\n{table(sub)}"
    return text.strip("\n") or "This command has no arguments."


def values(schema):
    """The values an option accepts, as Markdown."""
    if "enum" in schema:
        return ", ".join(f"`{v}`" for v in schema["enum"])
    if "oneOf" in schema:  # a list of values, or just one
        return ", ".join(dict.fromkeys(values(s) for s in schema["oneOf"] if s.get("type") != "array"))
    if isinstance(schema["type"], list):
        return " or ".join(values({"type": t}) for t in schema["type"])
    if schema["type"] == "array":
        return f"list of {values(schema['items'])}"
    if schema["type"] == "boolean":
        return "`yes`, `no`"
    return {"url": "URL", "interval": "time, such as `30 seconds`"}.get(schema.get("format")) or {"string": "text", "integer": "number"}.get(schema["type"], schema["type"])


def plugin_schema(name):
    schema = plugin.get_plugin_by_name(name).schema
    return next(s for s in [schema, *schema.get("oneOf", [])] if "properties" in s)


def plugin_table(name, without, old):
    """The options of a plugin, with the descriptions from the old table."""
    descriptions = dict(re.findall(r"^\| `(\w+)` \|.*\| (.*?) \|$", old, re.M))
    schema = plugin_schema(name)
    skip = plugin_schema(without)["properties"] if without else {}
    rows = []
    for option, sub in schema["properties"].items():
        if option in skip:
            continue
        default = {True: "`yes`", False: "`no`"}.get(sub["default"], f"`{sub['default']}`") if sub.get("default") not in (None, []) else ""
        if option in schema.get("required", []):
            default = "**required**"
        rows.append(f"| `{option}` | {values(sub)} | {default} | {descriptions.pop(option, 'TODO')} |")
    if descriptions:
        print(f"options of {name} that no longer exist: {', '.join(descriptions)}")
        REMOVED.update(descriptions)
    return "| Option | Values | Default | Description |\n| --- | --- | --- | --- |\n" + "\n".join(rows)


def bad_examples(parser, text):
    for block in EXAMPLES.finditer(text):
        for line in block[2].splitlines():
            line = line.strip().removeprefix("$ ")
            if not line.startswith("flexget "):
                continue
            errors = io.StringIO()
            try:
                with contextlib.redirect_stderr(errors), contextlib.redirect_stdout(io.StringIO()):
                    parser.parse_args(shlex.split(line, comments=True)[1:])
            except SystemExit as e:
                # PLUGIN and the like stand for something the reader fills in
                if e.code and not re.search(r"invalid choice: '[A-Z]+'", errors.getvalue()):
                    yield line, errors.getvalue().strip().splitlines()[-1:]


def bad_configs(text):
    for block in CONFIGS.finditer(text):
        config = textwrap.dedent(block[2])
        if not re.match("tasks:|templates:", config):  # a part of a task
            if config.startswith(("- ", "what:")):  # a part of a plugin
                continue
            if config.startswith("from:"):
                config = "discover:\n  what:\n    - next_series_episodes: yes\n" + textwrap.indent(config, "  ")
            config = "tasks:\n  example:\n" + textwrap.indent(config, "    ")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory, "config.yml")
            path.write_text(config)
            command = [Path(sys.executable).with_name("flexget"), "-c", path, "check"]
            result = subprocess.run(command, capture_output=True, text=True, check=False)
        output = result.stdout + result.stderr
        if result.returncode or "Config passed check" not in output:
            yield config, output


def main():
    plugin.load_plugins()
    parser = options.get_parser()
    failed = False
    documented = set()
    for path in sorted(DOCS.rglob("*.md")):
        text = path.read_text()
        documented.update(m[2] for m in BLOCK.finditer(text))
        new = BLOCK.sub(lambda m: f"{m[1]}\n{reference(parser, m[2])}\n\n{m[3]}", text)
        new = PLUGIN.sub(lambda m: f"{m[1]}\n{plugin_table(m[2], m[3], m[4])}\n\n{m[5]}", new)
        if "| TODO |" in new:
            print(f"NO DESCRIPTION {path.relative_to(DOCS)}")
            failed = True
        if new != text:
            path.write_text(new)
            print(f"updated {path.relative_to(DOCS)}")
        for line, error in bad_examples(parser, new):
            print(f"BAD EXAMPLE {path.relative_to(DOCS)}: {line}\n    {' '.join(error)}")
            failed = True
        if path.relative_to(DOCS).with_suffix("").parts[0] in ("Examples", "Searches"):
            for config, output in bad_configs(new):
                print(f"BAD CONFIG {path.relative_to(DOCS)}:\n{config}\n{output}")
                failed = True
    for name, _, _ in subcommands(parser):
        if name not in documented | NO_PAGE:
            print(f"NO PAGE for {name}")
            failed = True
    print(f"checked against FlexGet {flexget.__version__}")
    return failed or bool(REMOVED)


if __name__ == "__main__":
    sys.exit(main())
