# Kiểm định độc lập Part B

## Rà soát phần cài đặt trước khi có output cuối

Ảnh chụp có 49 cell trên commit nền `9dfdbc45d196d879b465b14392d139e2dff93160` và các thay đổi đang thực hiện. SHA-256 notebook `2a2d33f9469c8ecd11a8fc5c27a53f56c015ea2f6211536264d7e6407ae0862d`, module preprocessing `bef1d1a8d15d7ae86564805fd2d45e7f738df7d032cc50c8c2c3cd06e8cdf502`, module semantic `fb998cf1bfc0449d6090b476022318ff0b2af5576e39ef4264c73819cc9971c2`. Các cell bên dưới đánh số từ 0.

**UNVERIFIED** đối với G2/G3 ở revision này cho đến khi có kết quả chạy hoàn chỉnh và phân tích đối chiếu. Đây là rà soát tĩnh và kiểm tra hàm riêng, chưa phải nghiệm thu nhánh.

| Mục | Cell | Kiểm tra đã thực hiện |
| --- | --- | --- |
| B.1 | 0–26 | Có Top-50, Word Cloud và Zipf theo lớp, Mann–Whitney U, hiệu chỉnh Holm, rank-biserial, kiểm tra chất lượng cả hai split. Các đặc trưng cấu trúc chỉ thống kê trên train. Phần chọn trường cần liên hệ trực tiếp với số liệu quan sát và phân tích ba phương án. |
| B.2 | 27–29 | Hai chính sách chuẩn hóa, các bước kế tiếp cùng tokenizer tham chiếu và chỉ số độ dài/vocabulary, kèm audit trùng thô và sau chuẩn hóa. So sánh SVM nội bộ với ngưỡng Macro F1 tiền định. |
| B.3 | 30–32 | Bốn tokenizer đầy đủ, vocabulary/BPE fit trên train, OOV valid theo mẫu số của từng đơn vị và chỉ dùng mô tả. |
| B.4 | 33–35, 46 | MI dùng biến nhị phân xuất hiện và nhãn train, nats; so sánh Naive Bayes nội bộ theo cùng cấu hình, giữ lại để mô tả B.8 sau khóa chính sách. |
| B.5 | 36–38 | Có 4 cấu hình gồm đối chứng. Ánh xạ hình thái là quy tắc cố định, TF-IDF fit trong từng fold, score Logistic Regression theo 5 fold phân tầng. |
| B.6 | 39–41 | Cùng corpus train nội bộ, các vectorizer fit trên train, năm cấu hình có giao mẫu và cặp cosine chung. Silhouette theo nhãn thật trên không gian đặc trưng; SVD chỉ dùng để vẽ t-SNE sparse. |
| B.7 | 42–44, 46 | TF-IDF và MiniLM cùng văn bản đầu vào N0, cùng split cho phân loại, cùng mẫu cho hình học và K-Means. Phân biệt silhouette nhãn thật/cụm và ghi checkpoint, tokenizer, truncation. Các mảnh cache hợp lại đủ số hàng, không phải giới hạn cỡ tập phân loại. |
| B.8 | 45–48 | E0/E1 cùng n-gram và tham số TF-IDF/SVM, E2 chung N0 với E0. Chốt cấu hình trên split nội bộ rồi fit train 45.000 mẫu, đánh giá chính thức 15.000 mẫu valid. Audit trùng sau pipeline có nhánh phân tích độ nhạy với cùng tập valid còn lại. |

## Kiểm tra độc lập giới hạn

- Dùng Python từ `.venv` để parse HTML và chạy các bước chuẩn hóa trên một câu tổng hợp có `HTTP 404`, `ERR-123`, C++, C#, .NET, phiên bản, decorator và code directive. Các tín hiệu này còn trong N1 cập nhật, trong khi mention và hashtag nêu trong văn xuôi bị loại. Phạm vi regex chưa bao phủ mọi cú pháp và cần ghi trong phần phân tích thực nghiệm.
- So sánh `binary_mutual_information` trên ma trận CSR nhị phân 49×12 do RNG seed 42 tạo với `sklearn.metrics.mutual_info_score` từng cột. Kết quả khớp ở sai số tuyệt đối 10⁻¹⁴.
- Xác minh checkpoint `1110a243fdf4706b3f48f1d95db1a4f5529b4d41` tồn tại, có safetensors và giấy phép Apache-2.0. [Kho mô hình ở revision cố định](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41)
- Sau khi worker cung cấp kết quả, cần đối chiếu kết luận định lượng từng mục, đặc biệt chênh lệch dấu hiệu HTML/code giữa các nhãn có thể phản ánh quy trình tạo dữ liệu. Cần ghi giới hạn pretrained corpus có thể từng thấy câu hỏi Stack Exchange. Tất cả quyết định sau đó vẫn dựa trên kết quả nội bộ.
