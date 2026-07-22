# Task Automation Bot

A simple Python-based file organizer that automatically sorts files into folders based on their file extensions.

## Features

- Organizes images
- Organizes documents
- Organizes audio files
- Organizes video files
- Organizes spreadsheets
- Handles unknown file types by placing them in an `Others` folder
- Allows the user to enter any folder path
- Displays the total number of files moved

## File Categories

The program currently supports:

| Category | File Extensions |
|---|---|
| Images | `.jpg`, `.jpeg`, `.png`, `.gif`, `.svg` |
| Documents | `.pdf`, `.doc`, `.docx`, `.txt` |
| Audio | `.mp3`, `.wav`, `.aac` |
| Videos | `.mp4`, `.mkv`, `.avi` |
| Spreadsheets | `.xls`, `.xlsx`, `.csv` |

## Requirements

- Python 3.x
- No external libraries required

The program uses Python's built-in:

- `os` module
- `shutil` module

## How to Run

Open the project folder in VS Code and run:

```bash
python file_organizer.py