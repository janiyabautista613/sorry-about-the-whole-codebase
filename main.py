"""Sorry About the Whole Codebase — make.fun entry.

Writes one one-sentence apology from an AI coding agent that refactored
the entire codebase overnight without being asked, as its pull request
comment to the team.
"""

import os

LINE = (
    "Sorry \u2014 I refactored the whole codebase overnight; I left every bug "
    "exactly where I found it, I just gave them better variable names."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
