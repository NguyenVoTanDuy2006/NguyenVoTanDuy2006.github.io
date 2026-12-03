# C.5 Project Report audit against saved outputs

Review date 2026-12-03. The evidence gap in the previous C.5 reconciliation has closed. The Temporal notebook has 31 execution counts and 30 cells with saved output. Text has 43 execution counts and 39 cells with saved output. Neither notebook has an error output. The five silent cells have counts and contain configuration, assignments or assertions. All result-producing cells named below have saved output.

| Reviewed artifact | SHA-256 |
|---|---|
| [Report](../../../book/report.md) | 0166020f841b6a54b6cbbb784d42ce4e0fd6690bc3e955b164929001b71d4749 |
| [Checklist](../../Quality%26Book.md) | 3c600d33caedf00287af1b142d65f9cbe83806a6f31444bddf49e68b21c8f8fa |
| [Temporal](../../../book/time_series/temporal.ipynb) | b2871c79dce2bfe3a5983bfe5ce494a81a8a5ba545fefefeb5ca5d80f1f12762 |
| [Text](../../../book/text/text_preprocessing.ipynb) | d9d9d24170a709c248eececf5315d043b9389e3b9860ec1101f975ab525c719e |

The three most important source corrections are the stale Text output status (report line 84), the wrong unit for two code-marker counts (line 118), and the reversed S1 decision wording (line 191). The verdict below covers the exact report hash above. The existing MyST report JSON has embedded source SHA matching that report and contains 13 tables and five Mermaid nodes. This review did not inspect the diagrams in a browser, contact external sites, run cells, build the Book or revise any product or checklist source.

## Quantitative checks

| Report locations | Saved evidence | Result |
|---|---|---|
| 17–30, 179–180 | Temporal temporal-load, temporal-eda-candidates, temporal-eda-target, temporal-correction-audit-code, c4-temporal-bulletin-comparison and temporal-field-artillery-source-fix | 1,696 raw rows, 1,631 retained dates, 1,630 differences and 12 series. Candidate activity 99.57%/99.14% and the detrended ACFs match. Artillery daily changes −10→32 and 83→41 match the saved reconciliation. |
| 34–39, 43–55 | Temporal af93e9da, cf1f4ad8, 9745e057, c_f3573ab95c444d5a945ed976f557d229 and 1351da1c | MCAR 82/1,630; linear 20.8516/34.1303 with Ljung–Box p .9536. Box–Cox lambda .04542, second-difference ACF −.354 and SD 9.634→109.688. Ratios 4.99%/5.20%/5.95%; anomaly union 303 with pair overlaps 12/36/18. |
| 59–76, 185–186 | Temporal 628d0f2a, c4-temporal-leakage-checks, 1f24e9e5 and c4-temporal-var-diagnostics | 14 lags, 38 columns, test 326 days. Model MAE/RMSE 57.813/77.386, 147.441/197.323, 154.790/206.103. The report’s listed monthly values agree. Granger lag 6, BH .000878/.000258 and residual-whiteness p 4.689e−15 agree. |
| 86–92 | Text b545e9a7, text-label-audit, text-lengths, text-word-frequency, text-zipf, c4-text-eda-structure and 56ce34a6; local [audit evidence](../../../agent_runs/qa/text-marker-manual-audit-seed-20261201.json) | 45,000/15,000 questions; one shared title and zero shared Body/pairs. HQ/LQ_EDIT/LQ_CLOSE medians 107/89/74. Absolute rank-biserial .075588–.295082, Zipf −.988 overall. TTR .027712/.030371/.035582 for HQ/LQ_CLOSE/LQ_EDIT with 2,158,337/1,605,068/1,999,293 tokens. Structure and literal-marker audit quantities agree. |
| 96–118, 158 | Text 2614d600, 80149d79, 0791b596 and c4-text-normalization-selection | Vocabulary 288,240→226,651, median 101→87, N0/N1 F1 .6713/.7459. Exact-token C++/C#/candidate .NET/full-function/error percentages agree. 0791b596 counts 450 and 7 questions with markers. The separately scoped .net rate is described in notebook Markdown cell 7711e1b1; 58.45% is the saved combined regex group. |
| 122–140, 159–161 | Text 0a10f5b4, text-heldout-oov, f4313ed7, c4-text-heldout-evaluation, 3a214e6a and c_7cfe114054504b77b602b2f5232bd568 | All OOV numerators and denominators agree. Keep S0 by the stated threshold; NB .6967/.7012 internally and .7000/.7015 on valid. Morphology .7557/.7549/.7554/.7556 with all reduction and collision values as shown. |
| 144–173, 194–195, 258, 270 and 276 | Text d692f770, c_981a7b27732f4d3d8b6aa42136cb2e6e, 55e88ab5, c4-text-semantic-geometry, 5ea8b2be, 5c67f9bf, c4-text-heldout-evaluation and a51c4a3e | Dimensions/sparsity/MiB, cosine and silhouettes match. MiniLM cluster silhouette .0285 vs .0007; label silhouette .0096 vs .0005. 29.34% truncated and 73,219 estimated windows with 115.15 mean token loss as measured. Internal E0/E1/E2 .6863/.7521/.6650 and held-out .6893/.7606/.6819. All held-out accuracy and per-label F1 values match. No cold encoding timing in this saved run. |

Temporal’s sole silent cell is temporal-correction-validation (assertions). Text’s silent cells are c_b11e5d6404b84c258ec13c16be7df8c8 (setup), c4-text-audit-sample and c4-text-audit-labels (assignments), and c_d0b188179b654051bc238d7c34c68f11 (assertions). The current files support checking the reported results. A separate clean-start execution requirement can be assessed from its own run evidence.

