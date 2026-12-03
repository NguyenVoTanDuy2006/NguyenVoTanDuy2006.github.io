# Checkpoint TEXT

- Baseline HEAD `9dfdbc45d196d879b465b14392d139e2dff93160` cùng thay đổi có sẵn trong worktree. Notebook nguồn `book/text/text_preprocessing.ipynb`. Hai module mới `src/individualproject/text/preprocessing.py` và `src/individualproject/text/semantic.py`.
- G1 đã được QA phản hồi chấp nhận cho giao thức chia 80/20 nội bộ phân tầng, CV 5-fold, vocabulary và mô hình fit đúng train, sử dụng valid cho OOV và đánh giá sau khi khóa các cấu hình. Đánh giá MiniLM/TF-IDF cùng N0, cùng tập thử, chọn bằng F1 nội bộ; đánh giá cuối toàn bộ 45.000 / 15.000.
- B.1–B.8 đã có triển khai có thể đọc trong notebook, đang kiểm chứng; chưa đề nghị tích checklist. Dữ liệu thô không đổi. MiniLM chính thức `sentence-transformers/all-MiniLM-L6-v2@1110a243fdf4706b3f48f1d95db1a4f5529b4d41`, CPU, float32, batch 64, giới hạn 256 token, vector 384 chiều. NLTK `punkt_tab`, `stopwords`, `wordnet`. WordNet dùng POS danh từ cố định.
## Lượt trước khi sửa nhận diện HTML

Kết quả lịch sử trong mục này đã được thay thế bằng lượt hiệu chỉnh bên dưới.

- Chạy kiểm tra cell nhóm đầu trên CSV thật qua `/tmp/run_text_cells.py`; log `/tmp/text_stage3.log`. Kiểm tra N0/N1 sau text và word tokenizer đều 0 trùng giữa hai split. Macro F1 N0 0,6846, N1 0,7374 trên split nội bộ; D3=N1 theo ngưỡng 0,005 định trước. HTML tìm thấy ở 100% HQ và LQ_CLOSE, 22,48% LQ_EDIT; code block 63,56% HQ, 54,99% LQ_CLOSE, 0,27% LQ_EDIT. Chênh lệch cấu trúc có thể do cách tạo corpus.
- Notebook thực thi clean kernel đã chạy (unified exec handle 10844, log `/tmp/text_nbclient.log`, bản chạy trung gian `/tmp/text-executed.ipynb`). Chạy từ root qua `.venv/bin/python -u /tmp/execute_text_notebook.py`, với PATH thêm `.venv/bin`, NLTK_DATA và HF_HOME trong data/interim, HF_HUB_OFFLINE=1, OMP_NUM_THREADS=2, OPENBLAS_NUM_THREADS=2. Sandbox gọi kernel TCP ban đầu trả `PermissionError`; lần chạy với quyền thực thi đã khởi tạo kernel và có kết quả thật.
- Precache MiniLM shard đầu đã chạy đồng thời, handle 51331, lệnh `.venv/bin/python -u /tmp/cache_text_embeddings.py`, 12.000 hàng train và 3.000 hàng valid có phân tầng. Đây là phân đoạn cache; notebook vẫn mã hóa và lắp toàn bộ hàng về đúng thứ tự. Cache ở `data/interim/text_embeddings`.
- Bước tiếp theo: lấy số đo từ các lần chạy, giải quyết lỗi runtime nếu có, bổ sung nhận xét Markdown theo kết quả, chuyển outputs đã chạy vào notebook và gửi QA. Không sử dụng output sơ bộ làm bằng chứng G4/G5.

## Sửa nhận diện HTML và chạy lại

