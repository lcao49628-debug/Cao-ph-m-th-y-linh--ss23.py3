from core.flight_manager import add_flight
from utils.helpers import (
    show_flights,
    calculate_eta,
    create_log_folder
)

flights = [
    {
        "flight_id": "RA001",
        "passengers": 154,
        "depart_time": "2026-06-15 08:00:00",
        "duration_min": 120
    }
]

while True:

    print("1. Hiển thị chuyến bay")
    print("2. Thêm chuyến bay")
    print("3. Tính ETA")
    print("4. Tạo thư mục log")
    print("5. Thoát")

    try:
        choice = int(input("Chọn: "))

        match choice:
            case 1:
                show_flights(flights)

            case 2:
                add_flight(flights)

            case 3:
                calculate_eta(flights)

            case 4:
                create_log_folder()

            case 5:
                print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
                break

            case _:
                print("Vui lòng nhập từ 1-5!")

    except ValueError:
        print("Vui lòng nhập số từ 1-5!")