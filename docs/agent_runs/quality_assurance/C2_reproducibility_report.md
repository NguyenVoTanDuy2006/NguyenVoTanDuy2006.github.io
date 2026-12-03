# Reproducibility

**Trạng thái hiện tại:** C.2 đạt **113/113** tiêu chí. QA đã kiểm tra cây GitHub sau khi push; dữ liệu thô không có trong repository.

Execution Request [ER-C2-C6-01](execution_requests.md#er-c2-c6-01) đã hoàn tất. Các iteration cũ bên dưới giữ lại lịch sử; kết luận hiện tại được ghi ở phần kiểm tra cuối.

## Phạm vi

Đối chiếu toàn bộ nhóm **Reproducibility** trong [Quality & Book](../../Quality%26Book.md) với lockfile, snapshot dữ liệu, module/CLI khôi phục, README, tài nguyên ngoài, cấu hình và output thực nghiệm. Người dùng trực tiếp chạy notebook và build có thực thi. Không thay đổi nội dung checklist.

## Kiểm định ban đầu

QA độc lập rà soát các nhóm trên notebook Temporal `0e081f31…`, Text `1af7fef3…`, script khôi phục `46b34af7…` và báo cáo `009cc044…` trước các sửa đổi hiện tại:

| Nhóm | Kết quả ban đầu và căn cứ |
|---|---|
| Environment Management | PASS trong phạm vi Linux x86_64/CPU đã kiểm tra. `uv lock --check --offline` đạt với 152 gói; có log cài sạch và log môi trường Book riêng. |
| Data Source Documentation | PASS. Năm CSV khớp SHA-256 trong [manifest](../../dataset_snapshot.md); nguồn, phiên bản, giấy phép và schema có biên bản QA trước. |
| Data Acquisition & Preparation | Chỉ mục “Đảm bảo code tải và chuẩn bị dữ liệu nằm trong notebook hoặc module được import” chưa đạt: cả hai notebook gọi CLI bằng subprocess. Các kiểm tra schema, snapshot, no-overwrite và khôi phục trước đây có bằng chứng. |
| Credentials & Data Storage | PASS cho hướng dẫn và artifact local. README dẫn tới xác thực Kaggle; mã không hard-code credential; `.gitignore` chặn các đường dẫn credential, dữ liệu và cache đã rà. Kiểm tra local không chứng minh trạng thái GitHub hiện tại; người dùng đã hoãn việc rà GitHub nên mục đẩy dữ liệu thô vẫn mở. |
| External Resources | Các tài nguyên NLTK, revision MiniLM, đường dẫn cache và cách cài được ghi nhận. Output mới xác nhận model được tải với `HF_HOME` tách biệt; kiểm tra trước lượt chạy ghi nhận thư mục cache đó chưa tồn tại. POS tagging không được gọi; WordNet dùng POS danh từ cố định. |
| Experiment Configuration | Seed 42, cấu hình, split và các thông số của hai notebook đã được QA rà. Tài liệu chưa mô tả rõ biến động do Python hash seed, nền tảng/thư viện, phép tính song song, thời gian chạy và mốc sửa đổi file. |
| Results Reproducibility | Bảng/biểu đồ có code và output do người dùng tạo. Report mô tả giao thức D4 cũ; chưa đủ ghi chú về sai khác qua lần chạy. Cache key có kiểm tra cấu hình, thứ tự văn bản, model/revision và phiên bản thư viện; cache giả đã xác nhận đổi input/config đổi key, nhưng cache cohort đầy đủ của ứng viên mới cần được xác nhận lại. |

## Findings và bản xử lý trước lượt người dùng chạy

| ID | Owner, phạm vi, mức độ | Bản xử lý và tiêu chí đóng | Trạng thái |
|---|---|---|---|
| C2-RESTORE | MAIN + A/B · Data Acquisition & Preparation · MAJOR | Đã chuyển nguyên logic khôi phục vào module `individualproject.data_restore`; notebook import trực tiếp; CLI giữ làm wrapper. MAIN xác nhận AST của sáu hàm khôi phục giống hệt script trước đó, import/module helper trên snapshot local, CLI `--help`, JSON, AST và notebook schema. QA so sánh full JSON với snapshot trước C2 và chỉ thấy source/count/output của hai ô loader thay đổi. Tiêu chí vị trí code: STATIC PASS; output loader mới còn chờ người dùng chạy ở nghiệm thu tích hợp. | STATIC PASS · LOADER OUTPUT PENDING_USER_EXECUTION |
| C2-DETERMINISM | MAIN · Experiment Configuration/Results Reproducibility · MINOR | README ghi `PYTHONHASHSEED`, một worker của Word2Vec, `TEXT_THREADS`, giới hạn sai khác CPU/BLAS/hệ điều hành và tính biến động của runtime/mtime. QA xác nhận mô tả khớp cấu hình hiện tại; không đổi tham số thí nghiệm. | STATIC PASS |
| C2-TRACE | MAIN · Results Reproducibility · MAJOR | QA xác nhận báo cáo khớp D4 hiện tại: chọn trên split nội bộ train; OOV validation chỉ đo sau khi khóa cấu hình; giữ công khai việc validation đã từng ảnh hưởng giao thức cũ. Tất cả tám tỷ lệ OOV trong hai output đã lưu khớp các số báo cáo. README ghi rõ loader đã đổi và chưa có lượt kernel sạch cuối. | STATIC PASS · FINAL EXECUTION STILL REQUIRED |
| C2-CACHE | MAIN · External Resources/Results Reproducibility · MINOR | README mô tả đầy đủ các trường thực sự có trong key và loại trừ `TEXT_THREADS`, CPU model, BLAS và `PYTHONHASHSEED`; QA xác nhận phần này khớp với `semantic.py`. Bộ kiểm tra encoder giả cho thấy cache hit trả vector giống, encode cold/warm đúng và đổi thứ tự hoặc `max_seq_length` tạo key khác. Output đã lưu xác nhận cache cohort thực tế; lượt Text mới cũng tải checkpoint từ `HF_HOME` tách biệt. | PASS · C.2.5 retrieval verified |
| C2-REMOTE | MAIN · Credentials & Data Storage · Kiểm tra bên ngoài | Đã rà Git/local refs và quy tắc ignore, nhưng chưa kiểm tra GitHub trực tiếp. Người dùng đã hoãn phần GitHub. Không suy ra trạng thái remote; chỉ kiểm tra mục này khi phạm vi đó được mở lại. | DEFERRED_BY_USER |

## Bằng chứng sau vòng sửa thứ nhất

- Tạo [module dùng chung](../../../src/individualproject/data_restore.py) và giữ [CLI](../../../scripts/restore_data.py) làm lớp gọi hai hàm `restore_ukraine(Path)` và `restore_text(Path)`. `pyproject.toml` và lockfile không đổi.
- Notebook [Temporal](../../../book/time_series/temporal.ipynb) import và gọi trực tiếp `restore_ukraine(data_dir)`; notebook [Text](../../../book/text/text_preprocessing.ipynb) gọi `restore_text(data_dir)` và giữ hướng dẫn credential Kaggle. Chỉ output và execution count của hai ô loader bị xóa vì source đã thay; các ô còn lại giữ output.
- `uv run --locked --offline python scripts/restore_data.py --help` thoát 0 và hiển thị các tùy chọn CLI cũ. Gọi trực tiếp hai helper trong môi trường đã khóa trên các CSV hiện có thoát 0; cả Ukraine và Text báo dữ liệu khớp snapshot, không tải lại hoặc ghi đè. `py_compile` cho module/CLI đạt. QA xác nhận sáu hàm và constants snapshot được chuyển nguyên từ script cũ, không đổi logic khôi phục.
- `nbformat.validate` và AST parse toàn bộ code cells đạt, không có error output. Temporal còn 25/26 code cells có output; Text còn 26/27. Mỗi notebook chỉ thiếu output ở ô loader vừa sửa; đây là trạng thái chờ chạy của người dùng, không phải bằng chứng runtime mới.
- Cập nhật [README](../../../README.md) và [manifest snapshot](../../dataset_snapshot.md) để mô tả module import trực tiếp, wrapper CLI, seed/hash seed, giới hạn tính tái lập, nguồn sai khác thời gian và điều kiện cache.
- Cập nhật [báo cáo tổng hợp](../../../book/report.md): OOV D4 nội bộ Word `76.373/1.075.344` (7,10%); OOV validation Word `121.985/1.820.664` (6,70%). Các bảng validation khác cũng được tách rõ khỏi split nội bộ. QA tính lại cả tám tỷ lệ từ các cặp số nguyên lưu trong output và xác nhận cấu hình được khóa trước khi cell OOV validation chạy. Lịch sử đã từng xem validation vẫn được giữ như một hạn chế; không tuyên bố đánh giá hoàn toàn độc lập.

Revision sau sửa: module `data_restore.py` SHA-256 `6b230023…`; CLI `restore_data.py` `096aa0fc…`; Temporal `28004362…`; Text `ddeefd69…`; README `314e55fc…`; manifest `8d3cb16d…`; report `32f3292b…`. QA tái kiểm tra các hash này. Chưa có thay đổi dependency, output thí nghiệm, seed hoặc protocol ngoài phần D4 đã được cập nhật trước đó.

MAIN chỉ cập nhật dấu checkbox sau khi QA xác nhận PASS: 66 mục được đánh dấu; C.2 hiện **110/113**, Quality & Book **456/880**. Ba mục còn mở là kiểm tra trạng thái dữ liệu thô trên GitHub (đã hoãn theo yêu cầu người dùng), kiểm tra tải model khi checkpoint cache rỗng, và xác nhận cache thực tế không dùng cấu hình cũ. Không đổi từ ngữ, thứ tự hoặc phạm vi checklist. SHA-256 checklist hiện tại `229bdcc777daf84b50b35574ec1086157e43e2232f6da11c3f3f93e648b02e0e`; SHA-256 sau chuẩn hóa mọi marker về `[ ]` là `67fe8b4bacc48e82d0f18b530fe1b2584bf2f8482f96f4902376d8bec2605512`.

## Runtime trước lượt người dùng lưu output

1. QA đã xác nhận static PASS các yêu cầu áp dụng trên hash hiện tại, bao gồm các trường cache và D4/report.
2. Người dùng chạy hai notebook từ kernel mới trên revision tích hợp, lưu output cho các ô loader và cung cấp log chứng minh checkpoint/cache embedding tương ứng. Đây cũng là điều kiện nghiệm thu cuối C.6; agent không chạy notebook hoặc cell thay người dùng.
3. Để nghiệm thu mục tải model lạnh, lượt chạy cần dùng `HF_HOME` rỗng hoặc một cache checkpoint tách biệt. Nếu lượt cuối chỉ dùng cache ấm, giữ mục này ở PENDING_USER_EXECUTION và không tuyên bố đã kiểm tra tải lạnh.
4. Với cache embedding, QA kiểm tra log/output thực tế của cấu hình và toàn bộ shard; kiểm thử fake encoder chỉ chứng minh logic khóa/hit, không thay thế kết quả runtime. Sau khi nhận output, xác nhận source revision, execution counts, không có lỗi và đúng các giá trị OOV/protocol. Chỉ cập nhật marker có đủ bằng chứng; gate chỉ qua khi không còn yêu cầu runtime bắt buộc chưa xác nhận.

### Kiểm định độc lập output người dùng vừa lưu — 2026-12-03

- Temporal SHA-256 `468faa19e7446dcf9b384925bec1d62bbbe8faf0e27d229d175b4fbecaf778a6`; Text SHA-256 `d4df7b3194413241405c76b7c6fbf6e40dadfe0dab723fce17d040d35ec7a29a`. So sánh JSON với đúng hai blob trước chạy trong index tạm `/tmp/individualproject-candidate-20261202-23185.index`. Mọi source, ID và metadata toàn notebook/từng cell khớp; thay đổi chỉ ở output và execution count. Cả hai notebook qua `nbformat.validate`. Temporal có 26/26 ô code có output và counts 1–26. Text có 27/27 ô và counts liên tiếp 2–28. Không có cell error. Count bắt đầu ở 2 được ghi đúng như quan sát và không dùng riêng làm bằng chứng về trạng thái khởi động kernel. Text có cảnh báo thiếu IProgress cho thanh tiến độ và cảnh báo yêu cầu Hugging Face Hub chưa xác thực.
- **C2-RESTORE — PASS.** `temporal-load` xác nhận file Ukraine khớp snapshot, in bảng gốc 1.696×20 và mốc sửa đổi CSV. `text-load` xác nhận snapshot Text hiện có, in train 45.000×6 và valid 15.000×6. Đã so SHA-256 của năm CSV với manifest lần nữa, đều khớp.
- **C.2.7 dòng 345 — PASS cho cohort được dùng trong lượt này.** Text cell `55e88ab5` in checkpoint `sentence-transformers/all-MiniLM-L6-v2@1110a243fdf4706b3f48f1d95db1a4f5529b4d41`, CPU, batch 64, giới hạn 256, hai luồng. Các nhóm train 12.000/33.000 và valid 3.000/12.000 (cell `5c67f9bf`) đều hiển thị `Cache=True`. Code kiểm tra các nhóm bao phủ đủ chỉ số hàng, điền vector vào đúng thứ tự, rồi dùng toàn bộ cohort cho đánh giá. Mọi nhánh đọc cache thực tế tra theo SHA-256 của các trường cấu hình và chuỗi văn bản theo thứ tự, dùng `allow_pickle=False`, kiểm tra shape, float32, tính hữu hạn và chuẩn L2 (`semantic.py:49–85,88–129`). Nhóm >12.000 chia nhỏ bên trong và báo `Cache=True` nếu ít nhất một phần dùng cache, nên bảng này không chứng minh từng tệp con của nhóm 33.000 đều hit. PASS bao phủ việc tái sử dụng cache tương thích theo các trường đã định và cohort thực sự được đánh giá, không phải so sánh số học độc lập với mã hóa lại từ đầu.
- **C2-TRACE — PASS với output mới.** Bảng OOV ở cell `0a10f5b4` và `text-heldout-oov` vẫn khớp cả tám cặp số đếm của report. `pipeline_config` được ghi tại cell `5c67f9bf` trước phần đánh giá validation; validation OOV chạy sau đó. E1 validation Macro F1 vẫn là 0,7606.
- **C.2.5 dòng 281 — PASS.** Trong lượt chạy mới, output `text-load` ghi `HF_HOME` trong kernel và Hugging Face cùng trỏ đến `data/interim/huggingface-cold-c2`. Kiểm tra trước lượt chạy ghi nhận thư mục này chưa tồn tại. Cell `55e88ab5` báo model `sentence-transformers/all-MiniLM-L6-v2`, revision `1110a243fdf4706b3f48f1d95db1a4f5529b4d41`, và tải xong 103/103 weights; cache hiện có snapshot của đúng revision cùng `model.safetensors` (90.868.376 byte). Đây là bằng chứng tải model từ cache tách biệt. Output notebook không tự ghi trạng thái thư mục trước khi chạy, nên phần “chưa tồn tại” dựa trên lần kiểm tra filesystem trước lượt chạy. Cảnh báo Hugging Face Hub chưa xác thực không làm lần chạy thất bại.

**Kết luận hiện tại:** Output đã lưu xác nhận hai loader, cohort cache tương thích và tải model từ `HF_HOME` tách biệt. C.2 còn mở dòng 267 về kiểm tra dữ liệu thô trên GitHub theo yêu cầu hoãn của người dùng. Lượt rà này không chạy notebook/cell/build và không truy cập mạng.

**Đồng bộ sau kiểm định:** MAIN đã đánh dấu dòng 281 sau PASS độc lập. C.2 hiện đạt **112/113**; toàn bộ Quality & Book đạt **496/880**. Dòng 267 vẫn mở và giữ `DEFERRED_BY_USER`. Notebook Text được QA kiểm tra có SHA-256 `92f00a8bcd944fe986e49e4235b2706323bb5588b08082262649cbf0d405fe17`; 27/27 ô code có output, execution count liên tiếp 2–28 và không có output lỗi. Checklist hiện có SHA-256 `420a72bcc5a4b7118e4d4f95846033e28297a177b86edbf32c1b3ca20bb045b3`; sau khi chuẩn hóa toàn bộ marker về `[ ]`, hash là `67fe8b4bacc48e82d0f18b530fe1b2584bf2f8482f96f4902376d8bec2605512`, xác nhận nội dung checklist chỉ đổi ở trạng thái checkbox.

## Kiểm tra cuối — 03/12/2026

Sau khi người dùng cho phép push và deploy, QA kiểm tra hai nhánh remote. `origin/main` và nhánh mặc định `origin/master` có cùng cây nguồn đã rà; các thư mục dữ liệu chỉ chứa `.gitkeep`. Không có CSV, ZIP hay Parquet dữ liệu thô trong cây GitHub hoặc lịch sử commit. Bằng chứng độc lập nằm trong [C.3 repository report](C3_repository_report.md).

Năm CSV khớp manifest dữ liệu; notebook tích hợp hoàn thành trong kernel mới; model MiniLM đã được tải từ cache tách biệt trong kiểm định C.2.5. Dòng 267 đã đủ bằng chứng để chuyển sang PASS. C.2 hiện đạt **113/113** tiêu chí. Không cần chạy lại notebook để xác nhận trạng thái GitHub.
