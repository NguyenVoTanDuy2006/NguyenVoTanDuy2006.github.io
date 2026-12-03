# Tiền xử lý dữ liệu

Đồ án môn Khai phá dữ liệu của **Nguyễn Võ Tấn Duy (24127159)**, tập trung vào phân tích và
đánh giá các bước tiền xử lý cho dữ liệu chuỗi thời gian và văn bản.

Book được chia thành hai phần:

- [Chuỗi thời gian](time_series/temporal.ipynb): phân tích khám phá dữ liệu (EDA), xử lý khoảng trống, kiểm
  định tính dừng, phân rã, phát hiện dị thường và tạo đặc trưng dự báo.
- [Văn bản](text/text_preprocessing.ipynb): EDA, chuẩn hóa, tokenization, vector hóa
  và đánh giá biểu diễn văn bản.

Các notebook sẽ trình bày lý thuyết, cài đặt và phân tích kết quả cho từng kỹ thuật.
Phần [báo cáo](report.md) tổng hợp so sánh và hạn chế. Dữ liệu thô được tải từ nguồn
công khai và không lưu trực tiếp trong repository.

## Bối cảnh và động cơ

Tiền xử lý định hình dữ liệu dùng cho phân tích. Công việc gồm làm sạch và xử lý
giá trị thiếu, đồng thời biến đổi dữ liệu, chọn đặc trưng, tokenization và biểu diễn.
Những lựa chọn này có thể làm thay đổi thống kê quan sát được và kết quả của mô hình
downstream. Đồ án đánh giá tác động của các lựa chọn ấy để xác định bước nào phù hợp
với câu hỏi nghiên cứu và dữ liệu đang xét.

Hai nhánh khảo sát những vấn đề khác nhau: chuỗi thời gian về tổn thất được báo cáo
theo ngày và câu hỏi Stack Overflow có nhãn chất lượng. Chuỗi thời gian đặt ra các
câu hỏi về thứ tự ngày, giá trị thiếu và biến đổi chuỗi; văn bản đòi hỏi quyết định
về chuẩn hóa, tokenization và biểu diễn. Việc nghiên cứu cả hai dạng dữ liệu cho
phép xem xét cách lựa chọn tiền xử lý trong từng bối cảnh.

## Mục tiêu

Đồ án đặt ra các mục tiêu sau:

- Phân tích thống kê và khám phá đặc điểm của từng bộ dữ liệu.
- Thiết kế pipeline tiền xử lý phù hợp với câu hỏi nghiên cứu của mỗi nhánh.
- So sánh các kỹ thuật trong cùng giao thức đánh giá.
- Đo lường tác động của lựa chọn tiền xử lý lên kết quả downstream.
- Ghi lại dữ liệu, tham số, các bước xử lý và cách đánh giá để người khác có thể
  tái lập quy trình.

## Phạm vi

Nhánh Time Series dùng dữ liệu tổn thất trong chiến tranh Nga–Ukraine được báo cáo
theo ngày; phân tích xem xét chuỗi tích lũy, thay đổi theo ngày và các bước xử lý
phục vụ phân tích, phát hiện bất thường và dự báo. Nhánh Text dùng bộ câu hỏi
Stack Overflow giai đoạn 2016–2020 cùng nhãn chất lượng của bộ dữ liệu; nội dung
khảo sát gồm chuẩn hóa, tokenization, biểu diễn đặc trưng và phân loại.

Phương pháp nghiên cứu gồm EDA, phân tích thống kê, so sánh có kiểm soát, thiết kế
pipeline và đánh giá bằng mô hình downstream. Các mô hình dự báo và phân loại là
công cụ đo kết quả của những lựa chọn tiền xử lý trong giao thức đã nêu. Đồ án tập
trung vào phân tích và lựa chọn pipeline tiền xử lý; tối ưu hóa một mô hình dự báo
hay phân loại nói chung nằm ngoài phạm vi.

## Phương pháp luận

Theo Decision-Driven Data Preprocessing, EDA được dùng để tìm đặc điểm dữ liệu và
xác định câu hỏi cần giải quyết. Mỗi câu hỏi dẫn đến một so sánh có kiểm soát giữa
các phương án tiền xử lý trong cùng điều kiện đánh giá phù hợp, để kết quả có thể
đối chiếu. Quyết định dựa trên bằng chứng gồm các chỉ số và quan sát đã ghi nhận.
Kết luận nêu phạm vi áp dụng cùng những giới hạn của dữ liệu và giao thức, rồi xác
định pipeline phù hợp với câu hỏi đang xét.

## Dữ liệu

### Chuỗi thời gian: 2022 Russia Ukraine War