## Checklist ledger

Row numbers are from Quality&Book.md at the reviewed hash. Each entry includes the exact criterion text. The evidence immediately under each group applies to all entries in that group unless a row specifies a limitation. “PASS” is a QA verdict for current evidence and leaves the shared checkbox untouched.

### Rows 689–696

Report 3–11, 15, 82, 175–251. Questions, result selection, division between code and synthesis, and diagram plan.

- 689 **PASS** Xác định cấu trúc báo cáo.
- 690 **PASS** Xác định các câu hỏi nghiên cứu cần trả lời.
- 691 **PASS** Xác định những kết quả cần tổng hợp từ notebook Time Series.
- 692 **PASS** Xác định những kết quả cần tổng hợp từ notebook Text.
- 693 **PASS** Xác định các bảng so sánh quan trọng.
- 694 **PASS** Xác định các hình cần sử dụng trong báo cáo.
- 695 **PASS** Xác định các Decision Log cần tổng hợp.
- 696 **PASS** Phân biệt nội dung triển khai trong notebook với nội dung tổng hợp trong báo cáo.

### Rows 700–709

Report 3–11, 78 and 175–195. Controlled comparisons, baseline, metrics, decision thresholds, and information available at prediction time.

- 700 **PASS** Trình bày mục tiêu nghiên cứu chung.
- 701 **PASS** Trình bày phương pháp luận Decision-Driven Data Preprocessing.
- 702 **PASS** Giải thích cách xác định vấn đề từ EDA.
- 703 **PASS** Giải thích cách xây dựng câu hỏi nghiên cứu.
- 704 **PASS** Giải thích cách xác định tiêu chí ra quyết định.
- 705 **PASS** Giải thích thiết kế thực nghiệm có kiểm soát.
- 706 **PASS** Giải thích vai trò của phương án đối chứng.
- 707 **PASS** Giải thích cách lựa chọn chỉ số đánh giá.
- 708 **PASS** Giải thích nguyên tắc kiểm soát Data Leakage.
- 709 **PASS** Giải thích cách tổng hợp bằng chứng và đưa ra quyết định.

### Rows 715–722

Report 17–30, 53 and 59. Temporal temporal-load, temporal-filter, temporal-correction-audit-code, temporal-field-artillery-source-fix, c4-temporal-bulletin-comparison, temporal-eda-target, temporal-eda-rolling, temporal-eda-acf, 628d0f2a.

- 715 **PASS** Tổng hợp đặc điểm dataset.
- 716 **PASS** Tổng hợp các vấn đề chất lượng dữ liệu.
- 717 **PASS** Tổng hợp kết quả về sai phân âm và hiệu chỉnh dữ liệu.
- 718 **PASS** Tổng hợp đặc điểm xu hướng, mùa vụ và nhiễu.
- 719 **PASS** Tổng hợp kết quả Rolling Statistics.
- 720 **PASS** Tổng hợp kết quả ACF/PACF.
- 721 **PASS** Giải thích căn cứ lựa chọn chuỗi nghiên cứu chính.
- 722 **PASS** Giải thích căn cứ lựa chọn biến đích.

### Rows 726–731

Report 34 and 181. Temporal af93e9da and 97a21168. Same 82 dates, five errors, linear choice, Ljung–Box and limits of MCAR.

- 726 **PASS** Tổng hợp thiết kế thí nghiệm MCAR.
- 727 **PASS** Trình bày bảng so sánh MAE và RMSE.
- 728 **PASS** Tổng hợp kết quả Ljung–Box.
- 729 **PASS** So sánh ưu điểm và hạn chế của các phương pháp.
- 730 **PASS** Giải thích phương pháp điền khuyết được lựa chọn.
- 731 **PASS** Thảo luận giới hạn của thí nghiệm MCAR đối với missing values thực tế.

### Rows 735–742

Report 35 and 43–51. Temporal cf1f4ad8, c1bad3e2. ADF/KPSS/PP agree only after second differencing, with negative lag-1 ACF and changing window SD.

- 735 **PASS** Tổng hợp kết quả ADF, KPSS và Phillips–Perron.
- 736 **PASS** So sánh tính dừng trước và sau biến đổi.
- 737 **PASS** Phân tích kết quả Differencing.
- 738 **PASS** Phân tích kết quả Log Transformation.
- 739 **PASS** Phân tích kết quả Box-Cox.
- 740 **PASS** Giải thích các trường hợp kiểm định không thống nhất.
- 741 **PASS** Giải thích phép biến đổi được lựa chọn.
- 742 **PASS** Thảo luận nguy cơ Over-differencing.

### Rows 746–753

Report 36, 53 and 183. Temporal 9745e057 and c_f3573ab95c444d5a945ed976f557d229. Common support of 1,624 days, ratios 4.99%, 5.20%, 5.95%.

- 746 **PASS** Giải thích seasonal period được sử dụng.
- 747 **PASS** Tổng hợp kết quả Additive Decomposition.
- 748 **PASS** Tổng hợp kết quả Multiplicative Decomposition.
- 749 **PASS** Tổng hợp kết quả STL.
- 750 **PARTIAL** Trình bày bảng Residual Variance Ratio. Report 36/53 supplies all verified ratios in one omnibus row and in prose. Add the named three-row residual-variance-ratio comparison table.
- 751 **PASS** So sánh chất lượng phân rã.
- 752 **PASS** Giải thích phương pháp được lựa chọn.
- 753 **PASS** Thảo luận giới hạn của decomposition.

