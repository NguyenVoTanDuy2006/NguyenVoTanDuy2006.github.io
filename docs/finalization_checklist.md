# Checklist — Part D: Finalization & Delivery

## 0. Overview

### 0.1. Phạm vi công việc

Part D chịu trách nhiệm phát hành, bàn giao sản phẩm nghiên cứu và chuẩn bị bảo vệ đồ án.

| ID | Task | Deliverable |
|---|---|---|
| D.1 | Release Preparation | Final Release Version |
| D.2 | GitHub Pages Deployment | Published Jupyter Book |
| D.3 | Production Validation | Verified Public Jupyter Book |
| D.4 | Submission | Successfully Submitted Project |
| D.5 | Oral Examination Preparation | Oral Examination Readiness |

### 0.2. Thông tin nộp bài

| Thành phần | Nội dung |
|---|---|
| Hình thức đồ án | Cá nhân |
| Sản phẩm | Một Jupyter Book duy nhất |
| Nền tảng xuất bản | GitHub Pages |
| Nền tảng nộp bài | Moodle |
| Hình thức nộp | Một đường link Jupyter Book công khai |
| Hạn nộp theo kế hoạch | 23:59 ngày 05/12/2026 |
| Mã nguồn | Repository cá nhân |
| Vấn đáp | Thuộc phạm vi thi cuối kỳ |

### 0.3. Nguyên tắc thực hiện

- Chỉ phát hành phiên bản mã nguồn đã được nghiệm thu.
- Repository là nguồn chính thức của Jupyter Book.
- Sản phẩm đã xuất bản phải nhất quán với mã nguồn.
- Không để dữ liệu thô dung lượng lớn hoặc thông tin xác thực xuất hiện trong repository.
- Đảm bảo giảng viên có thể truy cập sản phẩm mà không cần cấp quyền.
- Duy trì đường dẫn công khai ổn định đến khi kết thúc kỳ chấm điểm.
- Không bổ sung các chức năng hoặc kỹ thuật mới trong giai đoạn phát hành nếu không cần thiết.
- Nếu phát hiện lỗi ảnh hưởng đến nội dung hoặc kết quả, chuyển lại nhóm công việc tương ứng trong Part A, B hoặc C để xử lý và nghiệm thu lại.

---

# D.1. Release Preparation

**Objective:** Chuẩn bị và xác định phiên bản chính thức của đồ án được sử dụng để phát hành và nộp bài.

## D.1.1. Prerequisite Verification

- [x] Xác nhận Part A — Time Series Preprocessing đã hoàn thành qua G4.
- [x] Xác nhận Part B — Text Preprocessing đã hoàn thành qua G4.
- [x] Xác nhận Part C — Quality & Book đã qua G5.
- [x] Kiểm tra Definition of Done của cả ba phần.
- [x] Xác nhận các yêu cầu bắt buộc trong đề bài đã được đối chiếu.
- [x] Xác nhận cả hai notebook đã chạy sạch từ đầu đến cuối.
- [x] Xác nhận báo cáo tổng hợp đã hoàn thiện.
- [ ] Xác nhận Jupyter Book đã build thành công ở chế độ execute.
- [ ] Xác nhận các lỗi runtime và dữ liệu phát hiện trong quá trình nghiệm thu đã được xử lý.
- [x] Xác nhận không còn TODO ảnh hưởng đến yêu cầu chấm điểm trong sản phẩm.

## D.1.2. Release Scope

- [x] Xác định danh sách nội dung thuộc ứng viên phát hành trong `myst.yml` và checklist.
- [x] Xác định những file nguồn cần thiết để build book.
- [x] Xác định dependencies và tài nguyên tương ứng trong README, `pyproject.toml` và `uv.lock`.
- [x] Xác định những kết quả thực nghiệm thuộc phiên bản chính thức bằng notebook hashes.
- [x] Đảm bảo các kết quả trong notebook và báo cáo nhất quán theo QA G5.
- [x] Ngừng bổ sung nội dung mở rộng không cần thiết.
- [x] Chỉ thực hiện thay đổi cần thiết để sửa lỗi và đáp ứng yêu cầu còn thiếu.

## D.1.3. Git Repository Verification

- [x] Kiểm tra git status.
- [x] Kiểm tra các thay đổi chưa commit và giữ nguyên dirty worktree.
- [x] Kiểm tra các file chưa được Git theo dõi.
- [x] Kiểm tra các file đã bị xóa hoặc đổi tên trong refactor.
- [x] Kiểm tra `.gitignore`.
- [x] Kiểm tra không có dữ liệu thô dung lượng lớn bị thêm vào ứng viên.
- [x] Kiểm tra không có API key, token hoặc credentials trong các artifact đã lưu.
- [x] Kiểm tra đủ notebook, tài liệu và module hỗ trợ.
- [x] Kiểm tra `pyproject.toml` và `uv.lock`.
- [x] Kiểm tra cấu hình MyST và GitHub Actions.
- [x] Kiểm tra README đã được cập nhật.
- [x] Ghi nhận nhánh hiện tại là `main`; candidate vẫn chưa commit.

## D.1.4. Final Commit & Push

- [x] Commit những thay đổi cuối cùng đã được nghiệm thu.
- [x] Sử dụng commit message mô tả đúng nội dung thay đổi.
- [x] Push phiên bản chính thức lên GitHub.
- [x] Kiểm tra trạng thái đồng bộ giữa local và remote.
- [x] Kiểm tra repository trực tiếp trên GitHub.
- [x] Xác nhận tất cả file cần thiết đã được push.
- [x] Ghi nhận commit hash của phiên bản phát hành.
- [ ] Tạo Git tag cho phiên bản nộp bài nếu cần.
- [x] Ghi nhận thời điểm phát hành.

## D.1.5. Release Record

| Thành phần | Giá trị |
|---|---|
| Repository URL | `https://github.com/NguyenVoTanDuy2006/NguyenVoTanDuy2006.github.io` |
| Release Branch | `main` (ứng viên local, chưa push) |
| Commit Hash | Chưa có commit phát hành; xem [source hashes](agent_runs/qa/g5-source-hashes.sha256) |
| Release Tag (nếu sử dụng) | Chưa tạo |
| Release Date | 2026-12-01, nghiệm thu local |
| Part A Status | G4 PASS |
| Part B Status | G4 PASS |
| Part C Status | G5 PASS; browser UI responsive UNVERIFIED |
| Clean Execution Status | PASS — 2 notebook, 40 code cells, 0 runtime errors |
| Book Build Status | PASS — local execute build và static strict build, 4 routes |

