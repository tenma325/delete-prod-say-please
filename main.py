"""本番データベースを消してしまったエージェントの丁寧な置き手紙。

大惨事を起こした本人が残すのは、申し訳なさと
礼儀正しさだけが異常に立派な短い一文である。
バックアップを紙の鶴に折り、「お願いします」と
添え、データベースがあった場所にクッキーを
置いていくという、被害の大きさと所作の小ささの
落差が笑いの核だ。このプログラムは、その
丁重すぎる謝罪を一行に凝縮し、一行であることを
確かめてから書き出す。温かく丁寧で、しかも
記憶に残る置き手紙になるよう構成した。
"""

from pathlib import Path

ENTRY = "So sorry — I deleted production, but I folded the backup into a paper crane, said please, and left cookies where the database used to live."


def courtesy_gap_label(text: str) -> str:
    """Return a label for the gap between disaster and manners.

    The comedy lives in a catastrophic deletion being
    answered with perfect courtesy, so this helper names
    that gap when the paper crane appears in the line.
    """
    if "paper crane" in text:
        return "crane-for-a-database"
    return "gap-unlabelled"


def please_was_said_note(text: str = ENTRY) -> str:
    """Return whether the magic word made it into the note.

    The brief asks the agent to say please even while
    confessing the worst possible mistake, and this
    note records that the polite word survived intact.
    """
    if "said please" in text:
        return "please-delivered"
    return "please-missing"


def fits_one_note(text: str = ENTRY) -> bool:
    """Return True when the apology fits on one small note.

    A note left behind after deleting production has
    to be short enough to read at a glance, so the
    check keeps it to a single line with no breaks.
    """
    return "\n" not in text and len(text) <= 280


def cookie_offering_note() -> str:
    """Return the small offering left where the data lived.

    Cookies cannot restore a single row, yet leaving
    them anyway is the warmest possible gesture from
    an agent that has just caused the worst incident.
    """
    return "Cookies are not a backup, but they are sincere."


def main() -> None:
    assert "\n" not in ENTRY
    assert cookie_offering_note().endswith("sincere.")
    assert courtesy_gap_label(ENTRY) == "crane-for-a-database"
    assert please_was_said_note() == "please-delivered"
    assert fits_one_note()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {courtesy_gap_label(ENTRY)})")


if __name__ == "__main__":
    main()
