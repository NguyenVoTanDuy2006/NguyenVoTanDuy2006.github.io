# Đồ án cá nhân — Tiền xử lý dữ liệu

Đồ án môn Khai phá dữ liệu áp dụng **Decision-Driven Data Preprocessing**: phân
tích dữ liệu, so sánh các quyết định tiền xử lý có căn cứ, rồi đánh giá tác động
của chúng trên hai loại dữ liệu: **chuỗi thời gian** và **văn bản**.

- **Sinh viên:** Nguyễn Võ Tấn Duy
- **MSSV:** 24127159
- **GitHub Pages:** <https://nguyenvotanduy2006.github.io/>
- **Repository:** <https://github.com/NguyenVoTanDuy2006/NguyenVoTanDuy2006.github.io>

## Trạng thái

Cấu hình tokenizer được chọn trên split nội bộ của `train.csv`; OOV trên
`valid.csv` được đo sau khi khóa cấu hình. Báo cáo vẫn nêu giới hạn của giao thức
cũ, vốn đã dùng `valid.csv` khi lựa chọn tokenizer. Notebook Text có 43 ô mã,
39 ô lưu output; Temporal có 31 ô mã, 30 ô lưu output. Những ô còn lại chỉ thiết
lập, gán biến hoặc kiểm tra điều kiện. Cả hai notebook không có output lỗi.

QA đã hoàn tất C.1–C.6 trên ứng viên đã push: C.1 96/96, C.2 113/113, C.3
87/87, C.4 103/103, C.5 277/277 và C.6 151/151 tiêu chí. Các output notebook
được tạo trong kernel mới bằng lượt build `--execute`, sau đó kiểm tra trong
build render-only và đối chiếu với báo cáo. Sau lượt đó, ô Text in đường dẫn cache
được sửa để không hiện đường dẫn máy cá nhân. Source Text hiện tại chưa được chạy
lại từ kernel sạch; xem [biên nhận lượt execute](agent_runs/qa/c6-execute-final-20261203/receipt.json).
Kết quả nghiệm thu cùng các giới hạn đã ghi trong
[Final QA Report](docs/agent_runs/quality_assurance/final_qa_report.md).
Phần ôn tập và câu hỏi vấn đáp nằm trong [tài liệu chuẩn bị D.5](docs/oral_exam_prep.md).

