# Phân tích và thiết kế: yêu cầu đặt xe lặp

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `first_repeat_v1` | `requests: list[str]`; chuỗi có thể có khoảng trắng/chữ thường | tuple `(i, j)` với `i` là vị trí lần đầu, `j` vị trí lặp sớm nhất, đếm từ 1 | `None` cho `[]`, một phần tử và danh sách không lặp |
| `first_repeat_v2` | `requests: list[str]`; chuỗi có thể có khoảng trắng/chữ thường | Cùng tuple `(i, j)` của giải pháp 1 | Cùng `None` của giải pháp 1 |
| `repeat_message` | `requests: list[str]` | Chuỗi thông báo kèm vị trí, tên chuẩn hóa | Không lặp: `"Không có yêu cầu lặp trong N yêu cầu."` |

## 2. Giải pháp 1

Ý tưởng:
So từng yêu cầu hiện tại, từ trái sang phải, với mọi yêu cầu đứng trước nó; dừng ngay tại lần lặp đầu tiên tìm được.

Minh họa trên ví dụ ở mục 1:
`KH001` ở 1, `KH002` ở 2, `KH003` ở 3. Tại vị trí 4 chuẩn hóa `KH002>HOANKIEM`, trùng vị trí 2 nên trả `(2, 4)`.

Mã giả:
```
for j in 1..len(requests)-1:
    for i in 0..j-1:
        if normalize(requests[j]) == normalize(requests[i]):
            return (i+1, j+1)
return None
```

## 3. Giải pháp 2

Ý tưởng:
Dùng dict lưu lần xuất hiện chuẩn hóa đầu tiên. Vì duyệt lần lặp sớm nhất là duyệt từ trái sang phải, lần gặp thứ hai đầu tiên chính là kết quả cần tìm.

Minh họa trên ví dụ ở mục 1:
Lần 1 lưu `KH001:1`, lần 2 lưu `KH002:2`, lần 3 lưu `KH003:3`; lần 4 tìm thấy `KH002` đã tồn tại với vị trí 2 nên trả `(2,4)`.

Mã giả:
```
seen = {}
for j, request in enumerate(requests, 1):
    key = normalize(request)
    if key in seen: return (seen[key], j)
    seen[key] = j
return None
```

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| 2.000 | 0.1247 | 0.000514 | 1.999.000 | 2.000 tra truy cập |
| 4.000 | 0.5075 | 0.000812 | 7.998.000 | 4.000 tra truy cập |
| 8.000 | 2.0889 | 0.001560 | 31.996.000 | 8.000 tra truy cập |

Phiên bản Python và máy đo: Python 3.14.5 (MSC v.1944 64-bit) trên ASUS TUF Gaming F15, Intel Core i5-12500H, RAM 15.6 GB. Đo bằng `timeit`, mỗi trường hợp là danh sách chuỗi không lặp.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n^2) | Trung bình O(n), trường hợp hash xấu O(n) |
| Bộ nhớ phụ (Big-O) | O(1) | O(n) |
| Kết quả đo | Tăng gần bốn lần khi n gấp đôi | Gần tuyến tính |
| Dễ đọc, dễ bảo trì | Dễ hiểu, mã ngắn | Rõ ràng, cần hiểu dict |
| Phù hợp với bối cảnh | Không phù hợp 200.000 yêu cầu | Rất phù hợp |

Giải pháp được chọn và lý do: chọn giải pháp 2 cho `repeat_message` vì xử lý 200.000 yêu cầu trong khoảng thời gian cố định và nhanh hơn đáng kể, đổi lấy bộ nhớ O(n) mà giới hạn dữ liệu chấp nhận được.

## 6. Chạy tay

| Yêu cầu | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| `A` | `{}`; không lặp; 0 so sánh | `{}`; không lặp |
| `B` | So `B` với `A`, khác; 1 | `{A:1,B:2}` |
| `B` lần 3 | So `B` với `A`, `B` -> trùng; 2; trả `(2,3)` | Tìm thấy `B:2`, trả `(2,3)` |

Trên ví dụ đủ 5 yêu cầu: GP1 thực hiện 1+2+3+1 =7 phép so sánh tới lần trùng (tính tổng các so sánh khác nhau), GP2 thực hiện 4 tra dict.