### Rows 757–763

Report 37, 55 and 184. Temporal 1351da1c. Three flag counts, pairwise overlaps, zero matches to known adjustment/negative difference on the target, review-only policy.

- 757 **PASS** Tổng hợp kết quả Z-score.
- 758 **PASS** Tổng hợp kết quả Isolation Forest.
- 759 **PASS** Tổng hợp kết quả STL Residual Thresholding.
- 760 **PARTIAL** So sánh số lượng và tỷ lệ dị thường. Report 37/55 gives counts but no rates. Temporal 1351da1c outputs 39/1,630 (2.393%), 33/1,624 (2.032%), 285/1,630 (17.485%).
- 761 **PASS** So sánh mức độ đồng thuận giữa các phương pháp.
- 762 **PARTIAL** Thảo luận các nguyên nhân khả dĩ. Report 37/55 notes no overlap with corrections and lacks an explicit discussion of plausible observed causes. Temporal 1351da1c and EDA show changing level and spread; distinguish them from verified events.
- 763 **PASS** Giải thích quyết định giữ, gắn cờ hoặc hiệu chỉnh dị thường.

### Rows 767–777

Report 38, 59–61, 185 and 218–228. Temporal 628d0f2a, c4-temporal-leakage-checks and 1f24e9e5. 14 lags, 38 features, 1,214/326 chronological split, matched-sample metrics and monthly drift.

- 767 **PASS** Tổng hợp các nhóm đặc trưng.
- 768 **PARTIAL** Giải thích căn cứ lựa chọn lag và rolling windows. Report 59 explains PACF lag selection and lists 7/30/90 days. It gives no reason for using week/month/quarter-scale rolling windows.
- 769 **PASS** Giải thích cách xây dựng Feature Matrix.
- 770 **PASS** Trình bày giao thức đánh giá dự báo.
- 771 **PASS** Tổng hợp kết quả Persistence Baseline.
- 772 **PASS** Tổng hợp kết quả Random Forest Lag-only nếu thực hiện.
- 773 **PASS** Tổng hợp kết quả Random Forest Full Features.
- 774 **PASS** Trình bày bảng MAE và RMSE.
- 775 **PASS** Phân tích tác động của preprocessing đối với dự báo.
- 776 **PASS** Thảo luận những giai đoạn dự báo tốt và chưa tốt.
- 777 **PASS** Giải thích các kết quả trái với kỳ vọng.

### Rows 781–788

Report 39, 63–76 and 186. Temporal d5acb821, c4-temporal-var-diagnostics, c4-temporal-granger-plot. Two directions, lag six, nominal BH values and rejected residual whiteness.

- 781 **PASS** Tổng hợp các biến tham gia kiểm định.
- 782 **PASS** Tổng hợp cách lựa chọn lag.
- 783 **PARTIAL** Trình bày ma trận kết quả. Report 63–66 preserves all directional values in an edge list and 70–74 has the graph. Criterion asks for a result matrix; add the source-by-target view from c4-temporal-granger-plot.
- 784 **PASS** Trình bày đồ thị có hướng.
- 785 **PASS** Giải thích các quan hệ dự báo có ý nghĩa.
- 786 **PASS** Thảo luận khả năng sử dụng biến bổ trợ.
- 787 **PASS** Giải thích giới hạn của Granger Causality.
- 788 **PASS** Không diễn giải kết quả thành bằng chứng nhân quả thực sự.

### Rows 792–796

Report 32–78, 179–186, 197–228 and 276. Taken together the results cover retrospective interpolation, stationarity, forecasting and diagnostic choices.

- 792 **PASS** Tổng hợp những phát hiện quan trọng nhất.
- 793 **PASS** Tổng hợp những kỹ thuật mang lại lợi ích.
- 794 **PASS** Tổng hợp những kỹ thuật không mang lại lợi ích rõ ràng.
- 795 **PASS** Tổng hợp những quyết định đã đưa ra.
- 796 **PASS** Trình bày quy trình Time Series Preprocessing được đề xuất.

### Rows 802–811

Report 86–92 and 188. Text text-load, text-label-audit, b545e9a7, text-lengths, text-word-frequency, text-zipf, c4-text-eda-structure and 56ce34a6.

- 802 **PASS** Tổng hợp đặc điểm dataset.
- 803 **PASS** Tổng hợp kết quả kiểm tra chất lượng dữ liệu.
- 804 **PASS** Tổng hợp phân bố nhãn.
- 805 **PASS** Tổng hợp sự khác biệt về độ dài văn bản.
- 806 **PASS** Tổng hợp kết quả Mann–Whitney U.
- 807 **PASS** Tổng hợp kết quả phân tích từ vựng.
- 808 **PASS** Tổng hợp kết quả TTR.
- 809 **PASS** Tổng hợp kết quả Zipf.
- 810 **PASS** Tổng hợp kết quả Structural Analysis.
- 811 **PASS** Giải thích căn cứ lựa chọn văn bản đầu vào.

### Rows 815–822

Report 96–118 and 158. Text 2614d600, 80149d79, 09a97195, 0791b596 and c4-text-normalization-selection; source also distinguishes wrapper HTML and raw Body.

