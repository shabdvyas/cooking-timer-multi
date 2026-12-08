# Cooking Timer Multi

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Run several named kitchen timers at once from the terminal.

## Features

- Multiple named timers in one command (pasta, rice, sauce...)
- Accepts seconds, minutes (20m) or seconds with suffix (90s)
- Live countdown for each timer with a clear DONE alert
- Quick --demo mode with short timers

## How to Run

```bash
python3 cooking_timer_multi.py --demo
```

No extra packages needed — Python standard library only. Run `python3 cooking_timer_multi.py --help` to see all options.

## Example Output

```
$ python3 cooking_timer_multi.py --demo

Timer started: Pasta (2s)
*** Pasta DONE! ***

Timer started: Sauce (1s)
*** Sauce DONE! ***

All demo timers finished. Dinner is served!
```

## Author

**Shabd Vyas** — Junior AI Engineer
- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
- Portfolio: [shabdvyas.in](https://shabdvyas.in)
