# Tái lập hai notebook

Trang này hướng dẫn chạy lại [notebook chuỗi thời gian](time_series/temporal.ipynb)
và [notebook văn bản](text/text_preprocessing.ipynb). Hai nhánh dùng snapshot dữ liệu
đã ghi checksum, môi trường Python 3.12 trong `uv.lock` và seed thực nghiệm 42.
Thực hiện các lệnh từ thư mục gốc repository.

## Chuẩn bị môi trường

Cần cài uv và Python 3.12. Để dựng Book, cần thêm Node.js và npm; workflow của
repository dùng Node.js 24. Cài đầy đủ môi trường cho cả hai notebook:

```bash
uv sync --locked
export PYTHONHASHSEED=42
export TEXT_THREADS=2
export NLTK_DATA="$PWD/data/interim/nltk_data"
export HF_HOME="$PWD/data/interim/huggingface"
uv run --locked python -m nltk.downloader -d "$NLTK_DATA" punkt_tab stopwords wordnet
```

Đặt các biến trước khi khởi chạy Python hoặc mở kernel. Trong VS Code, chọn
`.venv/bin/python` và khởi động kernel mới cho notebook cần chạy. Thay đổi
`PYTHONHASHSEED` trong kernel đang hoạt động không đổi hash seed của process đó.
Hugging Face cũng cần nhận `HF_HOME` trước khi thư viện được import.

## Khôi phục đúng snapshot dữ liệu

Dữ liệu thô không nằm trong repository. Khôi phục cả hai bộ dữ liệu và kiểm tra
checksum bằng lệnh:

```bash
uv run --locked python scripts/restore_data.py --part all
sha256sum data/raw/ukraine_war/*.csv data/raw/stack_overflow_60k/*.csv
```

Script dựng ba CSV Ukraine từ JSON tại GitHub commit
`cc985b81dd7abf2e2a38b3740e5495019ffa6270`. Hai CSV Stack Overflow được tải từ
Kaggle phiên bản 13 nếu chưa có. Mỗi file được kiểm tra SHA-256; file có sẵn nhưng
không khớp snapshot sẽ không bị ghi đè. Nếu phải tải Text, cần Kaggle CLI đã được
xác thực theo [hướng dẫn trong README](../README.md).

