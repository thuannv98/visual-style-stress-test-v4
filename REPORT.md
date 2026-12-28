# Báo cáo script, 2026-12-28

In đầy đủ, chưa cắt. Chạy lại bằng `npm run build` và `npm run check`. Cỡ chữ tối thiểu từ bản này là 48 px.

Script đo được nhãn, viền, gạch biển và luật nét. Nó **không** đo được: nhãn che người hoặc vật, hình có đúng sự thật không, bố cục có dễ hiểu không. Ba điều đó phải nhìn bằng mắt.

## 1. Bản này: đo trên khung hình thật

```
=== KIỂM TRA CHUYỂN ĐỘNG: ZhengHeDemo, 10 khung hình đo trên Chrome, mỗi 15 khung ===
  [ĐẠT] CỠ CHỮ
  [ĐẠT] SỐ TỪ
  [ĐẠT] TIÊU ĐỀ
  [ĐẠT] NHÃN CHẠM NHÃN
  [ĐẠT] NHÃN CHẠM TUYẾN
  [ĐẠT] NHÃN ĐÈ BỜ BIỂN
  [ĐẠT] VIỀN KHUNG
  [ĐẠT] GẠCH BIỂN
  [ĐẠT] GIỮ TOÀN CẢNH
=> ĐẠT

=== KIỂM TRA CHUYỂN ĐỘNG: Frame1, 50 khung hình đo trên Chrome, mỗi 5 khung ===
  [ĐẠT] CỠ CHỮ
  [ĐẠT] SỐ TỪ
  [ĐẠT] TIÊU ĐỀ
  [ĐẠT] NHÃN CHẠM NHÃN
  [ĐẠT] NHÃN CHẠM TUYẾN
  [ĐẠT] NHÃN ĐÈ BỜ BIỂN
  [ĐẠT] VIỀN KHUNG
  [ĐẠT] GẠCH BIỂN
  [ĐẠT] GIỮ TOÀN CẢNH
  Giữ toàn cảnh: 1.9 giây
=> ĐẠT

=== KIỂM TRA CHUYỂN ĐỘNG: Beat02, 40 khung hình đo trên Chrome, mỗi 15 khung ===
  [ĐẠT] CỠ CHỮ
  [ĐẠT] SỐ TỪ
  [ĐẠT] TIÊU ĐỀ
  [ĐẠT] NHÃN CHẠM NHÃN
  [ĐẠT] NHÃN CHẠM TUYẾN
  [ĐẠT] NHÃN ĐÈ BỜ BIỂN
  [ĐẠT] VIỀN KHUNG
  [ĐẠT] GẠCH BIỂN
  [ĐẠT] GIỮ TOÀN CẢNH
=> ĐẠT

=== KIỂM TRA CHUYỂN ĐỘNG: Beat11, 30 khung hình đo trên Chrome, mỗi 15 khung ===
  [ĐẠT] CỠ CHỮ
  [ĐẠT] SỐ TỪ
  [ĐẠT] TIÊU ĐỀ
  [ĐẠT] NHÃN CHẠM NHÃN
  [ĐẠT] NHÃN CHẠM TUYẾN
  [ĐẠT] NHÃN ĐÈ BỜ BIỂN
  [ĐẠT] VIỀN KHUNG
  [ĐẠT] GẠCH BIỂN
  [ĐẠT] GIỮ TOÀN CẢNH
=> ĐẠT

=== KIỂM TRA CHUYỂN ĐỘNG: Beat16, 38 khung hình đo trên Chrome, mỗi 15 khung ===
  [ĐẠT] CỠ CHỮ
  [ĐẠT] SỐ TỪ
  [ĐẠT] TIÊU ĐỀ
  [ĐẠT] NHÃN CHẠM NHÃN
  [ĐẠT] NHÃN CHẠM TUYẾN
  [ĐẠT] NHÃN ĐÈ BỜ BIỂN
  [ĐẠT] VIỀN KHUNG
  [ĐẠT] GẠCH BIỂN
  [ĐẠT] GIỮ TOÀN CẢNH
=> ĐẠT

=== KIỂM TRA CHUYỂN ĐỘNG: Beat17, 28 khung hình đo trên Chrome, mỗi 15 khung ===
  [ĐẠT] CỠ CHỮ
  [ĐẠT] SỐ TỪ
  [ĐẠT] TIÊU ĐỀ
  [ĐẠT] NHÃN CHẠM NHÃN
  [ĐẠT] NHÃN CHẠM TUYẾN
  [ĐẠT] NHÃN ĐÈ BỜ BIỂN
  [ĐẠT] VIỀN KHUNG
  [ĐẠT] GẠCH BIỂN
  [ĐẠT] GIỮ TOÀN CẢNH
=> ĐẠT

=== KIỂM TRA CHUYỂN ĐỘNG: Beat16b, 57 khung hình đo trên Chrome, mỗi 10 khung ===
  [ĐẠT] CỠ CHỮ
  [ĐẠT] SỐ TỪ
  [ĐẠT] TIÊU ĐỀ
  [ĐẠT] NHÃN CHẠM NHÃN
  [ĐẠT] NHÃN CHẠM TUYẾN
  [ĐẠT] NHÃN ĐÈ BỜ BIỂN
  [ĐẠT] VIỀN KHUNG
  [ĐẠT] GẠCH BIỂN
  [ĐẠT] GIỮ TOÀN CẢNH
=> ĐẠT

=== KIỂM TRA CHUYỂN ĐỘNG: Beat17b, 28 khung hình đo trên Chrome, mỗi 15 khung ===
  [ĐẠT] CỠ CHỮ
  [ĐẠT] SỐ TỪ
  [ĐẠT] TIÊU ĐỀ
  [ĐẠT] NHÃN CHẠM NHÃN
  [ĐẠT] NHÃN CHẠM TUYẾN
  [ĐẠT] NHÃN ĐÈ BỜ BIỂN
  [ĐẠT] VIỀN KHUNG
  [ĐẠT] GẠCH BIỂN
  [ĐẠT] GIỮ TOÀN CẢNH
=> ĐẠT

=== KIỂM TRA CHUYỂN ĐỘNG: Frame2, 1 khung hình đo trên Chrome, mỗi 150 khung ===
  [ĐẠT] CỠ CHỮ
  [ĐẠT] SỐ TỪ
  [ĐẠT] TIÊU ĐỀ
  [ĐẠT] NHÃN CHẠM NHÃN
  [ĐẠT] NHÃN CHẠM TUYẾN
  [ĐẠT] NHÃN ĐÈ BỜ BIỂN
  [ĐẠT] VIỀN KHUNG
  [ĐẠT] GẠCH BIỂN
  [ĐẠT] GIỮ TOÀN CẢNH
=> ĐẠT

=== KIỂM TRA CHUYỂN ĐỘNG: Frame3, 1 khung hình đo trên Chrome, mỗi 150 khung ===
  [ĐẠT] CỠ CHỮ
  [ĐẠT] SỐ TỪ
  [ĐẠT] TIÊU ĐỀ
  [ĐẠT] NHÃN CHẠM NHÃN
  [ĐẠT] NHÃN CHẠM TUYẾN
  [ĐẠT] NHÃN ĐÈ BỜ BIỂN
  [ĐẠT] VIỀN KHUNG
  [ĐẠT] GẠCH BIỂN
  [ĐẠT] GIỮ TOÀN CẢNH
=> ĐẠT

=== KIỂM TRA CHUYỂN ĐỘNG: CharacterSheet, 1 khung hình đo trên Chrome, mỗi 150 khung ===
  [ĐẠT] CỠ CHỮ
  [ĐẠT] SỐ TỪ
  [ĐẠT] TIÊU ĐỀ
  [ĐẠT] NHÃN CHẠM NHÃN
  [ĐẠT] NHÃN CHẠM TUYẾN
  [ĐẠT] NHÃN ĐÈ BỜ BIỂN
  [ĐẠT] VIỀN KHUNG
  [ĐẠT] GẠCH BIỂN
  [ĐẠT] GIỮ TOÀN CẢNH
=> ĐẠT

=== KIỂM TRA CHUYỂN ĐỘNG: Frame4, 1 khung hình đo trên Chrome, mỗi 150 khung ===
  [ĐẠT] CỠ CHỮ
  [ĐẠT] SỐ TỪ
  [ĐẠT] TIÊU ĐỀ
  [ĐẠT] NHÃN CHẠM NHÃN
  [ĐẠT] NHÃN CHẠM TUYẾN
  [ĐẠT] NHÃN ĐÈ BỜ BIỂN
  [ĐẠT] VIỀN KHUNG
  [ĐẠT] GẠCH BIỂN
  [ĐẠT] GIỮ TOÀN CẢNH
=> ĐẠT
```

