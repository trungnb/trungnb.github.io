---
title: "Benchmark Dữ liệu Tổng hợp ANSUR II với CTGAN & ctdGAN"
excerpt: "Benchmark ANSUR II hai giai đoạn: thử nghiệm fidelity–utility ban đầu và bản thiết kế phương pháp được cải tiến với hỗ trợ AI."
collection: portfolio
translation_key: portfolio-3-ctgan
date: 2026-06-15
lang: vi
permalink: /vi/portfolio/portfolio-3-ctgan/
---
**Kho lưu trữ dự án (GitHub):** [ANSUR-II-CTGAN-Benchmark](https://github.com/trungnb/ANSUR-II-CTGAN-Benchmark)  
**Công nghệ sử dụng:** Python, CTGAN, ctdGAN, SDMetrics, Scikit-Learn, XGBoost, GitHub Actions  

## Tổng quan
Dự án hai giai đoạn trên bộ dữ liệu nhân trắc học ANSUR II (n=6.068). V1 gồm các thử nghiệm ban đầu của tôi kết hợp độ tương đồng thống kê với tính hữu ích dự đoán; V2 là bản thiết kế lại có hỗ trợ AI, tập trung vào so sánh công bằng hơn, khả năng tái lập và benchmark nhiều seed.

<figure>
  <a href="/images/portfolio/ctgan-workflow-vi.svg"><img src="/images/portfolio/ctgan-workflow-vi.svg" alt="Benchmark dữ liệu tổng hợp ANSUR II: V1 · bản gốc → Rà soát V1 có hỗ trợ AI → V2 · thiết kế lại → Kết quả V2 → Giới hạn." width="900" height="656" loading="lazy"></a>
  <figcaption>Quy trình và giới hạn bằng chứng. Nguồn: <a href="https://github.com/trungnb/ANSUR-II-CTGAN-Benchmark">README của repo</a>; sơ đồ tạo bằng <code>scripts/render_diagrams.py</code> trong repo của trang web. Bấm vào hình để xem cỡ đầy đủ.</figcaption>
</figure>

## Cách tiếp cận
* Đánh giá CTGAN và ctdGAN bằng các chỉ số chất lượng phân phối cùng TRTR/TSTR trên nhiều mô hình hạ nguồn và biến đích.
* Thiết kế lại benchmark với chia dữ liệu thực cố định, chọn đặc trưng chỉ trên tập huấn luyện, cấu hình generator tương ứng, năm seed, khoảng tin cậy, baseline và GitHub Actions; đây là benchmark nhân trắc học, không phải nghiên cứu lâm sàng hay thẩm định riêng tư.

## Hình kết quả đã lưu

<figure>
  <a href="/images/portfolio/ctgan-results.png"><img src="/images/portfolio/ctgan-results.png" alt="Biểu đồ cột điểm chất lượng SDMetrics của năm lần chạy V1 và bản đồ nhiệt macro-F1 (huấn luyện trên dữ liệu tổng hợp, kiểm tra trên dữ liệu thật) cho bốn bộ phân loại." width="2186" height="1000" loading="lazy"></a>
  <figcaption>Tạo lại từ các bảng kết quả đã lưu bằng <code>scripts/render_figures.py</code> trong repo dự án; không chạy lại phân tích. Chữ trong hình là tiếng Anh. Hình thể hiện các lần chạy đơn V1 ban đầu với cấu hình generator khác nhau; bản thiết kế lại V2 thu hẹp khoảng cách ở Gender.</figcaption>
</figure>
