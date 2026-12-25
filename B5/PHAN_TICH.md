# Phân tích lỗi: thứ tự gọi khách lên xe
## 1. Chạy tay mã hiện tại
| Vòng | app còn lại | counter còn lại | Cặp so sánh | result |
| 1 | V512 (07:05) V430 (07:20) V601 (08:00) | V108 (07:05) V220 (07:40) V305 (09:10) | 07:05 V512 <= 07:05 V108 là sai | V108 |
| 2 | V512 (07:05) V430 (07:20) V601 (08:00) | V220 (07:40) V305 (09:10) | 07:05 V512 <= 07:40 V220 là đúng | V108 V512 |
| 3 | V430 (07:20) V601 (08:00) | V220 (07:40) V305 (09:10) | 07:20 V430 <= 07:40 V220 là đúng | V108 V512 V430 |
| 4 | V601 (08:00) | V220 (07:40) V305 (09:10) | 08:00 V601 <= 07:40 V220 là sai | V108 V512 V430 V220 |
| 5 | V601 (08:00) | V305 (09:10) | 08:00 V601 <= 09:10 V305 là đúng | V108 V512 V430 V220 V601 |
sau vòng 5 thì app rỗng nên dừng vòng while trong khi counter vẫn còn V305 ở giờ 09:10
vòng for thứ nhất duyệt app đang rỗng nên không thêm gì vào result
vòng for thứ hai lại tiếp tục duyệt app đang rỗng thay vì counter nên V305 bị bỏ qua hoàn toàn
## 2. Lỗi cùng giờ đặt
lệnh `app[0] <= counter[0]` so sánh cả tuple gồm giờ đặt và mã vé nên khi hai giờ đặt bằng nhau là 07:05 thì python so tiếp sang mã vé là V512 với V108 vì ký tự 5 lớn hơn 1 nên điều kiện sai khiến V108 của quầy lên trước V512 của ứng dụng để sửa lỗi thì chỉ so sánh phần tử đầu tiên là giờ đặt bằng cách viết `app[i][0] <= counter[j][0]`
## 3. Lỗi bỏ sót khách
dòng làm V305 bị bỏ lại là vòng lặp `for time, code in app:` thứ hai ở cuối hàm vì viết nhầm thành duyệt `app` thay vì `counter` nên phần vé còn dư bên quầy không được thêm vào kết quả
lỗi này không lộ ra khi quầy hết vé trước ứng dụng vì lúc đó `counter` đã rỗng hoàn toàn không còn khách nào ở quầy bị bỏ sót
## 4. Lỗi sửa list vào và cách dùng chỉ số
dòng in cuối ra 0 và 1 vì lệnh `pop(0)` lấy trực tiếp phần tử ra khỏi hai list đầu vào sau khi chạy xong `app` bị rút sạch còn 0 vé còn `counter` bị rút 2 vé đầu nên chỉ còn 1 vé cuối cùng là V305 có giờ đặt muộn nhất 09:10
mỗi lần gọi `pop(0)` trên list dài n phần tử sẽ rất chậm vì phải dịch chuyển toàn bộ n - 1 phần tử phía sau lên trước một vị trí tốn khoảng n bước
viết lại vòng lặp bằng hai chỉ số i và j như sau
```python
i = 0
j = 0
while i < len(app) and j < len(counter):
    if app[i][0] <= counter[j][0]:
        result.append(app[i][1])
        i += 1
    else:
        result.append(counter[j][1])
        j += 1
while i < len(app):
    result.append(app[i][1])
    i += 1
while j < len(counter):
    result.append(counter[j][1])
    j += 1
```
## 5. Lỗi ứng với bước nào
lỗi dùng `pop(0)` làm hỏng list vào ứng với bước 1 khởi tạo hai chỉ số i và j thay vì rút phần tử
lỗi so sánh cả mã vé ứng với bước 2 so sánh tiêu chí của hai phần tử hiện tại
lỗi duyệt nhầm `app` hai lần ở cuối ứng với bước 5 nối phần còn lại của cả hai list vào kết quả
## 6. Số phép so sánh và độ phức tạp
trên kịch bản 3 vé ứng dụng và 3 vé quầy thì vòng `while` chạy 5 lần nên hàm thực hiện đúng 5 phép so sánh giờ đặt
với số vé hai nguồn là m và n thì mỗi phần tử chỉ được duyệt qua đúng một lần nên độ phức tạp thời gian là O(m + n)
## 7. Nếu đổi quy định cùng giờ
nếu đổi thành cùng giờ thì khách quầy lên trước thì chỉ cần bỏ đúng một ký tự `=` ở điều kiện `<=` để thành `<` tức là `app[i][0] < counter[j][0]`
## 8. Bộ dữ liệu thử
| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
| app rỗng và counter có 07:00 V1 với 08:00 V2 | V1 V2 | V1 V2 |
| app có 06:00 V900 và counter có 06:00 V001 | V900 V001 | V900 V001 |
| app có 05:00 V1 và counter có 06:00 V2 với 07:00 V3 với 08:00 V4 | V1 V2 V3 V4 | V1 V2 V3 V4 |
| app có 06:00 V2 với 07:00 V3 với 08:00 V4 và counter có 05:00 V1 | V1 V2 V3 V4 | V1 V2 V3 V4 |