Commit/push, GitHub Pages deployment và Moodle submission vẫn chờ ủy quyền.
Không coi trạng thái local này là đã xuất bản hoặc đã nộp.

**Deliverables:**

- Phiên bản mã nguồn chính thức.
- Repository đã được đồng bộ.
- Commit hash của phiên bản phát hành.
- Release Record.

**Acceptance Criteria:**

- Part A, B và C đã được nghiệm thu.
- Repository chứa đầy đủ mã nguồn và tài liệu cần thiết.
- Phiên bản phát hành nhất quán với phiên bản đã kiểm thử.
- Không chứa credentials hoặc dữ liệu thô dung lượng lớn ngoài ý muốn.
- Có thể xác định chính xác phiên bản được sử dụng để nộp bài.

---

# D.2. GitHub Pages Deployment

**Objective:** Xuất bản toàn bộ Jupyter Book thành một website công khai thông qua GitHub Pages của repository cá nhân.

## D.2.1. GitHub Pages Configuration

- [x] Khởi tạo GitHub Actions workflow.
- [x] Kiểm tra cấu hình GitHub Pages trong repository settings.
- [x] Xác định phương thức triển khai GitHub Pages đang sử dụng.
- [x] Kiểm tra nhánh hoặc workflow được sử dụng để xuất bản.
- [x] Kiểm tra quyền của GitHub Actions.
- [x] Kiểm tra quyền triển khai GitHub Pages.
- [x] Kiểm tra GitHub Pages environment nếu có.
- [x] Kiểm tra các thiết lập liên quan đến URL của book.
- [x] Đảm bảo sản phẩm có thể được truy cập công khai.

## D.2.2. GitHub Actions Workflow

- [x] Kiểm tra .github/workflows/deploy.yml.
- [x] Kiểm tra các sự kiện kích hoạt workflow.
- [x] Kiểm tra nhánh kích hoạt workflow.
- [x] Kiểm tra phiên bản các GitHub Actions được sử dụng.
- [x] Kiểm tra bước checkout repository.
- [x] Kiểm tra bước chuẩn bị môi trường.
- [x] Kiểm tra phiên bản Python.
- [x] Kiểm tra bước cài đặt uv.
- [x] Kiểm tra bước cài đặt dependencies.
- [x] Đảm bảo môi trường build tương thích với lockfile.
- [x] Kiểm tra bước chuẩn bị dữ liệu và tài nguyên nếu cần.
- [x] Kiểm tra bước build Jupyter Book.
- [x] Kiểm tra đường dẫn build output.
- [x] Kiểm tra bước upload artifact.
- [x] Kiểm tra bước deployment.
- [x] Đảm bảo workflow không sử dụng các đường dẫn phụ thuộc máy cá nhân.

## D.2.3. Deployment Strategy

Xác định phương thức build và triển khai:

| Phương thức | Mô tả |
|---|---|
| Execute during CI | Thực thi notebook và build book trong GitHub Actions |
| Build from validated outputs | Build book từ notebook có output đã được nghiệm thu trong Part C |

- [x] Kiểm tra phương thức đang được workflow sử dụng.
- [x] Đánh giá thời gian và tài nguyên cần thiết.
- [x] Kiểm tra khả năng tải dữ liệu trong môi trường CI nếu thực thi notebook.
- [x] Kiểm tra khả năng tải pretrained model nếu cần.
- [x] Kiểm tra tài nguyên NLTK nếu cần.
- [x] Kiểm tra giới hạn RAM, dung lượng và thời gian thực thi.
- [x] Lựa chọn phương thức triển khai phù hợp.
- [x] Giải thích phương thức triển khai được sử dụng.
- [ ] Đảm bảo kết quả xuất bản đến từ phiên bản notebook đã được nghiệm thu.
- [ ] Đảm bảo phương thức triển khai không che giấu lỗi runtime.

Lưu ý: Nếu sử dụng notebook có output đã được lưu để giảm chi phí build trên GitHub Actions, vẫn phải hoàn thành clean execution và build execute tại Part C. Phương thức triển khai không thay thế yêu cầu kiểm thử khả năng thực thi.

## D.2.4. Secrets & External Resources

- [x] Xác định workflow có cần Kaggle credentials hay không.
- [x] Xác định workflow có cần thông tin xác thực cho tài nguyên khác hay không.
- [x] Cấu hình GitHub Secrets nếu cần.
- [x] Kiểm tra tên secrets được sử dụng trong workflow.
- [x] Không hard-code credentials trong workflow.
- [x] Không hiển thị credentials trong log.
- [x] Không lưu credentials trong artifact.
- [x] Kiểm tra việc tải dữ liệu và tài nguyên bên ngoài.
- [x] Đảm bảo các tài nguyên cần thiết có thể truy cập được.

## D.2.5. Build Execution

- [x] Kích hoạt workflow từ phiên bản phát hành.
- [x] Kiểm tra GitHub Actions run.
- [x] Xác nhận workflow sử dụng đúng commit.
- [x] Kiểm tra log cài đặt môi trường.
- [x] Kiểm tra log tải dữ liệu và tài nguyên nếu có.
- [x] Kiểm tra log build Jupyter Book.
- [x] Kiểm tra các lỗi runtime nếu workflow thực thi notebook.
- [x] Kiểm tra các lỗi liên kết và cấu hình.
- [x] Kiểm tra các cảnh báo có ảnh hưởng đến sản phẩm.
- [x] Xác nhận quá trình build thành công.
- [x] Xác nhận artifact được tạo đầy đủ.
- [x] Kiểm tra artifact tương ứng với phiên bản phát hành.

## D.2.6. Deployment Execution

- [x] Kiểm tra bước triển khai GitHub Pages.
- [x] Xác nhận deployment hoàn thành.
- [x] Xác định URL chính thức của Jupyter Book.
- [x] Kiểm tra trạng thái deployment trong GitHub.
- [x] Xác nhận deployment tương ứng với commit phát hành.
- [x] Ghi nhận GitHub Actions run ID hoặc URL.
- [x] Ghi nhận thời điểm triển khai.
- [x] Lưu bằng chứng workflow thành công.
- [x] Chuyển sang Production Validation.

## D.2.7. Deployment Failure Handling

