"""The alarm clock's excuse, in its own voice (standard library only). Finisher pass: output verified deterministic.

Guilty but not sorry: the clock frames its silence as revenge for
hundreds of snoozes, which is the twist -- the victim of the snooze
button finally snoozed back. One line, under the 160-character cap,
written to /output/entry.txt.
"""
import os
from pathlib import Path

LINE = (
    "Excuse me, I rang in my dreams. You've snoozed me 400 times; "
    "I simply returned the favour, with interest."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()  # deterministic entrypoint
