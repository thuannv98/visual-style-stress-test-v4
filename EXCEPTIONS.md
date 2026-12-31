# Ngoại lệ và luật chưa đạt

## Ngoại lệ có chủ đích

1. **Kéo ra toàn cảnh, Khung 1:** tỷ lệ 1,0 về 0,58 trong 0,8 giây, vượt giới hạn 8% mỗi 5 giây. Giữ toàn cảnh khoảng 2 giây. Nhãn ẩn trong lúc kéo để không bao giờ nhỏ hơn 48 px.
2. **Tiêu đề Khung 1 mờ đi trước khi camera lướt** và trở lại ở dải trống phía trên. Đây là một trong ba cách nêu ở `docs/03` mục 8.12.
3. **Khung 4 đối xứng**, điểm nhìn nằm giữa thay vì ở giao điểm tam phân, vì công trình đối xứng.
4. **Hình nhỏ hoặc ở xa dùng nét 3 px** (đảo nhỏ, quan trên chòi, tháp nhỏ).

## Chưa đạt hoặc cần chủ kênh quyết

1. **Cỡ chữ tối thiểu đã tăng lên 48 px.** Ở bề rộng 360 px chữ cao khoảng 9 px: đọc được, vẫn nhỏ.
2. **Khung 2 dày chi tiết.** Ở 360 px vẫn thấy vách đỏ, nhưng người ngủ và hàng hóa thành họa tiết. Phương án rút gọn: 7 khoang thay vì 13, bỏ người ngủ.
3. **Phông Georgia không có trên mọi máy**, nên cùng một code cho ra hình khác nhau. Đã đổi sang Gelasio (OFL, cùng độ rộng chữ với Georgia), cài qua npm. Phông chính thức của kênh vẫn chưa chốt.
4. **Mẫu nét đứt đổi từ 16,12 sang 14,18**, vì đầu nét tròn 8 px gần như lấp kín khoảng hở.

## Các cảnh video: chưa đạt hoặc cần biết

Đang dùng `Beat16b` và `Beat17b`. Bản đầu (`Beat16`, `Beat17`) chỉ giữ để so.

