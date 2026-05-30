student_list = [
    {
        "id": "SV001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "physics_score": 7.0,
        "chemistry_score": 9.0,
        "average_score": 8.17,
        "rank": "Giỏi"
    }
]

while True:
    print("\n--- QUẢN LÝ SINH VIÊN ---")
    print("1. Hiển thị danh sách sinh viên")
    print("2. Thêm mới sinh viên")
    print("3. Cập nhật sinh viên")
    print("4. Xóa sinh viên")
    print("5. Tìm kiếm sinh viên")
    print("6. Sắp xếp danh sách sinh viên")
    print("7. Thống kê điểm TB")
    print("8. Liệt kê sinh viên có điểm TB cao nhất / thấp nhất")
    print("0. Thoát chương trình")
    
    choice = input("Chọn chức năng (0-8): ").strip()
    
    match choice:
        case "1":
            print("\n--- DANH SÁCH SINH VIÊN ---")
            if not student_list:
                print("Danh sách hiện đang trống.")
            else:
                print("{:<10}{:<25}{:<8}{:<8}{:<8}{:<10}{:<12}".format("Mã SV", "Họ và tên", "Toán", "Lý", "Hóa", "Điểm TB", "Xếp loại"))
                for student in student_list:
                    print("{:<10}{:<25}{:<8}{:<8}{:<8}{:<10}{:<12}".format(
                        student["id"], student["name"], student["math_score"], student["physics_score"], student["chemistry_score"], student["average_score"], student["rank"]
                    ))

        case "2":
            print("\n--- THÊM SINH VIÊN MỚI ---")
            student_id = input("Nhập Mã SV: ").strip()
            
            is_duplicate = False
            for student in student_list:
                if student["id"] == student_id:
                    is_duplicate = True
                    break
            
            if is_duplicate:
                print("Lỗi: Mã SV này đã tồn tại!")
            else:
                name = input("Nhập tên sinh viên: ").strip()
                
                while True:
                    math_score = float(input("Nhập điểm Toán (0-10): "))
                    if 0 <= math_score <= 10:
                        break
                    print("Điểm phải trong khoảng từ 0 đến 10!")
                
                while True:
                    physics_score = float(input("Nhập điểm Lý (0-10): "))
                    if 0 <= physics_score <= 10:
                        break
                    print("Điểm phải trong khoảng từ 0 đến 10!")
                
                while True:
                    chemistry_score = float(input("Nhập điểm Hóa (0-10): "))
                    if 0 <= chemistry_score <= 10:
                        break
                    print("Điểm phải trong khoảng từ 0 đến 10!")
                
                average_score = round((math_score + physics_score + chemistry_score) / 3, 2)
                
                if average_score < 5.0:
                    rank = "Yếu"
                elif average_score < 7.0:
                    rank = "TB"
                elif average_score < 8.0:
                    rank = "Khá"
                else:
                    rank = "Giỏi"
                
                new_student = {
                    "id": student_id,
                    "name": name,
                    "math_score": math_score,
                    "physics_score": physics_score,
                    "chemistry_score": chemistry_score,
                    "average_score": average_score,
                    "rank": rank
                }
                student_list.append(new_student)
                print("Thêm sinh viên thành công!")

        case "3":
            print("\n--- CẬP NHẬT THÔNG TIN SINH VIÊN ---")
            search_id = input("Nhập Mã SV cần sửa: ").strip()
            is_found = False
            
            for student in student_list:
                if student["id"] == search_id:
                    is_found = True
                    print(f"Tìm thấy sinh viên: {student['name']}")
                    
                    while True:
                        student["math_score"] = float(input("Nhập lại điểm Toán mới (0-10): "))
                        if 0 <= student["math_score"] <= 10: 
                            break
                        print("Điểm phải trong khoảng từ 0 đến 10!")
                        
                    while True:
                        student["physics_score"] = float(input("Nhập lại điểm Lý mới (0-10): "))
                        if 0 <= student["physics_score"] <= 10: 
                            break
                        print("Điểm phải trong khoảng từ 0 đến 10!")
                        
                    while True:
                        student["chemistry_score"] = float(input("Nhập lại điểm Hóa mới (0-10): "))
                        if 0 <= student["chemistry_score"] <= 10: 
                            break
                        print("Điểm phải trong khoảng từ 0 đến 10!")
                    
                    student["average_score"] = round((student["math_score"] + student["physics_score"] + student["chemistry_score"]) / 3, 2)
                    
                    if student["average_score"] < 5.0:
                        student["rank"] = "Yếu"
                    elif student["average_score"] < 7.0:
                        student["rank"] = "TB"
                    elif student["average_score"] < 8.0:
                        student["rank"] = "Khá"
                    else:
                        student["rank"] = "Giỏi"
                        
                    print("Cập nhật lại Điểm TB và Xếp loại thành công!")
                    break
            
            if not is_found:
                print("Không tìm thấy mã sinh viên này.")

        case "4":
            print("\n--- XÓA SINH VIÊN ---")
            search_id = input("Nhập Mã SV cần xóa: ").strip()
            is_found = False
            
            for student in student_list:
                if student["id"] == search_id:
                    is_found = True
                    confirm = input(f"Bạn có chắc muốn xóa sinh viên {student['name']}? (y/n): ").strip().lower()
                    if confirm == 'y':
                        student_list.remove(student)
                        print("Xóa sinh viên thành công!")
                    else:
                        print("Đã hủy bỏ thao tác xóa.")
                    break
            
            if not is_found:
                print("Không tìm thấy mã sinh viên này.")

        case "5":
            print("\n--- TÌM KIẾM SINH VIÊN ---")
            keyword = input("Nhập Tên hoặc Mã SV cần tìm: ").strip().lower()
            
            search_results = []
            for student in student_list:
                if keyword in student["id"].lower() or keyword in student["name"].lower():
                    search_results.append(student)
            
            if search_results:
                print(f"\nTìm thấy {len(search_results)} kết quả phù hợp:")
                print("{:<10}{:<25}{:<8}{:<8}{:<8}{:<10}{:<12}".format("Mã SV", "Họ và tên", "Toán", "Lý", "Hóa", "Điểm TB", "Xếp loại"))
                for student in search_results:
                    print("{:<10}{:<25}{:<8}{:<8}{:<8}{:<10}{:<12}".format(
                        student["id"], student["name"], student["math_score"], student["physics_score"], student["chemistry_score"], student["average_score"], student["rank"]
                    ))
            else:
                print("Không tìm thấy sinh viên nào phù hợp.")

        case "6":
            print("\n--- SẮP XẾP DANH SÁCH SINH VIÊN ---")
            print("1. Sắp xếp theo Điểm TB giảm dần")
            print("2. Sắp xếp theo Tên tăng dần (A-Z)")
            sort_choice = input("Chọn kiểu sắp xếp (1-2): ").strip()
            
            sorted_list = list(student_list)
            
            if sort_choice == "1":
                for i in range(len(sorted_list) - 1):
                    for j in range(len(sorted_list) - i - 1):
                        if sorted_list[j]["average_score"] < sorted_list[j + 1]["average_score"]:
                            sorted_list[j], sorted_list[j + 1] = sorted_list[j + 1], sorted_list[j]
                print("\nDanh sách sau khi sắp xếp theo điểm TB giảm dần:")
                
            elif sort_choice == "2":
                for i in range(len(sorted_list) - 1):
                    for j in range(len(sorted_list) - i - 1):
                        if sorted_list[j]["name"].lower() > sorted_list[j + 1]["name"].lower():
                            sorted_list[j], sorted_list[j + 1] = sorted_list[j + 1], sorted_list[j]
                print("\nDanh sách sau khi sắp xếp theo tên A-Z:")
                
            else:
                print("Lựa chọn không hợp lệ!")
                continue
                
            print("{:<10}{:<25}{:<8}{:<8}{:<8}{:<10}{:<12}".format("Mã SV", "Họ và tên", "Toán", "Lý", "Hóa", "Điểm TB", "Xếp loại"))
            for student in sorted_list:
                print("{:<10}{:<25}{:<8}{:<8}{:<8}{:<10}{:<12}".format(
                    student["id"], student["name"], student["math_score"], student["physics_score"], student["chemistry_score"], student["average_score"], student["rank"]
                ))

        case "7":
            print("\n--- THỐNG KÊ HỌC LỰC ---")
            excellent_count = 0
            good_count = 0
            average_count = 0
            weak_count = 0
            
            for student in student_list:
                if student["rank"] == "Giỏi":
                    excellent_count += 1
                elif student["rank"] == "Khá":
                    good_count += 1
                elif student["rank"] == "TB":
                    average_count += 1
                elif student["rank"] == "Yếu":
                    weak_count += 1
                    
            print(f"Số lượng sinh viên loại Giỏi     : {excellent_count}")
            print(f"Số lượng sinh viên loại Khá      : {good_count}")
            print(f"Số lượng sinh viên loại Trung Bình: {average_count}")
            print(f"Số lượng sinh viên loại Yếu       : {weak_count}")

        case "8":
            print("\n--- SINH VIÊN CÓ ĐIỂM TB CAO NHẤT VÀ THẤP NHẤT ---")
            if not student_list:
                print("Danh sách hiện đang trống.")
            else:
                max_avg = student_list[0]["average_score"]
                min_avg = student_list[0]["average_score"]
                
                for student in student_list:
                    if student["average_score"] > max_avg:
                        max_avg = student["average_score"]
                    if student["average_score"] < min_avg:
                        min_avg = student["average_score"]
                
                print(f"Điểm cao nhất: {max_avg} | Điểm thấp nhất: {min_avg}\n")
                
                print("Sinh viên có điểm TB CAO NHẤT:")
                print("{:<10}{:<25}{:<8}{:<8}{:<8}{:<10}{:<12}".format("Mã SV", "Họ và tên", "Toán", "Lý", "Hóa", "Điểm TB", "Xếp loại"))
                for student in student_list:
                    if student["average_score"] == max_avg:
                        print("{:<10}{:<25}{:<8}{:<8}{:<8}{:<10}{:<12}".format(
                            student["id"], student["name"], student["math_score"], student["physics_score"], student["chemistry_score"], student["average_score"], student["rank"]
                        ))
                
                print("\nSinh viên có điểm TB THẤP NHẤT:")
                print("{:<10}{:<25}{:<8}{:<8}{:<8}{:<10}{:<12}".format("Mã SV", "Họ và tên", "Toán", "Lý", "Hóa", "Điểm TB", "Xếp loại"))
                for student in student_list:
                    if student["average_score"] == min_avg:
                        print("{:<10}{:<25}{:<8}{:<8}{:<8}{:<10}{:<12}".format(
                            student["id"], student["name"], student["math_score"], student["physics_score"], student["chemistry_score"], student["average_score"], student["rank"]
                        ))

        case "0":
            print("Đang thoát chương trình... Tạm biệt!")
            break

        case _:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 0 đến 8.")