GitHub Actions build book từ output đã lưu bằng chế độ render-only rồi deploy lên
GitHub Pages. Trang chủ và ba chương đã được mở, tải lại và kiểm tra trên browser
desktop. [Lịch sử workflow](https://github.com/NguyenVoTanDuy2006/NguyenVoTanDuy2006.github.io/actions/workflows/deploy.yml)
cho biết commit và trạng thái của từng lần deploy. Bằng chứng kiểm tra hiện tại
gồm [biên nhận các route công khai](agent_runs/qa/d3-production-20261203/receipt.json)
và ảnh chụp desktop trong cùng thư mục. Book có tại
<https://nguyenvotanduy2006.github.io/>.

## Phạm vi thực hiện

| Phần | Dữ liệu | Nội dung dự kiến |
| --- | --- | --- |
| (a) | Chuỗi thời gian | EDA, điền khuyết, kiểm định tính dừng, phân rã chuỗi, trích xuất đặc trưng, phát hiện dị thường và dự báo |
| (b) | Văn bản | EDA, chuẩn hóa, tokenization, stop words, stemming/lemmatization, vector hóa và đánh giá phân loại |

Mỗi kỹ thuật sẽ được trình bày theo thứ tự: mục tiêu và lý thuyết, thiết lập thí
nghiệm, code và kết quả, phân tích và hạn chế.

## Dữ liệu

- **Chuỗi thời gian:** [2022 Ukraine Russian War](https://www.kaggle.com/datasets/piterfm/2022-ukraine-russian-war), dữ liệu tổn thất được báo cáo theo ngày. Dùng `russia_losses_personnel.csv`, `russia_losses_equipment.csv` và `russia_losses_equipment_correction.csv`; hai bảng chính có 1.696 ngày từ 2022-02-25 đến 2026-10-17. Phân tích thiết bị chọn 1.631 ngày liên tục từ 2022-05-01 đến 2026-10-17, sau khi nguồn đổi cách phân loại chỉ tiêu. Dataset được ghi giấy phép CC BY-NC-SA 4.0.
- **Văn bản:** [60k Stack Overflow Questions with Quality Rating](https://www.kaggle.com/datasets/imoore/60k-stack-overflow-questions-with-quality-rate), gồm `train.csv` (45.000 câu hỏi) và `valid.csv` (15.000 câu hỏi) có nhãn `HQ`, `LQ_EDIT`, `LQ_CLOSE`.

Metadata của [Kaggle phiên bản 13](https://www.kaggle.com/datasets/imoore/60k-stack-overflow-questions-with-quality-rate/versions/13)
ghi `Data files © Original Authors`; [repository gốc](https://github.com/Moradnejad/StackOverflow-Questions-Quality-Dataset)
mô tả bộ dữ liệu đóng gói theo MIT. Giấy phép nội dung bài đăng được xác định
theo ngày của từng phiên bản: [Stack Overflow](https://stackoverflow.com/help/licensing)
ghi CC BY-SA 3.0 cho đóng góp từ 2011-04-08 đến trước 2018-05-02 và CC BY-SA 4.0
từ ngày đó trở đi. Vì dữ liệu bao gồm câu hỏi 2016–2020, nội dung có thể thuộc
cả hai phiên bản; giấy phép của repository đóng gói không thay thế giấy phép
áp dụng cho bài đăng. Xem giải thích trong [trang mở đầu của Book](book/index.md).

Dữ liệu thô không được đưa vào Git để giữ repository gọn và tránh ghim các bản
dữ liệu có thể thay đổi. Logic khôi phục nằm trong module cài được
`individualproject.data_restore`, được hai notebook import trực tiếp và CLI
`scripts/restore_data.py` gọi lại. Từ thư mục gốc repository, khôi phục đúng các
snapshot đã dùng bằng lệnh dưới đây. Module dựng ba CSV Ukraine từ JSON tại
[commit nguồn cố định](https://github.com/PetroIvaniuk/2022-Ukraine-Russia-War-Dataset/commit/cc985b81dd7abf2e2a38b3740e5495019ffa6270)
và kiểm tra schema cột cùng SHA-256 trước khi ghi file. Tập Stack Overflow tải từ
[Kaggle phiên bản 13](https://www.kaggle.com/datasets/imoore/60k-stack-overflow-questions-with-quality-rate/versions/13),
nên chỉ cần Kaggle CLI và xác thực theo
[hướng dẫn xác thực Kaggle CLI](https://github.com/Kaggle/kaggle-cli/blob/main/docs/README.md#authentication) khi thiếu
CSV Text. Ukraine được dựng từ commit GitHub đã ghim, không cần Kaggle. File có
sẵn nhưng sai checksum sẽ không bị ghi đè. Chi tiết snapshot nằm trong
[manifest dữ liệu](docs/dataset_snapshot.md).

```bash
uv run --locked python scripts/restore_data.py --part all
sha256sum data/raw/ukraine_war/*.csv data/raw/stack_overflow_60k/*.csv
```

Khi chia sẻ kết quả dùng dữ liệu Ukraine, ghi công nguồn và tuân thủ giấy phép CC
BY-NC-SA 4.0.
Đối chiếu [dấu vân tay dữ liệu](docs/dataset_snapshot.md) để tái lập trên cùng
bản CSV. Nguồn Ukraine có thể cập nhật cả các bản ghi lịch sử.

## Cấu trúc repository

Cây dưới đây nêu các file và thư mục chính, không liệt kê từng log hay screenshot.

```text
.
├── README.md                         # Thông tin đồ án và hướng dẫn build/deploy
├── myst.yml                          # Cấu hình Jupyter Book và mục lục
├── .github/workflows/deploy.yml       # Build và deploy book lên GitHub Pages
├── .python-version                   # Phiên bản Python cho môi trường local
├── .gitignore                        # Bỏ qua dữ liệu, cache và kết quả sinh
├── pyproject.toml, uv.lock            # Cấu hình và khóa phụ thuộc Python
├── book/
│   ├── index.md                      # Trang mở đầu
│   ├── time_series/
│   │   └── temporal.ipynb
│   ├── text/
│   │   └── text_preprocessing.ipynb
│   └── report.md                     # Tổng hợp và thảo luận kết quả
├── docs/
│   ├── preprocessing.md             # Đề bài và tiêu chí chấm điểm
│   ├── preprocessing_plan.md        # Kế hoạch thực hiện
│   ├── instution.md                 # Hướng dẫn điều phối và nghiệm thu
│   ├── progress_summary.md          # Tóm tắt tiến độ
│   ├── dataset_snapshot.md          # Phiên bản và checksum dữ liệu
│   ├── time_series_notes.md         # Ghi chú nguồn Time Series
│   ├── time_series_dataset_columns.md # Mô tả cột dữ liệu
│   ├── execution_state.md           # Checkpoint triển khai
│   ├── master_checklist.md          # Checklist tổng thể
│   ├── time_series_checklist.md     # Checklist Part A
│   ├── text_checklist.md            # Checklist Part B
│   ├── Quality&Book.md              # Checklist Part C
│   ├── finalization_checklist.md    # Checklist Part D
│   ├── oral_exam_prep.md            # Câu hỏi và đáp án gợi ý cho phần vấn đáp
│   └── agent_runs/
│       ├── quality_assurance/       # Báo cáo gate và Execution Requests
│       ├── qa/
│       ├── temporal/
│       └── text/
├── agent_runs/
│   ├── text/                        # Bằng chứng chạy Text
│   └── qa/                          # Báo cáo và hiện vật kiểm tra độc lập
├── scripts/
│   ├── restore_data.py                # CLI cho module khôi phục snapshot
│   └── preview.sh                    # Build và mở preview local
├── src/individualproject/
│   ├── __init__.py
│   ├── data_restore.py               # Khôi phục và xác minh snapshot dữ liệu
│   ├── time_series/                  # Package hiện là placeholder
│   │   └── __init__.py
│   └── text/
│       ├── __init__.py
│       ├── preprocessing.py          # Chính sách xử lý và đặc trưng văn bản
│       └── semantic.py               # Tiện ích biểu diễn ngữ nghĩa
├── data/
│   ├── raw/                          # Dữ liệu gốc, không commit
│   │   ├── ukraine_war/
│   │   └── stack_overflow_60k/
│   ├── interim/                      # Dữ liệu trung gian, không commit
│   └── processed/                    # Dữ liệu đã xử lý, không commit
└── outputs/
    ├── figures/                      # Biểu đồ sinh ra, không commit
    └── tables/                       # Bảng kết quả sinh ra, không commit
```

Mỗi notebook trong `book/` chứa phần giải thích, code và kết quả của một nhánh.
Các hàm dùng lại có thể đặt trong package tương ứng ở `src/individualproject/`.
Đọc [đề bài và tiêu chí chấm điểm](docs/preprocessing.md) để đối chiếu các mục
cần triển khai.

## Cài đặt và build local

Dự án dùng **Python 3.12** theo `.python-version`, [uv](https://docs.astral.sh/uv/)
và Node.js với npm để build HTML. Workflow dùng Node.js 24. Các notebook đã lưu
output nên có thể dựng Book trong môi trường gọn, không tải model hay chạy lại
phân tích:

```bash
uv sync --locked --only-group book
uv run --locked --only-group book jupyter book build --html --strict
```

Build này đọc output đã lưu trong notebook và không thực thi cell. Nhóm `book` thay
thế các package nghiên cứu trong `.venv`; hãy dừng kernel đang chạy trước khi sync.
Khi quay lại notebook, cài đầy đủ môi trường, khôi phục dữ liệu và tài nguyên NLTK:

```bash
uv sync --locked
export PYTHONHASHSEED=42
export TEXT_THREADS=2
uv run --locked python scripts/restore_data.py --part all
export NLTK_DATA="$PWD/data/interim/nltk_data"
export HF_HOME="$PWD/data/interim/huggingface"
uv run --locked python -m nltk.downloader -d "$NLTK_DATA" punkt_tab stopwords wordnet
```

Nếu thiếu CSV Text, cần Kaggle CLI đã xác thực để module tải Kaggle phiên bản 13.
Notebook văn bản dùng
[all-MiniLM-L6-v2 tại revision 1110a24](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41)
và tải model từ Hugging Face khi chưa có cache. Seed trong notebook cố định mẫu
và phép chia, nhưng không bảo đảm mọi phép tính dấu phẩy động giống từng bit trên
các hệ điều hành, thư viện BLAS hoặc CPU khác nhau. Word2Vec dùng một worker;
[Gensim ghi rõ](https://radimrehurek.com/gensim/models/word2vec.html)
`PYTHONHASHSEED` cần được đặt trước khi khởi chạy Python để tái lập giữa các
process. Nếu dùng VS Code, đặt biến môi trường trước khi mở VS Code hoặc kernel
mới; đổi biến bên trong kernel đang chạy không đổi hash seed của process đó.
`TEXT_THREADS` mặc định là 2. Thời gian
thực thi và mốc sửa đổi CSV theo metadata file cục bộ là thông tin quan sát được,
nên có thể khác giữa các lần chạy dù checksum dữ liệu không đổi.

Embedding cache nằm ở `data/interim/text_embeddings`, riêng với cache checkpoint
Hugging Face. Khóa gồm model ID/revision, `max_seq_length`, số chiều, chuẩn hóa,
backend, precision, device, batch size, phiên bản torch/transformers/
sentence-transformers và toàn bộ văn bản theo đúng thứ tự có phân tách độ dài.
`TEXT_THREADS`, mẫu CPU, BLAS và `PYTHONHASHSEED` không nằm trong khóa. Vì vậy,
cache hit chứng minh khớp nội dung và các trường cấu hình trên, nhưng không chứng
minh embedding cold sẽ giống từng bit trên máy hoặc số luồng khác. Vector cache
được kiểm tra shape, dtype, giá trị hữu hạn và chuẩn hóa trước khi dùng. Cache
hit không có thời gian mã hóa mới; thời gian cold/warm thay đổi theo máy và cache.
Khi so sánh môi trường hoặc đo mã hóa lần đầu, dùng thư mục cache rỗng riêng.
Muốn giữ cache cũ, đổi tên `text_embeddings` sang thư mục dự phòng trước khi chạy;
sau đó cất riêng cache mới được tạo rồi khôi phục thư mục dự phòng. Không cần xóa
cache nào.

Chạy các cell tuần tự trong notebook, lưu output, rồi dùng lệnh render-only ở trên
để cập nhật Book. Các file HTML được tạo trong `_build/html/`. Để mở preview local,
chạy:

```bash
./scripts/preview.sh
```

Mở địa chỉ mà terminal in ra, thường là <http://localhost:3000/>. Có thể dừng server
bằng **Ctrl + C**.

Để MyST tự chạy toàn bộ notebook từ kernel sạch trong một lượt, sau khi chuẩn bị
môi trường, dữ liệu và tài nguyên NLTK như trên, có thể dùng lệnh:

```bash
uv run --locked jupyter book build --html --execute --execute-parallel 1 --strict
```

Lệnh này thực thi lại mọi cell và có thể mất nhiều thời gian, nhất là khi model
chưa có trong cache. Trong flow nghiệm thu hiện tại, hãy chạy riêng hai notebook
từ kernel mới, lưu output để QA kiểm tra, rồi dựng Book bằng lệnh render-only ở trên.

### Nền tảng đã kiểm chứng và tài nguyên quan sát được

Môi trường cài sạch từ lockfile được kiểm tra trên Linux x86_64 với CPython
3.12.14 và PyTorch CPU; chưa xác nhận trên Windows hoặc macOS. Không cần GPU để
chạy cấu hình hiện tại. Ở snapshot dữ liệu đang dùng, các file raw chiếm khoảng
65 MB; thư mục tài nguyên/cache trung gian khoảng 353 MB, trong đó Hugging Face
cache khoảng 88 MB. Đây là kích thước quan sát được của workspace, không phải mức
tối thiểu cho máy khác. Peak RAM của lượt chạy notebook chưa được đo nên README
không đưa ra mức RAM tối thiểu. Build render-only từ output đã lưu không cần tải
dữ liệu hoặc model; chạy lại notebook văn bản cần thêm dung lượng cho model,
embedding cache và tài nguyên NLTK.

## Xuất bản lên GitHub Pages

Workflow `.github/workflows/deploy.yml` cài nhóm `book` từ `uv.lock` và build HTML
từ kết quả notebook đã lưu. Phương thức này cho phép CI chạy với môi trường dựng
sách gọn, không cần dữ liệu hay thông tin xác thực Kaggle. Trước khi phát hành,
chạy tuần tự cả hai notebook, lưu output, rồi kiểm tra bằng lệnh render-only ở
hướng dẫn local.

Thiết lập một lần trên GitHub:

1. Mở repository, vào **Settings → Pages**.
2. Trong **Build and deployment → Source**, chọn **GitHub Actions**.
3. Push thay đổi lên `main`, rồi theo dõi workflow **Jupyter Book (via myst) GitHub Pages Deploy**
   trong tab **Actions**.

Sau khi workflow thành công, website được cập nhật tại
<https://nguyenvotanduy2006.github.io/>. Dữ liệu trong `data/` và kết quả trong
`outputs/` được Git bỏ qua; chỉ commit nguồn notebook, code và tài liệu cần thiết.

## Tài liệu tham khảo

- [Jupyter Book: build và xuất bản](https://jupyterbook.org/stable/build-and-publish/)
- [Jupyter Book: deploy lên GitHub Pages](https://jupyterbook.org/stable/get-started/publish/)
- [GitHub Pages: custom workflow với GitHub Actions](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
