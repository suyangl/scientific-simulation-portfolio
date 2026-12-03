#!/usr/bin/env python3
"""Check root-relative repository paths mentioned in REPRODUCE.md."""

from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "REPRODUCE.md"
PATH_PATTERN = re.compile(
    r"(?<![A-Za-z0-9_.-])"
    r"(?:Simulation|Article|Maillage|Météo_Beirut|scripts|docker)"
    r"(?:/[A-Za-z0-9_.-]+)+"
)
ROOT_FILE_PATTERN = re.compile(
    r"(?<![A-Za-z0-9_.-])requirements-repro\.txt(?![A-Za-z0-9_.-])"
)
DOCUMENTED_UNTRACKED = {
    "Simulation/P2_plume/case_template/DATA/setup.xml",
}


def main() -> int:
    text = GUIDE.read_text(encoding="utf-8")
    paths = sorted(
        set(PATH_PATTERN.findall(text))
        | set(ROOT_FILE_PATTERN.findall(text))
        | DOCUMENTED_UNTRACKED
    )
    try:
        result = subprocess.run(
            ["git", "ls-files", "-z"],
            cwd=ROOT,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
    except subprocess.CalledProcessError as exc:
        print(exc.stderr.decode("utf-8", errors="replace").strip(), file=sys.stderr)
        return 2

    tracked = set(result.stdout.decode("utf-8").split("\0")) - {""}
    missing = []

    for path in paths:
        if path in DOCUMENTED_UNTRACKED:
            print(f"UNTRACKED {path} (recreate per REPRODUCE.md)")
        elif (ROOT / path).exists() and (path in tracked or any(
            tracked_path.startswith(path.rstrip("/") + "/")
            for tracked_path in tracked
        )):
            print(f"OK {path}")
        else:
            missing.append(path)
            print(f"MISSING {path}")

    if missing:
        print(f"Checked {len(paths)} paths: {len(missing)} missing.")
        return 1
    print(f"Checked {len(paths)} paths: all tracked paths exist or are documented.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
