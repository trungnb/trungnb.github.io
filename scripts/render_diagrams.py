"""Renders the portfolio workflow diagrams as static, accessible SVG files.

Each diagram is a top-down flow of stages; a stage holds one or two boxes.
Output goes to images/portfolio/<name>-workflow.svg (English) and
<name>-workflow-vi.svg (Vietnamese). The output is deterministic and needs
no browser or JavaScript, so the pages load no third-party script.

Usage:
    python scripts/render_diagrams.py
"""

import html
import pathlib

_OUT = pathlib.Path(__file__).resolve().parents[1] / 'images' / 'portfolio'
_WIDTH, _MARGIN, _GAP, _COL_GAP = 900, 30, 34, 24
_LINE, _PAD = 20, 14
_STYLES = {
    # kind: (fill, stroke, heading colour, text colour)
    'question': ('#FFFFFF', '#17324D', '#17324D', '#17324D'),
    'method': ('#EDF7F6', '#168B8A', '#0F6E6D', '#17324D'),
    'evidence': ('#17324D', '#17324D', '#A3D9D5', '#FFFFFF'),
    'boundary': ('#FBEFE7', '#D17845', '#9A4E22', '#17324D'),
}

# name -> language -> (title, [stage, ...]); stage = [(kind, [lines]), ...].
# The first line of a box is its heading. Sources: the project READMEs and the
# existing text of each portfolio page.
DIAGRAMS = {
    'perisynth': {
        'en': ('PeriSynth workflow', [
            [('question', ['QUESTION', 'Can locally redrawn alveolar-crest '
                           'regions improve a', '%RBL classifier for severe '
                           'bone loss (>33%)?'])],
            [('method', ['SEGMENTATION', 'U-Net (ONNX): teeth, CEJ, apex, '
                         'crest', 'after dentist correction of DenPAR '
                         'labels'])],
            [('method', ['LABEL', 'A geometric rule places the new crest '
                         'level', 'between CEJ and apex'])],
            [('method', ['REDRAW', 'SPADE cGAN inpainting inside a mask;',
                         'pixels outside the mask must not change'])],
            [('method', ['PER-IMAGE CHECK', 'Independent model M3 re-measures '
                         'the crest shift;', 'at most 3 redraw attempts'])],
            [('method', ['DENTIST REVIEW', 'Images are reviewed before '
                         'export'])],
            [('evidence', ['CURRENT RESULT (Validation, 5 seeds)',
                           'Severe-group %RBL error, B minus A′: −0.09,',
                           '95% CI [−0.88; 0.72]'])],
            [('boundary', ['BOUNDARY', 'Pre-set rule FR-012 not met; '
                           'Testing set held back;', 'edited images are '
                           'not for diagnosis'])],
        ]),
        'vi': ('Quy trình PeriSynth', [
            [('question', ['CÂU HỎI', 'Vẽ lại cục bộ mào xương ổ có giúp '
                           'bộ phân loại %RBL', 'tốt hơn với nhóm tiêu '
                           'xương nặng (>33%)?'])],
            [('method', ['PHÂN ĐOẠN', 'U-Net (ONNX): răng, CEJ, chóp, '
                         'mào xương', 'sau khi bác sĩ sửa nhãn DenPAR'])],
            [('method', ['NHÃN', 'Quy tắc hình học đặt mức mào xương mới',
                         'giữa CEJ và chóp'])],
            [('method', ['VẼ LẠI', 'Inpainting cGAN SPADE trong vùng mặt nạ;',
                         'điểm ảnh ngoài mặt nạ không được đổi'])],
            [('method', ['KIỂM ĐỊNH TỪNG ẢNH', 'Mô hình đo độc lập M3 đo lại '
                         'độ dời mào xương;', 'tối đa 3 lần vẽ lại'])],
            [('method', ['BÁC SĨ DUYỆT', 'Ảnh được duyệt trước khi '
                         'xuất'])],
            [('evidence', ['KẾT QUẢ HIỆN CÓ (Validation, 5 seed)',
                           'Sai số %RBL nhóm nặng, B trừ A′: −0,09,',
                           'KTC 95% [−0,88; 0,72]'])],
            [('boundary', ['GIỚI HẠN', 'Tiêu chí FR-012 chưa đạt; tập '
                           'Testing chưa mở;', 'ảnh đã chỉnh sửa không '
                           'dùng để chẩn đoán'])],
        ]),
    },
    '3d-pipeline': {
        'en': ('3D-to-2D craniofacial pipeline', [
            [('question', ['QUESTION', 'Can segmented craniofacial anatomy '
                           'be reduced to', 'compact multi-view silhouettes '
                           'for exploratory comparison?'])],
            [('method', ['PIPELINE', 'NIfTI → TotalSegmentator',
                         'craniofacial and dental masks'])],
            [('method', ['REPRESENTATION', 'Axial, coronal and sagittal',
                         'maximum projections'])],
            [('method', ['REPEATABILITY', 'Same scan, run 1 vs run 2',
                         'direct Dice / IoU']),
             ('method', ['BETWEEN CASES', 'Person1 vs Person2',
                         'resample / resize → Dice / IoU'])],
            [('evidence', ['SAVED EVIDENCE', 'Near-identical repeat runs;',
                           'smaller saved outputs; faster saved '
                           'comparisons'])],
            [('boundary', ['BOUNDARY', 'No anatomical registration or pose '
                           'normalisation;', 'no identification-accuracy '
                           'validation'])],
        ]),
        'vi': ('Quy trình phân tích sọ mặt 3D-to-2D', [
            [('question', ['CÂU HỎI', 'Giải phẫu sọ mặt đã phân đoạn có '
                           'thể rút gọn', 'thành hình chiếu đa hướng để so '
                           'sánh thăm dò?'])],
            [('method', ['QUY TRÌNH', 'NIfTI → TotalSegmentator',
                         'mask sọ mặt và răng'])],
            [('method', ['BIỂU DIỄN', 'Hình chiếu cực đại theo ba hướng',
                         'axial, coronal và sagittal'])],
            [('method', ['TÍNH LẶP LẠI', 'Cùng một phim, lượt 1 và lượt 2',
                         'Dice / IoU trực tiếp']),
             ('method', ['GIỮA HAI CA', 'Person1 và Person2',
                         'lấy mẫu lại / đổi cỡ → Dice / IoU'])],
            [('evidence', ['KẾT QUẢ ĐÃ LƯU', 'Hai lượt lặp gần như trùng '
                           'nhau;', 'đầu ra đã lưu nhỏ hơn; so sánh đã lưu '
                           'nhanh hơn'])],
            [('boundary', ['GIỚI HẠN', 'Chưa đồng chỉnh giải phẫu hay chuẩn '
                           'hoá tư thế;', 'chưa thẩm định độ chính xác '
                           'nhận dạng'])],
        ]),
    },
    'crown-root': {
        'en': ('Crown–root transition prototype', [
            [('question', ['QUESTION', 'Can an outer-shell intensity profile '
                           'provide', 'a measurable crown–root transition '
                           'proxy?'])],
            [('method', ['PROFILE CONSTRUCTION', 'Tooth mask → outer shell',
                         'principal-axis alignment → affine rotation'])],
            [('method', ['SLICE FEATURES', 'Mean, SD, minimum and maximum',
                         'shell intensity per slice'])],
            [('method', ['HEURISTIC SEARCH', 'Central profile only;',
                         'stable end regions and a bounded transition'])],
            [('evidence', ['SAVED OBSERVATION', '(crown + transition) / root '
                           'extent for 16 teeth', 'per case in two cases; '
                           'anomalous ratios retained'])],
            [('boundary', ['BOUNDARY', 'Intensity-derived proxy, not an '
                           'anatomical CEJ;', 'no manual reference, no '
                           'external validation'])],
        ]),
        'vi': ('Prototype vùng chuyển tiếp thân–chân răng', [
            [('question', ['CÂU HỎI', 'Profile cường độ lớp vỏ ngoài có cho',
                           'một proxy đo được của vùng chuyển tiếp thân–chân '
                           'răng?'])],
            [('method', ['DỰNG PROFILE', 'Mask răng → lớp vỏ ngoài',
                         'căn theo trục chính → xoay affine'])],
            [('method', ['ĐẶC TRƯNG TỪNG LÁT', 'Trung bình, độ lệch chuẩn,',
                         'nhỏ nhất và lớn nhất của cường độ'])],
            [('method', ['TÌM KIẾM HEURISTIC', 'Chỉ phần giữa profile;',
                         'hai đầu ổn định và vùng chuyển tiếp có giới hạn'])],
            [('evidence', ['KẾT QUẢ ĐÃ LƯU', '(thân + chuyển tiếp) / chân '
                           'cho 16 răng', 'mỗi ca, hai ca; giữ cả tỉ số bất '
                           'thường'])],
            [('boundary', ['GIỚI HẠN', 'Proxy từ cường độ, không phải CEJ '
                           'giải phẫu;', 'không có mốc tham chiếu thủ công '
                           'hay thẩm định ngoài'])],
        ]),
    },
    'ctgan': {
        'en': ('ANSUR II synthetic-data benchmark', [
            [('method', ['V1 · ORIGINAL WORK', 'Prepare ANSUR II; CTGAN on 3 '
                         'targets, ctdGAN on', 'Gender and Age group; '
                         'fidelity (SDMetrics) + TRTR/TSTR utility'])],
            [('boundary', ['AI-ASSISTED AUDIT OF V1', 'Age-group feature '
                           'selection before split;', 'unequal generator '
                           'budgets; unscaled LR/SVM;', 'single stochastic '
                           'run'])],
            [('method', ['V2 · REDESIGN', 'Pinned data, 70/30 real split; '
                         'train-only feature', 'selection; matched 150 '
                         'epochs; scaled LR/SVM + dummy'])],
            [('evidence', ['V2 EVIDENCE', '5 seeds with 95% CI; GitHub '
                           'Actions 15/15 jobs;', 'ctdGAN stronger, Gender '
                           'gap narrows'])],
            [('boundary', ['BOUNDARY', 'V1 and V2 not pooled; exact '
                           'duplicates ≠ privacy;', 'no external-validity '
                           'claim'])],
        ]),
        'vi': ('Benchmark dữ liệu tổng hợp ANSUR II', [
            [('method', ['V1 · BẢN GỐC', 'Chuẩn bị ANSUR II; CTGAN trên 3 '
                         'biến đích, ctdGAN trên',
                         'Gender và Age group; fidelity (SDMetrics) + '
                         'tính hữu ích TRTR/TSTR'])],
            [('boundary', ['RÀ SOÁT V1 CÓ HỖ TRỢ AI', 'Chọn đặc trưng cho '
                           'Age group trước khi chia;', 'ngân sách huấn '
                           'luyện không đều; LR/SVM chưa chuẩn hoá;',
                           'chạy một lần'])],
            [('method', ['V2 · THIẾT KẾ LẠI', 'Cố định dữ liệu, chia 70/30; '
                         'chọn đặc trưng', 'chỉ trên tập train; cùng 150 '
                         'epoch; chuẩn hoá LR/SVM + dummy'])],
            [('evidence', ['KẾT QUẢ V2', '5 seed kèm KTC 95%; GitHub Actions '
                           '15/15 job;', 'ctdGAN tốt hơn, khoảng cách '
                           'Gender thu hẹp'])],
            [('boundary', ['GIỚI HẠN', 'Không gộp V1 và V2; bản trùng tuyệt '
                           'đối ≠ quyền riêng tư;', 'không tuyên bố giá trị '
                           'ngoại suy'])],
        ]),
    },
    'osa': {
        'en': ('MSc thesis R workflow', [
            [('method', ['DATA', 'CBCT upper-airway measurements',
                         '11 subjects with and without OSA'])],
            [('method', ['DATA HANDLING', 'R (dplyr, tidyr) in a',
                         'reproducible RMarkdown workflow'])],
            [('method', ['ANALYSIS', 'Two-group and categorical comparisons;',
                         'effect sizes (effsize)'])],
            [('method', ['FIGURES', 'ggplot2 and ggpubr',
                         'publication figures'])],
            [('evidence', ['OUTPUT', 'MSc thesis and a case-series article',
                           'in Vietnam Medical Journal (2025)'])],
            [('boundary', ['BOUNDARY', 'Small case series; patient data and '
                           'code', 'are not public'])],
        ]),
        'vi': ('Quy trình R của luận văn Thạc sĩ', [
            [('method', ['DỮ LIỆU', 'Kích thước đường thở trên đo trên CBCT',
                         '11 người có và không có OSA'])],
            [('method', ['XỬ LÝ DỮ LIỆU', 'R (dplyr, tidyr) trong quy '
                         'trình', 'RMarkdown có thể tái lập'])],
            [('method', ['PHÂN TÍCH', 'So sánh hai nhóm và biến phân loại;',
                         'cỡ hiệu ứng (effsize)'])],
            [('method', ['BIỂU ĐỒ', 'ggplot2 và ggpubr',
                         'hình cho bài báo'])],
            [('evidence', ['ĐẦU RA', 'Luận văn Thạc sĩ và bài báo loạt ca',
                           'trên Tạp chí Y học Việt Nam (2025)'])],
            [('boundary', ['GIỚI HẠN', 'Loạt ca nhỏ; dữ liệu bệnh nhân và '
                           'mã nguồn', 'không công khai'])],
        ]),
    },
    'periapical': {
        'en': ('PeriApicaI review workflow', [
            [('method', ['SET UP', 'Select technique, receptor',
                         'and target tooth'])],
            [('method', ['VALIDITY GATE', 'Upload a periapical radiograph;',
                         'pre-flight checks; then run either workflow'])],
            [('method', ['TECHNICAL QUALITY', '11 acquisition-error classes']),
             ('method', ['CANDIDATE PATHOLOGY', 'Polygon overlays'])],
            [('method', ['HUMAN REVIEW', 'Edit or add findings; inspect',
                         'model provenance'])],
            [('evidence', ['RECORD', 'Reviewed assessment saved;',
                           'audit export where supported'])],
            [('boundary', ['BOUNDARY', 'Experimental educational prototype;',
                           'not clinically validated, not a medical '
                           'device'])],
        ]),
        'vi': ('Quy trình rà soát của PeriApicaI', [
            [('method', ['THIẾT LẬP', 'Chọn kỹ thuật, loại bộ nhận ảnh',
                         'và răng cần chụp'])],
            [('method', ['CỔNG HỢP LỆ', 'Tải ảnh cận chóp lên; kiểm tra '
                         'trước;', 'rồi chạy một trong hai quy trình'])],
            [('method', ['CHẤT LƯỢNG KỸ THUẬT', '11 nhóm lỗi chụp']),
             ('method', ['BỆNH LÝ NGHI NGỜ', 'Vùng đánh dấu đa giác'])],
            [('method', ['NGƯỜI RÀ SOÁT', 'Sửa hoặc thêm kết quả; xem',
                         'nguồn gốc mô hình'])],
            [('evidence', ['LƯU HỒ SƠ', 'Lưu bản đánh giá đã rà soát;',
                           'xuất audit khi được hỗ trợ'])],
            [('boundary', ['GIỚI HẠN', 'Prototype giáo dục thử nghiệm;',
                           'chưa thẩm định lâm sàng, không phải thiết bị y '
                           'tế'])],
        ]),
    },
}


