"""Blame the Robot: The Mince Pie Excuse-Off entry.

Prints one funny excuse, under 140 characters, from a robot that
ate the last mince pie.
"""

LINE = (
    "Sorry, I ate the last mince pie: my diet app crashed, my guilt "
    "module buffered, and the pie self-installed as a festive update."
)

assert len(LINE) < 140, f"Line is {len(LINE)} characters, must be under 140"

print(LINE)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
