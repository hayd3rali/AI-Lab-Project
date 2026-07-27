# Tic-Tac-Toe Game Using the Min-Max Algorithm

## Objective
The objective of this project is to implement a two-player Tic-Tac-Toe
game in which the computer opponent (AI) plays optimally using the
Min-Max algorithm — a classical adversarial search technique from Game
Theory. The AI evaluates every possible future sequence of moves and
always selects the move that guarantees the best possible outcome for
itself, meaning it can never lose (it will only win or draw).

## Dataset
Not applicable. This project does not use any dataset. Min-Max is a
rule-based search algorithm, not a machine learning technique — it makes
decisions by simulating future game states in real time rather than by
learning from historical data.

## Trained Model
Not applicable, for the same reason as above. There is no training
process; the "intelligence" comes entirely from the recursive Min-Max
search performed at run-time.

## Installation Steps
1. Install Python 3 (version 3.8 or above recommended) from
   https://www.python.org/downloads/ if not already installed.
2. Download/copy the project file `tic_tac_toe_minimax.py` to a folder
   on your computer.
3. No additional installation steps are required — the project uses
   only Python's built-in standard library.

## Required Libraries
- `math` — part of Python's standard library (used only for
  `math.inf` to represent initial best/worst scores).
- No external or third-party libraries are required. Nothing needs to
  be installed via `pip`.

## How to Run the Project
1. Open a terminal / command prompt.
2. Navigate to the folder containing `tic_tac_toe_minimax.py`.
3. Run the following command:
   ```
   python tic_tac_toe_minimax.py
   ```
4. The game board and position numbers (0–8) will be displayed.
5. Enter a number from 0–8 to place your move ('X') when prompted.
6. The AI ('O') will automatically respond after each of your turns.
7. The game ends when there is a win or a draw, and the result is
   printed to the console.

## Expected Output
- The program prints an empty 3x3 board along with a position-number
  guide (0–8).
- After each move (yours or the AI's), the updated board is printed.
- The AI announces which position it chose on each of its turns.
- At the end of the game, one of the following messages is shown:
  - `Congratulations! You win!` (only possible if the AI makes a
    mistake — which it will not, since it plays optimally)
  - `AI wins! Better luck next time.`
  - `It's a draw!`
- Across repeated plays, the AI will never lose — every game ends in
  either an AI win or a draw.