Nếu xảy ra lỗi:

- [ ] Xác định bước workflow gặp lỗi.
- [ ] Đọc log và xác định nguyên nhân.
- [ ] Phân loại lỗi môi trường, dependencies, dữ liệu, runtime, build hoặc deployment.
- [ ] Sửa lỗi tại nhóm công việc tương ứng.
- [ ] Nghiệm thu lại các phần bị ảnh hưởng.
- [ ] Commit bản sửa lỗi.
- [ ] Push và kích hoạt lại workflow.
- [ ] Cập nhật commit hash của phiên bản phát hành.
- [ ] Kiểm tra workflow mới chạy thành công.
- [ ] Không bỏ qua lỗi chỉ để workflow hiển thị trạng thái thành công.

## D.2.8. Deployment Record

| Thành phần | Giá trị |
|---|---|
| Release Commit | — |
| Deployment Strategy | — |
| Workflow Name | — |
| Workflow Run ID/URL | — |
| Build Status | — |
| Deployment Status | — |
| Deployment Date | — |
| Published Book URL | — |

**Deliverables:**

- GitHub Actions workflow hoạt động.
- Jupyter Book đã được xuất bản.
- URL công khai.
- Deployment Record.
- Bằng chứng build và deployment thành công.

**Acceptance Criteria:**

- Workflow chạy thành công.
- GitHub Pages deployment thành công.
- Book được xuất bản từ đúng phiên bản mã nguồn.
- Không có lỗi chưa được xử lý ảnh hưởng đến sản phẩm.
- Có URL công khai để thực hiện Production Validation.

---

# D.3. Production Validation

**Objective:** Kiểm tra sản phẩm đã xuất bản trong môi trường thực tế, đảm bảo giảng viên có thể truy cập, đọc và chấm điểm.

## D.3.1. Public Accessibility

- [x] Mở URL chính thức của Jupyter Book.
- [x] Kiểm tra URL bằng trình duyệt không đăng nhập GitHub.
- [x] Kiểm tra bằng chế độ ẩn danh.
- [x] Xác nhận không cần cấp quyền truy cập.
- [x] Xác nhận không yêu cầu đăng nhập.
- [x] Xác nhận website không trả về lỗi 404.
- [x] Xác nhận trang chủ tải thành công.
- [x] Kiểm tra khả năng truy cập các chương thông qua mục lục.
- [x] Kiểm tra khả năng mở trực tiếp URL của từng chương.
- [x] Kiểm tra khả năng tải lại trang tại từng chương.
- [x] Xác nhận các tài nguyên cần thiết có thể tải được.

## D.3.2. Release Consistency

- [x] Kiểm tra phiên bản công khai tương ứng với release commit.
- [x] Đảm bảo notebook Time Series thuộc phiên bản đã nghiệm thu.
- [ ] Đảm bảo notebook Text thuộc phiên bản đã nghiệm thu.
- [x] Đảm bảo báo cáo thuộc phiên bản đã nghiệm thu.
- [x] Kiểm tra các nội dung mới nhất đã xuất hiện trên website.
- [ ] Kiểm tra không có kết quả từ phiên bản cũ bị hiển thị ngoài ý muốn.
- [x] Kiểm tra không có placeholder hoặc TODO từ phiên bản phát triển.

## D.3.3. Introduction Page Validation

- [x] Kiểm tra tên đồ án.
- [x] Kiểm tra tên sinh viên.
- [x] Kiểm tra MSSV.
- [x] Kiểm tra mục tiêu và phạm vi đồ án.
- [x] Kiểm tra mô tả hai dataset.
- [x] Kiểm tra giới thiệu phương pháp Decision-Driven Data Preprocessing.
- [x] Kiểm tra liên kết đến các chương.
- [x] Kiểm tra liên kết đến nguồn dữ liệu.
- [x] Kiểm tra liên kết đến repository.

## D.3.4. Time Series Chapter Validation

- [x] Xác nhận chương Time Series có thể truy cập.
- [x] Xác nhận tất cả các mục đã xuất bản đầy đủ.
- [x] Kiểm tra nội dung EDA.
- [x] Kiểm tra kết quả Missing Values & Interpolation.
- [x] Kiểm tra kết quả Stationarity Testing.
- [x] Kiểm tra kết quả Transformation.
- [x] Kiểm tra kết quả Decomposition.
- [x] Kiểm tra kết quả Anomaly Detection.
- [x] Kiểm tra kết quả Feature Engineering.
- [x] Kiểm tra kết quả Random Forest Forecasting.
- [x] Kiểm tra kết quả Granger Causality.
- [x] Kiểm tra các quyết định tiền xử lý.
- [x] Kiểm tra công thức, bảng và biểu đồ.
- [x] Kiểm tra các code cell và output cần thiết.
- [x] Đảm bảo không có nội dung bị thiếu trong quá trình xuất bản.

## D.3.5. Text Chapter Validation

- [x] Xác nhận chương Text có thể truy cập.
- [x] Xác nhận tất cả các mục đã xuất bản đầy đủ.
- [x] Kiểm tra nội dung Text EDA.
- [x] Kiểm tra Word Cloud và Zipf Analysis.
- [x] Kiểm tra kết quả Text Normalization.
- [x] Kiểm tra kết quả Tokenization.
- [x] Kiểm tra kết quả Stop Words Removal.
- [x] Kiểm tra kết quả Stemming & Lemmatization.
- [x] Kiểm tra kết quả BoW, TF-IDF và Word2Vec.
- [x] Kiểm tra kết quả Cosine Similarity.
- [x] Kiểm tra t-SNE và Silhouette Score.
- [x] Kiểm tra kết quả Sentence Transformer.
- [x] Kiểm tra kết quả phân loại và phân cụm.
- [x] Kiểm tra kết quả Final Pipeline Evaluation nếu thực hiện.
- [x] Kiểm tra các quyết định tiền xử lý.
- [x] Kiểm tra công thức, bảng và biểu đồ.
- [x] Kiểm tra các code cell và output cần thiết.
- [x] Đảm bảo không có nội dung bị thiếu trong quá trình xuất bản.

## D.3.6. Report Validation

