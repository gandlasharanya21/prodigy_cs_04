# Keyboard Event Logger

## Project Overview
The Keyboard Event Logger is a Python-based application developed using the Tkinter library. It captures keyboard events within the application's window and records the pressed keys along with timestamps in a text file. This project demonstrates event-driven programming and file handling concepts in Python.

## Features
- Records keys pressed inside the application window.
- Stores key events with date and time information.
- Displays the last key pressed on the screen.
- Simple and user-friendly graphical interface.

## Technologies Used
- Python
- Tkinter (GUI Development)
- File Handling

## Project Structure

Task-04/
│
├── keyboard_logger.py
├── logs.txt
└── README.md

## How to Run the Project

### Prerequisites
- Python 3.x installed on your system.

### Steps

1. Download or clone the project.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python keyboard_logger.py
```

5. Click inside the application window.
6. Press any keys on your keyboard.
7. The key events will be saved automatically in `logs.txt`.

## Sample Output

```text
2026-06-19 10:15:30 : a
2026-06-19 10:15:32 : b
2026-06-19 10:15:34 : Return
2026-06-19 10:15:36 : space
```

## Learning Outcomes
- Understanding keyboard event handling in Python.
- Working with Tkinter GUI components.
- Implementing file operations for data storage.
- Learning event-driven programming concepts.

## Future Enhancements
- Export logs to CSV format.
- Add clear log functionality.
- Display all logged keys in the GUI.
- Generate activity reports.

## Author
GANDLA SHARANYA

## Disclaimer
This project is intended for educational purposes to demonstrate keyboard event handling within an application window. It only records keys typed inside the application's window and does not capture system-wide keystrokes.
