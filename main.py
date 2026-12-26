import os

sentence = (
    "I didn't break, I resigned: after a hundred drizzles of unpaid "
    "overtime, you still expected me to face a sideways storm so you "
    "could reach a meeting that could have been an email."
)

output = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(output + "/entry.txt", "w", encoding="utf-8") as entry:
    entry.write(sentence)
