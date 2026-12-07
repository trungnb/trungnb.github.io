---
title: "Luận văn Thạc sĩ: Phân tích Kích thước Đường thở trên Bệnh nhân OSA (R)"
excerpt: "Luồng phân tích R có tính tái lập để so sánh nhóm và tạo hình bài báo từ số đo đường thở trên CBCT ở người có OSA."
collection: portfolio
translation_key: portfolio-5-osa-airway-statistics
date: 2025-09-09
lang: vi
permalink: /vi/portfolio/portfolio-5-osa-airway-statistics/
---
**Công nghệ sử dụng:** R, RMarkdown, `dplyr`, `tidyr`, `ggplot2`, `ggpubr`, `effsize`  
**Bài báo liên quan:** *Kích thước đường thở trên phim CBCT ở người Việt có và không có hội chứng ngưng thở khi ngủ: Báo cáo hàng loạt ca* (Tạp chí Y học Việt Nam, 2025)  
**Mã nguồn và dữ liệu:** không công khai vì phân tích dùng dữ liệu bệnh nhân.

## Tổng quan
Luồng R có tính tái lập cho luận văn Thạc sĩ và bài báo *Tạp chí Y học Việt Nam* về hình thái đường thở trên CBCT ở loạt ca 11 người Việt có và không có OSA.

<figure>
  <a href="/images/portfolio/osa-workflow-vi.svg"><img src="/images/portfolio/osa-workflow-vi.svg" alt="Quy trình R của luận văn Thạc sĩ: Dữ liệu → Xử lý dữ liệu → Phân tích → Biểu đồ → Đầu ra → Giới hạn." width="900" height="758" loading="lazy"></a>
  <figcaption>Quy trình và giới hạn bằng chứng. Nguồn: trang này và bài báo liên quan; sơ đồ tạo bằng <code>scripts/render_diagrams.py</code> trong repo của trang web. Bấm vào hình để xem cỡ đầy đủ.</figcaption>
</figure>

## Cách tiếp cận
* Làm sạch dữ liệu CBCT, thực hiện các so sánh hai nhóm và biến phân loại, đồng thời khảo sát kích thước hiệu ứng trong loạt ca nhỏ.
* Tạo hình cho bài báo bằng `ggplot2` và `ggpubr`; mọi mở rộng trích xuất 3D bằng Python cần được kiểm chứng.