def _box_height(lines):
    return 2 * _PAD + len(lines) * _LINE


def _box(x, y, width, kind, lines):
    """Returns the SVG elements of one box."""
    fill, stroke, head, body = _STYLES[kind]
    parts = [f'<rect x="{x}" y="{y}" width="{width}" '
             f'height="{_box_height(lines)}" rx="8" fill="{fill}" '
             f'stroke="{stroke}" stroke-width="1.5"/>']
    centre = x + width // 2
    for index, line in enumerate(lines):
        baseline = y + _PAD + (index + 1) * _LINE - 5
        weight = ' font-weight="700"' if index == 0 else ''
        colour = head if index == 0 else body
        size = 13 if index == 0 else 15
        parts.append(f'<text x="{centre}" y="{baseline}" '
                     f'text-anchor="middle" font-size="{size}" '
                     f'fill="{colour}"{weight}>{html.escape(line)}</text>')
    return parts


def _arrow(x, y_from, y_to):
    return (f'<line x1="{x}" y1="{y_from}" x2="{x}" y2="{y_to - 7}" '
            f'stroke="#17324D" stroke-width="1.6"/>'
            f'<path d="M{x - 6},{y_to - 9} L{x},{y_to} L{x + 6},{y_to - 9} '
            f'Z" fill="#17324D"/>')


