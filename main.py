import os

line = (
    "I didn't ring at 5:30 today because after 214 mornings of you "
    "snoozing till 7:42 instead of hitting the gym, I figured I'd skip "
    "the part where we both pretend you're getting up."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
