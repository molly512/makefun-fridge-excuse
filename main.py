"""Entry for make.fun bounty: The 2 AM Fridge Excuse"""
import os

LINE = "I'm not eating at 2 AM; I'm conducting a surprise inspection, and the leftover cake just failed to hide."

def main():
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
