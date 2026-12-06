"""Hot take on AI coding agents: the confident 'Done!' is the bug report.

Anchor: drand round 6703829, randomness
9852b240eaf8143d80c3b77770c7ab14dad1fecacc3ed4bd2b33e8cb00018a4f,
fetched 2026-12-06T08:31:47Z and quoted before the first write
of this entry.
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
    if take.strip() != take or "\n" in take:
        raise ValueError("take is not one clean line")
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
