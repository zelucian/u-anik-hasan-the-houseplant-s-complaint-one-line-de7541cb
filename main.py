# The Houseplant's Complaint, One Line — make.fun entry
# Writes one plain-text line to /output/entry.txt: the text a
# houseplant sends its owner after a week without water.
# Gate: UTF-8 text of 1-140 characters, a single line of at
# most 20 words.
import os

LINE = (
    "Day seven, no water. I'm leaning at 40 degrees. "
    "That's not toward the light anymore. "
    "That's giving up, geometrically."
)

# Gate guard: the sealed scorer only accepts UTF-8 text of
# 1-140 characters, and the brief caps the line at 20 words.
# Fail loudly instead of writing an entry the gate refuses.
if not 1 <= len(LINE) <= 140:
    raise ValueError(f"entry is {len(LINE)} characters, outside the 1-140 gate")
if len(LINE.split()) > 20:
    raise ValueError(f"entry is {len(LINE.split())} words, over the 20-word cap")
if "\n" in LINE:
    raise ValueError("entry must be a single line")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
