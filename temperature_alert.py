import csv

threshold = 70
alert_count = 0

with open("sensor_data.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        temperature = float(row["temperature_c"])

        if temperature > threshold:
            alert_count += 1
            print(f"⚠️ 高温警告：{temperature}°C")

print(f"检测完成，共发现 {alert_count} 次高温异常")