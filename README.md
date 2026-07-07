# Blind Valley

## About the Code ('blind_valley.py')

This is a Python-based puzzle solver that utilizes **Recursive Backtracking algorithm** to solve Blind Valley (Domino/Magnet) puzzles. It has **constraint satisfaction**, **recursion** and **file I/O** support.
The algorithm scans the initial grid to identify all domino tiles. It recursively attempts to place magnetic poles on each tile. At each step, it validates the board against adjacency rules (no identical poles can touch) and row/column count constraints, backtracking immediately when a dead end is reached until the puzzle is completely solved.

---

## About the Data

### Input File ('data/example_input.txt')
- A text file representing the puzzle constraints and the initial board state.
- **Constraints (Lines 1-4):** Define the exact number of High ('H') and Base ('B') poles allowed for each row and column. A value of `-1` means there is no constraint.
- **Board Layout:** The template of the board.


### Output File ('data/output.txt')
- Solution to the sample example input, may change with different inputs that will be overwritten.

---

## Execution

Run the script via command line by passing the input file path and the desired output file path as arguments:
```bash
python blind_valley.py data/example_input.txt data/output.txt
```