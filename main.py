LINE = "Ok. Your mother says hi. I fixed the Wi-Fi by unplugging it, so I'm IT now. And who touched the thermostat? It was perfect at 68."

import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
