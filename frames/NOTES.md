# NOTES: Khung 1 đến 4, bảng nhân vật và các cảnh 2, 11, 16, 17

Nội dung Khung 1 đến 4 là giả định để thử phong cách, chưa phải hình cho video. Mọi hình tạo bằng code, không dùng mô hình tạo ảnh.
Mức xác thực: `PAGE` đã mở trang, `RECALL` từ trí nhớ và **chưa kiểm chứng**.

Thời gian làm: khoảng 20 phút máy cho cả bộ, không đo riêng từng khung.

## Khung 1: bản đồ Austronesia và demo Trịnh Hòa

- Bờ biển: Natural Earth 1:50m (phạm vi công cộng), qua gói npm `world-atlas` 2.0.2. Thay toàn bộ đa giác vẽ tay của v10, vì khi thêm châu Phi thì bản cũ thiếu hẳn bán đảo Ả Rập và Iran. Đây là thay đổi nhìn thấy được trên khung đã đóng băng.
- Đảo quá nhỏ so với tỷ lệ (Fiji, Tonga, Samoa, Hawaii, Tahiti, Rapa Nui...) vẽ thành chấm, không đúng kích thước.
- Tuyến là minh họa, nét đứt. Đã nắn ra biển để không cắt qua đảo. Không phải tuyến có tư liệu.

## Khung 2: mặt cắt tàu thời Trịnh Hòa

