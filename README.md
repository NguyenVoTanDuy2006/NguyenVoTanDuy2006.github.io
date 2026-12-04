# Đồ án cá nhân — Tiền xử lý dữ liệu

Đồ án môn Khai phá dữ liệu áp dụng **Decision-Driven Data Preprocessing**: phân
tích dữ liệu, so sánh các quyết định tiền xử lý có căn cứ, rồi đánh giá tác động
của chúng trên hai loại dữ liệu: **chuỗi thời gian** và **văn bản**.

- **Sinh viên:** Nguyễn Võ Tấn Duy
- **MSSV:** 24127159
- **GitHub Pages:** <https://nguyenvotanduy2006.github.io/>
- **Repository:** <https://github.com/NguyenVoTanDuy2006/NguyenVoTanDuy2006.github.io>

## Trạng thái

Hai notebook lưu mã và output của từng nhánh. Phần EDA Text đã được tổ chức lại
và chạy riêng qua MCP; các chỉnh sửa nội dung sau đó không thay thế một lượt
chạy toàn bộ từ kernel mới. Xem [báo cáo](book/report.md) để đọc kết quả và giới
hạn, hoặc [hướng dẫn tái lập](book/reproducibility.md) để chạy lại hai notebook.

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
[manifest dữ liệu](book/reproducibility.md#snapshot-du-lieu).

```bash
uv run --locked python scripts/restore_data.py --part all
sha256sum data/raw/ukraine_war/*.csv data/raw/stack_overflow_60k/*.csv
```

Khi chia sẻ kết quả dùng dữ liệu Ukraine, ghi công nguồn và tuân thủ giấy phép CC
BY-NC-SA 4.0.
Đối chiếu [dấu vân tay dữ liệu](book/reproducibility.md#snapshot-du-lieu) để tái lập trên cùng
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
│   ├── reproducibility.md            # Tái lập cả hai notebook
│   └── report.md                     # Tổng hợp và thảo luận kết quả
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
Hướng dẫn chạy hai notebook nằm trong [Tái lập hai notebook](book/reproducibility.md).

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
Hướng dẫn cài môi trường đầy đủ, khôi phục snapshot, chuẩn bị tài nguyên NLTK,
quản lý cache MiniLM và chạy cả hai notebook nằm trong
[Tái lập hai notebook](book/reproducibility.md). Chạy tuần tự các cell, lưu output,
rồi dùng lệnh dựng Book ở trên.

Các file HTML được tạo trong `_build/html/`. Để mở preview local,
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
