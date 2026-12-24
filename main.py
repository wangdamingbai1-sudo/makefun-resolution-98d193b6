# The resolution I already broke, in one funny line.
import os

LINE = (
    "My resolution was to check my phone less; I broke it at 00:07 "
    "by Googling whether checking the time counts."
)

if __name__ == "__main__":
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
