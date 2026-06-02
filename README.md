# Focus Timer

A terminal-based Pomodoro timer with a live progress bar and color output.

## Usage

```bash
python3 timer.py
```

You'll be prompted to set your work duration and number of sessions. Press Enter to accept the defaults (25-minute work blocks, 4 sessions).

## How it works

- **Work session** — countdown with a live progress bar
- **Short break** (5 min) — after each session
- **Long break** (15 min) — after every 4th session
- Press `Ctrl+C` at any prompt to exit cleanly

## Requirements

Python 3.6+ — no external dependencies.