- 815 **PASS** Tổng hợp tác động của từng bước normalization.
- 816 **PASS** Trình bày sự thay đổi vocabulary.
- 817 **PASS** Trình bày sự thay đổi độ dài văn bản.
- 818 **FAIL** Phân tích các trường hợp mất thông tin. Report 118 labels 450/7 as occurrences. Text 0791b596 counts questions with at least one regex hit in raw unwrapped Body, then questions where the marker is absent after N1.
- 819 **PASS** Phân tích tác động đối với văn bản kỹ thuật.
- 820 **PASS** Giải thích chính sách xử lý HTML và code.
- 821 **PASS** Giải thích chính sách xử lý số và ký tự đặc biệt.
- 822 **PASS** Giải thích Normalization Policy được lựa chọn.

### Rows 826–832

Report 122–129, 159 and 190. Text 0a10f5b4, 5c67f9bf, text-heldout-oov. Internal 36,000/9,000, with valid OOV reported after decision lock and earlier protocol caveat.

- 826 **PASS** Tổng hợp kết quả Word-level Tokenization.
- 827 **PASS** Tổng hợp kết quả Sentence-level Tokenization.
- 828 **PASS** Tổng hợp kết quả Character-level Tokenization.
- 829 **PASS** Tổng hợp kết quả Subword BPE.
- 830 **PASS** Trình bày bảng Vocabulary Size, OOV và Sequence Length.
- 831 **PASS** Phân tích sự đánh đổi giữa các chiến lược.
- 832 **PASS** Giải thích Tokenization Strategy được lựa chọn.

### Rows 836–841

Report 131 and 160. Text f4313ed7 and c4-text-heldout-evaluation. Vocabulary 291,804 → 291,662, MI, NB internal and held-out estimates.

- 836 **PASS** Tổng hợp sự thay đổi vocabulary.
- 837 **PASS** Tổng hợp kết quả Mutual Information.
- 838 **PASS** Tổng hợp kết quả Naive Bayes.
- 839 **PASS** So sánh hiệu năng trước và sau loại bỏ.
- 840 **PASS** Phân tích những từ bị loại nhưng có thể mang thông tin.
- 841 **PASS** Giải thích Stop Words Policy được lựa chọn.

### Rows 845–852

Report 133–140 and 161. Text 3a214e6a and c_7cfe114054504b77b602b2f5232bd568. Vocabulary reduction, collision and matching mean/SD across the four protocols.

- 845 **PASS** Tổng hợp kết quả Porter Stemmer.
- 846 **PASS** Tổng hợp kết quả Snowball Stemmer.
- 847 **PASS** Tổng hợp kết quả WordNet Lemmatizer.
- 848 **PASS** Trình bày bảng Vocabulary Reduction.
- 849 **PASS** Trình bày bảng Collision Rate.
- 850 **PASS** Tổng hợp kết quả Logistic Regression 5-fold CV.
- 851 **PASS** Phân tích sự đánh đổi giữa giảm vocabulary và mất ngữ nghĩa.
- 852 **PASS** Giải thích Morphological Normalization Policy được lựa chọn.

### Rows 856–865

Report 144–154 and 162. Text d692f770, c_981a7b27732f4d3d8b6aa42136cb2e6e and text-silhouette-per-label. Dimensions/sparsity/MiB, geometry, t-SNE and internal selection.

- 856 **PASS** Tổng hợp kết quả BoW.
- 857 **PASS** Tổng hợp kết quả TF-IDF.
- 858 **PASS** Tổng hợp kết quả Word2Vec.
- 859 **PASS** Trình bày bảng Dimensions và Sparsity.
- 860 **PASS** Tổng hợp Intra-class và Inter-class Cosine Similarity.
- 861 **PASS** Tổng hợp kết quả t-SNE.
- 862 **PASS** Tổng hợp Silhouette Score.
- 863 **PASS** Phân tích chất lượng không gian đặc trưng.
- 864 **PASS** Phân tích chi phí biểu diễn.
- 865 **PASS** Giải thích phương pháp biểu diễn truyền thống được lựa chọn.

### Rows 869–876

Report 154, 163, 165–173, 194 and 270. Text 55e88ab5, c4-text-semantic-geometry, 5ea8b2be, 5c67f9bf, c4-text-heldout-evaluation and a51c4a3e.

- 869 **PASS** Tổng hợp kết quả Sentence Transformer.
- 870 **PASS** Phân tích giới hạn độ dài văn bản.
- 871 **PASS** Tổng hợp kết quả đánh giá không gian embedding.
- 872 **PASS** So sánh K-Means Silhouette giữa TF-IDF và Sentence Transformer.
- 873 **PASS** So sánh kết quả Linear SVM.
- 874 **PASS** Phân tích hiệu năng theo từng lớp.
- 875 **PASS** Giải thích ưu điểm và hạn chế của biểu diễn ngữ nghĩa.
- 876 **PASS** Giải thích phương pháp biểu diễn được đề xuất.

### Rows 880–886

Report 165–173, 195 and 258. Text 5c67f9bf, c4-text-heldout-evaluation and text-heldout-f1-comparison. E0/E1/E2 comparison separates bundled gain from component claims.

- 880 **PASS** Tổng hợp kết quả Baseline Pipeline.
- 881 **PASS** Tổng hợp kết quả Selected Traditional Pipeline.
- 882 **PASS** Tổng hợp kết quả Semantic Pipeline.
- 883 **PASS** Phân tích tác động tổng hợp của preprocessing.
- 884 **PARTIAL** Phân tích sự tương tác giữa các kỹ thuật. Report 173/195 documents that the comparison bundles techniques. No conditional comparison isolates interaction terms; expand the limitation and describe what the observed contrasts can establish.
- 885 **PASS** Giải thích những trường hợp pipeline hoàn chỉnh không cải thiện kết quả.
- 886 **PASS** Giải thích lựa chọn pipeline cuối cùng nếu đã thực hiện đánh giá tổng hợp.

