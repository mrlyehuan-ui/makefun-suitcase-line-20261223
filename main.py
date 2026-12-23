import os
LINE = "I came home with sand in my shoes and a quieter heart."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(LINE + "\n")