- Full kernel lần trước kết thúc 14 cell code, nhưng kết quả cũ đã bị thay thế. So đối chiếu CSV cho thấy parser cũ có thể loại cả include và generic trong Body thô. Bản hiện tại phân biệt khung HTML bằng thẻ mở có dạng xác định, dùng allowlist bên trong khung và giữ Body thô. Mẫu kiểm tra độc lập `#include <iostream>`, `List<string>`, hashtag và entity đã đạt. Không dùng nhãn để nhận diện khung.
- Lượt clean kernel hiện hành là handle `12267`, log `/tmp/text_corrected_nbclient.log`, output `/tmp/text-executed-corrected.ipynb`. Đã qua nhóm EDA, đang chạy các kỹ thuật còn lại. SHA-256 CSV train `0a9cd30676d7fb4f8bbe6178b3a0bd5008a94498857ad15f981fff60c5fb9a34`, valid `c4c8e4b83eb4ed778c768173739792560a73136a78d7d18267f5393a221e3745`.
- Handle `46931` tái sử dụng chính xác embedding của các chuỗi không đổi theo cùng checkpoint, model config, phiên bản thư viện, byte văn bản và thứ tự hàng. Các chuỗi đã đổi được chạy suy luận mới. Log `/tmp/text_rekey.log`. Cache vẫn bỏ qua bởi Git.
- Sau khi kết thúc, `.venv/bin/python /tmp/finalize_text.py` kiểm tra code cell nguồn khớp lượt chạy, sao chép outputs và viết số liệu diễn giải từ bảng thực nghiệm hiện hành. Không làm thay đổi cell code đã chạy.
- Cache migration exited 0, 9/9 partitions, 3.758 train and 1.240 valid strings freshly encoded. The remaining 55.002 were byte-identical and reused with exact row alignment. Independent QA recomputed 12 changed + 12 unchanged vectors and observed maximum absolute difference about `1e-7`.
- Clean structural-metric prefix handle `60670` exited 0, log `/tmp/text_corrected_structure.log`, notebook `/tmp/text-executed-structure.ipynb`. Only the diagnostic cell 25 changed; no downstream experiment consumes its outputs or structural features. Now separately measures wrapper detection, raw HTML/pre/code-like syntax, parsed code indicators and fractions. Wrapper rate HQ/EDIT/CLOSE 100%/0,24%/100%; broad raw syntactic flags 100%/11,63%/100%. Raw pre syntax 63,56%/0,29%/54,99%; recognized pre code block 63,56%/0,02%/54,99%. Outputs will be combined with verified code-identical remainder from the clean full run.
- Corrected cell 28 finished (500,7 s from kernel start) and selected N1 again. Macro F1 N0 0,6713, N1 0,7459 on inner train split. Reference vocabulary raw 288.240, N0 282.161, N1 226.651. Zero exact duplicate texts or token sequences between training and held-out input after both policies.

### Kết quả đã quan sát từ lượt hiệu chỉnh

| Nhóm | Kết quả hiện có |
| --- | --- |
| B.1 | 45.000 train và 15.000 valid. Trung vị số từ HQ/LQ_EDIT/LQ_CLOSE là 107/89/74. Hệ số Zipf trên train là −0,988. Số liệu thẻ thô và khung ở phần trên lấy từ clean prefix. |
| B.2 | N1 được chọn, Macro F1 nội bộ 0,7459 so với 0,6713 của N0. Từ điển tham chiếu có 288.240 mục gốc, 282.161 N0 và 226.651 N1. Cả hai có 0 văn bản hoặc danh sách token trùng giữa split. |
| B.3 | Word 291.804 mục, 121.985/1.820.664 OOV, trung bình 121,38 đơn vị valid. Sentence có 58.009 mục và OOV 19.763/20.146. Character 1.030 mục và OOV 411/11.928.086. BPE 7.999 mục ngoài UNK và OOV 411/2.969.331, trung bình 197,96 token. D4 dùng word cho mô hình truyền thống và tokenizer pretrained cho MiniLM. |
| B.4 | Naive Bayes nội bộ 0,6967 giữ stop words và 0,7012 bỏ stop words. Lợi ích dưới ngưỡng 0,005 và vocabulary giảm 0,0487%, nên S0 được chọn. MI nhóm bỏ 0,001739 nat, nhóm giữ 0,000041 nat. |
| B.5 | Macro F1 trung bình CV None/Porter/Snowball/WordNet là 0,7557/0,7549/0,7554/0,7556. Collision 7,08%/6,94%/2,17% ở ba phương pháp hình thái. M0 None được chọn. |

B.6–B.8 bên dưới lấy từ lượt hiệu chỉnh đã thoát 0.

