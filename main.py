import os

SENTENCE = "I wasn't locked in—I took a mental health day and hired the deadbolt as security to keep my clingy owner outside."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE + "\n")
