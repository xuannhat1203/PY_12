import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

students = []

def show_students():
    if not students:
        print("Danh sách sinh viên trống!")
        return
    print("{:<6} {:<20} {:<10} {:<10} {:<10} {:<10}".format(
        "ID", "Tên", "Điểm Toán", "Điểm Lý", "Điểm Hóa", "Điểm TB"
    ))
    for s in students:
        print("{:<6} {:<20} {:<10} {:<10} {:<10} {:<10}".format(
            s["id"], s["ten"], s["diem_toan"], s["diem_ly"], s["diem_hoa"], s.get("diem_tb", 0)
        ))
def add_student():
    id = input("Nhập ID sinh viên: ")
    ten = input("Nhập tên sinh viên: ")
    diem_toan = float(input("Nhập điểm Toán: "))
    diem_ly = float(input("Nhập điểm Lý: "))
    diem_hoa = float(input("Nhập điểm Hóa: "))
    students.append({
        "id": id,
        "ten": ten,
        "diem_toan": diem_toan,
        "diem_ly": diem_ly,
        "diem_hoa": diem_hoa
    })
    print("Đã thêm sinh viên.")
def update_student():
    id = input("Nhập ID sinh viên cần cập nhật: ")
    for s in students:
        if s["id"] == id:
            s["ten"] = input("Nhập tên mới: ")
            s["diem_toan"] = float(input("Nhập điểm Toán mới: "))
            s["diem_ly"] = float(input("Nhập điểm Lý mới: "))
            s["diem_hoa"] = float(input("Nhập điểm Hóa mới: "))
            print("Đã cập nhật thông tin sinh viên.")
            return
    print("Không tìm thấy sinh viên với ID:", id)
def delete_student():
    id = input("Nhập ID sinh viên cần xoá: ")
    global students
    students = [s for s in students if s["id"] != id]
    print("Đã xoá sinh viên với ID:", id)
def search_student():
    id = input("Nhập ID sinh viên cần tìm: ")
    for s in students:
        if s["id"] == id:
            print("Thông tin sinh viên:")
            print("{:<6} {:<20} {:<10} {:<10} {:<10} {:<10}".format(
                "ID", "Tên", "Điểm Toán", "Điểm Lý", "Điểm Hóa", "Điểm TB"
            ))
            print("{:<6} {:<20} {:<10} {:<10} {:<10} {:<10}".format(
                s["id"], s["ten"], s["diem_toan"], s["diem_ly"], s["diem_hoa"], s.get("diem_tb", 0)
            ))
            return
    print("Không tìm thấy sinh viên với ID:", id)
def sort_students():    
    students.sort(key=lambda s: s["ten"])
    print("Đã sắp xếp danh sách sinh viên theo tên.")
def stats_average():
    if not students:
        print("Danh sách sinh viên trống!")
        return
    for s in students:
        s["diem_tb"] = (s["diem_toan"] + s["diem_ly"] + s["diem_hoa"]) / 3
    print("Đã tính điểm trung bình cho tất cả sinh viên.")
def plot_average(): 
    if not students:
        print("Danh sách sinh viên trống!")
        return
    names = [s["ten"] for s in students]
    averages = [s.get("diem_tb", 0) for s in students]
    plt.bar(names, averages)
    plt.xlabel("Tên sinh viên")
    plt.ylabel("Điểm trung bình")
    plt.title("Biểu đồ điểm trung bình sinh viên")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
def save_csv():
    if not students:
        print("Danh sách sinh viên trống!")
        return
    df = pd.DataFrame(students)
    df.to_csv("students.csv", index=False)
    print("Đã lưu danh sách sinh viên vào file students.csv.")

def menu():
    while True:
        print("""
1. Hiển thị danh sách sinh viên
2. Thêm mới sinh viên
3. Cập nhật thông tin sinh viên
4. Xoá sinh viên
5. Tìm kiếm sinh viên
6. Sắp xếp danh sách sinh viên
7. Thống kê điểm TB
8. Vẽ biểu đồ thống kê điểm TB
9. Lưu vào file CSV
10. Thoát
""")
        choice = input("Chọn chức năng: ")
        if choice == "1":
            show_students()
        elif choice == "2":
            add_student()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            search_student()
        elif choice == "6":
            sort_students()
        elif choice == "7":
            stats_average()
        elif choice == "8":
            plot_average()
        elif choice == "9":
            save_csv()
        elif choice == "10":
            print("Thoát chương trình.")
            break
        else:
            print("Chức năng không hợp lệ!")

if __name__ == "__main__":
    menu()