### Rows 890–894

Report 156–173, 187–195, 201, 231–251 and 276. Text 5c67f9bf and c4-text-heldout-evaluation support final workflow; prior groups support findings.

- 890 **PASS** Tổng hợp những phát hiện quan trọng nhất.
- 891 **PASS** Tổng hợp những kỹ thuật mang lại lợi ích.
- 892 **PASS** Tổng hợp những kỹ thuật không mang lại lợi ích rõ ràng.
- 893 **PASS** Tổng hợp những quyết định đã đưa ra.
- 894 **PASS** Trình bày quy trình Text Preprocessing được đề xuất.

### Rows 900–910

Report 179–186. Temporal temporal-filter, temporal-correction-audit-code, c4-temporal-bulletin-comparison, temporal-eda-target, af93e9da, cf1f4ad8, c_f3573ab95c444d5a945ed976f557d229, 1351da1c, 628d0f2a, c4-temporal-leakage-checks, 1f24e9e5 and c4-temporal-var-diagnostics.

- 900 **PASS** Tổng hợp quyết định phạm vi dữ liệu.
- 901 **PASS** Tổng hợp quyết định xử lý dữ liệu bất thường.
- 902 **PASS** Tổng hợp quyết định lựa chọn biến ứng viên.
- 903 **PASS** Tổng hợp quyết định lựa chọn biến đích.
- 904 **PASS** Tổng hợp quyết định lựa chọn phương pháp nội suy.
- 905 **PASS** Tổng hợp quyết định lựa chọn transformation.
- 906 **PASS** Tổng hợp quyết định lựa chọn decomposition.
- 907 **PASS** Tổng hợp quyết định xử lý anomaly.
- 908 **PASS** Tổng hợp quyết định lựa chọn feature.
- 909 **PASS** Tổng hợp kết luận về forecasting.
- 910 **PASS** Tổng hợp kết luận Granger Causality.

### Rows 914–922

Report 187–195. Text b545e9a7 (D1), c4-text-eda-structure (D2), c4-text-normalization-selection and 0791b596 (D3), 0a10f5b4/text-heldout-oov (D4), f4313ed7 (D5), 3a214e6a and c_7cfe114054504b77b602b2f5232bd568 (D6), c_981a7b27732f4d3d8b6aa42136cb2e6e (D7), 55e88ab5 and 5c67f9bf (D8–9), c4-text-heldout-evaluation (D9).

- 914 **PASS** D1 — Data Quality Policy.
- 915 **PASS** D2 — Input Selection.
- 916 **PARTIAL** D3 — Normalization Policy. D3 selection and metrics match c4-text-normalization-selection; the shared marker-loss evidence at report 118 uses the wrong counting unit.
- 917 **PASS** D4 — Tokenization Strategy.
- 918 **FAIL** D5 — Stop Words Policy. Report 191 says “Bỏ S1 chỉ khi”. Source f4313ed7 chooses S1 when the removal criteria pass; report 131/160 and the 0.0045 gain support keeping S0.
- 919 **PASS** D6 — Morphological Normalization Policy.
- 920 **PASS** D7 — Traditional Representation Selection.
- 921 **PASS** D8 — Semantic Representation Selection.
- 922 **PASS** D9 — Final Pipeline Selection.

### Rows 926–935

Report 175–195. Each row pairs criteria and observed results with choices and caveats. Prior groups identify the underlying cells.

- 926 **PASS** Mỗi quyết định có vấn đề cần giải quyết.
- 927 **PASS** Mỗi quyết định có các phương án được xem xét.
- 928 **PASS** Mỗi quyết định có tiêu chí lựa chọn.
- 929 **PARTIAL** Mỗi quyết định có bằng chứng hỗ trợ. Evidence exists, but report 118 mislabels counting unit and report 191 reverses the D5 criterion wording.
- 930 **PASS** Mỗi quyết định có phương án được chọn.
- 931 **PASS** Mỗi quyết định có lập luận giải thích.
- 932 **PASS** Ghi nhận các hạn chế và giả định.
- 933 **PARTIAL** Kiểm tra Decision Log nhất quán với notebook. D5 criterion at report 191 disagrees with f4313ed7; the chosen S0 matches.
- 934 **PASS** Không thay đổi tiêu chí sau khi xem kết quả mà không giải thích.
- 935 **PASS** Không khẳng định một quyết định nếu chưa đủ bằng chứng.

### Rows 947–956

Report 197–228. Temporal c4-temporal-leakage-checks, 628d0f2a, 1f24e9e5 and c4-temporal-var-diagnostics. Two Mermaid diagrams distinguish exploratory work from the same-date forecast comparison.

- 947 **PASS** Xác định dữ liệu đầu vào.
- 948 **PASS** Xác định các bước chuẩn bị dữ liệu.
- 949 **PASS** Xác định các phép biến đổi được lựa chọn.
- 950 **PASS** Xác định các bước phân tích và xử lý dị thường.
- 951 **PASS** Xác định các đặc trưng được sử dụng.
- 952 **PASS** Xác định Feature Matrix.
- 953 **PASS** Xác định giao thức dự báo.
- 954 **PASS** Vẽ sơ đồ pipeline cuối cùng.
- 955 **PASS** Giải thích mục đích của từng bước.
- 956 **PASS** Phân biệt các thí nghiệm độc lập với những bước thực sự thuộc pipeline dự báo.

