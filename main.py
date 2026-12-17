"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short English steps to /output/entry.txt.
Deterministic, no network, standard library only.
"""

import os
import shutil
from pathlib import Path

ENTRY = (
    "1. Off the heat now; lid off 2 minutes so smoky steam escapes; "
    "never stir.\n"
    "2. Spoon only pale top rice into a warm, dry bowl, stopping 2 cm "
    "above the crust; leave tan grains behind.\n"
    "3. Cover with a clean damp towel 5 minutes to draw off smoke, "
    "then fluff gently and serve hot.\n"
)


def clean_output_contents(output_dir: Path) -> None:
    """Remove only the contents of the output folder, never the folder."""
    for child in output_dir.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    clean_output_contents(output_dir)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
