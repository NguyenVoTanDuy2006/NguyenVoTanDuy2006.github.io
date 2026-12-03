# Từ điển cột và dữ liệu thiếu của bộ 2022 Russia Ukraine War

## Nguồn và cách đọc số liệu

Petro Ivaniuk (`piterfm`) biên soạn bộ dữ liệu từ các công bố của Bộ Tổng tham
mưu Lực lượng Vũ trang Ukraine và Bộ Quốc phòng Ukraine. Tác giả phát hành CSV
trên Kaggle và JSON trên GitHub. Số liệu trong hai bảng chính là ước tính lũy kế
về tổn thất của phía Nga theo nguồn Ukraine. Sai phân giữa hai ngày liên tiếp đo
thay đổi của số công bố và có thể bao gồm hiệu chỉnh. Bảng Oryx được tác giả phát
hành riêng. [Trang Kaggle](https://www.kaggle.com/datasets/piterfm/2022-ukraine-russian-war), [README của tác giả](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset#data-sources)

Khi đối chiếu ngày 14/05/2026, cả 14 số đếm thiết bị có giá trị và số
`personnel` trong CSV đều khớp với tổng lũy kế cùng ngày của bản tin nguồn.
Bản tin gắn phần tăng theo ngày với 13/05/2026. [Bản tin Bộ Quốc phòng Ukraine ngày 14/05/2026](https://mod.gov.ua/en/news/total-russian-combat-losses-in-ukraine-as-of-may-14-2026)

Metadata Kaggle ghi giấy phép CC BY-NC-SA 4.0 và mô tả lịch cập nhật CSV hằng tuần.
Kho GitHub ghi MIT và mô tả lịch cập nhật JSON hằng ngày. Các thống kê bên dưới
áp dụng cho bản CSV cục bộ dừng ở 17/10/2026. [Metadata Kaggle](https://www.kaggle.com/api/v1/datasets/view/piterfm/2022-ukraine-russian-war), [README GitHub](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset#data), [LICENSE GitHub](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset/blob/main/LICENSE)

## Phạm vi kiểm tra

Các số đếm bên dưới tính trực tiếp từ ba CSV trong `data/raw/ukraine_war/` trước khi
lọc hoặc điền khuyết. Một ô được tính là thiếu nếu rỗng sau khi bỏ khoảng trắng.
Giá trị số `0` được tính là quan sát có dữ liệu.

| Tệp CSV | Số dòng × số cột | Khoảng ngày | Độ phủ |
| --- | ---: | --- | --- |
| `russia_losses_equipment.csv` | 1.696 × 20 | 25/02/2022–17/10/2026 | Một dòng mỗi ngày, đủ ngày lịch và không trùng ngày. |
| `russia_losses_personnel.csv` | 1.696 × 5 | 25/02/2022–17/10/2026 | Cùng tập khóa `date`, `day` với bảng thiết bị. |
| `russia_losses_equipment_correction.csv` | 28 × 16 | 13/10/2022–31/12/2025 | Các ngày hiệu chỉnh rời rạc. 28 dòng có đủ các trường. |

## Các cột trong bảng thiết bị

`date` là ngày báo cáo, `day` là số thứ tự ngày theo nguồn. Các cột đếm lưu giá trị
tích lũy. Một số cột được xuất dưới dạng số có đuôi `.0`, nhưng mọi giá trị có mặt
trong các cột đếm đều là số nguyên. Khoảng trong cột cuối là từ ngày đầu đến ngày
cuối có giá trị. Số ô thiếu phản ánh cả những ô trống ở giữa hai mốc đó.

| Cột | Ý nghĩa | Số ô thiếu | Có giá trị từ–đến |
| --- | --- | ---: | --- |
| `date` | Ngày báo cáo, định dạng `YYYY-MM-DD`. | 0 | Toàn kỳ |
| `day` | Số thứ tự ngày chiến tranh theo nguồn, từ 2 đến 1.697. | 0 | Toàn kỳ |
| `aircraft` | Máy bay. | 0 | Toàn kỳ |
| `helicopter` | Trực thăng. | 0 | Toàn kỳ |
| `tank` | Xe tăng. | 0 | Toàn kỳ |
| `APC` | Xe bọc thép chở quân theo tên cột của tác giả. | 0 | Toàn kỳ |
| `field artillery` | Hệ thống pháo binh. | 0 | Toàn kỳ |
| `MRL` | Hệ thống pháo phản lực phóng loạt. | 0 | Toàn kỳ |
| `military auto` | Xe quân sự, ghi riêng trong giai đoạn đầu. | 1.631 (96,17%) | 25/02/2022–30/04/2022 |
| `fuel tank` | Xe bồn chở nhiên liệu, ghi riêng trong giai đoạn đầu. | 1.631 (96,17%) | 25/02/2022–30/04/2022 |
| `drone` | Thiết bị bay không người lái thuộc nhóm UAV/RPA theo tác giả. | 0 | Toàn kỳ |
| `naval ship` | Tàu chiến và xuồng theo mô tả của tác giả. | 0 | Toàn kỳ |
| `anti-aircraft warfare` | Hệ thống phòng không. | 0 | Toàn kỳ |
| `special equipment` | Thiết bị chuyên dụng. | 19 (1,12%) | 16/03/2022–17/10/2026 |
| `mobile SRBM system` | Hệ thống tên lửa đạn đạo tầm ngắn cơ động. | 1.660 (97,88%) | 26/03/2022–30/04/2022 |
| `greatest losses direction` | Nhãn văn bản về hướng có tổn thất lớn nhất theo báo cáo. | 1.493 (88,03%) | 25/04/2022–02/01/2023 |
| `vehicles and fuel tanks` | Nhóm gộp xe quân sự và xe bồn nhiên liệu. | 65 (3,83%) | 01/05/2022–17/10/2026 |
| `cruise missiles` | Nhóm tên lửa hành trình sau khi đổi cách phân loại. | 65 (3,83%) | 01/05/2022–17/10/2026 |
| `submarines` | Tàu ngầm. | 566 (33,37%) | 14/09/2023–17/10/2026 |
| `ground robotic systems` | Hệ thống robot mặt đất. | 1.528 (90,09%) | 03/05/2026–17/10/2026 |

Tên trường và chữ viết tắt được đối chiếu với [danh mục của tác giả](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset#tracking).
Tỷ lệ trong bảng dùng mẫu số 1.696 ngày.

## Các cột trong bảng nhân lực và bảng hiệu chỉnh

| Cột nhân lực | Ý nghĩa | Số ô thiếu |
| --- | --- | ---: |
| `date` | Ngày báo cáo. | 0 |
| `day` | Số thứ tự ngày theo nguồn. | 0 |
| `personnel` | Số tổn thất nhân lực tích lũy do nguồn ước tính. Tài liệu công khai chưa cho phép tách số tử trận và số bị thương từ cột này. | 0 |
| `personnel*` | Từ định tính đi kèm con số. CSV chứa 1.690 giá trị `about` (khoảng) và 6 giá trị `more` (hơn). | 0 |
| `POW` | Số tù binh chiến tranh. Có 62 quan sát từ 25/02/2022 đến 27/04/2022, trong đó có 4 giá trị 0. | 1.634 (96,34%) |

Tác giả dẫn dự án Invaders cho số tù binh và ghi theo dõi `POW` dừng từ
28/04/2022. Mọi ô của cột này từ ngày đó trở đi đều trống trong CSV cục bộ.
[README về nguồn dữ liệu](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset#data-sources), [danh mục biến](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset#tracking)

Bảng hiệu chỉnh có hai trường tham chiếu `date`, `day` và 14 trường số
`aircraft`, `helicopter`, `tank`, `APC`, `field artillery`, `MRL`, `drone`,
`naval ship`, `submarines`, `anti-aircraft warfare`, `special equipment`,
`vehicles and fuel tanks`, `cruise missiles` và `personnel`. Các trường số
chứa cả giá trị âm, dương và 0. Cả 28 ngày đều có trong hai bảng chính, nhưng hai
dòng có `day` không khớp với cùng `date` (13/10/2022 và 23/06/2024).

Ví dụ, ngày 13/10/2022, sai phân của `APC` trong bảng chính là −14, bảng
hiệu chỉnh ghi −25 và bản tin cùng ngày ghi mức tăng +11. Trong trường hợp này,
+11 + (−25) bằng −14. Ở một mốc khác, bảng hiệu chỉnh ghi `aircraft` +3 ngày
27/05/2023, còn mức lũy kế trong bảng chính tăng 3 ở bước chuyển sang ngày
28/05/2023. README chưa nêu quy tắc căn mốc và áp dụng chung cho mọi dòng.
[Tệp JSON hiệu chỉnh](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset/blob/main/data/russia_losses_equipment_correction.json), [bản tin ngày 13/10/2022](https://www.kmu.gov.ua/en/news/total-combat-losses-of-the-enemy-from-24022022-to-13102022), [README, mục Data](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset#data)

## Diễn giải các ô trống

- **Đổi cách phân loại.** Từ 01/05/2022, `military auto` và `fuel tank` được gộp
  thành `vehicles and fuel tanks`. Tác giả cũng ghi `mobile SRBM system` được gộp
  vào nhóm `cruise missiles`. CSV khớp các mốc này. Tài liệu không đưa công thức
  để tái tạo chuỗi `cruise missiles` trước ngày đổi danh mục.
  [Danh mục biến của tác giả](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset#tracking)
- **Bắt đầu có dữ liệu muộn.** `special equipment`, `submarines` và
  `ground robotic systems` có một đoạn trống ở đầu và có dữ liệu liên tục từ
  quan sát đầu tiên đến cuối bản cục bộ. Các mốc trong bảng là ngày đầu có giá trị
  trong CSV. Bản tin ngày 14/09/2023 công bố tàu ngầm thành mục riêng, khớp
  với giá trị đầu tiên của cột `submarines`. Bộ Tổng tham mưu Ukraine xác nhận
  bổ sung `ground robotic systems` vào báo cáo hằng ngày từ 03/05/2026.
  Số lũy kế 1.306 trong bản tin hôm đó khớp giá trị đầu tiên trong CSV.
  [Bản tin 14/09/2023](https://www.kmu.gov.ua/en/news/zahalni-boiovi-vtraty-protyvnyka-z-24022022-po-14092023), [thông báo bổ sung mục thống kê](https://www.zsu.gov.ua/news/heneralnyi-shtab-rozshyriuie-perelik-vtrat-protyvnyka), [bản tin 03/05/2026](https://mod.gov.ua/en/news/total-russian-combat-losses-in-ukraine-as-of-may-3-2026)
- **Trường mô tả có khoảng trống giữa kỳ.** `greatest losses direction` có
  203/253 ngày có giá trị trong khoảng 25/04/2022–02/01/2023. Sau mốc cuối, toàn bộ
  giá trị đều trống. Tác giả ghi mốc bắt đầu nhưng không nêu lý do thiếu hoặc
  ngừng cập nhật. [Danh mục biến của tác giả](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset#tracking)

Các mẫu thiếu phụ thuộc rõ vào thời gian. Giữ nguyên ô trống khi đọc CSV và đánh
giá thí nghiệm MCAR trên các giá trị đã được ghi nhận. Sau khi lấy sai phân, ngày đầu
của đoạn quan sát có thể thiếu sai phân dù giá trị tích lũy hôm đó đã có.

## Đối chiếu với phạm vi notebook

Trong giai đoạn 01/05/2022–17/10/2026, 12 cột số thiết bị có đủ 1.631 quan sát.
`military auto`, `fuel tank` và `mobile SRBM system` trống toàn kỳ.
`greatest losses direction` thiếu 1.434 ô (87,92%), `ground robotic systems`
thiếu 1.463 ô (89,70%) và `submarines` thiếu 501 ô (30,72%). Trên đoạn có dữ
liệu, `submarines` chỉ tăng một lần từ 1 lên 2. Notebook loại sáu cột này khỏi
bảng phân tích, còn 14 cột đầy đủ gồm `date`, `day` và 12 cột thiết bị.
[Notebook chuỗi thời gian](../book/time_series/temporal.ipynb)
