import os

line = "Sorry I'm late, my cat sat on my keys like she was incubating my whole departure."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
