hashtags = []
username = ""
video_title = ""
video_description = ""


def normalize_hashtags(hashtag_input):
    hashtag_list = hashtag_input.split(",")
    normalized_list = []

    for tag in hashtag_list:
        tag = tag.strip()

        if tag:
            normalized_list.append(tag)

    return normalized_list


def validate_hashtag(hashtag):
    if hashtag == "":
        return "Hashtag không được rỗng"

    if not hashtag.startswith("#"):
        return "Hashtag phải bắt đầu bằng ký tự #"

    if " " in hashtag:
        return "Hashtag không được chứa khoảng trắng"

    if len(hashtag) < 2:
        return "Hashtag phải có ít nhất 2 ký tự"

    content = hashtag[1:]

    if not content.replace("_", "").isalnum():
        return "Hashtag chỉ được chứa chữ cái, số hoặc dấu gạch dưới"

    return "valid"


while True:
    print("\n===== HỆ THỐNG KIỂM DUYỆT NỘI DUNG VIDEO TIKTOK =====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả video")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice == 1:
        username = input("Nhập tên tài khoản: ").strip()

        if username == "":
            print("Tên tài khoản không được rỗng")
            continue

        video_title = input("Nhập tiêu đề video: ").strip().title()

        video_description = input("Nhập mô tả video: ").strip()

        if video_description == "":
            print("Mô tả video không được rỗng")
            continue

        hashtag_input = input(
            "Nhập danh sách hashtag (cách nhau bởi dấu phẩy): "
        )

        hashtags = normalize_hashtags(hashtag_input)

        word_count = len(video_description.split())

        print("\n===== BÁO CÁO VIDEO =====")
        print(f"Tài khoản: {username}")
        print(f"Tiêu đề: {video_title}")
        print(f"Mô tả: {video_description}")
        print(f"Độ dài mô tả: {len(video_description)}")
        print(f"Số lượng từ: {word_count}")
        print(f"Hashtags: {hashtags}")
        print(f"Số lượng hashtag: {len(hashtags)}")
        print(f"Mô tả chữ thường: {video_description.lower()}")
        print(f"Mô tả chữ hoa: {video_description.upper()}")

    elif choice == 2:
        account_name = input("Nhập tên tài khoản TikTok: ").strip()

        if account_name == "":
            print("Tên tài khoản không được rỗng")
            continue

        normalized_account = "@" + account_name.lower()

        print("Tên tài khoản ban đầu:", account_name)
        print("Tên tài khoản chuẩn hóa:", normalized_account)

    elif choice == 3:
        new_hashtag = input("Nhập hashtag cần kiểm tra: ").strip()

        result = validate_hashtag(new_hashtag)

        if result == "valid":
            hashtags.append(new_hashtag)

            print("Hashtag hợp lệ")
            print("Danh sách hashtag hiện tại:", hashtags)

        else:
            print(result)

    elif choice == 4:
        if video_description == "":
            print("Chưa có mô tả video để xử lý")
            continue

        old_keyword = input("Nhập từ khóa cần tìm: ").strip()
        new_keyword = input("Nhập từ khóa thay thế: ").strip()

        count = video_description.count(old_keyword)

        if count > 0:
            updated_description = video_description.replace(
                old_keyword,
                new_keyword
            )

            print("Mô tả sau khi thay thế:")
            print(updated_description)

            print(f"Số lần xuất hiện: {count}")

            video_description = updated_description

        else:
            print("Không tìm thấy từ khóa trong mô tả video")

    elif choice == 5:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")