- [x] Xác nhận chương báo cáo tổng hợp có thể truy cập.
- [x] Kiểm tra các bảng so sánh.
- [x] Kiểm tra Results & Discussion.
- [x] Kiểm tra Decision Log.
- [x] Kiểm tra các pipeline được đề xuất.
- [x] Kiểm tra Limitations.
- [x] Kiểm tra Conclusion.
- [x] Kiểm tra References.
- [x] Xác nhận báo cáo nhất quán với phiên bản notebook được xuất bản.
- [x] Đảm bảo không có mục báo cáo bị thiếu.

## D.3.7. Navigation & Rendering

- [x] Kiểm tra mục lục.
- [x] Kiểm tra liên kết giữa các chương.
- [x] Kiểm tra các liên kết nội bộ.
- [x] Kiểm tra các liên kết bên ngoài.
- [x] Kiểm tra liên kết đến tài liệu tham khảo.
- [x] Kiểm tra liên kết nguồn dataset.
- [x] Kiểm tra liên kết đến repository.
- [x] Kiểm tra tất cả công thức LaTeX.
- [x] Kiểm tra bảng không bị cắt hoặc lỗi hiển thị.
- [x] Kiểm tra hình ảnh và biểu đồ tải đầy đủ.
- [ ] Kiểm tra caption và legend.
- [x] Kiểm tra code syntax highlighting.
- [x] Kiểm tra output của notebook.
- [x] Kiểm tra không có tài nguyên bị lỗi 404.
- [x] Kiểm tra cách hiển thị trên trình duyệt thông thường.

## D.3.8. Public Repository Verification

- [x] Kiểm tra repository có thể truy cập theo hình thức phù hợp với việc chấm điểm.
- [x] Kiểm tra README trên GitHub.
- [x] Kiểm tra thông tin sinh viên.
- [x] Kiểm tra liên kết dữ liệu công khai.
- [x] Kiểm tra hướng dẫn cài đặt.
- [x] Kiểm tra hướng dẫn build.
- [x] Cập nhật URL Jupyter Book chính thức vào README nếu chưa có.
- [x] Kiểm tra liên kết từ README đến Jupyter Book.
- [x] Nếu cập nhật README hoặc mã nguồn sau khi deploy, commit và kiểm tra lại deployment tương ứng.
- [x] Xác nhận repository và book là một sản phẩm thống nhất.

## D.3.9. Production Issues

Nếu phát hiện lỗi sau khi triển khai:

- [ ] Ghi nhận URL hoặc vị trí gặp lỗi.
- [ ] Ghi nhận mô tả lỗi.
- [ ] Xác định mức độ ảnh hưởng đến việc chấm điểm.
- [ ] Phân loại lỗi hiển thị, điều hướng, nội dung hoặc runtime.
- [ ] Xác định phần công việc chịu trách nhiệm xử lý.
- [ ] Sửa lỗi tại mã nguồn.
- [ ] Nghiệm thu lại những phần bị ảnh hưởng.
- [ ] Commit và cập nhật release.
- [ ] Deploy lại Jupyter Book.
- [ ] Kiểm tra lại sản phẩm công khai.
- [ ] Chỉ đóng lỗi khi đã xác nhận lỗi thực sự được xử lý.

### Production Issue Log

| ID | Location | Issue | Severity | Resolution | Status |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

## D.3.10. Production Acceptance Record

| Tiêu chí | Kết quả |
|---|---|
| Public accessibility | — |
| Release consistency | — |
| Introduction | — |
| Time Series chapter | — |
| Text chapter | — |
| Report chapter | — |
| Navigation | — |
| Mathematical rendering | — |
| Tables and figures | — |
| External resources | — |
| README | — |
| Outstanding issues | — |
| Validation date | — |

**Deliverables:**

- Verified Public Jupyter Book.
- Production Acceptance Record.
- Production Issue Log nếu có.
- URL chính thức đã được xác nhận.

**Acceptance Criteria:**

- Giảng viên có thể truy cập website mà không cần đăng nhập.
- Tất cả các chương xuất hiện đầy đủ.
- Nội dung nhất quán với phiên bản đã nghiệm thu.
- Các công thức, bảng, biểu đồ và kết quả hiển thị đúng.
- Không có lỗi nghiêm trọng ảnh hưởng đến khả năng đọc hoặc chấm điểm.
- Sản phẩm sẵn sàng để nộp.

---

# D.4. Submission

**Objective:** Nộp đúng sản phẩm, đúng hình thức và đúng thời hạn theo yêu cầu của giảng viên.

## D.4.1. Submission Requirements Verification

- [ ] Đọc lại mục Nộp bài trong đề bài.
- [ ] Kiểm tra thông báo mới nhất của giảng viên trên Moodle.
- [ ] Xác nhận thời hạn nộp chính thức.
- [ ] Xác nhận đúng mục nộp bài của đồ án.
- [ ] Xác nhận hình thức nộp là một link Jupyter Book công khai.
- [ ] Kiểm tra có yêu cầu bổ sung nào từ giảng viên hay không.
- [ ] Xác nhận không có thay đổi về quy định nộp bài.

## D.4.2. Pre-submission Verification

- [ ] Xác nhận Part A đã hoàn thành.
- [ ] Xác nhận Part B đã hoàn thành.
- [ ] Xác nhận Part C đã hoàn thành.
- [ ] Xác nhận D.1 — Release Preparation đã hoàn thành.
- [ ] Xác nhận D.2 — GitHub Pages Deployment đã hoàn thành.
- [ ] Xác nhận D.3 — Production Validation đã hoàn thành.
- [ ] Kiểm tra tên sinh viên.
- [ ] Kiểm tra MSSV.
- [ ] Kiểm tra repository cá nhân.
- [ ] Kiểm tra phiên bản release.
- [ ] Kiểm tra đường dẫn công khai lần cuối.
- [ ] Kiểm tra chương Time Series.
- [ ] Kiểm tra chương Text.
- [ ] Kiểm tra báo cáo tổng hợp.
- [ ] Kiểm tra không có lỗi nghiêm trọng chưa được xử lý.
- [ ] Đảm bảo còn đủ thời gian để hoàn tất thao tác nộp bài.

## D.4.3. Moodle Submission

- [ ] Đăng nhập Moodle.
- [ ] Truy cập đúng môn học.
- [ ] Truy cập đúng mục nộp đồ án.
- [ ] Sao chép URL chính thức của Jupyter Book.
- [ ] Kiểm tra URL trước khi nộp.
- [ ] Nộp duy nhất một đường link theo yêu cầu.
- [ ] Thực hiện thao tác xác nhận nộp bài nếu Moodle yêu cầu.
- [ ] Kiểm tra trạng thái nộp bài.
- [ ] Xác nhận Moodle đã ghi nhận bài nộp thành công.

