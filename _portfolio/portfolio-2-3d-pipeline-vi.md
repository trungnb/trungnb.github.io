---
title: "Prototype Phân tích Hình dạng Sọ mặt 3D-to-2D"
excerpt: "Proof-of-concept trên hai CBCT, khảo sát hình chiếu sọ mặt đa hướng gọn nhẹ cho quy trình định danh pháp y tiềm năng."
collection: portfolio
translation_key: portfolio-2-3d-pipeline
date: 2026-07-17
lang: vi
permalink: /vi/portfolio/portfolio-2-3d-pipeline/
---
**Kho lưu trữ dự án (GitHub):** [3D-Craniofacial-Pipeline](https://github.com/trungnb/3D-Craniofacial-Pipeline)  
**Công nghệ sử dụng:** Python, TotalSegmentator, NiBabel, NumPy, Pandas  

## Tổng quan
Proof-of-concept trên hai CBCT, so sánh các hình chiếu 2D gọn nhẹ của cấu trúc sọ mặt đã phân vùng với mask 3D tương ứng. Các lần chạy đã lưu khảo sát tính lặp lại tính toán trên cùng scan, thời gian so sánh, dung lượng đầu ra và độ chồng lấp giữa hai ca.

<figure>
  <a href="/images/portfolio/3d-pipeline-workflow-vi.svg"><img src="/images/portfolio/3d-pipeline-workflow-vi.svg" alt="Quy trình phân tích sọ mặt 3D-to-2D: Câu hỏi → Quy trình → Biểu diễn → Tính lặp lại / Giữa hai ca → Kết quả đã lưu → Giới hạn." width="900" height="758" loading="lazy"></a>
  <figcaption>Quy trình và giới hạn bằng chứng. Nguồn: <a href="https://github.com/trungnb/3D-Craniofacial-Pipeline">README của repo</a>; sơ đồ tạo bằng <code>scripts/render_diagrams.py</code> trong repo của trang web. Bấm vào hình để xem cỡ đầy đủ.</figcaption>
</figure>

## Cách tiếp cận
* Phân vùng cấu trúc sọ mặt và tạo hình chiếu cực đại theo ba trục axial, coronal và sagittal, sau đó so sánh đầu ra 2D với 3D bằng thời gian, dung lượng, Dice và IoU.
* Các hình chiếu lặp lại từ cùng một scan có độ nhất quán cao và phép so sánh 2D đã lưu có chi phí thấp hơn; với chỉ hai ca, kết quả chưa chứng minh độ chính xác định danh hay giá trị lâm sàng.

## Hình kết quả đã lưu

<figure>
  <a href="/images/portfolio/3d-pipeline-results.svg"><img src="/images/portfolio/3d-pipeline-results.svg" alt="Biểu đồ cột: thời gian so sánh và Dice, IoU của hình chiếu cho hai lần lặp trên cùng phim và một so sánh giữa hai ca, cùng dung lượng đầu ra đã lưu của lượt 1 cho mỗi ca." width="1200" height="690" loading="lazy"></a>
  <figcaption>Tạo lại từ các bảng kết quả đã lưu bằng <code>scripts/render_figures.py</code> trong repo dự án; không chạy lại phân tích. Chữ trong hình là tiếng Anh.</figcaption>
</figure>