| Chi tiết | Cơ sở | Mức |
|---|---|---|
| Vách ngăn kín nước, sống đáy | Có ở tàu đắm Tuyền Châu và Shinan, theo [NOVA](https://www.pbs.org/wgbh/nova/sultan/archeology2.html) | PAGE |
| 13 khoang | Marco Polo ghi "13 holds" cho tàu lớn, theo [Wikipedia](https://en.wikipedia.org/wiki/Baochuan). Không phải số liệu tàu Trịnh Hòa | PAGE, nguồn thứ cấp |
| Trục bánh lái | Trục dài khoảng 11 m tìm thấy ở xưởng tàu Nam Kinh, theo Wikipedia. Phần bánh không còn, nên vẽ nét đứt | PAGE, nguồn thứ cấp |
| Kích thước | Đang tranh cãi, nên không ghi số đo. Hình người tương ứng tàu dài khoảng 45 m, gần ước tính 45,7 m của Church | PAGE, nguồn thứ cấp |
| Số buồm, cabin, chỗ ngủ, cách xếp hàng, dáng thân | Tái dựng | RECALL |

NOVA nói rõ: không có bằng chứng khảo cổ nào về chính các tàu kho báu. Thân tàu vẽ nét liền vì dựa trên loại tàu đã khai quật, không phải trên một con tàu Trịnh Hòa.

## Khung 3: thi Hương

| Chi tiết | Cơ sở | Mức |
|---|---|---|
| Thí sinh tự mang lều, cọc, chõng, nón lá, bình nước, ống quyển treo trước ngực | [Bài về thi Hương, Chim Việt Cành Nam](https://rongmotamhon.net/static/chimvie3/42/chquynh_vanga_thihuong.htm) | PAGE |
| Dấu đóng trên quyển thi trong lúc thi | Như trên (dấu Nhật Trung) | PAGE |
| Chòi canh | Như trên, trường Nam Định có 7 chòi; ảnh 1897 ở [VnExpress](https://e.vnexpress.net/photo/arts/a-glimpse-into-vietnamese-exams-in-19th-century-4937115.html) | PAGE (chỉ đọc chú thích, chưa xem ảnh) |
| Áo dài năm thân, khăn vấn, dáng lều hình vòm, bàn viết, tư thế ngồi | Chưa có nguồn | RECALL |
| Vị trí và kích thước con dấu | Phóng to để làm điểm nhìn | Quy ước |

Hoa văn con dấu và các dòng chữ là họa tiết trừu tượng, không giả chữ Hán. Trước khi dùng cho video thi Hương cần đối chiếu trang phục và lều với ảnh Nam Định 1897.

## Khung 4: Borobudur

- Từ [Wikipedia](https://en.wikipedia.org/wiki/Borobudur) (PAGE, nguồn thứ cấp): 6 tầng vuông gồm cả chân đế, 3 tầng tròn, 32/24/16 tháp nhỏ, cao 35 m, chân đế 123 m và tường 4 m, số hốc tượng 104/104/88/72/64. Mỗi mặt đứng vẽ một phần tư số hốc và nửa trước của mỗi vòng tháp.
- Ước lượng (RECALL): chiều rộng và chiều cao từng tầng phía trên chân đế, bề ngang tháp chính, số cổng, dãy núi phía sau.
- Tượng Phật chỉ là ký hiệu dáng ngồi. Đường đỏ dừng dưới các tầng tròn để không gạch ngang phần thiêng.

## Nhân vật

- `character_sheet.svg` để xem, `rig/candidate_*.svg` để dựng chuyển động: 3 tư thế, đi có 2 nhịp, mỗi phần là một nhóm có `data-pivot`.
- Mặt: hai nét thẳng khi nhìn trước, hai cung nhẹ khi nhìn xuống. Không vẽ nét xếch.
- Mỗi hình đều có `_fill` và `_line` riêng. Tệp gộp đã dịch lớp màu 4 px; tệp `_fill` thì chưa dịch.

## Cảnh 2: Madagascar và Rapa Nui

- Bờ biển như Khung 1. Dải vàng chỉ khoảng cách theo chiều đông, không phải đường đi. Rapa Nui vẽ thành chấm, không đúng kích thước.

## Cảnh 11: thuyền có phao và thuyền hai thân

| Chi tiết | Cơ sở | Mức |
|---|---|---|
| Thân chữ V bo tròn, đòn ngang buộc vào mạn, sàn ván nhẹ | [Ghi chú thiết kế của Herb Kāne](https://archive.hokulea.com/designing.html), nói về Hōkūleʻa | PAGE |
| Phao, chốt nối phao, tỷ lệ giữa hai thuyền | Hình khái quát, không theo một chiếc thuyền cụ thể | RECALL |
| Cây con là chồi khoai môn: cuống dài, lá hình tim rủ xuống | [Canoe Plants: kalo](https://canoeplants.com/kalo.html). Bản đầu trông như quả dứa, cây gốc châu Mỹ, nên đã vẽ lại | PAGE |
| Giỏ, lợn, hình dáng gói rêu | Tự dựng | RECALL |

## Cảnh 16 và 17: Hōkūleʻa

Đã đối chiếu với hai ảnh chụp: một ảnh cũ (chưa rõ năm chụp và bản quyền) và một ảnh năm 2015 (© Polynesian Voyaging Society, Jason Patterson). Ảnh chỉ dùng để tham khảo cấu tạo thuyền: không đồ lại, không lấy bố cục, không để trong kho mã hay video.

| Theo ảnh | Mức |
|---|---|
| Đuôi thuyền cao, gần thẳng đứng, có hai đuôi vì là hai thân; nửa trên thân màu kem, dưới màu nâu; đường buộc zíc zắc | Đã xem ảnh cũ; ảnh 2015 có cùng dáng đuôi |
| Đầu thanh ngang vuông, buộc dây vào mạn; lan can cọc, bạt thấp phủ chỗ ngủ | Đã xem ảnh cũ |
| Cột đứng riêng, sào của buồm buộc dọc cột; cần cong; buồm màu vàng nâu; chòi lá giữa hai cột | Đã xem ảnh cũ |
| Chiều cao đuôi, số chỗ buộc, số thanh ngang, chỗ dây lèo bắt vào | Ước lượng bằng mắt |

| Chi tiết | Cơ sở | Mức |
|---|---|---|
| Dài 64 ft 9 in, mớn nước 2 ft 6 in, mái chèo lái ở đuôi, bạt phủ chỗ ngủ, ghế hoa tiêu, lan can | [Bản vẽ](https://hokulea.com/wp-content/uploads/hokulea-diagram.pdf) | PAGE |
| Chỗ ngủ dọc hai bên sàn, dưới bạt, khoảng 6 × 3 ft, hai người dùng chung; bệ hoa tiêu ở phía sau | [Đời sống trên thuyền](https://archive.hokulea.com/ike/canoe_living/daily_life.html) | PAGE |
| Mái chèo lái dài khoảng 18 ft trên trục, luôn có người giữ; đồ dự trữ trong thân; buồm càng cua | [Smithsonian](https://www.smithsonianmag.com/smithsonian-institution/nine-days-sailor-scholars-life-aboard-canoe-circumnavigating-globe-180959369/) | PAGE |
| Buồm đỏ | [Soundings 2016](https://soundingsonline.com/boats/hokulea-is-more-than-just-an-ocean-voyaging-canoe/). Đó là màu sau này. Ở đây vẽ vàng nâu theo ảnh cũ; chưa có nguồn chữ nào xác nhận màu buồm năm 1976 | PAGE |
| Vị trí chính xác của cột buồm, đường khâu buồm, hình bệ hoa tiêu, đồ trong khoang, trang phục | Tái dựng | RECALL |

- Chỉ vẽ nửa đuôi của một thân; cột buồm thứ hai nằm ngoài khung.
- Hoa tiêu là bóng người, không có nét mặt, không phải chân dung Mau Piailug.
- Lịch 4 giờ làm, 8 giờ nghỉ là nếp thường ngày trên Hōkūleʻa, không phải lịch riêng của chuyến 1976.

### Bản sửa 16b và 17b

| Chi tiết | Cơ sở | Mức |
|---|---|---|
| Rời vịnh Honolua, Maui, ngày 1/5/1976; thấy đảo Mataiva ngày 1/6; tới Tahiti ngày 4/6 | [Ben Finney](https://archive.hokulea.com/holokai/1976/ben_finney.html) | PAGE |
| Đi sát gió để lấy thêm độ đông, rồi gió đông nam dưới xích đạo đẩy về phía tây nam | Như trên. Trang không cho kinh độ | PAGE |
| Độ cong của tuyến, điểm xa nhất về phía đông (khoảng 147° tây) | Ước lượng để vẽ | RECALL |
| Hoa tiêu ngồi trên bệ phía đuôi, thức khoảng 20 giờ một ngày | [Đời sống trên thuyền](https://archive.hokulea.com/ike/canoe_living/daily_life.html) | PAGE |
| Áo và tóc của hoa tiêu | Tự dựng. Quay lưng, không thấy mặt | RECALL |

Nhãn thêm so với kịch bản: "Hawaii" và "Tahiti" ở cảnh 16b.

## Cảnh 1: bàn tay

- Bàn tay chung, để màu giấy. Ngón đang đếm màu đỏ, ngón đã đếm màu vàng.

## Cảnh 3: Đông Polynesia và Bắc Mỹ

- Bờ biển và đảo: Natural Earth 1:10m và 1:50m, phép chiếu bảo toàn diện tích (Lambert), cùng số km trên mỗi điểm ảnh cho cả hai hình. Vì vậy so sánh diện tích là thật.
- Đường viền Bắc Mỹ gồm Trung Mỹ tới biên giới Panama và Colombia cùng các đảo lớn phía bắc; Diện tích trên màn hình khoảng 21,3 triệu km² (chưa tính Greenland và các đảo nhỏ).
- "Hơn 500 đảo, vùng rộng cỡ Bắc Mỹ": S17 trong kịch bản (PAGE).

## Cảnh 5: Đài Loan

- Natural Earth 1:50m. Chỉ Đài Loan được tô đỏ.

## Cảnh 12 đến 14: sao, sóng, chim, mây

- Cơ sở: S7 trong kịch bản (Feinberg 2025, PAGE): đường sao là chuỗi sao mọc cùng một điểm; người lái cảm được sóng trong đêm; chim làm tổ trên đất bay ra buổi sáng, về buổi chiều; mây tụ trên đảo cao.
- Thuyền ở ba cảnh này là hình chung, không phải Hōkūleʻa. Chim dáng nhạn biển, không chỉ một loài (RECALL).

## Cảnh 15: hàng trên thuyền

| Chi tiết | Cơ sở | Mức |
|---|---|---|
| Khoai môn, khoai mỡ, chuối, lợn, chó, gà | S5 và S8 trong kịch bản | PAGE |
| Cây con bọc rêu ẩm, treo trong chòi, tránh hơi muối | S8 (Holmes 1981), một nguồn | PAGE |
| Dáng chòi, thân thuyền, giống vật nuôi, buồng chuối chín | Tự dựng. Chuối để trồng được chở dạng chồi, ở đây vẽ quả cho dễ nhận | RECALL |

## Cảnh 4, 6, 9, 10

- Cảnh 4: đĩa biển là sơ đồ. Không vẽ nhà sử học.
- Cảnh 6: con số 400 ngôn ngữ và khoảng 5.000 năm từ S1 trong kịch bản. Hình cây là tự sinh.
- Cảnh 9: hai cách hiểu từ S3 và S4 trong kịch bản. Hai nửa có cùng một làng, cùng cỡ. Dáng nhà, dáng thuyền: RECALL.
- Cảnh 10: tuyến như Khung 1. Vòng tròn chỉ có ở nhánh đông. Nhánh tây không có điểm dừng vì chưa biết đường đi.

## Cảnh 18 và 19

| Chi tiết | Cơ sở | Mức |
|---|---|---|
| Thức ăn tươi, khô, lên men; nước mưa chảy từ buồm; nước đựng trong bầu; dây câu kéo sau thuyền | [Holmes 1981](https://archive.hokulea.com/ike/canoe_living/holmes_provisioning.html) | PAGE |
| Bát gỗ, cá khô xẻ, gói lá buộc dây | Tự dựng | RECALL |
| Làm việc vặt, chơi nhạc, nhớ nhà | S9 trong kịch bản | PAGE |
| Đàn nhỏ (uke), buộc lại các phần của thuyền | S9 trong kịch bản | PAGE |
| Khăn đỏ, tư thế | Tự dựng | RECALL |

## Cảnh 24

| Chi tiết | Cơ sở | Mức |
|---|---|---|
| Dừng lâu ở Samoa và Tonga, khoảng 1.800 năm | [Wilmshurst và cộng sự 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3033267) | PAGE |
| Quần đảo Society trước (khoảng 1025 đến 1120), rồi các đảo còn lại trong một đợt (khoảng 1190 đến 1290); Rapa Nui khoảng 1200 đến 1253 | Như trên | PAGE |
| Đường đi cụ thể, việc qua quần đảo Cook, nơi xuất phát tới New Zealand | Phác họa | RECALL |

## Cảnh 25 và 27

- Cảnh 25: không vẽ trang phục, bờ biển hay tên nơi, vì chưa biết nơi gặp.
- Cảnh 27: vệt nước và đường chỉ tay là cùng một nét. Bàn tay lấy từ cảnh 1.

## Cảnh 7, 8, 20 đến 23 và 26

| Chi tiết | Cơ sở trong kịch bản | Mức |
|---|---|---|
| 7: đồ gốm và rìu đá, hướng nam rồi đông | C08, S5; S4 phản biện | PAGE |
| 7: dáng nồi, hoa văn, rìu tra cán | Tự dựng | RECALL |
| 8: ba người ở Vanuatu, một ở Tonga; gần với Amis, Atayal (Đài Loan) và Kankanaey (Philippines) | C39, S23 | PAGE |
| 20: hơn 7.000 km | C22, tự tính | Tính toán |
| 21: Southeast Barito và Banjar | C23, C40 | PAGE |
| 21: vị trí vùng Ma'anyan trên bản đồ | Gần đúng | RECALL |
| 22: một học giả gợi ý, tuyến không rõ | C25, C26 | PAGE |
| 22: buồm vuông nghiêng có sào dưới, cột hai chân, buồm mũi, phao ngắn hơn thân, chòi, bánh lái bên | [Wikipedia, Borobudur ship](https://en.wikipedia.org/wiki/Borobudur_ship), dẫn Inglis 2014, tr. 108 đến 116. Chưa mở được luận văn gốc | PAGE, nguồn thứ cấp |
| 22: đường nét thân tàu | Tự dựng | RECALL |
| 23: gạo và đậu xanh ở Comoros sớm hơn, gạo ở Madagascar muộn hơn, không có đậu xanh | C28, S12, do máy đọc bảng | PAGE |
| 26: lima, lima, dimy, rima | C35, C36, C41 | PAGE |

Bờ biển: Natural Earth 1:50m.

## Thuyền vẽ lại (đã duyệt, đã đưa vào video)

Mã: `illustration/canoe.py`, `illustration/beat11_canoes.py`. Dùng ở các beat 4, 9, 11, 12, 13, 14, 18, 27. Beat 15 chỉ nâng thân thứ hai và thêm thanh ngang. Hình lắc của beat 11 là các bản vẽ nối nhau, 10 hình mỗi giây (`cels` trong `data/beats.json`).

- Có nguồn (https://archive.hokulea.com/designing.html, https://archive.hokulea.com/buildparts.html): buồm tam giác nhọn xuống dưới; cạnh buồm buộc vào sào bằng dây; cần dưới cong; dây néo trước và hai bên giữ cột; dây lèo từ cần tới sau; thanh ngang buộc bằng dây; sàn ở giữa hai thân.
- Phỏng đoán khi vẽ, chưa có nguồn: chiều dài phao so với thân, khoảng cách phao, số thanh ngang (2 và 5), số vòng buộc, độ cao cột so với sào, chỗ dây lèo bắt vào thân.
- Người trên thuyền ở beat 13 và 14 vẽ lớn hơn thật để nhìn rõ. Beat 13 nhìn từ trên xuống như beat 11; beat 14 nhìn ngang, thân sau chỉ lộ hai đầu.