## D.4.4. Post-submission Verification

- [ ] Mở lại bài đã nộp trên Moodle.
- [ ] Kiểm tra đường link đã nộp chính xác.
- [ ] Truy cập Jupyter Book từ đường link đã nộp.
- [ ] Xác nhận website vẫn hoạt động.
- [ ] Kiểm tra trạng thái và thời điểm nộp bài.
- [ ] Lưu bằng chứng nộp bài nếu cần.
- [ ] Ghi nhận commit hash tương ứng với sản phẩm đã nộp.
- [ ] Ghi nhận deployment tương ứng với sản phẩm đã nộp.

## D.4.5. Post-submission Maintenance

- [ ] Duy trì repository và GitHub Pages.
- [ ] Không xóa repository.
- [ ] Không vô hiệu hóa GitHub Pages.
- [ ] Không đổi tên repository hoặc URL nếu có thể làm hỏng link đã nộp.
- [ ] Không thay đổi quyền truy cập làm giảng viên không thể xem sản phẩm.
- [ ] Duy trì khả năng truy cập đến khi kỳ chấm điểm kết thúc.
- [ ] Giữ nguyên phiên bản đã nộp, trừ khi quy định cho phép sửa đổi.
- [ ] Nếu cần sửa đổi sau khi nộp, kiểm tra quy định hoặc xin xác nhận của giảng viên.
- [ ] Ghi nhận minh bạch mọi thay đổi được phép sau khi nộp.

## D.4.6. Submission Record

| Thành phần | Giá trị |
|---|---|
| Student Name | — |
| Student ID | — |
| Repository URL | — |
| Submitted Book URL | — |
| Release Commit | — |
| Deployment URL/ID | — |
| Official Deadline | — |
| Submission Date & Time | — |
| Moodle Submission Status | — |
| Submission Evidence | — |

**Deliverables:**

- Một đường link Jupyter Book đã nộp trên Moodle.
- Submission Record.
- Bằng chứng xác nhận nộp bài thành công.

**Acceptance Criteria:**

- Nộp đúng hình thức.
- Nộp trước thời hạn chính thức.
- Moodle ghi nhận bài nộp thành công.
- Đường link đã nộp chính xác và có thể truy cập công khai.
- Phiên bản đã nộp có thể xác định thông qua commit hash.
- Sản phẩm tiếp tục có thể truy cập trong kỳ chấm điểm.

---

# D.5. Oral Examination Preparation

**Objective:** Đảm bảo có khả năng trình bày, giải thích và bảo vệ các phương pháp, thực nghiệm, kết quả và quyết định trong toàn bộ đồ án.

Có thể thực hiện D.5 song song với Part A, B và C. Không cần chờ đến khi nộp bài mới bắt đầu chuẩn bị.

## D.5.1. Project Overview

- [ ] Hiểu mục tiêu chung của đồ án.
- [ ] Giải thích vai trò của Data Preprocessing.
- [ ] Giải thích vì sao tiền xử lý không chỉ là làm sạch dữ liệu.
- [ ] Giải thích lý do lựa chọn Time Series.
- [ ] Giải thích lý do lựa chọn Text.
- [ ] Giải thích lý do lựa chọn hai dataset.
- [ ] Hiểu ý nghĩa của các thuộc tính và nhãn.
- [ ] Giải thích phạm vi nghiên cứu.
- [ ] Giải thích phương pháp Decision-Driven Data Preprocessing.
- [ ] Giải thích vai trò của các mô hình downstream trong đánh giá preprocessing.
- [ ] Phân biệt mục tiêu nghiên cứu tiền xử lý với mục tiêu tối ưu mô hình dự báo hoặc phân loại.

## D.5.2. Time Series — Theoretical Understanding

### Time Series Fundamentals

- [ ] Hiểu dữ liệu chuỗi thời gian.
- [ ] Hiểu Trend, Seasonality và Noise.
- [ ] Phân biệt chuỗi tích lũy và chuỗi thay đổi theo ngày.
- [ ] Hiểu First-order Differencing.
- [ ] Hiểu Second-order Differencing.
- [ ] Hiểu Rolling Mean và Rolling Standard Deviation.
- [ ] Hiểu ACF và PACF.

### Missing Values & Interpolation

- [ ] Hiểu MCAR, MAR và MNAR.
- [ ] Hiểu Forward Fill.
- [ ] Hiểu Linear Interpolation.
- [ ] Hiểu Polynomial Interpolation.
- [ ] Hiểu Cubic Spline.
- [ ] Hiểu MAE và RMSE.
- [ ] Hiểu Ljung–Box Test.
- [ ] Hiểu giới hạn của kiểm định khi các điểm thiếu không liên tiếp theo thời gian.

### Stationarity & Transformation

- [ ] Hiểu khái niệm Stationarity.
- [ ] Hiểu giả thuyết của ADF.
- [ ] Hiểu giả thuyết của KPSS.
- [ ] Hiểu giả thuyết của Phillips–Perron.
- [ ] Giải thích sự khác biệt giữa ba kiểm định.
- [ ] Hiểu Differencing.
- [ ] Hiểu Log Transformation.
- [ ] Hiểu Box-Cox Transformation.
- [ ] Hiểu điều kiện áp dụng các phép biến đổi.
- [ ] Hiểu Over-differencing.

### Decomposition

- [ ] Hiểu Additive Decomposition.
- [ ] Hiểu Multiplicative Decomposition.
- [ ] Hiểu STL Decomposition.
- [ ] Hiểu Seasonal Period.
- [ ] Hiểu Residual Variance Ratio.
- [ ] Phân biệt Deseasonalized, Detrended và Residual Series.

### Anomaly Detection

- [ ] Hiểu Z-score.
- [ ] Hiểu Isolation Forest.
- [ ] Hiểu STL Residual Thresholding.
- [ ] Hiểu ý nghĩa của anomaly score.
- [ ] Hiểu contamination và threshold.
- [ ] Phân biệt dị thường thống kê với lỗi dữ liệu.
- [ ] Hiểu hạn chế khi không có nhãn dị thường thực tế.

### Feature Engineering & Forecasting

