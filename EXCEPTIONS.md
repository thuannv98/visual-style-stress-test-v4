# EXCEPTIONS — Ngoại lệ có chủ đích (v7)

1. **Zoom-out toàn cảnh cuối Khung 1 (vượt giới hạn 8% / 5s ở Mục 8)**
   - Trạng thái: `scale` từ `1.0` về `0.6171` (`5.2s -> 6.0s`), giữ toàn cảnh `6.0s -> 7.0s`.
   - Lý do: Cần thu trọn tuyến từ Madagascar tới Rapa Nui vào khung 1920x1080 cân giữa ~90% diện tích.
   - Đề xuất: Bổ sung ngoại lệ *Reveal Pull-back* vào luật v0.2.

2. **Nét chi tiết 3px cho đảo nhỏ**
   - Trạng thái: Các đảo nhỏ dùng `3px` thay vì `8px` ở tọa độ gốc.
   - Lý do: Viền `8px` lấn át đảo nhỏ.
