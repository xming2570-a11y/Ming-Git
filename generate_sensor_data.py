"""生成可复现的模拟设备传感器数据（并非真实测量值）。"""

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path


def main():
    rng = random.Random(42)
    start = datetime(2026, 1, 1, 0, 0, 0)
    output = Path(__file__).with_name("sensor_data.csv")
    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["timestamp", "temperature_c", "vibration_mm_s", "current_a"])
        for index in range(100):
            writer.writerow([
                (start + timedelta(minutes=index)).isoformat(),
                round(rng.uniform(35, 75), 2),
                round(rng.uniform(0.2, 5.0), 2),
                round(rng.uniform(2, 15), 2),
            ])
    print(f"已生成 100 条模拟数据：{output}")


if __name__ == "__main__":
    main()
