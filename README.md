# Simple Text Editor (Notepad)

A simple desktop-based text editor built with Python and Tkinter. It allows users to create, view, update, and delete text records stored in a local SQLite database.

## Features
- **Add Text Record**: Create and save new text entries.
- **View Text Records**: View a list of saved records.
- **Update Text Record**: Edit existing records.
- **Delete Text Record**: Remove unwanted records.
- **Persistent Storage**: Data is stored in `notepad.db`.

## Requirements
- Python 3.x
- Tkinter (usually included with Python)
- SQLite3 (included with Python)

## How to Run
1. Open a terminal or command prompt.
2. Navigate to the project directory:
   ```sh
   cd "C:\Users\ay\Desktop\BSIT 2 C\note"
   ```
3. Run the application:
   ```sh
   python main.py
   ```

## Project Structure
- `main.py`: The main application entry point and GUI logic.
- `database.py`: Handles database connections and CRUD operations.
- `notepad.db`: The SQLite database file (created automatically).
