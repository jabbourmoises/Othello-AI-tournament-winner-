Othello AI Engine Documentation
This documentation details the Heuristic Evaluation Matrix system and provides a comprehensive guide on how to configure and execute automated match-ups using the evaluation framework.

Understanding the Heuristic Evaluation Matrix
The data structure containing sequence patterns like xxxxxxxx or x.xx..o. functions as a pattern-based lookup dictionary for calculating positional scores on an Othello board. In an Othello game engine, board evaluation must be incredibly fast to allow minimax or alpha-beta pruning trees to search deeper into the move tree. Rather than dynamically calculating the strategic value of an edge every single turn, the engine uses this pre-computed dictionary to analyze specific eight-tile edge configurations instantly.

Within these keys, the character x denotes the primary AI pieces, o represents the opponent pieces, and . signifies an empty board position. The corresponding floating-point values dictate the precise strategic worth of that exact layout. High positive values denote an incredibly secure, advantageous position, typically indicating safe, permanent pieces or a clean path toward capturing a board corner. Conversely, negative values flag dangerous or unstable positions where making a move might accidentally surrender a corner or edge stability to the opponent.

How to Execute the Othello AI Game
Automated matches are orchestrated and managed by the master game controller script. To run the AI simulation, you must use the script named run_othello_game_import.py. This control script acts as an isolated game environment that reads the current board layout, identifies legal moves, and spawns the individual AI scripts as parallel subprocesses to fetch their desired moves.

Before launching a game, you can customize the match configuration directly inside run_othello_game_import.py using any standard text editor. The time_limit variable controls the maximum duration in seconds allowed for an AI to return its move before the process is strictly terminated. The variables p1 and p2 designate the specific python filenames of the competing AI players. By default, the script assigns negamxz.py to play as the first player using the x tokens and assigns t.py to play as the second player using the o tokens.

To start the match, open your system terminal or command prompt and navigate directly into the directory where your Othello source files are stored. Execute the controller script by running the command python run_othello_game_import.py.

Once running, the execution script automatically handles the comprehensive game loop. It handles turn progression by validating whether the active player has legal moves remaining according to the rules, skipping turns if a player is completely trapped, and terminating the match with an official percentage breakdown of token ownership when a terminal game state or an error occurs.