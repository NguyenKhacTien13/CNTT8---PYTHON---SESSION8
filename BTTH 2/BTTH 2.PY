discount_codes = []
keywords_list = []

shop_name = ""
product_name = ""
product_description = ""
category_name = ""


def normalize_keywords(keyword_input):
    keyword_items = keyword_input.split(",")
    normalized_keywords = []

    for keyword in keyword_items:
        keyword = keyword.strip()

        if keyword != "":
            normalized_keywords.append(keyword)

    return normalized_keywords


def normalize_shop_name(name):
    name = name.strip().lower()
    name = "-".join(name.split())

    if not name.startswith("shop-"):
        name = "shop-" + name

    return name


def validate_discount_code(code):
    if code == "":
        return "Mã giảm giá không được rỗng"

    if " " in code:
        return "Mã giảm giá không được chứa khoảng trắng"

    if len(code) < 6 or len(code) > 12:
        return "Mã giảm giá phải có độ dài từ 6 đến 12 ký tự"

    if not code.isupper():
        return "Mã giảm giá phải viết hoa toàn bộ"

    if not code.isalnum():
        return "Mã giảm giá chỉ được chứa chữ cái và chữ số"

    if not code.startswith("SALE"):
        return "Mã giảm giá phải bắt đầu bằng SALE"

    return "valid"


while True:
    print("\n===== HỆ THỐNG KIỂM DUYỆT NỘI DUNG SẢN PHẨM SHOPPEE =====")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice == 1:
        shop_name = input("Nhập tên shop: ").strip()

        if shop_name == "":
            print("Tên shop không được bỏ trống")
            continue

        product_name = input("Nhập tên sản phẩm: ").strip().title()

        product_description = input("Nhập mô tả sản phẩm: ").strip()

        if product_description == "":
            print("Mô tả sản phẩm không được rỗng")
            continue

        category_name = input("Nhập danh mục sản phẩm: ")
        category_name = category_name.strip().lower()

        keyword_input = input(
            "Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): "
        )

        keywords_list = normalize_keywords(keyword_input)

        print("\n===== BÁO CÁO SẢN PHẨM =====")
        print(f"Tên shop: {shop_name}")
        print(f"Tên sản phẩm: {product_name}")
        print(f"Mô tả sản phẩm: {product_description}")
        print(f"Độ dài mô tả: {len(product_description)}")
        print(f"Danh mục: {category_name}")
        print(f"Danh sách từ khóa: {keywords_list}")
        print(f"Số lượng từ khóa: {len(keywords_list)}")
        print(f"Mô tả chữ thường: {product_description.lower()}")
        print(f"Mô tả chữ hoa: {product_description.upper()}")

    elif choice == 2:
        raw_shop_name = input("Nhập tên shop cần chuẩn hóa: ")

        if raw_shop_name.strip() == "":
            print("Tên shop không được bỏ trống")
            continue

        normalized_shop = normalize_shop_name(raw_shop_name)

        print("Tên shop ban đầu:", raw_shop_name)
        print("Tên shop chuẩn hóa:", normalized_shop)

    elif choice == 3:
        discount_code = input("Nhập mã giảm giá: ").strip()

        validation_result = validate_discount_code(discount_code)

        if validation_result == "valid":
            discount_codes.append(discount_code)

            print("Mã giảm giá hợp lệ")
            print("Danh sách mã giảm giá hiện tại:")
            print(discount_codes)

        else:
            print(validation_result)

    elif choice == 4:
        if product_description == "":
            print("Chưa có mô tả sản phẩm để xử lý")
            continue

        old_keyword = input("Nhập từ khóa cần tìm: ").strip()
        new_keyword = input("Nhập từ khóa thay thế: ").strip()

        keyword_count = product_description.count(old_keyword)

        if keyword_count > 0:
            updated_description = product_description.replace(
                old_keyword,
                new_keyword
            )

            print(f"Số lần xuất hiện của từ khóa: {keyword_count}")
            print("Mô tả sau khi thay thế:")
            print(updated_description)

            product_description = updated_description

        else:
            print("Không tìm thấy từ khóa trong mô tả sản phẩm")

    elif choice == 5:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")