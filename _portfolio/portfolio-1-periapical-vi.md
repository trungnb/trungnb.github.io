---
title: "PeriApicaI: Prototype AI cho Chẩn đoán Hình ảnh Nha khoa"
excerpt: "Prototype web thử nghiệm dùng các mô hình Gemini đa phương thức để hỗ trợ rà soát hình ảnh cận chóp."
collection: portfolio
translation_key: portfolio-1-periapical
date: 2026-08-01
lang: vi
permalink: /vi/portfolio/portfolio-1-periapical/
---
**Đường dẫn dự án:** [https://periapical.ai.studio](https://periapical.ai.studio)  
**Kho lưu trữ dự án (GitHub):** [PeriApicaI](https://github.com/trungnb/PeriApicaI)  
**Thời gian:** 08–10/2026; tạm dừng phát triển từ 10/2026  
**Công cụ:** Google Gemini API (LLM đa phương thức); quy trình, prompt và logic rà soát do mình thiết kế; mã nguồn viết với sự hỗ trợ của AI  

## Tổng quan
**PeriApicaI** là prototype phục vụ đào tạo, thử nghiệm phản hồi có hỗ trợ AI cho hình ảnh cận chóp. Mình thiết kế quy trình, prompt và logic rà soát; mã nguồn viết với sự hỗ trợ của AI. Kết quả chỉ có tính tham khảo; dự án chưa được thẩm định lâm sàng và không phải thiết bị y tế.

## Chứng nhận

**Đạt hạng Bạc (Top 500) tại chương trình AI Riser Vietnam 2026 với dự án PeriApicaI.** [Chứng nhận hoàn thành chương trình](/files/AI_Riser_Vietnam_2026_Top_500_Nguyen_Bao_Trung.pdf) cấp cho Nguyễn Bảo Trung.

<figure>
  <a href="/images/portfolio/periapical-workflow-vi.svg"><img src="/images/portfolio/periapical-workflow-vi.svg" alt="Quy trình rà soát của PeriApicaI: Thiết lập → Cổng hợp lệ → Chất lượng kỹ thuật / Bệnh lý nghi ngờ → Người rà soát → Lưu hồ sơ → Giới hạn." width="900" height="738" loading="lazy"></a>
  <figcaption>Quy trình và giới hạn bằng chứng. Nguồn: <a href="https://github.com/trungnb/PeriApicaI">README của repo</a>; sơ đồ tạo bằng <code>scripts/render_diagrams.py</code> trong repo của trang web. Bấm vào hình để xem cỡ đầy đủ.</figcaption>
</figure>

## Cách tiếp cận

* Hỗ trợ đánh giá chất lượng kỹ thuật và các vùng bệnh lý nghi ngờ; suy luận Gemini một hoặc hai mô hình lưu provenance, với consensus tổng hợp ở chế độ hai mô hình.
* Dùng schema có cấu trúc và trạng thái rà soát của con người để tách đầu ra mô hình khỏi quyết định tiếp theo.

Mọi kết luận về hiệu năng hoặc ứng dụng lâm sàng cần được đánh giá trên dữ liệu có quản trị phù hợp, gán nhãn và rà soát độc lập.
