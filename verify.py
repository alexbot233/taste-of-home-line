"""Verify the competition entry output meets the gate and brief requirements.

Uses the OUT_DIR environment variable (default: /output) to locate entry.txt.
"""
import os

out_dir = os.environ.get("OUT_DIR", "/output")
path = os.path.join(out_dir, "entry.txt")

# File exists
assert os.path.exists(path), f"Missing output file: {path}"

# UTF-8 and readable
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

# Gate: 1 to 200 characters, not only white space
# (The file holds the line plus a single trailing newline; the limit
# applies to the line itself.)
line = content.rstrip("\n")
assert 1 <= len(line) <= 200, f"Line length {len(line)} not in 1..200"
assert line.strip(), "Line is only whitespace"

# One sentence / one utterance: a single line ending with sentence punctuation.
assert "\n" not in line, "Entry must be a single line"
assert line.endswith((".", "!", "?")), "Entry should read as one sentence"

# Must name a dish and a trick (basic sanity checks)
lower = line.lower()
# Dish cue: mentions a recognizable dish name
dish_cues = ["fried rice", "rice", "soup", "pie", "stew", "cake", "pasta", "toast", "chicken", "eggs"]
assert any(cue in lower for cue in dish_cues), "Entry must name a dish"

# Trick cue: concrete action/condition words indicating a specific move
trick_cues = ["leave it alone", "pan", "until", "rest", "spoon", "pinch", "minute", "heat", "stir"]
assert any(cue in lower for cue in trick_cues), "Entry must name a concrete trick"

print(f"OK: {path} is valid ({len(line)} chars)")
print(f"Line: {line}")
