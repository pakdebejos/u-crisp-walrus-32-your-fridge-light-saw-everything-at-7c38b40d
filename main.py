"""Keeping the Evidence Cold: one-line entry for make.fun.

The program writes exactly one line - a fridge light's 3 a.m. testimony about a leftover, an excuse and breakfast blame - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 135 UTF-8 characters, inside the 1-160 gate.
"""
import os

LINE = "I watched him finish his sister's birthday cake 'to level it off'; tomorrow the dog takes the blame, and I just keep the evidence cold."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