1. **Hōkūleʻa (cảnh 16, 17) đã đối chiếu với hai ảnh chụp, nhưng chưa xác nhận được ảnh cũ chụp năm nào.** Màu buồm, màu thân và chòi lá theo ảnh cũ. Chưa coi là đã kiểm chứng; phần mô tả video nên nói hình được vẽ dựa trên bản vẽ và ảnh.
2. **Cảnh 17:** cả ba người là bóng đen. Hai người đổi ca mặc mỗi người một áo màu để phân biệt; màu và dáng áo chưa có nguồn. Máy lùi 13% trong 6,9 giây để khớp khung cuối cảnh 16, vượt nhẹ giới hạn 8% mỗi 5 giây.
3. **Tuyến ở cảnh 16b là phác họa.** Điểm đi, việc lấy thêm độ đông, nơi thấy đất liền và điểm đến có nguồn. Độ cong là ước lượng, nên vẽ nét đứt.
4. **Cảnh 16b** đẩy máy chậm 13% trong 8,8 giây (giới hạn 8% mỗi 5 giây). Trung bình đúng luật; đoạn giữa nhanh hơn trung bình vì chuyển động mềm đầu và cuối.
5. **Cảnh 3 không vẽ đủ 500 đảo.** Dữ liệu bờ biển chỉ có một phần, và đảo quá sát nhau gộp thành một chấm. Con số nằm ở nhãn, kèm nhãn "Not every island shown". Đảo nhỏ ngoài Đông Polynesia bị bỏ để mỗi chấm đều thuộc vùng đang nói.
6. **Cảnh 14 cong hơn Trái Đất thật rất nhiều**, để thấy vì sao đảo còn khuất. Đây là sơ đồ, không theo tỷ lệ.
7. **Cảnh 15 không theo tỷ lệ:** cây và vật nuôi phóng to để đọc được. Dáng thuyền, chòi và cách xếp hàng là tự dựng.
8. **Cảnh 12:** bốn ngôi sao và quỹ đạo (nghiêng 15°) chỉ là ví dụ, không phải sao có tên. Đảo vẽ nét đứt vì còn khuất.
9. **Cảnh 11** nhìn từ trên xuống, dùng hai cỡ hình, nối bằng cắt thẳng ở giây 7,4. Chưa có nguồn: chiều dài phao, khoảng cách phao, số thanh ngang (2 và 5). Độ nghiêng của thân khi chưa có phao là phóng đại.
10. **Cảnh 5** phóng 1,45 lần trong 1,3 giây. Đây là cú zoom nhấn có chủ đích, vượt giới hạn tốc độ máy.
11. **Cảnh 6:** cây có 84 lá và hình dạng do máy sinh ngẫu nhiên. Không phải cây đã công bố, không đủ 400 ngôn ngữ. Có nhãn "Simplified tree" trên hình.
12. **Cảnh 9:** mỗi bên có ba bóng người nhỏ và nhiều thuyền, vượt mức ba nhân vật chính. Nhà, thuyền là hình chung.
13. **Cảnh 10 và 24:** mọi tuyến là phác họa, nét đứt. Cảnh 24 dùng nét đen cho tuyến phụ để tuyến đỏ duy nhất là tuyến tới Rapa Nui.
14. **Cảnh 18:** gáo hứng nước màu đỏ là điểm nhìn, vì nước không thể vẽ đỏ. Đồ đựng thức ăn không có nguồn.
15. **Cảnh 19:** cả ba người là bóng đen. Khăn đỏ là tự dựng, chưa có nguồn, để làm điểm nhìn. Đàn nhỏ và việc buộc lại dây có trong S9.
16. **Cảnh 25:** sáu bóng người không có trang phục để đọc, hai bên là hình phản chiếu của nhau. Hai nhóm cùng tiến lại gần bằng nhau, vì chưa biết ai đi tới đâu.
17. **Cảnh 27:** ngón tay tô thẳng màu vàng đất, không qua màu đỏ như cảnh 1, để đường đỏ trên lòng bàn tay là điểm đỏ duy nhất.
18. **Cảnh 7:** tám hình gốm và rìu đá rải đều để dễ đọc. Chúng không đánh dấu nơi khai quật; nhãn "Not exact find sites" nói rõ. Tuyến là phác họa.
19. **Cảnh 8:** hai chùm dây chung từ Vanuatu và Tonga. Dây không nói người nào gần với nhóm nào. Dây là mối liên hệ, không phải đường đi. Ba đèn ở Vanuatu tách ra để đếm được, không phải ba địa điểm.
20. **Cảnh 21:** Madagascar và Borneo không cùng tỷ lệ. Điểm Ma'anyan đặt gần đúng theo trí nhớ. Điểm Banjar là Banjarmasin.
21. **Cảnh 22:** buồm vuông nghiêng, cột hai chân, buồm mũi, phao, chòi và bánh lái bên theo mô tả tàu trên phù điêu Borobudur (nguồn thứ cấp). Đường nét thân tàu là tự dựng. Chưa đối chiếu ảnh phù điêu, và không có bằng chứng tàu trong lời kể trông như vậy. Đường gãy không phải tuyến thật; đoạn qua eo Sunda chỉ để không cắt ngang đất liền.
22. **Cảnh 23:** độ sâu lớp đất là sơ đồ. Số hạt không phải số liệu. Chưa có người đối chiếu bảng số liệu cây trồng. Đậu xanh vẽ màu chàm vì bảng màu không có xanh lá. Hai cột có tên ngay từ khung đầu. Câu cuối dùng hai đường bằng nhau từ châu Phi và châu Á gặp ở Madagascar: đường nói về nguồn gốc, không phải tuyến đi hay tỷ lệ. Có thêm hai nhãn "Africa" và "Asia" ngoài danh sách của kịch bản.
23. **Cảnh 8** mở bằng khung cuối cảnh 7, nên trong 1,6 giây đầu có nhãn và hình của cảnh 7 đang mờ đi.
24. **Cảnh 26:** có bốn nhãn (tên nơi kèm từ), vượt mức ba nhãn chính, vì lời kể nêu bốn nơi. Bốn bản đồ nhỏ không cùng tỷ lệ và không đặt theo vị trí thật.
25. **Cảnh 13:** thuyền nhìn từ trên xuống nhưng chân trời nhìn ngang, nên phối cảnh không thật. Chấp nhận để thấy rõ hai thân là một thuyền. Mây che gần hết trời mà mặt biển không tối đi.
26. **Buồm và dây (cảnh 4, 9, 13, 14, 18, 27):** cột đứng, sào thẳng buộc dọc cột, cần cong, dây néo và một dây lèo có nguồn (hokulea.com). Chưa có nguồn: độ cao cột so với sào, số chỗ buộc, chỗ dây lèo bắt vào thuyền. Cảnh 9 và 27 bỏ dây vì hình quá nhỏ. Cảnh 18 không vẽ dây néo trước vì mũi thuyền ngoài khung.
27. **Cảnh 12 và 13** là một cú máy liền: cùng thuyền, biển và trời. Thuyền nhấp nhô suốt cảnh 12, nên sóng có trước khi lời kể nhắc tới. Các sao mọc chậm và sát nhau hơn bản cũ vì chân trời cao hơn.
28. **Khớp giọng đọc (`scripts/retime.py`):** giờ của từng từ ước lượng theo số chữ trong câu, sai số vài phần mười giây. Chưa có người nghe để xác nhận.
29. **Cảnh 1** đẩy máy rất chậm (tối đa 6%) sau khi đếm xong, để hình không đứng yên 5 giây.
30. **Cảnh 16b:** đã sửa ở bản 6. Nhãn "Hawaii" hạ xuống 8 px, mọi khung đều đạt.
31. **Bản đồ cắt (cảnh 2, 5, 7, 8, 10, 20, 22):** khung bản đồ cắt để không có bờ biển Việt Nam. Cảnh 2 và 10 thành dải hẹp, có giấy trống trên và dưới; nhãn "Two branches" nằm ngoài khung bản đồ. Script đo cho phép nhãn nằm hẳn ngoài khung nếu cách viền ít nhất 24 px. Cảnh 7 và 8 có Đài Loan và Philippines sát mép trái.
