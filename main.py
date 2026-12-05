"""One-line 2027 Bitcoin + AI prediction entry for make.fun.

The program prints one bold, checkable 2027 forecast and writes the
same line to the grader's output file. Resolution order for the output
location (per the bounty playbook): ENTRY_OUT as a file or a directory,
then MAKEFUN_OUTPUT_DIR, then /output/entry.txt, then the working
directory as a last resort only.
"""

import os
import sys

CALL_2027 = (
    "By 31 Dec 2027, AI agents settle $10B of machine-to-machine "
    "trade in Bitcoin \u2014 and BTC closes the year above $300,000."
)


def resolve_entry_target():
    """Work out the full path of the entry.txt to write."""
    direct = os.environ.get("ENTRY_OUT", "").strip()
    if direct:
        if os.path.isdir(direct):
            return os.path.join(direct, "entry.txt")
        return direct
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def emit_line(path, line):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)


def main():
    target = resolve_entry_target()
    try:
        emit_line(target, CALL_2027)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        emit_line(target, CALL_2027)
    sys.stdout.write(CALL_2027 + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