Nguồn, phiên bản và checksum nằm trong [manifest dữ liệu](#snapshot-du-lieu).
Đối chiếu snapshot trước khi so sánh kết quả, vì dữ liệu tại nguồn có thể thay đổi.

(snapshot-du-lieu)=
## Snapshot dữ liệu

Các checksum dưới đây xác định đúng tệp CSV dùng trong phân tích. Đối chiếu chúng
sau khi khôi phục dữ liệu; bản cập nhật khác ở nguồn là một snapshot khác.

### Ukraine

Ba CSV được dựng từ JSON tại commit đã ghim. Bảng trang thiết bị và nhân lực được
sắp theo ngày giảm dần trước khi xuất CSV; bảng hiệu chỉnh giữ thứ tự nguồn.
Module `individualproject.data_restore` kiểm tra cả schema cột và checksum.
Phạm vi ngày phân tích được lọc sau đó trong notebook Temporal.

| Tệp | Số byte | SHA-256 |
|---|---:|---|
| `russia_losses_equipment.csv` | 150451 | `fdef321678dc5240c077a7547d1d71467cdf142dda617df7eb5ea4ce70ce263c` |
| `russia_losses_equipment_correction.csv` | 1445 | `9c97a5e7c5b638cddcf272cf2d573ff3573dc9643b0da9f97e4c46d2e2fb9368` |
| `russia_losses_personnel.csv` | 50291 | `a49a5b54807a6521511bba4c48b907a9e1c0fa6ca40ad8587e6ec8ec8a4c37ec` |

### Stack Overflow

Hai tệp thuộc Kaggle phiên bản 13, cập nhật ngày 12/10/2020. Chúng chứa các cột
`Id`, `Title`, `Body`, `Tags`, `CreationDate` và `Y`. Train có 45.000 hàng,
validation có 15.000 hàng; ba nhãn HQ, LQ_EDIT và LQ_CLOSE có số lượng bằng nhau
trong từng split. Tags và CreationDate không được dùng làm đặc trưng phân loại.

| Tệp | Số byte | SHA-256 |
|---|---:|---|
| `train.csv` | 50356825 | `0a9cd30676d7fb4f8bbe6178b3a0bd5008a94498857ad15f981fff60c5fb9a34` |
| `valid.csv` | 16822118 | `c4c8e4b83eb4ed778c768173739792560a73136a78d7d18267f5393a221e3745` |

## Chạy notebook chuỗi thời gian

Mở [temporal.ipynb](time_series/temporal.ipynb), khởi động kernel mới rồi chạy các
cell theo thứ tự từ đầu đến cuối. Notebook tự đọc bảng trang thiết bị và bảng
hiệu chỉnh sau bước kiểm tra snapshot.

Phạm vi phân tích, seed, tỷ lệ che MCAR, cửa sổ rolling, cấu hình dự báo và VAR
được đặt ở phần đầu notebook. Giữ các giá trị này khi tái lập kết quả đã báo cáo.
Các kiểm tra dữ liệu, ma trận đặc trưng và kết quả số được thực hiện trong từng
phần. Sau khi chạy xong, lưu notebook cùng output và đối chiếu các bảng nội suy,
kiểm định tính dừng, dự báo và Granger với [báo cáo](report.md).

## Chạy notebook văn bản

Mở [text_preprocessing.ipynb](text/text_preprocessing.ipynb), khởi động kernel mới
rồi chạy tuần tự từ phần chuẩn bị đến phần đánh giá pipeline. Các cell dùng biến
từ phần trước; chạy riêng một cell kết quả trong kernel mới sẽ thiếu biến.

NLTK cần `punkt_tab`, `stopwords` và `wordnet`. MiniLM dùng model
`sentence-transformers/all-MiniLM-L6-v2` tại revision
`1110a243fdf4706b3f48f1d95db1a4f5529b4d41`, được ghim trong
[module ngữ nghĩa](../src/individualproject/text/semantic.py). Cấu hình hiện tại
mã hóa trên CPU, batch 64 và mặc định hai luồng; `TEXT_THREADS` điều khiển số luồng.
Lần đầu cần kết nối để tải checkpoint nếu cache chưa có.

Train có 45.000 câu và validation có 15.000 câu. Các lựa chọn pipeline dựa trên
split nội bộ của train; `pipeline_config` ở phần đánh giá ghi lại cấu hình đã chọn.
Các lượt rà candidate còn dùng seed 20261201 cho mẫu phân tầng 900 câu, được đặt
ngay tại cell lấy mẫu. Giữ seed, thứ tự dữ liệu và các nhãn rà đã lưu để tái lập
đúng mẫu. Sau khi chạy xong, lưu notebook cùng output rồi đối chiếu bảng phân loại,
OOV và chi phí với báo cáo.

### Phân biệt các loại cache

| Thư mục hoặc biến | Nội dung |
|---|---|
| `NLTK_DATA` | Tài nguyên ngôn ngữ của NLTK. |
| `HF_HOME` | Checkpoint, tokenizer và cache tải từ Hugging Face. |
| `data/interim/text_embeddings` | Vector MiniLM đã tính cho văn bản đầu vào. |

Khóa embedding cache gồm văn bản theo đúng thứ tự, model và revision, giới hạn
độ dài, số chiều, chuẩn hóa, backend, precision, device, batch size cùng phiên bản
torch, transformers và sentence-transformers. Vector được kiểm tra shape, dtype,
giá trị hữu hạn và chuẩn hóa trước khi dùng. Khi cache được dùng lại, notebook
không có thời gian mã hóa mới để báo cáo như một lượt chạy từ đầu.

Để kiểm tra tải checkpoint khi cache trống, đặt `HF_HOME` vào một thư mục mới
trước khi mở kernel. Để đo thời gian mã hóa khi chưa có embedding cache, cất thư
mục `data/interim/text_embeddings` hiện tại ở nơi dự phòng trước khi chạy.
Hai việc này kiểm tra hai loại cache khác nhau; có thể giữ nguyên cache cũ.
Nếu chạy ngoại tuyến, cần tải đủ checkpoint và tài nguyên trước, rồi đặt
`HF_HUB_OFFLINE=1` trước khi mở kernel.

Seed cố định giúp tái lập mẫu và cách chia dữ liệu. `TEXT_THREADS`, CPU, BLAS và
`PYTHONHASHSEED` không thuộc khóa embedding cache, nên cache hit chưa xác nhận
kết quả mã hóa mới sẽ giống từng bit trên môi trường khác. Thời gian chạy và
metadata thời điểm sửa file cũng có thể thay đổi dù checksum dữ liệu giữ nguyên.

## Dựng Book từ output đã lưu

Sau khi lưu hai notebook, dựng HTML bằng lệnh:

```bash
uv run --locked jupyter book build --html --strict
```

Lệnh trên đọc output đã lưu, không chạy lại các cell. HTML được tạo trong
`_build/html/`. Mở preview bằng:

```bash
./scripts/preview.sh
```

Nếu chỉ cần dựng Book, có thể dùng nhóm phụ thuộc `book` theo
[README](../README.md). Nhóm này thay thế các thư viện nghiên cứu trong `.venv`;
trước khi quay lại notebook, cài lại môi trường đầy đủ bằng `uv sync --locked`.
GitHub Actions cũng dựng Book từ output đã commit.
