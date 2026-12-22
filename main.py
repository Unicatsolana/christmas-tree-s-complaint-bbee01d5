import os

LINE = (
    "For three weeks I've held your star, lights and forty glass ornaments "
    "while Dad trips over my extension cord nightly \u2014 tonight, someone "
    "else can be this house's load-bearing wall."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
