# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Copilot SDK trong VS Code | Không có link chia sẻ (môi trường nội bộ) | Hoàn thiện mã nguồn, kiểm thử và phân tích mini project |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | giữ | Dữ liệu `[{"kwh": 10}, {"kwh": 20}]` -> 30 | Đúng yêu cầu, O(n), không thay đổi dữ liệu |
| ai_bo_phien_xong | sửa | `[xong, xong, dang_sac]` -> hàm AI còn `"xong"` | Xóa trong lúc duyệt làm bỏ sót và thay đổi danh sách đầu vào |
| ai_dem_luot | loại bỏ | `["A", "A", "B"]` -> kết quả đúng nhưng thời gian O(n²) | Kết quả đúng nhưng mỗi phần tử lại quét danh sách; không dùng trong bản sửa hiện tại |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Hàm `ai_bo_phien_xong` dùng `ds_phien.remove(phien)` trong khi duyệt. Với dữ liệu `[xong, xong, dang_sac]`, phần tử đầu bị xóa, iterator nhảy sang phần tử `dang_sac`, nên phần tử `xong` thứ hai vẫn còn trong kết quả. Đồng thời danh sách đầu vào cũng bị thay đổi. Tôi phát hiện bằng test với hai phiên `"xong"` liên tiếp, rồi viết `bo_phien_xong` tạo list mới bằng điều kiện `trang_thai != "xong"`; bản sửa O(n) và không sửa dữ liệu đầu vào.