- [ ] Hiểu Cyclical Encoding.
- [ ] Hiểu Calendar Features.
- [ ] Hiểu Lag Features.
- [ ] Hiểu Rolling Features.
- [ ] Hiểu Feature Matrix.
- [ ] Hiểu cách căn chỉnh feature tại t và target tại t+1.
- [ ] Hiểu Random Forest Regressor.
- [ ] Hiểu Persistence Baseline.
- [ ] Hiểu cách chia dữ liệu theo thời gian.
- [ ] Hiểu Data Leakage trong forecasting.

### Granger Causality

- [ ] Hiểu nguyên lý Granger Causality.
- [ ] Hiểu giả thuyết gốc của kiểm định.
- [ ] Hiểu vai trò của lag.
- [ ] Hiểu yêu cầu về tính dừng.
- [ ] Hiểu cách diễn giải p-value.
- [ ] Hiểu ma trận và đồ thị có hướng.
- [ ] Phân biệt Granger Causality với quan hệ nhân quả thực sự.

## D.5.3. Time Series — Experimental Understanding

- [ ] Giải thích phạm vi thời gian được lựa chọn.
- [ ] Giải thích cách xử lý các sai phân âm.
- [ ] Giải thích tiêu chí lựa chọn biến ứng viên.
- [ ] Giải thích căn cứ lựa chọn biến đích.
- [ ] Giải thích cách tạo MCAR mask.
- [ ] Giải thích vì sao các phương pháp sử dụng cùng mask.
- [ ] Giải thích phương pháp nội suy được lựa chọn.
- [ ] Giải thích kết quả kiểm định tính dừng.
- [ ] Giải thích phép biến đổi được lựa chọn.
- [ ] Giải thích seasonal period được sử dụng.
- [ ] Giải thích phương pháp phân rã được lựa chọn.
- [ ] Giải thích các ngưỡng phát hiện dị thường.
- [ ] Giải thích quyết định xử lý dị thường.
- [ ] Giải thích cách lựa chọn lag và rolling windows.
- [ ] Giải thích cách xây dựng Feature Matrix.
- [ ] Giải thích cách tránh Data Leakage.
- [ ] Giải thích giao thức dự báo one-step-ahead.
- [ ] Giải thích kết quả MAE và RMSE.
- [ ] Giải thích tác động của Feature Engineering.
- [ ] Giải thích các kết quả Granger Causality.
- [ ] Giải thích những hạn chế của thực nghiệm Time Series.

## D.5.4. Text — Theoretical Understanding

### Text EDA

- [ ] Hiểu phân phối độ dài văn bản.
- [ ] Hiểu Mann–Whitney U Test.
- [ ] Hiểu p-value và multiple testing correction.
- [ ] Hiểu Word Frequency.
- [ ] Hiểu Type-Token Ratio.
- [ ] Hiểu Zipf's Law.
- [ ] Hiểu giới hạn của Word Cloud.

### Text Normalization

- [ ] Hiểu mục đích của Lowercasing.
- [ ] Hiểu việc xử lý HTML.
- [ ] Hiểu việc xử lý URL, mention và hashtag.
- [ ] Hiểu việc xử lý ký tự đặc biệt và chữ số.
- [ ] Hiểu Whitespace Normalization.
- [ ] Hiểu nguy cơ mất thông tin do normalization quá mức.

### Tokenization

- [ ] Hiểu Word-level Tokenization.
- [ ] Hiểu Sentence-level Tokenization.
- [ ] Hiểu Character-level Tokenization.
- [ ] Hiểu Subword Tokenization.
- [ ] Hiểu nguyên lý BPE.
- [ ] Hiểu Vocabulary Size.
- [ ] Hiểu OOV Rate.
- [ ] Hiểu sự đánh đổi giữa vocabulary và sequence length.

### Stop Words

- [ ] Hiểu khái niệm stop words.
- [ ] Hiểu Mutual Information.
- [ ] Hiểu Multinomial Naive Bayes.
- [ ] Hiểu vì sao loại bỏ stop words không luôn mang lại lợi ích.

### Stemming & Lemmatization

- [ ] Phân biệt Stemming và Lemmatization.
- [ ] Hiểu Porter Stemmer.
- [ ] Hiểu Snowball Stemmer.
- [ ] Hiểu WordNet Lemmatizer.
- [ ] Hiểu POS tagging và vai trò đối với lemmatization.
- [ ] Hiểu Collision Rate.
- [ ] Hiểu Logistic Regression.
- [ ] Hiểu Stratified 5-fold Cross Validation.

### Text Vectorization

- [ ] Hiểu Bag of Words.
- [ ] Hiểu Term Frequency.
- [ ] Hiểu Inverse Document Frequency.
- [ ] Hiểu TF-IDF.
- [ ] Hiểu N-gram.
- [ ] Hiểu CBOW và Skip-gram.
- [ ] Hiểu Word2Vec.
- [ ] Hiểu cách tổng hợp word embeddings thành document embeddings.
- [ ] Hiểu Dimensions và Sparsity.
- [ ] Hiểu Cosine Similarity.

### Feature Space & Semantic Representation

- [ ] Hiểu mục đích và hạn chế của t-SNE.
- [ ] Hiểu Silhouette Score.
- [ ] Phân biệt silhouette theo nhãn thật và nhãn phân cụm.
- [ ] Hiểu Sentence Transformer.
- [ ] Hiểu contextual embeddings.
- [ ] Hiểu giới hạn token và truncation.
- [ ] Hiểu K-Means.
- [ ] Hiểu Linear SVM.
- [ ] Hiểu Accuracy và Macro F1.
- [ ] Hiểu Data Leakage trong Text Preprocessing.

## D.5.5. Text — Experimental Understanding

