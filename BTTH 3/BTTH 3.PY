sender_name = ""
sender_phone = ""
pickup_address = ""

receiver_name = ""
receiver_phone = ""
delivery_address = ""

delivery_note = ""


def normalize_text(text):
    return " ".join(text.strip().split())


def validate_phone(phone):
    if phone == "":
        return "Số điện thoại không được bỏ trống"

    if not phone.isdigit():
        return "Số điện thoại không hợp lệ"

    if len(phone) != 10:
        return "Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự"

    return "valid"


def hide_phone(phone):
    return phone[:3] + "*****" + phone[-2:]


def normalize_order_code(order_code):
    order_code = order_code.strip().upper()
    order_code = "-".join(order_code.split())

    if not order_code.startswith("GRAB-"):
        order_code = "GRAB-" + order_code

    return order_code


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Nhập dữ liệu đơn hàng và xem báo cáo")
    print("2. Chuẩn hóa mã đơn hàng")
    print("3. Ẩn số điện thoại khách hàng")
    print("4. Tìm kiếm và thay thế từ khóa trong ghi chú")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice == 1:
        sender_name = input("Nhập tên người gửi: ").strip()

        if sender_name == "":
            print("Tên người gửi không được bỏ trống")
            continue

        sender_phone = input("Nhập số điện thoại người gửi: ").strip()

        phone_check = validate_phone(sender_phone)

        if phone_check != "valid":
            print(phone_check)
            continue

        pickup_address = input("Nhập địa chỉ lấy hàng: ").strip()

        if pickup_address == "":
            print("Địa chỉ lấy hàng không được bỏ trống")
            continue

        receiver_name = input("Nhập tên người nhận: ").strip()

        if receiver_name == "":
            print("Tên người nhận không được bỏ trống")
            continue

        receiver_phone = input("Nhập số điện thoại người nhận: ").strip()

        phone_check = validate_phone(receiver_phone)

        if phone_check != "valid":
            print(phone_check)
            continue

        delivery_address = input("Nhập địa chỉ giao hàng: ").strip()

        if delivery_address == "":
            print("Địa chỉ giao hàng không được bỏ trống")
            continue

        delivery_note = input("Nhập ghi chú giao hàng: ").strip()

        if delivery_note == "":
            print("Ghi chú giao hàng không được bỏ trống")
            continue

        sender_name = sender_name.title()
        receiver_name = receiver_name.title()

        pickup_address = normalize_text(pickup_address)
        delivery_address = normalize_text(delivery_address)

        word_count = len(delivery_note.split())

        print("\n===== BÁO CÁO ĐƠN HÀNG =====")
        print(f"Tên người gửi: {sender_name}")
        print(f"Tên người nhận: {receiver_name}")
        print(f"Địa chỉ lấy hàng: {pickup_address}")
        print(f"Địa chỉ giao hàng: {delivery_address}")
        print(f"Ghi chú: {delivery_note}")
        print(f"Độ dài ghi chú: {len(delivery_note)}")
        print(f"Số lượng từ: {word_count}")
        print(f"Ghi chú chữ thường: {delivery_note.lower()}")
        print(f"Ghi chú chữ hoa: {delivery_note.upper()}")

    elif choice == 2:
        raw_order_code = input("Nhập mã đơn hàng: ")

        if raw_order_code.strip() == "":
            print("Mã đơn hàng không được bỏ trống")
            continue

        normalized_code = normalize_order_code(raw_order_code)

        print("Mã đơn hàng ban đầu:", raw_order_code)
        print("Mã đơn hàng chuẩn hóa:", normalized_code)

    elif choice == 3:
        sender_phone_input = input("Nhập số điện thoại người gửi: ").strip()

        sender_check = validate_phone(sender_phone_input)

        if sender_check != "valid":
            print(sender_check)
            continue

        receiver_phone_input = input("Nhập số điện thoại người nhận: ").strip()

        receiver_check = validate_phone(receiver_phone_input)

        if receiver_check != "valid":
            print(receiver_check)
            continue

        print("SĐT người gửi:", hide_phone(sender_phone_input))
        print("SĐT người nhận:", hide_phone(receiver_phone_input))

    elif choice == 4:
        if delivery_note == "":
            print("Chưa có ghi chú giao hàng để tìm kiếm")
            continue

        old_keyword = input("Nhập từ khóa cần tìm: ").strip()
        new_keyword = input("Nhập từ khóa thay thế: ").strip()

        keyword_count = delivery_note.count(old_keyword)

        if keyword_count > 0:
            updated_note = delivery_note.replace(
                old_keyword,
                new_keyword
            )

            print(f"Số lần xuất hiện của từ khóa: {keyword_count}")
            print("Ghi chú sau khi thay thế:")
            print(updated_note)

            delivery_note = updated_note

        else:
            print("Không tìm thấy từ khóa trong ghi chú giao hàng")

    elif choice == 5:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")