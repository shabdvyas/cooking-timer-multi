#!/usr/bin/env python3
"""Cooking Timer Multi - run several named kitchen timers at once."""
import argparse
import time


class Timer:
    def __init__(self, name, seconds):
        self.name = name
        self.seconds = seconds

    def fmt(self):
        m, s = divmod(int(self.seconds), 60)
        return f"{m}m {s:02d}s" if m else f"{s}s"


def run_timers(timers, fast=False):
    """Run timers one after another, counting down each second."""
    for timer in timers:
        print(f"\nTimer started: {timer.name} ({timer.fmt()})")
        remaining = int(timer.seconds)
        while remaining > 0:
            print(f"  {timer.name}: {remaining}s left", end="\r")
            time.sleep(0.01 if fast else 1)
            remaining -= 1
        print(f"\n*** {timer.name} DONE! ***")


def parse(spec):
    """Parse 'name=seconds' specs like 'pasta=600' or 'rice=20m'."""
    name, value = spec.split("=", 1)
    value = value.strip().lower()
    if value.endswith("m"):
        seconds = float(value[:-1]) * 60
    elif value.endswith("s"):
        seconds = float(value[:-1])
    else:
        seconds = float(value)
    return Timer(name.strip(), seconds)


def demo():
    run_timers([Timer("Pasta", 2), Timer("Sauce", 1)], fast=True)
    print("\nAll demo timers finished. Dinner is served!")


def main():
    ap = argparse.ArgumentParser(description="Run multiple named cooking timers.")
    ap.add_argument("timers", nargs="*", help="Timers as name=seconds (e.g. pasta=600 rice=20m)")
    ap.add_argument("--demo", action="store_true", help="Run a quick demo with 2 short timers")
    args = ap.parse_args()
    if args.demo:
        demo()
        return
    if not args.timers:
        print("Usage: python3 cooking_timer_multi.py pasta=600 rice=20m sauce=90s")
        print("Add --demo for a quick demo.")
        return
    try:
        run_timers([parse(spec) for spec in args.timers])
    except ValueError:
        print("Bad timer format. Use name=seconds, name=10m or name=90s.")
    print("\nAll timers finished. Dinner is served!")


if __name__ == "__main__":
    main()
