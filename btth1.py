while True:
    print("+===========================================+")
    print("                   HỆ THỐNG QUẢN LÝ TIKTOK               ")
    print("+===========================================+")
    print("1. Nhập và phân tích thông tin video")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra tính hợp lệ của hashtag")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("5. Thoát chương trình")
    print("+============================================+")

    choice = input("Nhập lựa chọn của bạn: ")

    match choice:
        case "1":
            account_name = input("Tên tài khoản: ")
            title = input("Tiêu đề video: ")
            description = input("Mô tả video: ")
            hashtag = input("Danh sách hashtag: ")

            print(f"Tên tài khoản: {account_name.strip()}")
            print(f"Tiêu đề video: {title.strip().title()}")
            print(f"Mô tả video: {description.strip()}")
            print(f"Độ dài mô tả: {len(description.strip())}")
            count_space = description.count(" ")
            print(f"Số từ trong mô tả: {count_space + 1}")
            temp = hashtag.split(",")
            new_list_hashtag = "".join(temp)
            print(f"Danh sách hashtag: {new_list_hashtag.strip()}")
            count_hashtag = hashtag.split(",")
            print(f"Số hashtag: {len(count_hashtag)}")
            print(f"Mô tả chữ thường: {description.lower()}")
            print(f"Mô tả chữ hoa: {description.upper()}")

        case "2":
            print("Tên tài khoản ban đầu:", account_name)
            print("Tên tài khoản chuẩn hóa:", "@" + account_name.lower())

        case "3":
            new_hashtag = input("Nhập hashtag mới: ")
            if (len(new_hashtag) == 0):
                print("Hashtag không được rỗng")
            elif not new_hashtag.startswith("#"):
                print("Hashtag phải bắt đầu bằng ký tự #")
            elif len(new_hashtag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự")
            elif " " in new_hashtag:
                print("Hashtag k được chứa khoảng trắng")
            else:
                print("Hashtag hợp lệ")
                hashtag = hashtag + new_hashtag
                print(f"Danh sách hâshtag mới: {hashtag}")

        case "4":
            find_word = input("Nhập từ khóa cần tìm: ")
            replace_word = input("Nhập từ khóa thay thế: ")
            count = description.lower().count(find_word.lower())

            if count > 0:
                description = description.replace(find_word, replace_word)
        
            print(f"Số lần tìm thấy: {count}")
            print(f"Mô tả mới: {description}")
            
        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ")