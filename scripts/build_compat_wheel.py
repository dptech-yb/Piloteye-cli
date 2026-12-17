"""Build the GitHub-only wheel pinned by older DataCore installers and updaters."""

import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    with TemporaryDirectory() as tmp:
        stage = Path(tmp)
        for name in ("LICENSE", "README.md"):
            shutil.copyfile(ROOT / name, stage / name)
        shutil.copytree(
            ROOT / "src/datacore_cli",
            stage / "src/datacore_cli",
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
        )
        project = (ROOT / "pyproject.toml").read_text("utf-8")
        if project.count('name = "piloteye-data"') != 1:
            raise RuntimeError("Unexpected distribution name")
        (stage / "pyproject.toml").write_text(
            project.replace('name = "piloteye-data"', 'name = "datacore-cli"'), "utf-8"
        )
        subprocess.run(
            [sys.executable, "-m", "build", "--wheel", "--outdir", str(ROOT / "dist"), tmp],
            check=True,
        )


if __name__ == "__main__":
    main()
