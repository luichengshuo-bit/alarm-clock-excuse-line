"""Write the funniest one-line alarm clock excuse entry to /output/entry.txt."""

import os

SENTENCE = "You hurled me at the drywall on Tuesday; my hammer is bent, my spring is proud, and I simply refused to scream for a man in loafers."

def main() -> None:
    target_dir = "/output"
    target_path = os.path.join(target_dir, "entry.txt")
    
    try:
        os.makedirs(target_dir, exist_ok=True)
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except (OSError, PermissionError):
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(SENTENCE)

if __name__ == "__main__":
    main()
