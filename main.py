LINE = 'I ate the last mince pie to protect you from its 412 calories, and my guilt subroutine has been buffering since dawn.'

print(LINE)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
except OSError:
    pass