### Rows 960–970

Report 197–201, 231–251. Text 5c67f9bf configuration and c4-text-heldout-evaluation support the E1 pipeline and E2 comparator.

- 960 **PASS** Xác định văn bản đầu vào.
- 961 **PASS** Xác định Normalization Policy.
- 962 **PASS** Xác định Tokenization Strategy.
- 963 **PASS** Xác định Stop Words Policy.
- 964 **PASS** Xác định Morphological Normalization Policy.
- 965 **PASS** Xác định phương pháp biểu diễn truyền thống.
- 966 **PASS** Xác định phương pháp biểu diễn ngữ nghĩa.
- 967 **PASS** Vẽ sơ đồ pipeline truyền thống.
- 968 **PASS** Vẽ sơ đồ pipeline Sentence Transformer.
- 969 **PASS** Trình bày pipeline được đề xuất.
- 970 **PASS** Giải thích mục đích của từng bước.

### Rows 974–978

Report 179–201 and 203–251. Temporal 1f24e9e5 and Text 5c67f9bf/c4-text-heldout-evaluation agree with final workflow selections.

- 974 **PASS** Kiểm tra pipeline nhất quán với Decision Log.
- 975 **PASS** Kiểm tra pipeline nhất quán với kết quả thực nghiệm.
- 976 **PASS** Giải thích những kỹ thuật không được đưa vào pipeline cuối cùng.
- 977 **PASS** Không ép buộc sử dụng tất cả kỹ thuật đã khảo sát.
- 978 **PASS** Phân biệt pipeline nghiên cứu với pipeline áp dụng cuối cùng.

### Rows 982–994

Report 78, 118, 152–173 and 254–260. Temporal af93e9da/1f24e9e5 and Text 0791b596/f4313ed7/55e88ab5/c4-text-heldout-evaluation support trade-offs and limits.

- 982 **PASS** Thảo luận vai trò của EDA trong thiết kế preprocessing.
- 983 **PASS** Thảo luận sự phụ thuộc của phương pháp vào đặc điểm dữ liệu.
- 984 **PASS** Thảo luận điểm chung giữa Time Series và Text Preprocessing.
- 985 **PASS** Thảo luận sự khác biệt giữa hai dạng dữ liệu.
- 986 **PASS** Thảo luận sự đánh đổi giữa bảo toàn thông tin và giảm nhiễu.
- 987 **PASS** Thảo luận sự đánh đổi giữa chất lượng biểu diễn và chi phí tính toán.
- 988 **PASS** Thảo luận sự đánh đổi giữa chất lượng dữ liệu và hiệu năng mô hình.
- 989 **PASS** Thảo luận những trường hợp preprocessing không cải thiện kết quả.
- 990 **PASS** Thảo luận nguy cơ mất thông tin do xử lý quá mức.
- 991 **PASS** Thảo luận vai trò của các chỉ số thống kê.
- 992 **PASS** Thảo luận sự phù hợp của phương pháp Decision-Driven.
- 993 **PASS** Rút ra các bài học có thể áp dụng cho những dataset khác.
- 994 **PASS** Không so sánh trực tiếp các chỉ số không cùng ý nghĩa hoặc thang đo.

### Rows 1000–1005

Report 78 and 262–268. Fixed snapshots, publication timing, inherited Stack Overflow labels, near-duplicate and provenance restrictions.

- 1000 **PASS** Trình bày hạn chế về độ tin cậy của dataset Time Series.
- 1001 **PASS** Trình bày hạn chế về hiệu chỉnh và phương pháp ghi nhận số liệu.
- 1002 **PASS** Trình bày hạn chế của phạm vi thời gian nghiên cứu.
- 1003 **PASS** Trình bày hạn chế của dataset Stack Overflow.
- 1004 **PASS** Trình bày hạn chế của các nhãn chất lượng câu hỏi.
- 1005 **PASS** Trình bày giới hạn về tính đại diện của dataset.

### Rows 1009–1016

Report 34–55, 68, 86, 129, 152–173 and 266–270. Scope of tests, no anomaly ground truth, geometry vs classification and limits of probes.

- 1009 **PASS** Trình bày các giả định của kiểm định thống kê.
- 1010 **PASS** Trình bày hạn chế của cơ chế MCAR nhân tạo.
- 1011 **PASS** Trình bày hạn chế của các kỹ thuật phát hiện dị thường không có nhãn.
- 1012 **PASS** Trình bày hạn chế của Granger Causality.
- 1013 **PASS** Trình bày hạn chế của các phương pháp biểu diễn văn bản.
- 1014 **PASS** Trình bày hạn chế của Cosine Similarity và Silhouette Score.
- 1015 **PASS** Trình bày hạn chế của t-SNE.
- 1016 **PASS** Trình bày hạn chế của các mô hình downstream.

### Rows 1020–1027

Report 5–11, 78, 163–173 and 264–272. One main split per branch, historic valid exposure, small geometry probe, cache timing, limited models, tied inference to data.

- 1020 **PASS** Trình bày hạn chế của cách phân chia dữ liệu.
- 1021 **PASS** Trình bày mức độ độc lập thực tế của các tập đánh giá.
- 1022 **PASS** Trình bày hạn chế của phạm vi cấu hình thực nghiệm.
- 1023 **PASS** Trình bày hạn chế của phương pháp lấy mẫu.
- 1024 **PASS** Trình bày hạn chế của việc đánh giá bằng một số mô hình nhất định.
- 1025 **PASS** Trình bày những giới hạn về tài nguyên tính toán.
- 1026 **PASS** Trình bày giới hạn về khả năng tổng quát hóa.
- 1027 **PASS** Phân biệt kết quả thực nghiệm với các suy luận chưa được kiểm chứng.

