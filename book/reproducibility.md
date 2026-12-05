# Tái lập hai notebook

Trang này hướng dẫn chạy lại [notebook chuỗi thời gian](time_series/temporal.ipynb)
và [notebook văn bản](text/text_preprocessing.ipynb). Hai nhánh dùng snapshot dữ liệu
đã ghi checksum, môi trường Python 3.12 trong `uv.lock` và seed chính 42.
Các phép kiểm tra độ nhạy dùng thêm seed 43/44 theo từng thí nghiệm.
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
uv run --locked python scripts/verify_nltk_resources.py --data-dir "$NLTK_DATA"
```

Đặt các biến trước khi khởi chạy Python hoặc mở kernel. Trong VS Code, chọn
`.venv/bin/python` và khởi động kernel mới cho notebook cần chạy. Thay đổi
`PYTHONHASHSEED` trong kernel đang hoạt động không đổi hash seed của process đó.
Hugging Face cũng cần nhận `HF_HOME` trước khi thư viện được import.

### Snapshot tài nguyên NLTK

Phiên bản thư viện NLTK được khóa trong `uv.lock`; dữ liệu ngôn ngữ được kiểm tra
riêng bằng [manifest SHA-256](../scripts/nltk_resources.sha256). Các checksum này
được đo từ ba gói đang có trong thư mục tài nguyên của dự án khi rà tái lập ngày
05/12/2026. Chúng xác định snapshot hiện tại; output cũ chưa lưu checksum tài
nguyên nên chưa thể xác nhận mọi lượt chạy trước đều dùng đúng snapshot này.

| Tệp ZIP, tính từ `NLTK_DATA` | SHA-256 |
|---|---|
| `tokenizers/punkt_tab.zip` | `e57f64187974277726a3417ca6f181ec5403676c717672eef6a748a7b20e0106` |
| `corpora/stopwords.zip` | `48c0e52d8b52546e827f53761fb30300c0ab94f70660d28bd65ba0a86270946b` |
| `corpora/wordnet.zip` | `cbda5ea6eef7f36a97a43d4a75f85e07fccbb4f23657d27b4ccbc93e2646ab59` |

Chạy lệnh kiểm tra ngay sau bước tải NLTK và trước khi mở kernel. Script kiểm tra
cả ba ZIP; nếu có bản giải nén, từng file phải khớp nội dung trong ZIP tương ứng.
Script chỉ đọc và trả mã lỗi khi thiếu file hoặc checksum khác. Lệnh downloader
tải theo tên gói nên có thể nhận bản mới hơn từ nguồn; nếu kiểm tra thất bại,
cần dùng bản sao lưu khớp manifest để tái lập snapshot này. Giữ cả ZIP khi sao lưu.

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

Phạm vi phân tích, seed, tỷ lệ che MCAR và cửa sổ rolling được đặt ở phần đầu
notebook. Cấu hình thực thi dự báo và VAR nằm trong
[module đánh giá Temporal](../src/individualproject/time_series/evaluation.py):
`forecast_ablation` dùng RF 300 cây, `min_samples_leaf=5`, seed 42 và một luồng;
PACF tìm tối đa 14 lag, STL dùng 90 ngày lịch sử. `granger_specification_grid`
dùng lag 6/14/21/28 và adjusted whiteness tại lag 33. BIC được báo theo từng
đặc tả, không thay thế lưới bằng bước chọn một bậc VAR. Giữ module và lockfile
khớp manifest khi tái lập; các biến cấu hình không được dùng đã được bỏ khỏi
đầu notebook.
Danh sách 12 biến được khóa theo schema, chọn hai ứng viên và target bằng
60% ngày đầu. Thay dữ liệu 40% cuối phải giữ nguyên kết quả chọn. Backtest có
ba cửa sổ train/test 60/10, 70/10, 80/20; PACF chọn riêng trên train từng cửa
sổ, persistence có ở cả ba và mọi đặc trưng chỉ dùng lịch sử trước ngày đích.
Nội suy so ba seed MCAR và một đoạn liên tục có hai đầu neo; Ljung–Box theo
lịch chỉ áp dụng khi tập ngày chung khớp toàn bộ đoạn che và sai số cách nhau
đúng một ngày. Thiếu một điểm ở đầu hoặc cuối cũng bỏ qua phép kiểm định, với
trạng thái `incomplete masked interval`. Granger giữ lưới 16 đặc
tả, 32 hướng, cùng ngày likelihood, BH toàn family và gate chẩn đoán đầy đủ.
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

Train có 45.000 câu và validation có 15.000 câu. Hàm chọn cấu hình dùng split
phân tầng 80/20 trong phần train được phép. CV hình thái 5 phần chỉ dùng
`inner_fit`, TF-IDF học lại trong từng fold. Outer CV 3 phần gọi cùng hàm chọn
trên `outer_train`, fit lại cấu hình đã khóa trên phần đó rồi chấm `outer_eval`.
Mỗi Id train có đúng một dự đoán ngoài fold; báo Macro F1 từng fold và gộp OOF
riêng cho quy trình chọn cấu hình TF-IDF (chuẩn hóa, stop words, hình thái,
n-gram). Outer CV không lặp bước chọn giữa E0/E1/E2. Cả hai cấp CV chạy tuần tự,
n_jobs=1 và giới hạn BLAS/OpenMP khi fit.
EDA dùng valid để kiểm tra chất lượng và phân bố lớp; mọi quyết định cấu hình
dùng train. Sau khóa cấu hình mới chấm điểm mô hình và OOV trên valid. Tập này
đã từng được khảo sát nên không gọi là test độc lập.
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

## Kết quả chạy sau bản sửa bổ sung

Sau khi sửa ba lỗi, cả hai notebook đã chạy lại toàn bộ qua MCP: Temporal có
58/58 code cell thành công, Text có 66/66. Mỗi notebook bắt đầu sau restart
kernel; bộ đếm thực tế trong lượt này là 1–58 và 1–66. Output đã lưu, không còn
cell ablation/nội suy hoặc export chờ chạy. Mọi hàng ablation được tạo mới khi
vào cell; kiểm định Ljung–Box theo ngày yêu cầu đủ toàn bộ đoạn che.

[Biên bản lượt chạy](../agent_runs/qa/review-followup-run-20261205/review.md),
biên nhận [Temporal](../agent_runs/qa/review-followup-run-20261205/temporal-execution.receipt.json)
và [Text](../agent_runs/qa/review-followup-run-20261205/text-execution.receipt.json)
ghi metadata thực thi. Các biên nhận 03/12 và những lượt trước vẫn được giữ
nguyên như lịch sử. Môi trường đầy đủ đã được khôi phục từ `uv.lock`; embedding
cache MiniLM hợp lệ được dùng lại. Thời gian mã hóa từ đầu vẫn chưa được đo.

## Đối chiếu nguồn sau chạy

[Manifest trước chạy](../agent_runs/qa/review-followup-run-20261205/pre-run-manifest.json)
ghi SHA-256 source của các code cell theo thứ tự, module, lockfile và dữ liệu.
[Quan sát sau chạy](../agent_runs/qa/review-followup-run-20261205/after-run-observation.json)
xác nhận nguồn khớp và ghi hash toàn notebook sau lưu output. Nhận xét Markdown
được biên tập theo số liệu mới sau thực thi. Chỉ tiền tố đường dẫn máy/kernel
trong cảnh báo được ẩn; nội dung cảnh báo, số liệu và hình giữ nguyên.

Sau lượt chạy trên, cảnh báo được ẩn theo yêu cầu: đầu notebook lọc warning
Python; nhánh Text đặt mức log Hugging Face là ERROR. Output đã lưu chỉ bỏ các
khối cảnh báo, giữ số liệu, hình, dòng tiến độ và lỗi thực thi. Bản gốc được giữ
riêng; đây là chỉnh hiển thị, không phải một lượt chạy thí nghiệm mới. Do thêm
cấu hình ở đầu code cell, [manifest hiển thị hiện tại](../agent_runs/qa/warning-display-20261205/presentation-manifest.json)
có code hash mới. [Biên bản chỉnh hiển thị](../agent_runs/qa/warning-display-20261205/review.md)
đối chiếu phần code tính toán và output trước/sau; manifest cùng biên nhận MCP
cũ vẫn giữ nguyên.

Sau review Astra medium, mô tả giao thức và cấu hình đã được sửa, bảng F1 thêm
E1, bảng Granger đưa kết luận lên trước và hai hình EDA có bản lớn. Các cell
setup/hiển thị liên quan đã chạy riêng qua MCP, giữ bộ đếm thực tế; không gọi
đây là lượt chạy toàn bộ mới. Bảng Text được dựng lại từ số đo CLI đã lưu, không
fit lại mô hình. [Biên nhận hiển thị](../agent_runs/qa/astra-seven-fixes-20261205/targeted-display-receipt.json)
và [manifest hiện tại](../agent_runs/qa/astra-seven-fixes-20261205/presentation-manifest.json)
ghi rõ phạm vi; manifest cũ vẫn dùng cho lượt lịch sử tương ứng.

Khi tự sửa hoặc chạy một lượt mới, cần lưu output rồi đối chiếu source trước
khi nghiệm thu. Kernel mới không có các biến của lượt trước dù notebook đã có
output; hãy chạy tuần tự các phần phụ thuộc. Nếu chỉ cần dựng Book từ bản hiện
tại thì không phải chạy lại notebook. Để kiểm tra source, dùng một file mới:

```bash
uv run --locked python scripts/audit_notebooks.py \
  --compare agent_runs/qa/astra-seven-fixes-20261205/presentation-manifest.json \
  --output "/tmp/codebook-audit-$(date -u +%Y%m%dT%H%M%S).json"