Bộ dữ liệu do [Petro Ivaniuk công bố trên Kaggle](https://www.kaggle.com/datasets/piterfm/2022-ukraine-russian-war),
tổng hợp số liệu tổn thất nhân lực và trang thiết bị được báo cáo theo ngày. Nguồn
gốc mô tả các bảng nhân lực, trang thiết bị và các bản hiệu chỉnh; mỗi bản ghi là số
liệu tích lũy đến ngày tương ứng. Vì vậy, trước khi phân tích mức thay đổi theo ngày,
cần chuyển chuỗi tích lũy thành sai phân và kiểm tra các thay đổi định nghĩa biến.
Thông tin nguồn và cấu trúc chi tiết được ghi trong
[repository của tác giả](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset).

Các file CSV chính trong bản Kaggle là `russia_losses_personnel.csv`,
`russia_losses_equipment.csv` và `russia_losses_equipment_correction.csv`. File đầu
chứa số liệu nhân lực; file thứ hai chứa các loại trang thiết bị; file cuối ghi các
điều chỉnh cho dữ liệu trang thiết bị. Cấu trúc và các trường có thể thay đổi theo
các phiên bản cập nhật.

Theo thông tin giấy phép đã ghi cho bản Kaggle, dữ liệu được cung cấp theo
[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): cần ghi công,
không sử dụng cho mục đích thương mại và chia sẻ phần dữ liệu được điều chỉnh theo
cùng giấy phép. Repository GitHub của tác giả cũng hiển thị MIT; do hai trang nguồn
ghi giấy phép khác nhau, đồ án sử dụng và trích dẫn bản Kaggle theo điều khoản hiển
thị tại trang Kaggle, đồng thời dẫn nguồn repository gốc. Cần kiểm tra lại metadata
trên Kaggle khi tải dữ liệu.

### Văn bản: 60k Stack Overflow Questions with Quality Rating

Bộ dữ liệu gồm 60.000 câu hỏi Stack Overflow giai đoạn 2016–2020; bản Kaggle v13
do Eisa phát hành và chia thành `train.csv` (45.000 mẫu) cùng `valid.csv`
(15.000 mẫu). Bộ dữ liệu gốc do Issa Annamoradnejad, Jafar Habibi và Mohammadamin
Fazli xây dựng; xem mô tả và trích dẫn trong
[repository của bộ dữ liệu](https://github.com/Moradnejad/StackOverflow-Questions-Quality-Dataset)
và trang tải
[60k Stack Overflow Questions with Quality Rating](https://www.kaggle.com/datasets/imoore/60k-stack-overflow-questions-with-quality-rate).

Các nhãn mã hóa quy tắc thu thập ban đầu: `HQ` là câu hỏi chất lượng cao chưa
từng chỉnh sửa; `LQ_EDIT` là bài có điểm âm, được cộng đồng chỉnh sửa nhiều lần
nhưng vẫn mở; `LQ_CLOSE` là bài chất lượng thấp bị đóng mà chưa chỉnh sửa. Đây là
nhãn theo tiêu chí nguồn, không phải thước đo phổ quát về chất lượng câu hỏi.

Hai file CSV `train.csv` và `valid.csv` chứa dữ liệu câu hỏi cùng nhãn chất lượng;
trường văn bản chính là tiêu đề và nội dung câu hỏi. Giữ nguyên validation split của
tác giả để đánh giá, không dùng validation để fit các bước tiền xử lý.

Metadata của [Kaggle phiên bản 13](https://www.kaggle.com/datasets/imoore/60k-stack-overflow-questions-with-quality-rate/versions/13)
ghi `Data files © Original Authors`; [repository gốc](https://github.com/Moradnejad/StackOverflow-Questions-Quality-Dataset)
mô tả bộ dữ liệu đóng gói theo MIT. Giấy phép nội dung bài đăng được xác định
theo ngày của từng phiên bản: [Stack Overflow](https://stackoverflow.com/help/licensing)
ghi CC BY-SA 3.0 cho đóng góp từ 2011-04-08 đến trước 2018-05-02 và CC BY-SA 4.0
từ ngày đó trở đi. Vì dữ liệu bao gồm câu hỏi 2016–2020, nội dung có thể thuộc
cả hai phiên bản; giấy phép của repository đóng gói không thay thế giấy phép
áp dụng cho bài đăng.

### Tải lại dữ liệu

Không commit dữ liệu thô vào repository. Từ thư mục gốc, khôi phục và kiểm tra
snapshot đã ghi nhận bằng lệnh:

```bash
uv run --locked python scripts/restore_data.py --part all
sha256sum data/raw/ukraine_war/*.csv data/raw/stack_overflow_60k/*.csv
```

Script dựng các CSV Ukraine từ JSON tại một GitHub commit cố định; Text được tải
từ Kaggle phiên bản 13 nếu thiếu. Mỗi file được kiểm tra SHA-256 và file có sẵn
nhưng sai snapshot sẽ không bị ghi đè. Kaggle CLI cùng thông tin xác thực chỉ cần
thiết lập nếu phải tải lại dữ liệu Text; xem [hướng dẫn Kaggle API](https://github.com/Kaggle/kaggle-cli/blob/main/docs/README.md#authentication).
Nguồn, phiên bản và checksum chi tiết nằm trong [manifest dữ liệu](../docs/dataset_snapshot.md).