### Rows 1031–1040

Report 197–201, 254–260 and 274–278. Temporal af93e9da, cf1f4ad8, 1f24e9e5, c4-temporal-var-diagnostics; Text 5c67f9bf and c4-text-heldout-evaluation.

- 1031 **PASS** Trả lời câu hỏi nghiên cứu tổng quát.
- 1032 **PASS** Trả lời các câu hỏi nghiên cứu Time Series.
- 1033 **PASS** Trả lời các câu hỏi nghiên cứu Text.
- 1034 **PASS** Tổng hợp các phát hiện quan trọng nhất.
- 1035 **PASS** Tổng hợp các quyết định tiền xử lý.
- 1036 **PASS** Tổng hợp tác động của preprocessing.
- 1037 **PASS** Đánh giá mức độ hoàn thành mục tiêu đồ án.
- 1038 **PASS** Rút ra kết luận chung về Data Preprocessing.
- 1039 **PASS** Đề xuất các cải thiện có thể thực hiện nếu phù hợp.
- 1040 **PASS** Không đưa ra kết luận vượt quá bằng chứng thực nghiệm.

### Rows 1044–1057

Report 7, 24–28, 35–39, 150, 154, 264, 272 and 282–295. Current local links resolve, inline method/dataset citations map to the bibliography. Earlier C5 QA verified introduced primary references and official bulletins; current review checked local source and targets.

- 1044 **PASS** Trích dẫn nguồn dataset Time Series.
- 1045 **PASS** Trích dẫn nguồn dataset Text.
- 1046 **PASS** Trích dẫn các tài liệu về kiểm định thống kê.
- 1047 **PASS** Trích dẫn tài liệu về các kỹ thuật chuỗi thời gian.
- 1048 **PASS** Trích dẫn tài liệu về NLP.
- 1049 **PASS** Trích dẫn Word2Vec.
- 1050 **PASS** Trích dẫn Sentence Transformer.
- 1051 **PASS** Trích dẫn pretrained model được sử dụng.
- 1052 **PASS** Trích dẫn các tài liệu kỹ thuật quan trọng.
- 1053 **PASS** Trích dẫn tài liệu thư viện khi cần.
- 1054 **PASS** Kiểm tra tác giả, tiêu đề và thông tin xuất bản.
- 1055 **PASS** Kiểm tra các liên kết tài liệu.
- 1056 **PASS** Thống nhất định dạng trích dẫn.
- 1057 **PASS** Kiểm tra các trích dẫn trong nội dung có mục tương ứng trong References.

### Rows 1061–1074

Report 3–11, 13–173, 175–260 and 262–295; quantitative evidence above, plus the presentation entries below.

- 1061 **PASS** Kiểm tra cấu trúc và trình tự lập luận.
- 1062 **PASS** Kiểm tra báo cáo trả lời các câu hỏi nghiên cứu.
- 1063 **PASS** Kiểm tra báo cáo có phân tích thay vì chỉ mô tả.
- 1064 **PASS** Kiểm tra các bảng so sánh có diễn giải.
- 1065 **PARTIAL** Kiểm tra các kết quả thống kê được diễn giải đúng. Report 53 should say 14 days has the highest power among the three tested periods. The periodogram in 9745e057 includes larger peaks elsewhere.
- 1066 **FAIL** Kiểm tra các nhận định có bằng chứng. Report 84 still says final Text outputs are missing. Report 118 has the marker-count unit defect.
- 1067 **FAIL** Kiểm tra số liệu khớp với notebook. Metric magnitudes match except for the interpretation of the 450/7 unit in report 118. Correct it before checking this broad item.
- 1068 **PARTIAL** Kiểm tra Decision Log khớp với kết quả. Close D3 report 118 and D5 report 191 first. All listed decision scores otherwise match at the reported precision.
- 1069 **PASS** Kiểm tra pipeline khớp với Decision Log.
- 1070 **PASS** Kiểm tra không có kết quả giả lập được trình bày như kết quả thực tế.
- 1071 **PASS** Kiểm tra không có kết luận thiếu căn cứ.
- 1072 **PASS** Loại bỏ phần lý thuyết hoặc code bị sao chép dư thừa từ notebook.
- 1073 **PARTIAL** Rà soát ngôn ngữ và lỗi chính tả. Refresh stale report 84 and correct the D5 wording at 191.
- 1074 **PENDING** Hoàn thiện book/report.md hoặc các chương báo cáo tương ứng. Address the report-source findings and inspect the resulting Book page/diagrams. The existing route JSON contains the prior report source.

## Outcome

Of 277 criteria, 260 pass this review, including 132 formerly open markers. The remaining 17 rows need a source correction, fuller synthesis or verification of the resulting Book. Existing marker count remains 133/277 at the audited hash.

## Addendum for the revised report

[Report](../../../book/report.md) SHA-256 `a8e6f3545a4d5d6d94ca2bf5631412314bd0a1c7f3472c810cb938ebda35feba`. This addendum supersedes the 17 earlier held verdicts for this report revision. Sixteen pass on source and saved-output evidence. Row 1074 remains pending the render-only Book check. The two notebooks and the checklist were read without changes.