## 2. Chứng minh script bắt được lỗi: cùng script chạy trên v10 (commit 05115e9), khi mức tối thiểu còn là 36 px

```
=== KIỂM TRA CHUYỂN ĐỘNG: Frame1, 42 khung hình đo trên Chrome, mỗi 5 khung ===
  [TRƯỢT] CỠ CHỮ
      CỠ CHỮ: 'Taiwan' dưới 36 px (0.5 đến 5.5 giây, tệ nhất 30 px)
      CỠ CHỮ: 'Island Southeast Asia' dưới 36 px (1.7 đến 5.5 giây, tệ nhất 30 px)
      CỠ CHỮ: 'Madagascar' dưới 36 px (3.3 đến 4.2 giây, tệ nhất 34 px)
      CỠ CHỮ: 'Melanesia' dưới 36 px (4.3 đến 5.5 giây, tệ nhất 25 px)
      CỠ CHỮ: 'Polynesia' dưới 36 px (4.8 đến 5.5 giây, tệ nhất 25 px)
      CỠ CHỮ: 'Rapa Nui (Easter Island)' dưới 36 px (5.3 đến 5.5 giây, tệ nhất 30 px)
  [TRƯỢT] TIÊU ĐỀ
      TIÊU ĐỀ: chạm hoặc che 'Taiwan' (4.5 đến 5.3 giây, tệ nhất 0 px)
  [ĐẠT] NHÃN CHẠM NHÃN
  [ĐẠT] NHÃN CHẠM TUYẾN
  [ĐẠT] NHÃN ĐÈ BỜ BIỂN
  [TRƯỢT] VIỀN KHUNG
      VIỀN KHUNG: 'Rapa Nui (Easter Island)' cách viền dưới 24 px (5.7 đến 6.8 giây, tệ nhất -82 px)
  [TRƯỢT] GẠCH BIỂN
      GẠCH BIỂN: khoảng cách trên màn hình đổi 1.62 lần khi zoom (0.0 đến 0.0 giây)
  [TRƯỢT] GIỮ TOÀN CẢNH
      GIỮ TOÀN CẢNH: 1.0 giây, cần ít nhất 1.5 (6.8 đến 6.8 giây)
  Giữ toàn cảnh: 1.0 giây
=> TRƯỢT

=== KIỂM TRA CHUYỂN ĐỘNG: ZhengHeDemo, 30 khung hình đo trên Chrome, mỗi 5 khung ===
  [TRƯỢT] CỠ CHỮ
      CỠ CHỮ: 'Nanjing' dưới 36 px (0.5 đến 4.8 giây, tệ nhất 34 px)
      CỠ CHỮ: 'Malacca' dưới 36 px (1.7 đến 4.8 giây, tệ nhất 34 px)
      CỠ CHỮ: 'Calicut' dưới 36 px (2.8 đến 4.8 giây, tệ nhất 34 px)
      CỠ CHỮ: 'Hormuz' dưới 36 px (3.8 đến 4.8 giây, tệ nhất 34 px)
  [TRƯỢT] TIÊU ĐỀ
      TIÊU ĐỀ: chạm hoặc che 'Hormuz' (3.8 đến 4.8 giây, tệ nhất 0 px)
  [ĐẠT] NHÃN CHẠM NHÃN
  [ĐẠT] NHÃN CHẠM TUYẾN
  [ĐẠT] NHÃN ĐÈ BỜ BIỂN
  [ĐẠT] VIỀN KHUNG
  [ĐẠT] GẠCH BIỂN
  [ĐẠT] GIỮ TOÀN CẢNH
=> TRƯỢT
```

