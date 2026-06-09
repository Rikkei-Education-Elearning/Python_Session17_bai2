# 1. Phân tích Input:
#    - menu_choice (str): lựa chọn menu từ 1-4.
#    - product_list (list[str]): danh sách sản phẩm theo định dạng:
#      "MãSP-Tên-Giá-ĐánhGiá"
#
# 2. Phân tích Output:
#    - Hiển thị tem nhãn sản phẩm bằng format_map() và F-String.
#    - Sắp xếp danh sách theo:
#         + Rating giảm dần.
#         + Nếu rating bằng nhau thì giá tăng dần.
#    - Tính tổng giá trị kho bằng functools.reduce().
#    - Thông báo lỗi khi dữ liệu sai định dạng hoặc sai kiểu dữ liệu.
#
# 3. Đề xuất giải pháp:
#    - Dùng split("-") để tách dữ liệu sản phẩm.
#    - Dùng format_map() để tạo tem nhãn.
#    - Dùng sort(key=...) để sắp xếp.
#    - Trả về tuple (-rating, price):
#         + -rating giúp rating giảm dần.
#         + price giữ nguyên giúp giá tăng dần.
#    - Dùng functools.reduce() cộng dồn giá trị kho.
#    - Dùng try-except xử lý:
#         + IndexError khi thiếu trường dữ liệu.
#         + ValueError khi ép kiểu int/float thất bại.
#
# 4. Thuật toán:
#
#    B1. Khởi tạo product_list.
#
#    B2. Lặp menu bằng while True:
#
#        Nếu chọn 1:
#            - Hiển thị tem nhãn sản phẩm.
#
#        Nếu chọn 2:
#            - Sắp xếp theo rating giảm dần.
#            - Nếu bằng nhau thì giá tăng dần.
#            - In danh sách sau khi sắp xếp.
#
#        Nếu chọn 3:
#            - Tách giá từ từng sản phẩm.
#            - Dùng reduce cộng dồn.
#            - Hiển thị tổng giá trị kho.
#
#        Nếu chọn 4:
#            - Thoát chương trình.
#
#        Ngược lại:
#            - Báo lỗi lựa chọn không hợp lệ.
#
# 5. Giải thích sort(key):
#    - key là hàm trả về giá trị dùng để so sánh khi sắp xếp.
#    - Với tuple (-rating, price):
#
#      Ví dụ:
#      (-4.8, 250000)
#      (-4.5, 550000)
#      (-4.5, 850000)
#
#      Python sẽ so sánh phần tử đầu tiên trước:
#      -4.8 < -4.5
#      => rating 4.8 đứng trước 4.5
#
#      Nếu phần tử đầu tiên bằng nhau:
#      (-4.5, 550000)
#      (-4.5, 850000)
#
#      Python so sánh tiếp price:
#      550000 < 850000
#
#      => Giá thấp hơn đứng trước.
#
# 6. Giải thích reduce():
#    - reduce(function, iterable)
#      thực hiện cộng dồn từng phần tử.
#
#      Ví dụ:
#      [550000, 250000, 850000]
#
#      B1: 550000 + 250000 = 800000
#      B2: 800000 + 850000 = 1650000
#
#      Kết quả cuối cùng:
#      1650000


import functools


product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def display_product_labels():
    print("\n--- DANH SÁCH TEM NHÃN ---")

    for product in product_list:
        try:
            product_data = product.split("-")

            product_id = product_data[0]
            product_name = product_data[1]
            price = int(product_data[2])
            rating = float(product_data[3])

            product_info = {
                "product_id": f"{product_id:<10}",
                "product_name": product_name,
                "price": f"{price:,}",
                "rating": rating
            }

            template = (
                "Mã: {product_id} | "
                "Tên: {product_name:<20} | "
                "Giá: {price} VND | "
                "Rating: {rating}*"
            )

            print(template.format_map(product_info))

        except IndexError:
            product_id = product.split("-")[0]
            print(f"Bỏ qua sản phẩm [{product_id}] do sai cấu trúc dữ liệu")

        except ValueError:
            product_id = product.split("-")[0]
            print(f"Bỏ qua sản phẩm [{product_id}] do dữ liệu không hợp lệ")


def get_sort_key(product):
    try:
        product_data = product.split("-")

        rating = float(product_data[3])
        price = int(product_data[2])

        return (-rating, price)

    except (IndexError, ValueError):
        return (float("inf"), float("inf"))


def sort_products():
    product_list.sort(key=get_sort_key)

    print("\n--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for index, product in enumerate(product_list, start=1):
        print(f"{index}. {product}")


def calculate_total_inventory_value():
    prices = []

    for product in product_list:
        try:
            product_data = product.split("-")

            if len(product_data) < 4:
                raise IndexError

            price_text = product_data[2]

            if not price_text.isdigit():
                raise ValueError

            prices.append(int(price_text))

        except IndexError:
            product_id = product.split("-")[0]
            print(f"Bỏ qua sản phẩm [{product_id}] do sai cấu trúc dữ liệu")

        except ValueError:
            product_id = product.split("-")[0]
            print(f"Bỏ qua sản phẩm [{product_id}] do dữ liệu không hợp lệ")

    total_value = functools.reduce(
        lambda accumulator, current: accumulator + current,
        prices,
        0
    )

    return total_value


while True:
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
    print("2. Sắp xếp sản phẩm thông minh (sort key)")
    print("3. Tính tổng giá trị kho hàng (reduce)")
    print("4. Đóng hệ thống")
    print("================================================")

    menu_choice = input("Chọn chức năng (1-4): ").strip()
    match menu_choice:
        case "1":
            display_product_labels()

        case "2":
            sort_products()

        case "3":
            total_value = calculate_total_inventory_value()

            print("\n--- TỔNG GIÁ TRỊ KHO ---")
            print(
                f"Tổng giá trị các mặt hàng hiện tại là: "
                f"{total_value:,} VND."
            )

        case "4":
            print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
            break

        case _:
            print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")