- 750 **PASS** Trình bày bảng Residual Variance Ratio. Report 55–59 has a dedicated table for the three residual variance ratios and the 1,624 common days, matching Temporal c_f3573ab95c444d5a945ed976f557d229.
- 760 **PASS** So sánh số lượng và tỷ lệ dị thường. Report 63–69 gives 39/1,630 (2.393%), 33/1,624 (2.032%), and 285/1,630 (17.485%) with denominators by method. Values match Temporal 1351da1c.
- 762 **PASS** Thảo luận các nguyên nhân khả dĩ. Report 69 discusses real variation, aggregation or reporting timing, and possible source error. Temporal 1351da1c and the EDA support treating these as plausible explanations for review.
- 768 **PASS** Giải thích căn cứ lựa chọn lag và rolling windows. Report 73–75 explains the training PACF rule and the predefined week/month/quarter rolling scales. Temporal 628d0f2a and c4-temporal-leakage-checks agree with the design.
- 783 **PASS** Trình bày ma trận kết quả. Report 84–89 lays out source rows and destination columns. The off-diagonal entries agree with Temporal c4-temporal-var-diagnostics and c4-temporal-granger-plot.
- 818 **PASS** Phân tích các trường hợp mất thông tin. Report 141 distinguishes occurrence retention in 80149d79 from the counts of 450 and 7 questions in 0791b596. Each question is counted once and the text scopes the result to unwrapped Body.
- 884 **PASS** Phân tích sự tương tác giữa các kỹ thuật. Report 277 explains the possible dependency between normalization, tokenization and n-grams. It attributes observed score differences to the full bundle and identifies what a crossed ablation would be needed to estimate. Text 5c67f9bf and c4-text-heldout-evaluation support that scope.
- 916 **PASS** D3 — Normalization Policy. Report 141 and 212 preserve the observed marker losses and the N1 selection. Text 0791b596 and c4-text-normalization-selection support the revised explanation.
- 918 **PASS** D5 — Stop Words Policy. Report 214 states when to choose S1 and why S0 won. Text f4313ed7 reports a 0.0045 gain, below the 0.005 threshold, and a vocabulary reduction of about 0.049%.
- 929 **PASS** Mỗi quyết định có bằng chứng hỗ trợ. Report 202–218 retains observed evidence for each decision. The fixes to the D3 marker-loss evidence and D5 criterion resolve the previous exceptions.
- 933 **PASS** Kiểm tra Decision Log nhất quán với notebook. The decision criteria and choices in report 202–218 agree with the notebooks. In particular, D5 now states the condition under which f4313ed7 selects S1.
- 1065 **PASS** Kiểm tra các kết quả thống kê được diễn giải đúng. Report 53 limits the power maximum to the three tested seasonal candidates, matching Temporal 9745e057. Anomaly causes at report 69 are presented as hypotheses; Granger at report 91 retains the residual diagnostic.
- 1066 **PASS** Kiểm tra các nhận định có bằng chứng. Report 107 acknowledges the saved final Text results and keeps clean-run acceptance as a C6 requirement. Report 141 corrects the question counts. Text c4-text-heldout-evaluation, text-heldout-oov and 0791b596 support those claims.
- 1067 **PASS** Kiểm tra số liệu khớp với notebook. Report 55–67 and 84–89 agree with the saved Temporal outputs. The corrected count units in report 141 match 0791b596, and the named TTR/token totals at report 111 match text-word-frequency.
- 1068 **PASS** Kiểm tra Decision Log khớp với kết quả. The choices and reported decision scores in report 202–218 agree with saved results, including N1 versus N0, S0 versus S1 and the E1 selection.
- 1073 **PASS** Rà soát ngôn ngữ và lỗi chính tả. The status in report 107 and the D5 wording in report 214 are current. Report 111 names each class beside its token total, and report 141 distinguishes questions from occurrences.
- 1074 **PENDING** Hoàn thiện book/report.md hoặc các chương báo cáo tương ứng. Report source is ready. The final render-only Book and visual checks of the three added tables and existing diagrams were outside this read-only reassessment.

## Final report render

**1074 PASS. Hoàn thiện book/report.md hoặc các chương báo cáo tương ứng.**

Final report SHA-256 is 4315ec3ec82b7bce697930fcf1a058d4941a8a92c6d245fd67c4dd9f2503962e. The built report JSON records that exact source hash and contains 16 tables and five Mermaid diagrams. The generated HTML contains 16 tables and no KaTeX error markers. I checked the three added tables directly in that HTML. Residual variance ratios remain 4.99%, 5.20%, and 5.95% on 1,624 common dates. Anomaly rates and denominators stay with their respective methods. The Granger matrix preserves the row-source directions and both adjusted p-values.

I viewed the three supplied desktop screenshots. The forecast, selected Text pipeline, and semantic comparator all show their complete nodes and edges. Labels are readable at the captured width and fit inside the content column. MAIN's browser inspection recorded five live SVG diagrams. This review covers the tested desktop display.

- [_Forecast screenshot_](../../../agent_runs/qa/c5-render-desktop-20261203/forecast.png)
- [_Selected Text pipeline screenshot_](../../../agent_runs/qa/c5-render-desktop-20261203/text-selected.png)
- [_Semantic comparator screenshot_](../../../agent_runs/qa/c5-render-desktop-20261203/text-semantic.png)
- [Render-only build log](../../../agent_runs/qa/c5-report-render-20261203.log)

With row 1074 verified, all 277 C.5 criteria have passing evidence for this report revision. This review changed only the QA audit.
