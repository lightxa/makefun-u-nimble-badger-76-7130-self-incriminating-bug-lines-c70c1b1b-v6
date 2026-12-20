import os
from pathlib import Path

# Candidates considered:
# 1. A complaint that Delete deleted a photo after being tapped.
# 2. A complaint that search found nothing for a typed password.
# 3. A login complaint about a password invented and forgotten by its owner.
# Winner: candidate 3, because the reporter's blunder is obvious in one
# breath, needs no programming knowledge, and lands on the forgotten secret.
ENTRY = "BUG: App rejects the password I changed yesterday, wrote down nowhere, and have already forgotten"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
