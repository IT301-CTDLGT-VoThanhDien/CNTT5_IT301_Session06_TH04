# Phân tích và thiết kế lộ trình Ahamove

## 1. Dữ liệu vào và kết quả

Gọi `n` là số điểm dừng trước thao tác. Menu và vị trí điểm dừng đánh số từ `1`. Các hàm nghiệp vụ dùng chỉ số list từ `0` khi dịch hoặc đổi chỗ.

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp biên hoặc dữ liệu sai |
|---|---|---|---|
| 1. Xem lộ trình | Chọn `1` | In các điểm theo thứ tự hiện tại, theo dạng `1. Kho Quận 1 -> 2. Chợ Bến Thành -> ...`. | Khi đã xóa hết điểm, in `Lộ trình rỗng.` |
| 2. Chèn điểm dừng | Chọn `2`, nhập vị trí nguyên `i` từ `1` đến `n + 1` và tên từ 1 đến 40 ký tự sau khi bỏ khoảng trắng hai đầu. | Chèn tại `i` và in `Đã chèn vào vị trí <i> (dịch <k> điểm).` với `k = n + 1 - i`. | Chèn đầu dịch `n` điểm, chèn cuối dịch `0`. Lộ trình rỗng chỉ nhận vị trí `1`. Dữ liệu sai được báo theo các dòng bên dưới. |
| 3. Xóa điểm dừng | Chọn `3`, nhập vị trí nguyên `i` từ `1` đến `n`. | Xóa điểm tại `i` và in `Đã xóa <tên> (dịch <k> điểm).` với `k = n - i`. | Xóa đầu dịch `n - 1` điểm, xóa cuối dịch `0`. Lộ trình rỗng báo `Lỗi: Vị trí phải từ 1 đến 0`. |
| 4.1. Đảo ngược | Chọn `4`, rồi chọn `1`. | Đảo cả lộ trình và in `Đã đảo ngược (<s> lần đổi chỗ).` với `s = n // 2`. | Lộ trình có `0` hoặc `1` điểm thực hiện `0` lần đổi chỗ. |
| 4.2. Xoay lộ trình | Chọn `4`, rồi chọn `2` và nhập vị trí nguyên `k` từ `1` đến `n`. | Đưa điểm thứ `k` lên đầu, chuyển các điểm trước nó xuống cuối theo thứ tự ban đầu và in `Đã xoay (<s> lần đổi chỗ).` | `k = 1` giữ nguyên và trả về `0`. `k = n` đưa điểm cuối lên đầu. Với 200.000 điểm và `k = 100001`, thực hiện 200.000 lần đổi chỗ trong giới hạn 2 giây. |
| 5. Thoát | Chọn `5`. | In `Chúc tài xế giao hàng thuận lợi!` và kết thúc. | Lựa chọn sai ở menu chính được báo rồi quay lại menu chính. |

- Vị trí sai kiểu ở bất kỳ thao tác nào cần vị trí sẽ báo `Lỗi: Vị trí phải là số nguyên`.
- Vị trí nguyên ngoài khoảng sẽ báo `Lỗi: Vị trí phải từ 1 đến <giới hạn>`, với giới hạn là `n + 1` khi chèn và `n` khi xóa hoặc xoay.
- Tên trống hoặc dài quá 40 ký tự sau khi bỏ khoảng trắng hai đầu sẽ báo `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự`.
- Lựa chọn sai ở menu phụ sẽ báo `Lựa chọn không hợp lệ.`
- Lựa chọn sai ở menu chính sẽ báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 2. Luồng chương trình

