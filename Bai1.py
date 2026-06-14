import math
import os
import datetime

shipments = [
    {
        "id": "TRK-001",
        "from_lat": 21.0285, "from_lon": 105.8542,
        "to_lat": 10.8231, "to_lon": 106.6297,
        "depart": "2026-06-10 08:00:00",
        "deadline": "2026-06-11 12:00:00"
    },
    {
        "id": "TRK-002",
        "from_lat": 21.0285, "from_lon": 105.8542,
        "to_lat": 16.0544, "to_lon": 108.2022,
        "depart": "2026-06-10 09:30:00",
        "deadline": "2026-06-10 15:00:00"
    },
]

if not os.path.exists("logs"):
    os.mkdir("logs")
print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")

def calc_distance(lat1, lon1, lat2, lon2):
    delta_lat = lat2 - lat1
    delta_lon = lon2 - lon1
    return math.sqrt(delta_lat**2 + delta_lon**2) * 111

for shipment in shipments:
    print("\n[CHUYẾN XE", shipment["id"], "]")

    distance_km = calc_distance(
        shipment["from_lat"], shipment["from_lon"],
        shipment["to_lat"], shipment["to_lon"]
    )
    print(f" + Khoảng cách vận chuyển: {distance_km:.2f} km")

    depart_time = datetime.datetime.strptime(shipment["depart"], "%Y-%m-%d %H:%M:%S")
    print(f" + Thời gian khởi hành: {depart_time}")

    hours_needed = distance_km / 60
    eta = depart_time + datetime.timedelta(hours=hours_needed)
    print(f" + Dự kiến cập bến (ETA): {eta}")

    deadline_time = datetime.datetime.strptime(shipment["deadline"], "%Y-%m-%d %H:%M:%S")

    if eta <= deadline_time:
        print(" + Trạng thái: 🟢 AN TOÀN (Kịp tiến độ trước deadline)")
    else:
        print(f" + Trạng thái: 🔴 CẢNH BÁO (Trễ hạn! Deadline yêu cầu lúc {deadline_time.time()})")

print("\n========================================================")