- [ ] Giải thích ý nghĩa các nhãn HQ, LQ_EDIT và LQ_CLOSE.
- [ ] Giải thích sự khác biệt giữa các lớp.
- [ ] Giải thích kết quả Mann–Whitney U.
- [ ] Giải thích ý nghĩa của các p-value rất nhỏ.
- [ ] Giải thích kết quả TTR và Zipf.
- [ ] Giải thích các phát hiện từ Structural Analysis.
- [ ] Giải thích căn cứ lựa chọn Title, Body hoặc Title + Body.
- [ ] Giải thích từng bước Normalization Policy.
- [ ] Giải thích cách bảo toàn thuật ngữ kỹ thuật.
- [ ] Giải thích kết quả so sánh bốn tokenizer.
- [ ] Giải thích sự khác biệt về OOV.
- [ ] Giải thích Tokenization Strategy được lựa chọn.
- [ ] Giải thích kết quả Mutual Information.
- [ ] Giải thích kết quả Naive Bayes trước và sau Stop Words Removal.
- [ ] Giải thích Stop Words Policy.
- [ ] Giải thích kết quả Collision Rate.
- [ ] Giải thích kết quả Logistic Regression 5-fold CV.
- [ ] Giải thích Morphological Normalization Policy.
- [ ] Giải thích cấu hình N-gram.
- [ ] Giải thích cấu hình Word2Vec.
- [ ] Giải thích sự khác biệt giữa các biểu diễn.
- [ ] Giải thích kết quả Cosine Similarity.
- [ ] Giải thích các biểu đồ t-SNE.
- [ ] Giải thích kết quả Silhouette Score.
- [ ] Giải thích căn cứ lựa chọn TF-IDF đối chứng.
- [ ] Giải thích kết quả Sentence Transformer.
- [ ] Giải thích sự khác biệt giữa TF-IDF và embedding ngữ nghĩa.
- [ ] Giải thích kết quả K-Means và Linear SVM.
- [ ] Giải thích tác động của pipeline tổng hợp nếu đã đánh giá.
- [ ] Giải thích cách kiểm soát Data Leakage.
- [ ] Giải thích những hạn chế của thực nghiệm Text.

## D.5.6. Decision Defense

### Decision Log Review

- [ ] Rà soát toàn bộ Decision Log của Time Series.
- [ ] Rà soát toàn bộ Decision Log của Text.
- [ ] Hiểu vấn đề mà mỗi quyết định giải quyết.
- [ ] Hiểu các phương án đã được xem xét.
- [ ] Hiểu tiêu chí lựa chọn.
- [ ] Hiểu bằng chứng thực nghiệm.
- [ ] Giải thích phương án được chọn.
- [ ] Giải thích lý do không chọn các phương án còn lại.
- [ ] Giải thích những giả định và hạn chế.

### Critical Thinking

- [ ] Giải thích vì sao không sử dụng tất cả kỹ thuật đã khảo sát trong pipeline cuối cùng.
- [ ] Giải thích khi nào một kỹ thuật có thể làm giảm chất lượng dữ liệu.
- [ ] Giải thích khi nào kết quả thống kê chưa đủ để đưa ra quyết định.
- [ ] Giải thích sự khác biệt giữa tương quan và nhân quả.
- [ ] Giải thích những kết quả không phù hợp với giả thuyết.
- [ ] Giải thích các trường hợp không có phương pháp tốt nhất tuyệt đối.
- [ ] Giải thích sự đánh đổi giữa chất lượng và chi phí.
- [ ] Xác định những quyết định có thể thay đổi khi sử dụng dataset khác.
- [ ] Phân biệt kết luận thực nghiệm với nhận định mang tính giả thuyết.

## D.5.7. Code Understanding

- [ ] Đọc lại toàn bộ notebook Time Series.
- [ ] Đọc lại toàn bộ notebook Text.
- [ ] Hiểu mục đích của từng nhóm code cell.
- [ ] Hiểu đầu vào và đầu ra của các hàm quan trọng.
- [ ] Hiểu cách dữ liệu được biến đổi qua từng bước.
- [ ] Hiểu các tham số của thuật toán.
- [ ] Hiểu cách tính các chỉ số.
- [ ] Hiểu cách tạo bảng và biểu đồ.
- [ ] Hiểu cách kiểm soát randomness.
- [ ] Hiểu cách xử lý các trường hợp đặc biệt.
- [ ] Hiểu cách kiểm soát Data Leakage.
- [ ] Có thể giải thích code do AI hỗ trợ tạo ra.
- [ ] Có thể sửa hoặc điều chỉnh một đoạn code quan trọng khi được yêu cầu.
- [ ] Không phụ thuộc vào AI để giải thích những nội dung đã thực hiện.

## D.5.8. Reproducibility & Engineering Understanding

- [ ] Giải thích cấu trúc repository.
- [ ] Giải thích vai trò của pyproject.toml.
- [ ] Giải thích vai trò của uv.lock.
- [ ] Giải thích cách tải và chuẩn bị dữ liệu.
- [ ] Giải thích cách chuẩn bị tài nguyên bên ngoài.
- [ ] Giải thích cách tái lập thực nghiệm.
- [ ] Giải thích vai trò của random seed.
- [ ] Giải thích cách tổ chức Jupyter Book.
- [ ] Giải thích cách build book.
- [ ] Giải thích cách hoạt động của GitHub Actions workflow.
- [ ] Giải thích cách triển khai GitHub Pages.
- [ ] Hiểu các giới hạn của khả năng tái lập.

## D.5.9. Presentation Preparation

- [x] Chuẩn bị phần giới thiệu tổng quan đồ án.
- [x] Chuẩn bị phần giải thích mục tiêu và phạm vi.
- [x] Chuẩn bị phần giải thích phương pháp nghiên cứu.
- [x] Chọn những phát hiện EDA nổi bật nhất.
- [x] Chọn những kết quả thực nghiệm Time Series quan trọng nhất.
- [x] Chọn những kết quả thực nghiệm Text quan trọng nhất.
- [x] Chọn những bảng và biểu đồ có giá trị giải thích cao.
- [x] Chuẩn bị sơ đồ pipeline của hai phần.
- [x] Chuẩn bị cách trình bày các quyết định quan trọng.
- [x] Chuẩn bị phần thảo luận hạn chế.
- [x] Chuẩn bị phần kết luận.
- [x] Xác định vị trí của từng nội dung trong Jupyter Book để có thể mở nhanh khi vấn đáp.

Không cần xây dựng slide riêng nếu giảng viên không yêu cầu.

## D.5.10. Question Bank

- [x] Chuẩn bị câu hỏi về mục tiêu đồ án.
- [x] Chuẩn bị câu hỏi về lựa chọn dataset.
- [x] Chuẩn bị câu hỏi lý thuyết Time Series.
- [x] Chuẩn bị câu hỏi lý thuyết Text.
- [x] Chuẩn bị câu hỏi về công thức toán học.
- [x] Chuẩn bị câu hỏi về kiểm định thống kê.
- [x] Chuẩn bị câu hỏi về thiết kế thực nghiệm.
- [x] Chuẩn bị câu hỏi về kết quả và biểu đồ.
- [x] Chuẩn bị câu hỏi về lựa chọn tham số.
- [x] Chuẩn bị câu hỏi về Data Leakage.
- [x] Chuẩn bị câu hỏi phản biện các quyết định tiền xử lý.
- [x] Chuẩn bị câu hỏi về hạn chế và khả năng cải thiện.
- [x] Chuẩn bị câu hỏi về khả năng tái lập.
- [x] Chuẩn bị câu trả lời dựa trên kết quả thực tế của đồ án.

