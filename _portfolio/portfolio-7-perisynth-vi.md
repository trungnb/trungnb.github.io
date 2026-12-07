---
title: "PeriSynth: Vẽ lại mào xương ổ có nhãn trên ảnh X-quang cận chóp"
excerpt: "Dự án nhóm vẽ lại mào xương ổ trên ảnh X-quang cận chóp thật, kèm nhãn hình học và kiểm định từng ảnh, để bổ sung ca tiêu xương nặng cho bộ phân loại."
collection: portfolio
translation_key: portfolio-7-perisynth
date: 2026-11-07
lang: vi
permalink: /vi/portfolio/portfolio-7-perisynth/
---
**Đường dẫn dự án:** [https://c5-app-t141.perisynth.io.vn](https://c5-app-t141.perisynth.io.vn) (cần đăng nhập)  
**Dự án:** dự án nhóm 3 người, AI20K Build Phase, Chương trình Đào tạo Nhân tài AI Thực chiến, Khóa V; 11/2026–nay  
**Công cụ:** Python, PyTorch, ONNX Runtime, FastAPI, Next.js, Google Cloud Run  

## Tổng quan
Ca tiêu xương nặng (%RBL > 33%) là nhóm ít nhất trong dữ liệu ảnh cận chóp có nhãn. PeriSynth tìm hiểu liệu vùng mào xương ổ được vẽ lại cục bộ trên ảnh thật, mỗi ảnh kèm nhãn hình học và kiểm định riêng, có giúp bộ phân loại %RBL làm tốt hơn với nhóm này hay không. Ảnh đã chỉnh sửa không dùng để chẩn đoán.

<figure>
  <a href="/images/portfolio/perisynth-workflow-vi.svg"><img src="/images/portfolio/perisynth-workflow-vi.svg" alt="Quy trình PeriSynth: Câu hỏi → Phân đoạn → Nhãn → Vẽ lại → Kiểm định từng ảnh → Bác sĩ duyệt → Kết quả hiện có (validation, 5 seed) → Giới hạn." width="900" height="982" loading="lazy"></a>
  <figcaption>Quy trình và giới hạn bằng chứng. Nguồn: trang này; sơ đồ tạo bằng <code>scripts/render_diagrams.py</code> trong repo của trang web. Bấm vào hình để xem cỡ đầy đủ.</figcaption>
</figure>

## Cách tiếp cận
* Phân đoạn răng, CEJ, chóp và mào xương bằng U-Net (ONNX), sau khi bác sĩ sửa nhãn DenPAR.
* Đặt mức mào xương mới giữa CEJ và chóp theo quy tắc hình học; vị trí này chính là nhãn.
* Vẽ lại vùng mào bằng cGAN SPADE trong vùng mặt nạ; điểm ảnh ngoài mặt nạ không được thay đổi.
* Một mô hình đo độc lập (M3) đo lại độ dời mào xương trên từng ảnh, tối đa ba lần vẽ lại; bác sĩ duyệt ảnh trước khi xuất.

## Vai trò của mình
Mình xây dựng quy tắc lâm sàng để vẽ lại mào xương ổ, sửa nhãn dữ liệu DenPAR và duyệt mẫu ảnh đầu ra.

## Kết quả hiện có
Benchmark bộ phân loại trên tập Validation của DenPAR (5 seed; tập Testing chưa mở): sai số %RBL ở nhóm tiêu xương nặng của nhánh B (thêm ảnh cGAN) trừ nhánh A′ (nhân bản ảnh thật) là −0,09, KTC 95% [−0,88; 0,72]. Tiêu chí thành công đặt trước (FR-012) chưa đạt, nên kết quả hiện có chưa chứng minh ảnh vẽ lại có ích hơn nhân bản ảnh thật. Ứng dụng chưa được thử nghiệm với người dùng thật.
