# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Chưa cập nhật
- **Lớp:** Chưa cập nhật
- **Link repository:** https://git.rikkei.edu.vn/it108_k25-thanhdai/baitap1
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel Core i5-1135G7 @ 2.40GHz, Windows 11, Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` | Enqueue/dequeue O(1), xem đầu O(1) | Phù hợp FIFO và cần thêm cuối/lấy đầu nhanh | `list` vì `pop(0)` O(n); `deque` bị cấm cho cài đặt LinkedQueue |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` | Dequeue O(1) | Tách rõ hai mức ưu tiên và giữ thứ tự FIFO | Một queue duy nhất khó áp dụng quy tắc ưu tiên liên tiếp |
| Xe rời hàng chờ (FR-07) | Duyệt `LinkedQueue` | Tìm/xóa O(n) | Không cần cài đặt ngoài; tìm theo biển số ở hàng ưu tiên trước | `list.remove()` O(n) nhưng không đáp ứng yêu cầu dùng linked structure |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `LinkedStack` cho hai ngăn xếp lịch sử | Push/pop O(1) | Ghi lại thao tác gần nhất và đảo ngược theo LIFO | `list` có thể dùng nhưng không theo yêu cầu cấu trúc liên kết |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | Append O(1), tự bỏ phần tử cũ | Giữ đúng 5 xe mới nhất và tự giới hạn độ dài | `list` phải cắt thủ công và có thể O(n) |
| Tính tiền theo bậc (FR-08) | Đệ quy trên bảng giá | O(b), b là số bậc | Trực tiếp mô tả từng bậc và đáp ứng yêu cầu không dùng vòng lặp | Vòng lặp bị cấm trong hàm; duyệt bảng bằng `for` không phù hợp |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Chỉ tạo node và cập nhật `tail`/`_size` |
| LinkedQueue.dequeue | O(1) | Chỉ cập nhật `head`, `tail` và `_size` |
| LinkedQueue.roi_hang | O(n) | Có thể phải duyệt đến cuối để tìm giá trị |
| LichSac.huy_lich | O(n) | `list.index()` tìm vị trí và `pop()` dịch các phần tử sau nó |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Chèn lại tại vị trí đã lưu có thể dịch phần tử sau vị trí |
| TramSac.xe_den | O(n) | Kiểm tra trùng bằng cách chuyển hai hàng sang list |
| TramSac.goi_xe | O(1) | Chỉ dequeue một hàng, cập nhật bộ đếm và deque 5 phần tử |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
 n | list pop(0) (ms) | LinkedQueue dequeue (ms) | deque popleft (ms)
100 | 0.0 | 0.1 | 0.0
1000 | 0.3 | 0.6 | 0.1
5000 | 113.6 | 2.8 | 0.7
10000 | 385.3 | 6.4 | 1.5

```

Khi n tăng từ 1000 lên 5000, `list.pop(0)` tăng rất mạnh vì mỗi lần xóa đầu phải dịch toàn bộ phần tử còn lại. `LinkedQueue` và `deque` giữ thời gian gần tuyến tính vì xóa đầu là O(1). Với n gấp đôi ở vùng lớn, `list.pop(0)` tăng gần bậc hai còn hai cách còn lại tăng khoảng tuyến tính. Vì VoltGo cần gọi xe theo FIFO với nhiều thao tác, nên dùng `LinkedQueue` để đáp ứng yêu cầu cấu trúc dữ liệu và giữ dequeue O(1).

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt đúng mọi phần tử và cộng `kwh` |
| ai_bo_phien_xong | Sai | O(n) | Xóa trực tiếp khi duyệt nên bỏ sót phần tử liên tiếp và thay đổi danh sách đầu vào |
| ai_dem_luot | Đúng kết quả | O(n²) | Mỗi phần tử tạo list comprehension và gọi `count()` nên lặp lại nhiều lần |
