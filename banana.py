"""Banana For Scale - measuring the world, one banana at a time."""
import argparse

BANANA_METRES = 0.19  # one (1) standard banana

UNITS = {
    "baby_banana": 0.12,
    "banana": BANANA_METRES,
    "double_banana": 0.38,
    "suspiciously_long_banana": 0.31,
}

def to_bananas(metres: float, unit: str = "banana") -> float:
    """Convert metres into bananas. Science!"""
    return round(metres / UNITS[unit], 2)

def from_bananas(bananas: float, unit: str = "banana") -> float:
    """Convert bananas back into metres (for the boring people)."""
    return round(bananas * UNITS[unit], 2)

def describe(length_m: float) -> str:
    b = to_bananas(length_m)
    verdict = "a respectable banana situation" if b >= 5 else "alarmingly few bananas"
    return f"{length_m}m is {b} bananas long - {verdict}."

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Measure things in bananas.")
    p.add_argument("metres", nargs="?", type=float, default=1.0)
    a = p.parse_args()
    print(describe(a.metres))
    print("In baby bananas:", to_bananas(a.metres, "baby_banana"))
