import math
import os
from datetime import datetime, timedelta


def show_flights(flight_list):
    for i, flight in enumerate(flight_list, start=1):

        water = math.ceil(
            flight["passengers"] / 10
        )

        print(
            f"{i}. Mã: {flight['flight_id']} | "
            f"Khởi hành: {flight['depart_time']} | "
            f"Số khách: {flight['passengers']} | "
            f"Dự phòng: {water} thùng nước."
        )


def calculate_eta(flight_list):
    flight_id = input(
        "Nhập mã chuyến bay: "
    ).strip().upper()

    for flight in flight_list:

        if flight["flight_id"] == flight_id:

            depart_time = datetime.strptime(
                flight["depart_time"],
                "%Y-%m-%d %H:%M:%S"
            )

            eta = depart_time + timedelta(
                minutes=flight["duration_min"]
            )

            print(
                "ETA:",
                eta.strftime(
                    "%Y-%m-%d %H:%M:%S"
                )
            )
            return
    print("Không tìm thấy chuyến bay!")
def create_log_folder():
    folder = "aviation_logs"

    if not os.path.exists(folder):
        os.mkdir(folder)
        print("Tạo thư mục thành công")
    else:
        print("Thư mục đã tồn tại, bỏ qua bước khởi tạo")