| Nhóm | Kết quả từ candidate cuối của worker |
| --- | --- |
| B.6 | Không có hàng 0 ở 9.000 hàng eval nội bộ với năm biểu diễn. Mẫu hình học giữ đủ 600 câu, 200 mỗi lớp. Silhouette nhãn BoW/TF-IDF1/TF-IDF2/TF-IDF3/Word2Vec lần lượt −0,0090/0,0012/0,0007/0,0005/−0,0113. Số chiều tương ứng 51.986/51.986/303.821/571.959/100. TF-IDF dải đến bigram chọn theo Macro F1 0,7521, so với 0,7459 (unigram) và 0,7484 (đến trigram). |
| B.7 | 45.000 + 15.000 vector MiniLM hợp nhất đúng thứ tự, 384 chiều, float32, hữu hạn, chuẩn L2. Tỷ lệ train vượt giới hạn 256 là 29,344%. Silhouette cụm TF-IDF N0/MiniLM N0 0,0007/0,0285. Silhouette nhãn 0,0005/0,0096. Linear SVM cùng N0 trên valid cho Macro F1 0,6893/0,6819. |
| B.8 | E0/E1/E2 Macro F1 nội bộ 0,6863/0,7521/0,6650. Valid 0,6893/0,7606/0,6819, accuracy 0,6921/0,7619/0,6861. Gain E1−E0 lớn nhất ở LQ_EDIT, F1 0,6422 lên 0,7587. Không có văn bản valid trùng train theo chính sách E0/E1. E1 chốt từ split nội bộ, gồm Title + Body → N1 → word → giữ stop words → giữ hình thái → TF-IDF (1,2) → Linear SVM. |

## Handoff candidate

- SHA-256 notebook `f66338ca7eebf4f396006234ac4c0d3510a1c9feee6c054363c01905b25a84f4`, preprocessing.py `41eadd3c5b56df578477a97cb9d55fd642a527ca2ff64bc160dd674e978b84da`, semantic.py `e32d98926ccf7d37c1616259bdd2d12f68c39949e9a047d13cb82d03ed52341a`.
- Worker chạy `/tmp/execute_text_corrected.py` bằng Python dự án từ thư mục root, kernel `python3`. PATH bắt đầu bằng `.venv/bin`, NLTK_DATA=`$PWD/data/interim/nltk_data`, HF_HOME=`$PWD/data/interim/huggingface`, HF_HUB_OFFLINE=1, MPLCONFIGDIR=`/tmp/text-mpl`, OPENBLAS_NUM_THREADS=2, OMP_NUM_THREADS=2, TEXT_THREADS mặc định 2. Handle 12267 exit 0 sau khi thực thi cell cuối ở 914,5 giây. Lượt prefix `/tmp/execute_text_structure.py` dùng cùng môi trường cho EDA và ba biến luồng bằng 1. Handle 60670 exit 0.
- Notebook candidate ghép các output khi mã cell trùng khớp chính xác qua `/tmp/finalize_text.py`. Cell 25 dùng output prefix có chỉ báo cấu trúc cập nhật. Mười ba code cell khác lấy từ lượt đầy đủ. Kiểm tra candidate qua `nbformat.validate`, `compile` từng code cell và đếm execution count 1–14, 0 output lỗi, 14 PNG. `git diff --check` exit 0. G5 vẫn cần chạy toàn bộ candidate cùng book từ một môi trường build mới.
- Cảnh báo thực thi gồm thông báo ipykernel về TCP loopback và TqdmWarning không có widget IProgress. Model vẫn tải đủ 103 trọng số và thi hành toàn bộ. Không có lỗi runtime. Log định lượng `/tmp/text_final_metrics.log`, log chạy `/tmp/text_corrected_nbclient.log`, `/tmp/text_corrected_structure.log` và `/tmp/text_rekey.log`.
- Hạn chế chính: nguồn định dạng theo lớp, near-duplicates chưa đo, tái dùng train phát triển qua các quyết định, POS WordNet là danh từ cố định, hình học mô tả mẫu 600 bản ghi và không xác minh được giao giữa pretrained corpus với câu hỏi bài tập. Token dài của MiniLM bị cắt ở 256. Các mẫu raw code vẫn có thể mất toán tử ngoài regex trong N1.

| Nhóm checklist đề nghị QA đối chiếu | Vị trí candidate (đánh từ 0) |
| --- | --- |
| B.1 | 0–26, kết quả 10/13/16/19/22/25, quyết định D1–D2 ở 26 |
| B.2 | 27–29, D3 |
| B.3 | 30–32, D4 |
| B.4 | 33–35 và kết quả NB valid ở 46, D5 |
| B.5 | 36–38, D6 |
| B.6 | 39–41, D7 |
| B.7 | 42–44 và đối chứng E0/E2 ở 46, D8 |
| B.8–B.10 | 45–48, D9, cấu hình phiên bản và giới hạn |

Worker báo `READY_FOR_REVIEW`, chờ QA độc lập và tích hợp của MAIN. Mục đích của checkpoint là hỗ trợ quyết định của MAIN về checklist, G4 và G5.
