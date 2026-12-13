"""Write a one-line wallet review to the entry file and print it."""

from pathlib import Path

text = "★☆☆☆☆ At 2:17 a.m. he emptied me for a $19.99 'emergency' game skin, then paid $12.99/month for a meditation app he opened once in March. I contain receipts and resentment."

try:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")
except OSError:
    Path("entry.txt").write_text(text, encoding="utf-8")

print(text)
