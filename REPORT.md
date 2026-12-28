# Báo cáo script, 2026-12-28

In đầy đủ, chưa cắt. Chạy lại bằng `npm run build` và `npm run check`. Cỡ chữ tối thiểu từ bản này là 48 px.

Script đo được nhãn, viền, gạch biển và luật nét. Nó **không** đo được: nhãn che người hoặc vật, hình có đúng sự thật không, bố cục có dễ hiểu không. Ba điều đó phải nhìn bằng mắt.

## 1. Bản này: đo trên khung hình thật

```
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat07, 20 khung hình đo trên Chrome, mỗi 15 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat08, 32 khung hình đo trên Chrome, mỗi 15 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat20, 26 khung hình đo trên Chrome, mỗi 15 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat21, 28 khung hình đo trên Chrome, mỗi 15 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat22, 32 khung hình đo trên Chrome, mỗi 15 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat23, 20 khung hình đo trên Chrome, mỗi 30 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat26, 20 khung hình đo trên Chrome, mỗi 30 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat04, 28 khung hình đo trên Chrome, mỗi 15 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat06, 20 khung hình đo trên Chrome, mỗi 15 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat09, 36 khung hình đo trên Chrome, mỗi 15 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat10, 36 khung hình đo trên Chrome, mỗi 10 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat18, 32 khung hình đo trên Chrome, mỗi 15 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat19, 22 khung hình đo trên Chrome, mỗi 15 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat24, 45 khung hình đo trên Chrome, mỗi 10 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat25, 22 khung hình đo trên Chrome, mỗi 15 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat27, 15 khung hình đo trên Chrome, mỗi 30 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat01, 24 khung hình đo trên Chrome, mỗi 10 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat03, 27 khung hình đo trên Chrome, mỗi 10 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat05, 30 khung hình đo trên Chrome, mỗi 10 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat12, 38 khung hình đo trên Chrome, mỗi 15 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat13, 27 khung hình đo trên Chrome, mỗi 10 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat14, 42 khung hình đo trên Chrome, mỗi 10 khung ===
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

=== KIỂM TRA CHUYỂN ĐỘNG: Beat15, 33 khung hình đo trên Chrome, mỗi 10 khung ===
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
islands in the data: 679 dots drawn: 273
North America without Greenland, million km2: 21.3
eye (262, 772) sight at island 707 sea at island 883
beat 20 ends (362.1428571428571, 716.0) (1448.571428571429, 460.0) | beat 21 points (1453.9999999999986, 570.0) (1393.9999999999986, 728.4000000000001)
beat 22 course over land, px: 0.0
taiwan 755 310
malay 611 478
madagascar 176 673
rapa_nui 1771 738
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_0.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_0_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_0_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_0_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_0_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_0_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_1.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_1_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_1_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_1_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_1_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_1_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_2.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_2_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_2_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_2_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_2_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_2_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_3.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_3_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_3_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_3_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_3_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_3_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_4.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_4_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_4_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_4_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_4_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/finger_4_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/hand.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/hand_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/hand_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/hand_lines.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/hand_lines_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat01/hand_lines_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat03/islands.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat03/islands_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat03/islands_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat03/north_america.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat03/north_america_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat03/north_america_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat03/sea.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat03/sea_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat03/sea_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/canoe.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/canoe_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/canoe_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/course.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/course_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/course_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/disc.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/disc_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/disc_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/front.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/front_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/front_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/onward.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/onward_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/onward_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/stop.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/stop_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat04/stop_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_1.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_1_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_1_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_2.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_2_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_2_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_3.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_3_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_3_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_4.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_4_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_4_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_5.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_5_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_5_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_6.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_6_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/band_6_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/leaves.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/leaves_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/leaves_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/root.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/root_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat06/root_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_0.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_0_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_0_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_0_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_0_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_0_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_1.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_1_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_1_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_1_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_1_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_1_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_2.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_2_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_2_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_2_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_2_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_2_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_3.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_3_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_3_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_3_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_3_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_3_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_4.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_4_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_4_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_4_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_4_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_4_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_5.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_5_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_5_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_5_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_5_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_5_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_6.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_6_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_6_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_6_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_6_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_6_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_7.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_7_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_7_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_7_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_7_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat07/icon_7_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/end_luzon.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/end_luzon_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/end_luzon_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/end_taiwan.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/end_taiwan_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/end_taiwan_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/glow.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/glow_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/glow_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/light_0.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/light_0_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/light_0_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/light_1.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/light_1_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/light_1_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/light_2.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/light_2_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/light_2_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/light_3.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/light_3_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/light_3_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/threads_luzon.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/threads_luzon_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/threads_luzon_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/threads_taiwan.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/threads_taiwan_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat08/threads_taiwan_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_0.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_0_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_0_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_1.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_1_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_1_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_2.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_2_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_2_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_3.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_3_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_3_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_4.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_4_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_4_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_5.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_5_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_5_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_6.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_6_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/fleet_6_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/ground.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/ground_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/ground_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/one.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/one_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/one_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/village_left.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/village_left_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/village_left_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/village_right.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/village_right_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/village_right_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/word_0.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/word_0_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/word_0_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/word_1.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/word_1_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/word_1_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/word_2.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/word_2_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/word_2_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/word_3.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/word_3_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat09/word_3_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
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
=== LUẬT PHONG CÁCH: frames/beats/beat11/float_near.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/float_near_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/float_near_line.svg ===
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
=== LUẬT PHONG CÁCH: frames/beats/beat11/float_new_near.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/float_new_near_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/float_new_near_line.svg ===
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
=== LUẬT PHONG CÁCH: frames/beats/beat11/hull_near.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/hull_near_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/hull_near_line.svg ===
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
=== LUẬT PHONG CÁCH: frames/beats/beat11/sea_near.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/sea_near_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat11/sea_near_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/canoe.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/canoe_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/canoe_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/sea.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/sea_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/sea_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/sky.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/sky_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/sky_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/star.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/star_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/star_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/star_lit.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/star_lit_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/star_lit_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/track.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/track_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/track_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/water.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/water_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat12/water_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/canoe.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/canoe_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/canoe_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/clouds.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/clouds_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/clouds_left.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/clouds_left_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/clouds_left_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/clouds_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/clouds_right.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/clouds_right_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/clouds_right_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/sea.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/sea_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/sea_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/sky.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/sky_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/sky_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/swell.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/swell_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat13/swell_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/birds_home.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/birds_home_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/birds_home_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/birds_out.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/birds_out_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/birds_out_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/canoe.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/canoe_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/canoe_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/cloud.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/cloud_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/cloud_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/front.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/front_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/front_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/island.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/island_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/island_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/sea.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/sea_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/sea_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/sight.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/sight_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/sight_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/sun.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/sun_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat14/sun_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/bananas.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/bananas_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/bananas_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/boat.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/boat_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/boat_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/chicken.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/chicken_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/chicken_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/dog.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/dog_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/dog_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/pig.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/pig_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/pig_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/sea.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/sea_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/sea_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/shoot.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/shoot_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/shoot_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/shoots.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/shoots_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/shoots_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/taro.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/taro_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/taro_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/yams.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/yams_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat15/yams_line.svg ===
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
=== LUẬT PHONG CÁCH: frames/beats/beat17/sea_night.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/sea_night_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat17/sea_night_line.svg ===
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
=== LUẬT PHONG CÁCH: frames/beats/beat18/boat.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/boat_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/boat_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/dried.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/dried_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/dried_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/fermented.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/fermented_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/fermented_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/fishing.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/fishing_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/fishing_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/fresh.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/fresh_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/fresh_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/gourd.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/gourd_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/gourd_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/rain.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/rain_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/rain_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/runoff.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/runoff_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/runoff_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/sail.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/sail_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/sail_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/sea.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/sea_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat18/sea_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/deck.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/deck_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/deck_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/looking.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/looking_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/looking_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/mending.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/mending_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/mending_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/sea_back.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/sea_back_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/sea_back_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/sea_front.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/sea_front_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/sea_front_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/singing.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/singing_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/singing_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/sun.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/sun_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat19/sun_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat20/end_east.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat20/end_east_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat20/end_east_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat20/end_west.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat20/end_west_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat20/end_west_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat20/thread.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat20/thread_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat20/thread_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/gap.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/gap_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/gap_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/helix.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/helix_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/helix_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/madagascar.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/madagascar_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/madagascar_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/speech.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/speech_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/speech_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/start.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/start_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/start_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/thread_dna.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/thread_dna_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/thread_dna_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/thread_language.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/thread_language_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/thread_language_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/window.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/window_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat21/window_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat22/line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat22/line_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat22/line_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat22/ship.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat22/ship_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat22/ship_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/focus.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/focus_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/focus_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/from_africa.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/from_africa_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/from_africa_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/from_asia.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/from_asia_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/from_asia_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/island.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/island_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/island_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/meeting.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/meeting_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/meeting_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/mung_old.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/mung_old_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/mung_old_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/rice_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/rice_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/rice_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/rice_old.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/rice_old_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/rice_old_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/soil_0.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/soil_0_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/soil_0_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/soil_1.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/soil_1_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/soil_1_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/soil_2.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/soil_2_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/soil_2_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/soil_3.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/soil_3_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat23/soil_3_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat25/ground.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat25/ground_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat25/ground_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat25/left.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat25/left_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat25/left_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat25/right.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat25/right_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat25/right_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat25/space.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat25/space_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat25/space_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_0.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_0_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_0_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_0_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_0_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_0_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_1.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_1_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_1_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_1_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_1_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_1_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_2.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_2_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_2_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_2_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_2_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_2_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_3.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_3_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_3_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_3_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_3_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_3_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_4.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_4_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_4_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_4_new.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_4_new_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/finger_4_new_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/hand.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/hand_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/hand_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/hand_lines.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/hand_lines_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/hand_lines_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/place_madagascar.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/place_madagascar_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/place_madagascar_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/place_malay.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/place_malay_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/place_malay_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/place_rapa_nui.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/place_rapa_nui_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/place_rapa_nui_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/place_taiwan.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/place_taiwan_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat26/place_taiwan_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/canoe.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/canoe_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/canoe_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/crease_red.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/crease_red_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/crease_red_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/finger_0.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/finger_0_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/finger_0_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/finger_1.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/finger_1_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/finger_1_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/finger_2.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/finger_2_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/finger_2_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/finger_3.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/finger_3_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/finger_3_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/finger_4.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/finger_4_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/finger_4_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_0.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_0_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_0_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_1.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_1_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_1_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_2.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_2_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_2_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_3.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_3_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_3_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_4.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_4_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_4_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_5.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_5_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_5_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_lines.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_lines_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/hand_lines_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/sea.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/sea_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/sea_line.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/wake.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/wake_fill.svg ===
  [ĐẠT] Bảng màu (6 màu và bản nhạt 60%)
  [ĐẠT] Hai độ dày nét (8 và 3 px)
  [ĐẠT] Không gradient, blur, ảnh nhúng
  [ĐẠT] Không có chữ trong hình
  [ĐẠT] Lớp nét chỉ có nét, lớp màu chỉ có màu
=== LUẬT PHONG CÁCH: frames/beats/beat27/wake_line.svg ===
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