1. Gọi `make_route()` một lần để tạo lộ trình ban đầu từ 5 điểm mẫu.
2. In menu chính và đọc lựa chọn. Xem lộ trình dùng thứ tự hiện tại của list. Chèn, xóa và xoay đọc vị trí bằng `read_pos()`. Chèn đọc thêm tên. Sắp lại lộ trình đọc lựa chọn từ menu phụ.
3. Gọi hàm nghiệp vụ tương ứng. Khi chèn, kiểm tra vị trí và tên, thêm một ô rồi dịch từ phải sang trái để mỗi điểm được đọc trước khi ô của nó bị ghi đè. Khi xóa, lưu tên điểm cần xóa, dịch từ trái sang phải rồi bỏ ô cuối. Khi đảo, đổi chỗ hai đầu đoạn và tiến dần vào giữa.
4. In kết quả của thao tác. Khi gặp `ValueError`, in `Lỗi: <thông báo>`. Sau mỗi thao tác hoặc lần nhập sai, quay lại menu chính.
5. Khi chọn `5`, in lời chúc và kết thúc vòng lặp. Khi luồng nhập kết thúc, thoát vòng lặp.

## 3. Số điểm phải dịch

Vị trí giữa được minh họa bằng `i = n // 2 + 1` với `n ≥ 3`. Chỉ các điểm cũ thay đổi vị trí mới được tính là điểm dịch.

| Thao tác | Vị trí 1 | Giữa (`i = n // 2 + 1`) | Cuối | Số điểm dịch tại vị trí `i` | Thời gian tệ nhất |
|---|---|---|---|---|---|
| Chèn | `n` | `n - n // 2` | `0` tại vị trí `n + 1` | `n + 1 - i` | `O(n)` |
| Xóa | `n - 1` | `n - n // 2 - 1` | `0` tại vị trí `n` | `n - i` | `O(n)` |

Ở cuối list, thêm và bỏ ô cuối có thời gian `O(1)` tính theo trung bình khấu hao vì Python đôi khi cấp phát lại vùng lưu trữ cho list. Hai vòng dịch dùng `O(1)` bộ nhớ phụ.

## 4. Xoay bằng ba lần đảo

Với `k = 3`, đoạn đầu gồm hai điểm đầu tiên và đoạn sau bắt đầu từ Nhà thờ Đức Bà. Các khoảng chỉ số bên dưới tính từ `0` và bao gồm cả hai đầu.

| Bước | Lộ trình sau bước | Số lần đổi chỗ ở bước này |
|---|---|---|
| Ban đầu | Kho Quận 1 → Chợ Bến Thành → Nhà thờ Đức Bà → Landmark 81 → Thảo Điền | |
| Đảo đoạn đầu `[0, 1]` | Chợ Bến Thành → Kho Quận 1 → Nhà thờ Đức Bà → Landmark 81 → Thảo Điền | 1 |
| Đảo đoạn sau `[2, 4]` | Chợ Bến Thành → Kho Quận 1 → Thảo Điền → Landmark 81 → Nhà thờ Đức Bà | 1 |
| Đảo cả list `[0, 4]` | Nhà thờ Đức Bà → Landmark 81 → Thảo Điền → Kho Quận 1 → Chợ Bến Thành | 2 |

Gọi `A` là đoạn trước điểm thứ `k` và `B` là đoạn từ điểm thứ `k` đến cuối. Hai lần đảo đầu tạo `đảo(A) + đảo(B)`. Đảo toàn bộ đổi thứ tự hai đoạn và đảo nội bộ mỗi đoạn thêm một lần, thu được `B + A` với thứ tự ban đầu trong từng đoạn.

Với `k > 1`, mỗi lần đảo đoạn dài `m` cần `m // 2` lần đổi chỗ. Tổng số là `(k - 1) // 2 + (n - k + 1) // 2 + n // 2`. Tổng bằng `n` nếu hai đoạn đều có độ dài chẵn, và bằng `n - 1` trong các trường hợp còn lại. Ví dụ trên có `1 + 1 + 2 = 4` lần đổi chỗ. Với `k = 1`, hàm trả về ngay `0`.

Đảo cả lộ trình tốn `O(n)` thời gian. Xoay với `k > 1` tốn `O(n)` thời gian và với `k = 1` tốn `O(1)`. Cả hai thao tác dùng `O(1)` bộ nhớ phụ vì chỉ giữ các chỉ số, bộ đếm và phần tử đang đổi chỗ. Cách xoay bằng `route[k - 1:] + route[:k - 1]` tạo các list lát cắt và list kết quả, cần `O(n)` bộ nhớ phụ.
