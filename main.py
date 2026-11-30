import os

LINE = "Sorry, I have to miss the meeting \u2014 my cat walked across my keyboard and accepted a different meeting in my place."

# Gate: entry.txt must be 1-140 characters of UTF-8 text, not only whitespace.
assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
# Deadpan, specific, sounds like something a person would really say:
# a cat on the keyboard is a small true detail, and "accepted a different
# meeting in my place" is the fresh twist that earns the laugh.

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
