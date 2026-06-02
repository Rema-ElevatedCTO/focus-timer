#!/usr/bin/env python3
import time
import sys
import os
import signal

WORK_MINUTES = 25
SHORT_BREAK = 5
LONG_BREAK = 15
SESSIONS_BEFORE_LONG = 4

COLORS = {
    "red":    "\033[91m",
    "green":  "\033[92m",
    "yellow": "\033[93m",
    "cyan":   "\033[96m",
    "bold":   "\033[1m",
    "reset":  "\033[0m",
}

def color(text, *names):
    codes = "".join(COLORS[n] for n in names)
    return f"{codes}{text}{COLORS['reset']}"

def clear():
    os.system("clear" if os.name == "posix" else "cls")

def beep():
    print("\a", end="", flush=True)

def progress_bar(elapsed, total, width=40):
    filled = int(width * elapsed / total)
    bar = "█" * filled + "░" * (width - filled)
    pct = int(100 * elapsed / total)
    return f"[{bar}] {pct:3d}%"

def fmt_time(seconds):
    m, s = divmod(int(seconds), 60)
    return f"{m:02d}:{s:02d}"

def run_phase(label, minutes, session_num, total_sessions):
    total = minutes * 60
    start = time.time()

    try:
        while True:
            elapsed = time.time() - start
            remaining = total - elapsed
            if remaining <= 0:
                break

            clear()
            print()
            print(color(f"  FOCUS TIMER", "bold", "cyan"))
            print(color(f"  Session {session_num} of {total_sessions}", "yellow"))
            print()
            print(color(f"  ▶ {label}", "bold"))
            print()
            print(f"  {progress_bar(elapsed, total)}")
            print()
            print(color(f"  {fmt_time(remaining)} remaining", "green" if remaining > 60 else "red"))
            print()
            print(color("  Press Ctrl+C to quit", "reset"))

            time.sleep(0.5)
    except KeyboardInterrupt:
        print()
        print(color("\n  Goodbye! Stay focused. 👋", "yellow"))
        sys.exit(0)

    beep()

def main():
    signal.signal(signal.SIGINT, signal.SIG_DFL)

    print(color("\n  FOCUS TIMER — Pomodoro", "bold", "cyan"))
    print()

    try:
        work_input = input(color(f"  Work minutes [{WORK_MINUTES}]: ", "yellow")).strip()
        work_mins = int(work_input) if work_input else WORK_MINUTES

        sessions_input = input(color(f"  Number of sessions [{SESSIONS_BEFORE_LONG}]: ", "yellow")).strip()
        total_sessions = int(sessions_input) if sessions_input else SESSIONS_BEFORE_LONG
    except (ValueError, KeyboardInterrupt):
        print(color("\n  Using defaults.", "reset"))
        work_mins = WORK_MINUTES
        total_sessions = SESSIONS_BEFORE_LONG

    for i in range(1, total_sessions + 1):
        run_phase(f"Work — Session {i}", work_mins, i, total_sessions)

        clear()
        print()
        is_long = (i % SESSIONS_BEFORE_LONG == 0)
        break_mins = LONG_BREAK if is_long else SHORT_BREAK
        break_label = "Long break — stretch & hydrate!" if is_long else "Short break"

        print(color(f"  ✓ Session {i} complete!", "bold", "green"))
        print()

        if i < total_sessions:
            print(color(f"  Next: {break_label} ({break_mins} min)", "cyan"))
            print()
            try:
                input(color("  Press Enter to start break, Ctrl+C to quit...", "yellow"))
            except KeyboardInterrupt:
                print(color("\n  Done for now. Great work!", "green"))
                sys.exit(0)

            run_phase(break_label, break_mins, i, total_sessions)

            print()
            try:
                input(color("  Break over! Press Enter to start next session...", "yellow"))
            except KeyboardInterrupt:
                print(color("\n  Done for now. Great work!", "green"))
                sys.exit(0)

    clear()
    print()
    print(color(f"  🎉 All {total_sessions} sessions complete!", "bold", "green"))
    print(color(f"  Total focus time: {total_sessions * work_mins} minutes", "cyan"))
    print()

if __name__ == "__main__":
    main()
