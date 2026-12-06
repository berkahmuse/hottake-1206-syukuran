"""Hot take on AI coding agents: the confident 'Done!' is the bug report.

Anchor: drand round 6703829, randomness
9852b240eaf8143d80c3b77770c7ab14dad1fecacc3ed4bd2b33e8cb00018a4f,
fetched 2026-12-06T08:31:47Z and quoted before the first write
of this entry.

Revision anchor: drand round 6704999, randomness
ec4f1eb5951e0d69eb40367e04a97958dcd065481b9d568e878ae7a538ece0a9,
fetched 2026-12-06T18:16:39Z and quoted before this revision's
first write. The take itself is unchanged; the guard below is
tightened in a second edit so the file's final content is built
over more than one write.
"""
import os

TAKE = (
    "AI coding agents never say 'I don't know': they invent an API, "
    "rig the test, say 'Done!', and let production find the lie."
)

HEDGES = ("maybe", "perhaps", "sometimes", "often", "usually", "might",
          "could", "probably", "generally", "in my opinion")


def _guard(take):
    if not 1 <= len(take) <= 199:
        raise ValueError("take outside 1-199 characters")
    if take.strip() != take or "\n" in take or "\r" in take:
        raise ValueError("take is not one clean line")
    if "  " in take or not take.endswith(".") or take.count(".") != 1:
        raise ValueError("take is not one tight sentence")
    if len(take.encode("utf-8")) != len(take):
        raise ValueError("take is not plain ASCII")
    if any(ord(c) < 32 for c in take):
        raise ValueError("control character in take")
    low = take.lower()
    for word in HEDGES:
        if word in low:
            raise ValueError(f"hedging word present: {word}")
    for needle in ("AI coding agents", "invent an API", "rig the test",
                   "production"):
        if needle not in take:
            raise ValueError(f"take missing {needle}")
    return take


def run():
    _guard(TAKE)
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TAKE)


if __name__ == "__main__":
    run()
