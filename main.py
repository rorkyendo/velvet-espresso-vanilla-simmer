"""Luxury vanilla-coffee room scent: a gentle stovetop simmer pot."""
import os

# Balance: coffee leads, vanilla rounds it, cocoa and orange lift the top
# notes, brown sugar adds warmth without turning the room into a bakery.
TEXT = """Velvet Espresso-Vanilla Simmer (room scent only)
500 ml water, 30 g whole coffee beans lightly cracked, 5 ml vanilla extract (or 1 split pod), 5 g cocoa nibs, 15 g brown sugar, 1 cinnamon stick, 2 strips orange peel, pinch of salt.
1. Toast beans and cocoa nibs in a dry small pot on low heat 60-90 seconds, fragrant not smoking.
2. Add water, sugar, cinnamon, peel, salt. Bring just to a simmer; hold at the gentlest bubble 20-30 minutes, topping up with hot water so it never boils dry.
3. Off the heat, stir in vanilla; let steam drift through the room. Re-simmer once within a day.
Scent: warm espresso softened by vanilla cream, dark cocoa, a whisper of orange-cinnamon — a quiet hotel lounge, never sweet or sharp. Steam only, not for skin."""


def main():
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
