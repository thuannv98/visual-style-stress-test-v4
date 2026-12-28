# Ngoại lệ và luật chưa đạt

## Ngoại lệ có chủ đích

1. **Kéo ra toàn cảnh, Khung 1:** tỷ lệ 1,0 về 0,58 trong 0,8 giây, vượt giới hạn 8% mỗi 5 giây. Giữ toàn cảnh khoảng 2 giây. Nhãn ẩn trong lúc kéo để không bao giờ nhỏ hơn 36 px.
2. **Tiêu đề Khung 1 mờ đi trước khi camera lướt** và trở lại ở dải trống phía trên. Đây là một trong ba cách nêu ở `docs/03` mục 8.12.
3. **Khung 4 đối xứng**, điểm nhìn nằm giữa thay vì ở giao điểm tam phân, vì công trình đối xứng.
4. **Hình nhỏ hoặc ở xa dùng nét 3 px** (đảo nhỏ, quan trên chòi, tháp nhỏ).

## Chưa đạt hoặc cần chủ kênh quyết

1. **Chữ 36 px vẫn nhỏ trên điện thoại.** Ở bề rộng 360 px, chữ chỉ còn khoảng 7 px: đọc được nhưng phải cố. Đề xuất tăng tối thiểu lên 48 px.
2. **Khung 2 dày chi tiết.** Ở 360 px vẫn thấy vách đỏ, nhưng người ngủ và hàng hóa thành họa tiết. Phương án rút gọn: 7 khoang thay vì 13, bỏ người ngủ.
3. **Phông Georgia không có trên mọi máy**, nên cùng một code cho ra hình khác nhau. Đã đổi sang Gelasio (OFL, cùng độ rộng chữ với Georgia), cài qua npm. Phông chính thức của kênh vẫn chưa chốt.
4. **Mẫu nét đứt đổi từ 16,12 sang 14,18**, vì đầu nét tròn 8 px gần như lấp kín khoảng hở.
