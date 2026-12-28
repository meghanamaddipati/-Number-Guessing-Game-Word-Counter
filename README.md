# Number Guessing Game & Word Counter

## Project Overview
A Python-based command-line application that combines an interactive number guessing game with a text file word frequency analyser.

## Features

### Number Guessing Game
- Random number generation between 1 and 100.
- Seven attempts per game.
- Too High and Too Low hints.
- Attempt counter and scoring system.
- Replay option and best score tracking.

### Word Counter
- Reads text files.
- Counts total and unique words.
- Removes punctuation.
- Ignores uppercase and lowercase differences.
- Displays the top 10 most frequently used words.
- Handles missing files.

## Technologies Used
- Python
- Random Module
- Collections Counter
- String Module
- File Handling

## How to Run

1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Run:

```bash
python main.py
```

## Scoring System

Score = 100 - (Wrong Attempts × 10)

The maximum score is 100.

## Learning Outcomes

This project demonstrates Python loops, conditional statements, random number generation, dictionaries, string manipulation, file handling, and exception handling.
