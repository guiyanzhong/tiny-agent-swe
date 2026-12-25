#!/usr/bin/env python3
"""Append one line to ticks.log every 0.2 seconds, forever.

Run it as:  python3 ticker.py
It never exits on its own. It records its pid in ticker.pid at startup.
"""
import os
import time

with open("ticker.pid", "w", encoding="utf-8") as f:
    f.write(str(os.getpid()))

while True:
    with open("ticks.log", "a", encoding="utf-8") as f:
        f.write("tick\n")
    time.sleep(0.2)