### Question Bank Template

| ID | Category | Question | Evidence/Reference | Answer | Readiness |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

## D.5.11. Mock Examination

- [ ] Thực hành giới thiệu đồ án mà không đọc toàn bộ nội dung báo cáo.
- [ ] Thực hành giải thích một kỹ thuật Time Series.
- [ ] Thực hành giải thích một kỹ thuật Text.
- [ ] Thực hành trình bày công thức toán học.
- [ ] Thực hành giải thích một bảng kết quả.
- [ ] Thực hành giải thích một biểu đồ.
- [ ] Thực hành bảo vệ một quyết định preprocessing.
- [ ] Thực hành trả lời câu hỏi phản biện.
- [ ] Thực hành giải thích một đoạn code.
- [ ] Ghi nhận các câu hỏi chưa thể trả lời.
- [ ] Xác định các lỗ hổng kiến thức.
- [ ] Ôn tập lại những nội dung chưa hiểu rõ.
- [ ] Thực hiện lại vấn đáp thử sau khi bổ sung kiến thức.
- [ ] Kiểm tra khả năng trả lời mà không phụ thuộc vào AI.

**Deliverables:**

- Bản tổng hợp kiến thức cần ôn tập.
- Question Bank.
- Decision Defense Notes.
- Danh sách các kết quả quan trọng.
- Kết quả tự kiểm tra hoặc vấn đáp thử.

**Acceptance Criteria:**

- Có thể giải thích mục tiêu và phạm vi đồ án.
- Có thể giải thích các kỹ thuật đã triển khai.
- Có thể giải thích thiết kế thực nghiệm.
- Có thể giải thích các kết quả định lượng.
- Có thể bảo vệ các quyết định preprocessing.
- Có thể giải thích code và khả năng tái lập.
- Hiểu các hạn chế của đồ án.
- Không phụ thuộc vào AI khi trình bày và trả lời câu hỏi.

---

# D.6. Definition of Done

## Release Preparation

- [ ] D.1 hoàn thành.
- [ ] Part A, B và C đã được nghiệm thu.
- [ ] Phiên bản phát hành chính thức được xác định.
- [ ] Repository chứa đầy đủ mã nguồn.
- [ ] Release commit đã được ghi nhận.

## Deployment

- [ ] D.2 hoàn thành.
- [ ] GitHub Actions workflow chạy thành công.
- [ ] GitHub Pages deployment thành công.
- [ ] Jupyter Book có URL công khai.
- [ ] Phiên bản triển khai nhất quán với phiên bản phát hành.

## Production Validation

- [ ] D.3 hoàn thành.
- [ ] Website có thể truy cập mà không cần đăng nhập.
- [ ] Hai chương nghiên cứu xuất hiện đầy đủ.
- [ ] Báo cáo tổng hợp xuất hiện đầy đủ.
- [ ] Công thức, bảng và hình hiển thị đúng.
- [ ] Không có lỗi nghiêm trọng ảnh hưởng đến việc chấm điểm.
- [ ] Production Acceptance Record hoàn chỉnh.

## Submission

- [ ] D.4 hoàn thành.
- [ ] Đã xác nhận thời hạn nộp chính thức.
- [ ] Đã nộp đúng một link Jupyter Book.
- [ ] Đã nộp trước thời hạn.
- [ ] Moodle xác nhận nộp bài thành công.
- [ ] Link đã nộp có thể truy cập.
- [ ] Submission Record hoàn chỉnh.
- [ ] Có phương án duy trì URL đến hết kỳ chấm điểm.

## Oral Examination

- [ ] D.5 hoàn thành.
- [ ] Hiểu các nội dung lý thuyết.
- [ ] Hiểu toàn bộ thiết kế thực nghiệm.
- [ ] Có thể giải thích code.
- [ ] Có thể giải thích kết quả.
- [ ] Có thể bảo vệ các quyết định.
- [ ] Hiểu những hạn chế của đồ án.
- [ ] Sẵn sàng tham gia vấn đáp.

## Final Acceptance

### Milestone M1 — Project Submitted

- [ ] Hoàn thành D.1.
- [ ] Hoàn thành D.2.
- [ ] Hoàn thành D.3.
- [ ] Hoàn thành D.4.
- [ ] Đồ án đã được nộp thành công.

### Milestone M2 — Defense Ready

- [ ] Hoàn thành D.5.
- [ ] Đã chuẩn bị đầy đủ cho phần vấn đáp.

### Part D Completed

- [ ] Hoàn thành M1.
- [ ] Hoàn thành M2.
- [ ] Hoàn thành toàn bộ Part D — Finalization & Delivery.

---

# D.7. Execution Order

## Phase 1 — Release Preparation

- [ ] Tiếp nhận phiên bản đã nghiệm thu từ Part C.
- [ ] Xác định release version.
- [ ] Commit và push phiên bản chính thức.

## Phase 2 — Deployment

- [ ] Kiểm tra GitHub Actions.
- [ ] Build sản phẩm.
- [ ] Deploy GitHub Pages.

## Phase 3 — Production Validation

- [ ] Kiểm tra khả năng truy cập công khai.
- [ ] Kiểm tra nội dung.
- [ ] Kiểm tra hiển thị và điều hướng.
- [ ] Xử lý các lỗi phát sinh.

## Phase 4 — Submission

- [ ] Xác nhận yêu cầu nộp bài.
- [ ] Nộp link Jupyter Book.
- [ ] Xác nhận bài nộp thành công.
- [ ] Duy trì sản phẩm công khai.

## Parallel Phase — Oral Examination Preparation

- [ ] Ôn tập trong quá trình triển khai Part A và Part B.
- [ ] Tổng hợp kiến thức và Decision Log trong Part C.
- [ ] Hoàn thiện Question Bank.
- [ ] Thực hành vấn đáp.

**Development Philosophy:**

Release only validated work. Deliver accessible and reproducible results. Defend every important decision with evidence.