Mục "tuyến chạy trên đất liền" ở phần 3 dùng bờ biển Natural Earth, nên không so được với đa giác thô của v10.

## 3. Bản này: luật đọc được từ tệp

```
=== DỮ LIỆU BẢN ĐỒ: data/map_austronesia.json ===
  [ĐẠT] Tuyến 'route_main' chạy trên đất liền 0 px
  [ĐẠT] Tuyến 'route_west' chạy trên đất liền 0 px
  [ĐẠT] Tuyến 'route_east' chạy trên đất liền 1 px
=== DỮ LIỆU BẢN ĐỒ: data/map_zheng_he.json ===
  [ĐẠT] Tuyến 'route_zheng_he' chạy trên đất liền 10 px
=== LUẬT PHONG CÁCH: frames/beats/beat11/deck_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/deck_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/deck_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/float.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/float_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/float_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/float_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/float_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/float_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/food.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/food_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/food_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/hull2.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/hull2_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/hull2_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/hull2_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/hull2_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/hull2_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/hulls.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/hulls_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/hulls_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/person.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/person_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/person_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/pig.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/pig_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/pig_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/plant.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/plant_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/plant_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/sea.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/sea_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/sea_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat16/canoe.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat16/canoe_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat16/canoe_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat16/sea_back.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat16/sea_back_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat16/sea_back_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat16/sea_front.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat16/sea_front_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat16/sea_front_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/bed_a.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/bed_a_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/bed_a_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/bed_b.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/bed_b_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/bed_b_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/canoe.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/canoe_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/canoe_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/cut.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/cut_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/cut_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/deck.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/deck_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/deck_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/deck_navigator.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/deck_navigator_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/deck_navigator_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/helm_a.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/helm_a_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/helm_a_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/helm_b.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/helm_b_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/helm_b_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/night.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/night_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/night_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/rig.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/rig_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/rig_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/sea_back.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/sea_back_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/sea_back_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/sea_front.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/sea_front_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/sea_front_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/sun.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/sun_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/sun_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/character_sheet.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/character_sheet_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/character_sheet_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/demo_zheng_he.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/demo_zheng_he_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/demo_zheng_he_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/frame1_austronesia.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/frame1_austronesia_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/frame1_austronesia_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/frame2_ship.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/frame2_ship_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/frame2_ship_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/frame3_exam.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/frame3_exam_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/frame3_exam_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/frame4_borobudur.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/frame4_borobudur_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/frame4_borobudur_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/rig/candidate_standing.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/rig/candidate_walking_1.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/rig/candidate_walking_2.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/rig/candidate_writing.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu

=> TỔNG KẾT: ĐẠT
```