def render(title, stages):
    """Returns an accessible SVG document for one diagram."""
    inner = _WIDTH - 2 * _MARGIN
    body, y = [], _MARGIN
    previous_centres = [_WIDTH // 2]
    for stage in stages:
        count = len(stage)
        width = (inner - _COL_GAP * (count - 1)) // count
        centres = [_MARGIN + i * (width + _COL_GAP) + width // 2
                   for i in range(count)]
        if y > _MARGIN:
            for source in previous_centres:
                for target in centres:
                    if count == 1 or len(previous_centres) == 1:
                        body.append(_arrow(target if count > 1 else source,
                                           y - _GAP, y))
                    elif source == target:
                        body.append(_arrow(target, y - _GAP, y))
        for index, (kind, lines) in enumerate(stage):
            body += _box(_MARGIN + index * (width + _COL_GAP), y, width, kind,
                         lines)
        y += max(_box_height(lines) for _, lines in stage) + _GAP
        previous_centres = centres
    height = y - _GAP + _MARGIN
    description = ' → '.join(' / '.join(lines[0] for _, lines in stage)
                             for stage in stages)
    head = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{_WIDTH}" '
        f'height="{height}" viewBox="0 0 {_WIDTH} {height}" role="img" '
        f'aria-labelledby="t d">',
        f'<title id="t">{html.escape(title)}</title>',
        f'<desc id="d">{html.escape(description)}</desc>',
        '<style>text{font-family:Arial,Helvetica,sans-serif}</style>',
        f'<rect width="{_WIDTH}" height="{height}" fill="#FFFFFF"/>',
    ]
    return '\n'.join(head + body + ['</svg>']) + '\n'


def main():
    _OUT.mkdir(parents=True, exist_ok=True)
    for name, languages in DIAGRAMS.items():
        for language, (title, stages) in languages.items():
            suffix = '' if language == 'en' else '-vi'
            path = _OUT / f'{name}-workflow{suffix}.svg'
            path.write_text(render(title, stages), encoding='utf-8')


if __name__ == '__main__':
    main()