```

Script chỉ đọc và đối chiếu nguồn, không chạy notebook. Nó từ chối ghi đè file
có sẵn. Kết quả lệch hash vẫn được ghi vào file mới và trả mã lỗi; không dùng
đường dẫn manifest hoặc biên nhận đã bàn giao làm `--output`. Hash khớp hoặc
bộ đếm liên tục chưa tự chứng minh kernel sạch; bằng chứng restart và thực thi
được ghi riêng. Không đổi số liệu hoặc bộ đếm để làm chúng khớp manifest.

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

Nếu cần build có thực thi, xem [hướng dẫn execute trong README](../README.md#cài-đặt-và-build-local).
MyST có thể dùng lại `_build/execute`; README hướng dẫn cất cache này trước khi
yêu cầu chạy mới và đối chiếu log/biên nhận. Execute cache khác checkpoint và
embedding cache; không xóa chúng chỉ để dựng lại HTML.

Nếu chỉ cần dựng Book, có thể dùng nhóm phụ thuộc `book` theo
[README](../README.md). `preview.sh` cũng dùng `--only-group book` cho cả bước
cài môi trường, build và mở server. Nhóm này thay thế các thư viện nghiên cứu trong `.venv`;
trước khi quay lại notebook, cài lại môi trường đầy đủ bằng `uv sync --locked`.
GitHub Actions cũng dựng Book từ output đã commit.
