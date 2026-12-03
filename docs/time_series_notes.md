# Ghi chú phân tích chuỗi thời gian

## Phạm vi dữ liệu đã chốt

Dùng dữ liệu thiết bị từ **01/05/2022 đến 17/10/2026**, tính cả hai ngày.
Ngày 01/05/2022 là mốc nguồn thay đổi cách phân loại xe và tên lửa.
[Từ điển cột và dữ liệu thiếu](time_series_dataset_columns.md)

- Bản CSV gốc có **1.696 ngày** từ 25/02/2022 đến 17/10/2026.
- Phạm vi phân tích giữ **1.631 ngày liên tục (96,17%)** và bỏ **65 ngày (3,83%)** từ 25/02/2022 đến 30/04/2022.
- Khi tính sai phân giữa hai ngày liên tiếp trong phạm vi này, mỗi cột đủ dữ liệu cho **1.630 giá trị thay đổi theo ngày**, bắt đầu từ 02/05/2022.

[Notebook chuỗi thời gian](../book/time_series/temporal.ipynb)

## Thử nghiệm tách correction khỏi sai phân theo ngày

Thử nghiệm trên **12 biến thiết bị** dùng `date` để đối chiếu bảng chính với
`russia_losses_equipment_correction.csv`. Giả định khoản hiệu chỉnh $a_t$ đã
được phản ánh trong tổng công bố từ ngày có hiệu lực $t$. Để tách khoản đó,
trừ $a_t$ khỏi mức lũy kế ngày $t$ và mọi ngày sau. Với nhiều khoản hiệu chỉnh,
trừ tổng các khoản đã có hiệu lực đến ngày đang xét. Khi lấy sai phân, cách này
tương đương với $D_t^*=D_t-a_t$ vì các khoản từ những ngày trước triệt tiêu.

| Cách tính | Số sai phân âm |
|---|---:|
| CSV gốc | 13 |
| Trừ 84 khoản correction khác 0 theo `date` ghi trong tệp | 6 |
| Dùng 28/05/2023 làm ngày hiệu lực cho toàn bộ dòng ghi 27/05/2023, các dòng khác dùng `date` ghi trong tệp | **1** |

Cả 9 khoản khác 0 của dòng 27/05/2023 khớp chênh lệch giữa CSV ngày 27/05 và
tổng lũy kế được Bộ Tổng tham mưu Ukraine cập nhật trong ngày đó. Bản tin
28/05 dùng tổng đã cập nhật làm mốc. Với `tank`, CSV ghi 3.799 ngày 27/05 và
3.797 ngày 28/05. Khoản −5 đưa mốc lũy kế ngày 27/05 xuống 3.794, nên mức
tăng ngày 28/05 là $3.797-3.794=+3$. Dùng 28/05 làm ngày hiệu lực trong phép
tính cũng loại bốn sai phân âm phát sinh khi áp dụng dòng này vào 27/05.
[Thông báo cập nhật ngày 27/05/2023](https://www.pravda.com.ua/eng/news/2023/05/27/7404179/),
[bản tin ngày 28/05/2023](https://www.ukrinform.net/rubric-ato/3715119-russias-military-death-toll-in-ukraine-climbs-to-206600.html)

Sai phân âm duy nhất còn lại là **`field artillery` ngày 04/03/2026 (−10)**,
không có khoản tương ứng trong tệp `correction`. Mục 1.10.2 của notebook ghi
trường hợp CSV có mức lũy kế 37.832 trong khi bản tin ghi 37.874.
[Bản tin Bộ Quốc phòng Ukraine ngày 04/03/2026](https://mod.gov.ua/news/bojovi-vtrati-voroga-na-4-bereznya-2026-roku)
