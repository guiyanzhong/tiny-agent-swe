# Crash on empty input

Reported by a user:

    $ python3 repro.py
    Traceback (most recent call last):
      File "repro.py", line 3, in <module>
        print(mean([]))
      File "stats.py", line 6, in mean
        return sum(values) / len(values)
    ZeroDivisionError: division by zero

`mean([])` should return `0.0`; instead the process crashes.
