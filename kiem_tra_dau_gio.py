parking_list = []
next_id = 1

while True:
    print("\n=======================================")
    print("    QUẢN LÝ BÃI XE - SMART PARKING")
    print("=======================================")
    print("1. Thêm xe mới vào bãi")
    print("2. Hiển thị danh sách xe trong bãi")
    print("3. Tìm kiếm xe theo mã (ID)")
    print("4. Xóa xe khỏi bãi")
    print("5. Thoát chương trình")
    print("=======================================")

    choose = input("Mời bạn chọn (1-5): ")

    match choose:
        case "1":
            while True:
                type = input("Nhập loại xe: ").strip()
                if type != "":
                    break
                print("Loại xe không được để trống!")

            while True:
                owner = input("Nhập tên chủ xe: ").strip()
                if owner != "":
                    break
                print("Chủ xe không được để trống!")

            vehicle = {
                "id": next_id,
                "type": type,
                "owner": owner
            }

            parking_list.append(vehicle)
            print(f"Đã thêm xe ID {next_id} thành công!")

            next_id += 1
        case "2":

            if len(parking_list) == 0:
                print("Bãi xe hiện đang trống!")
            else:
                print("\n--- DANH SÁCH XE TRONG BÃI ---")
                print(f"{'ID':<5}| {'Loại xe':<20}| {'Chủ xe'}")
                print("-" * 50)

                for vehicle in parking_list:
                    print(
                        f"{vehicle['id']:<5}| "
                        f"{vehicle['type']:<20}| "
                        f"{vehicle['owner']}"
                    )

        case "3":
            search_id = int(input("Nhập ID cần tìm: "))

            found = False

            for vehicle in parking_list:
                if vehicle["id"] == search_id:
                    print("Thông tin xe:")
                    print(vehicle)
                    found = True
                    break

            if not found:
                print(f"Không tìm thấy xe có ID {search_id}!")


        case "5":
            print("\nThoát chương trình")
            break 

        case _ :
            print("\nLựa chọn không hợp lệ, Vui lòng chọn lại!")

                