# /// ESSENTIAL ALBUMS ///

A desktop app that randomly selects an album to listen to from a crowdsourced list of recommendations.

Built in Python with a custom tkinter UI.

---

## Background

This started as a practical problem: too many album recommendations from friends, no good way to work through them. The app pulls from a maintained Excel spreadsheet of submissions, picks one at random, fetches the album artwork automatically, and tracks listening progress so you don't repeat yourself.

---

## Features

- Randomly selects an album from a list stored in an Excel file
- Fetches album artwork automatically via API
- Displays album title, artist, genre, and who recommended it
- Opens the album directly in Apple Music
- Tracks listening history and progress (e.g. 1 / 177 listened)
- REWIND button resets progress and history
- Custom cassette-player UI built with tkinter
- Packaged as a standalone Windows .exe

---

## Tech Stack

- Python 3
- tkinter (UI)
- Pillow (image handling)
- pandas (Excel data loading)
- requests (artwork fetching)
- json (history tracking)
- PyInstaller (executable packaging)

---

## Project Structure

```
album-randomiser/
├── main.py            # Entry point
├── ui.py              # UI layout and logic
├── picker.py          # Random selection logic
├── data_loader.py     # Reads album data from Excel
├── art_fetcher.py     # Fetches album artwork
├── history_manager.py # Tracks listening history
├── history.json       # Persistent history store
└── cassette.ico       # App icon
```

---

## Running the App

Clone the repo and install dependencies:

```bash
pip install pillow requests pandas
```

Then run:

```bash
python main.py
```

Or build the executable:

```bash
python -m PyInstaller --onefile --windowed --icon=cassette.ico main.py
```

---

## Album List Format

The app reads from an Excel file called `Essential Albums.xlsx`. The spreadsheet expects the following columns:

| Album | Artist | Genre | Recommended By |

A sample file is not included in this repo as the list is personal, but the format is straightforward to replicate.

---

## Author

Craig Roxburgh
[github.com/craigroxburgh](https://github.com/craigroxburgh)
