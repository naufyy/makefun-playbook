import os

TEXT = (
    "Day 1: email 25 property managers offering rental listing write-ups at $20 each, "
    "first two free. The agent turns each flat's photos, floor area and commute into a "
    "100-word listing in 2 minutes. Day 2: 5 managers reply; 2 order 15 listings each, "
    "$600. Day 3-4: the agent delivers 30 listings; both pay on delivery. Day 5: one "
    "manager asks for 20 more at $20, $400. Total $1,000 exactly. Cost: $0. Allow for 2 "
    "managers ghosting: you emailed 25, so losing 2 still leaves the plan intact. First "
    "action today: the agent writes 2 sample listings from live rental ads."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
