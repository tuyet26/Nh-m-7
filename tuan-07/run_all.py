"""
================================================================================
CHƯƠNG TRÌNH ĐIỀU HÀNH TỔNG HỢP & XUẤT BÁO CÁO KIỂM THỬ TUẦN 7
Chủ đề: CHỜ ĐÚNG LÚC (WAITS) & CHỨC NĂNG 2 (Web & Mobile)
Nhánh: week-07
================================================================================
- Điều phối thực thi 19 Test Cases từ Thành viên 1 đến Thành viên 5.
- Hỗ trợ chạy riêng Thành viên 1 (theo đúng yêu cầu trong ảnh giao việc).
- Tự động xuất báo cáo HTML giao diện hiện đại & báo cáo Markdown.
================================================================================
"""
import os
import sys
import time
from datetime import datetime

# UTF-8 stdout fix on Windows
if sys.stdout.encoding and sys.stdout.encoding.lower() != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

from selenium_helper import get_driver

import thanh_vien_1
import thanh_vien_2
import thanh_vien_3
import thanh_vien_4
import thanh_vien_5


def generate_html_report(results, report_path, title, subtitle, member_name=None):
    """Tạo báo cáo HTML hiện đại, chuyên nghiệp với Dashboard thống kê và ảnh minh chứng phóng to."""
    total = len(results)
    passed = sum(1 for r in results if r.get("status") == "PASS")
    failed = total - passed
    pass_percent = round((passed / total * 100), 1) if total > 0 else 0

    rows_html = ""
    for idx, r in enumerate(results, 1):
        status_badge = '<span class="badge badge-pass">✅ PASS</span>' if r.get("status") == "PASS" else '<span class="badge badge-fail">❌ FAIL</span>'
        img_html = ""
        img_path = r.get("image", "")
        if img_path and img_path.lower().endswith(".png"):
            img_html = f'<a href="{img_path}" target="_blank" class="img-preview-btn">🔍 Xem ảnh ({os.path.basename(img_path)})</a>'
        else:
            img_html = f'<span class="text-muted">{img_path}</span>'

        member_col = f"<td>{r.get('member', member_name or '')}</td>" if "member" in r or member_name else ""

        rows_html += f"""
        <tr>
            <td class="text-center">{idx}</td>
            <td class="font-bold">{r.get('id', '')}</td>
            {member_col}
            <td>{r.get('name', '')}</td>
            <td><code>{r.get('condition', '')}</code></td>
            <td class="text-center">{status_badge}</td>
            <td>{r.get('note', '')}</td>
            <td class="text-center">{img_html}</td>
        </tr>
        """

    member_header = "<th>Thành viên</th>" if any("member" in r for r in results) or member_name else ""

    html_content = f"""<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
    <style>
        :root {{
            --primary: #4f46e5;
            --primary-light: #e0e7ff;
            --success: #10b981;
            --success-light: #d1fae5;
            --danger: #ef4444;
            --bg-dark: #0f172a;
            --bg-card: #1e293b;
            --text-main: #f8fafc;
            --text-sub: #94a3b8;
            --border: #334155;
        }}
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: 'Inter', sans-serif;
            background: linear-gradient(135deg, #0b0f19 0%, #1e1b4b 100%);
            color: var(--text-main);
            min-height: 100vh;
            padding: 40px 20px;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}
        header {{
            background: rgba(30, 41, 59, 0.7);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
        }}
        h1 {{
            font-size: 28px;
            font-weight: 800;
            background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 8px;
        }}
        .subtitle {{
            color: var(--text-sub);
            font-size: 15px;
        }}
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        .stat-card {{
            background: rgba(30, 41, 59, 0.8);
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 20px;
            display: flex;
            flex-direction: column;
            gap: 8px;
        }}
        .stat-card .label {{
            font-size: 13px;
            color: var(--text-sub);
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}
        .stat-card .value {{
            font-size: 32px;
            font-weight: 800;
        }}
        .val-total {{ color: #38bdf8; }}
        .val-pass {{ color: #34d399; }}
        .val-rate {{ color: #a78bfa; }}
        .table-card {{
            background: rgba(30, 41, 59, 0.8);
            border: 1px solid var(--border);
            border-radius: 16px;
            overflow: hidden;
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
        }}
        .table-card-header {{
            padding: 20px 25px;
            border-bottom: 1px solid var(--border);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        .table-card-header h2 {{
            font-size: 18px;
            font-weight: 700;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 14px;
            text-align: left;
        }}
        th {{
            background: rgba(15, 23, 42, 0.6);
            color: var(--text-sub);
            font-weight: 600;
            padding: 14px 18px;
            border-bottom: 1px solid var(--border);
        }}
        td {{
            padding: 14px 18px;
            border-bottom: 1px solid rgba(51, 65, 85, 0.4);
            vertical-align: middle;
        }}
        tr:hover td {{
            background: rgba(255, 255, 255, 0.03);
        }}
        .badge {{
            display: inline-block;
            padding: 4px 10px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 700;
        }}
        .badge-pass {{
            background: rgba(16, 185, 129, 0.15);
            color: #34d399;
            border: 1px solid rgba(16, 185, 129, 0.3);
        }}
        .badge-fail {{
            background: rgba(239, 68, 68, 0.15);
            color: #f87171;
            border: 1px solid rgba(239, 68, 68, 0.3);
        }}
        code {{
            font-family: 'JetBrains Mono', monospace;
            background: rgba(0, 0, 0, 0.3);
            color: #f472b6;
            padding: 2px 6px;
            border-radius: 4px;
            font-size: 12px;
        }}
        .img-preview-btn {{
            color: #38bdf8;
            text-decoration: none;
            font-weight: 600;
            font-size: 12px;
            display: inline-block;
            padding: 4px 10px;
            border-radius: 6px;
            background: rgba(56, 189, 248, 0.1);
            border: 1px solid rgba(56, 189, 248, 0.2);
            transition: all 0.2s;
        }}
        .img-preview-btn:hover {{
            background: rgba(56, 189, 248, 0.25);
            color: #ffffff;
        }}
        .text-center {{ text-align: center; }}
        .font-bold {{ font-weight: 700; }}
        .text-muted {{ color: var(--text-sub); }}
        footer {{
            margin-top: 30px;
            text-align: center;
            color: var(--text-sub);
            font-size: 13px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>{title}</h1>
            <p class="subtitle">{subtitle} | Thời gian: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}</p>
        </header>

        <div class="stats-grid">
            <div class="stat-card">
                <span class="label">Tổng Test Cases</span>
                <span class="value val-total">{total}</span>
            </div>
            <div class="stat-card">
                <span class="label">Kiểm thử thành công</span>
                <span class="value val-pass">{passed}</span>
            </div>
            <div class="stat-card">
                <span class="label">Tỷ lệ PASS</span>
                <span class="value val-rate">{pass_percent}%</span>
            </div>
        </div>

        <div class="table-card">
            <div class="table-card-header">
                <h2>Bảng Kết Quả Chi Tiết Từng Kịch Bản</h2>
            </div>
            <table>
                <thead>
                    <tr>
                        <th class="text-center" style="width: 50px;">STT</th>
                        <th style="width: 90px;">Mã TC</th>
                        {member_header}
                        <th>Tên Test Case</th>
                        <th>Điều kiện kiểm tra</th>
                        <th class="text-center" style="width: 100px;">Trạng thái</th>
                        <th>Ghi chú kết quả</th>
                        <th class="text-center" style="width: 180px;">Minh chứng</th>
                    </tr>
                </thead>
                <tbody>
                    {rows_html}
                </tbody>
            </table>
        </div>

        <footer>
            <p>Báo cáo tự động được tạo bởi hệ thống Selenium Automation Testing - Tuần 7 (Week-07)</p>
        </footer>
    </div>
</body>
</html>
"""
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"📄 Đã xuất báo cáo HTML: {report_path}")


def generate_markdown_report(results, report_path, title, subtitle, member_name=None):
    """Tạo báo cáo định dạng Markdown."""
    total = len(results)
    passed = sum(1 for r in results if r.get("status") == "PASS")
    pass_percent = round((passed / total * 100), 1) if total > 0 else 0

    lines = [
        f"# {title}",
        f"**{subtitle}**  ",
        f"- Thời gian thực hiện: `{datetime.now().strftime('%d/%m/%Y %H:%M:%S')}`",
        f"- Tổng số Test Cases: **{total}**",
        f"- Số ca ĐẠT (PASS): **{passed}** ({pass_percent}%)",
        "",
        "## Bảng chi tiết kết quả kiểm thử",
        ""
    ]

    has_member = any("member" in r for r in results) or member_name
    if has_member:
        lines.append("| STT | Mã TC | Thành viên | Tên Test Case | Điều kiện chờ | Trạng thái | Ghi chú & Minh chứng |")
        lines.append("|:---:|:---:|:---|:---|:---|:---:|:---|")
    else:
        lines.append("| STT | Mã TC | Tên Test Case | Điều kiện chờ | Trạng thái | Ghi chú & Minh chứng |")
        lines.append("|:---:|:---:|:---|:---|:---:|:---|")

    for idx, r in enumerate(results, 1):
        status_str = "**✅ PASS**" if r.get("status") == "PASS" else "**❌ FAIL**"
        img_str = f"Ảnh: `{r.get('image', '')}`" if r.get("image") else "N/A"
        member_col = f" {r.get('member', member_name or '')} |" if has_member else ""
        lines.append(f"| {idx} | {r.get('id', '')} |{member_col} {r.get('name', '')} | `{r.get('condition', '')}` | {status_str} | {r.get('note', '')}<br>{img_str} |")

    lines.append("")
    lines.append("---")
    lines.append("*Báo cáo khởi tạo tự động bởi `run_all.py`*")

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"📄 Đã xuất báo cáo Markdown: {report_path}")


def run_single_member_1(headless=True):
    """Chạy riêng bài làm của Thành viên 1 và xuất báo cáo riêng."""
    print("\n" + "=" * 80)
    print("▶ CHẠY RIÊNG BÀI LÀM CỦA THÀNH VIÊN 1 (ĐỖ ĐÌNH VIỆT - TC01 - TC03)")
    print("=" * 80)
    tv1_res = thanh_vien_1.run_tests(keep_open=False, headless=headless)
    
    # Xuất báo cáo riêng cho Thành viên 1
    base_dir = os.path.dirname(os.path.abspath(__file__))
    html_path = os.path.join(base_dir, "BAO_CAO_THANH_VIEN_1.html")
    md_path = os.path.join(base_dir, "BAO_CAO_THANH_VIEN_1.md")
    generate_html_report(
        tv1_res,
        html_path,
        "BÁO CÁO KIỂM THỬ TỰ ĐỘNG - THÀNH VIÊN 1: EXPLICIT WAIT CƠ BẢN",
        "Người thực hiện: Đỗ Đình Việt | Trang: Dynamic Controls (/dynamic_controls)",
        member_name="Đỗ Đình Việt"
    )
    generate_markdown_report(
        tv1_res,
        md_path,
        "BÁO CÁO KIỂM THỬ TỰ ĐỘNG - THÀNH VIÊN 1: EXPLICIT WAIT CƠ BẢN",
        "Người thực hiện: Đỗ Đình Việt | Trang: Dynamic Controls (/dynamic_controls)",
        member_name="Đỗ Đình Việt"
    )
    return tv1_res


def run_all_members(headless=True):
    """Chạy toàn bộ 5 thành viên (19 Test Cases) và xuất báo cáo tổng hợp."""
    print("\n" + "=" * 85)
    print("🚀 BẮT ĐẦU CHẠY KIỂM THỬ TỔNG HỢP TOÀN NHÓM (19 TEST CASES) - TUẦN 7")
    print("   Chủ đề: CHỜ ĐÚNG LÚC (WAITS) & CHỨC NĂNG 2")
    print("=" * 85)

    all_results = []

    # TV1
    tv1_res = thanh_vien_1.run_tests(keep_open=False, headless=headless)
    for r in tv1_res:
        r["member"] = "Thành viên 1 (Việt)"
    all_results.extend(tv1_res)

    # TV2
    tv2_res = thanh_vien_2.run_tests(keep_open=False, headless=headless)
    for r in tv2_res:
        r["member"] = "Thành viên 2 (Nam)"
    all_results.extend(tv2_res)

    # TV3
    tv3_res = thanh_vien_3.run_tests(keep_open=False, headless=headless)
    for r in tv3_res:
        r["member"] = "Thành viên 3 (Tuấn)"
    all_results.extend(tv3_res)

    # TV4
    tv4_res = thanh_vien_4.run_tests(keep_open=False, headless=headless)
    for r in tv4_res:
        r["member"] = "Thành viên 4 (Tuyết)"
    all_results.extend(tv4_res)

    # TV5
    tv5_res = thanh_vien_5.run_tests(keep_open=False, headless=headless)
    for r in tv5_res:
        r["member"] = "Thành viên 5 (Hiếu)"
    all_results.extend(tv5_res)

    # Xuất báo cáo tổng hợp
    base_dir = os.path.dirname(os.path.abspath(__file__))
    html_all = os.path.join(base_dir, "BAO_CAO_TONG_HOP_TUAN_7.html")
    md_all = os.path.join(base_dir, "BAO_CAO_TONG_HOP_TUAN_7.md")

    generate_html_report(
        all_results,
        html_all,
        "BÁO CÁO TỔNG HỢP KIỂM THỬ TỰ ĐỘNG TUẦN 7: WAITS & CHỨC NĂNG 2",
        "Toàn bộ 19 Test Cases của 5 Thành viên nhóm | Nhánh week-07"
    )
    generate_markdown_report(
        all_results,
        md_all,
        "BÁO CÁO TỔNG HỢP KIỂM THỬ TỰ ĐỘNG TUẦN 7: WAITS & CHỨC NĂNG 2",
        "Toàn bộ 19 Test Cases của 5 Thành viên nhóm | Nhánh week-07"
    )

    # Xuất báo cáo riêng cho Thành viên 1 luôn để sẵn sàng nộp
    html_tv1 = os.path.join(base_dir, "BAO_CAO_THANH_VIEN_1.html")
    md_tv1 = os.path.join(base_dir, "BAO_CAO_THANH_VIEN_1.md")
    generate_html_report(
        tv1_res,
        html_tv1,
        "BÁO CÁO KIỂM THỬ TỰ ĐỘNG - THÀNH VIÊN 1: EXPLICIT WAIT CƠ BẢN",
        "Người thực hiện: Đỗ Đình Việt | Trang: Dynamic Controls (/dynamic_controls)",
        member_name="Đỗ Đình Việt"
    )
    generate_markdown_report(
        tv1_res,
        md_tv1,
        "BÁO CÁO KIỂM THỬ TỰ ĐỘNG - THÀNH VIÊN 1: EXPLICIT WAIT CƠ BẢN",
        "Người thực hiện: Đỗ Đình Việt | Trang: Dynamic Controls (/dynamic_controls)",
        member_name="Đỗ Đình Việt"
    )

    return all_results


if __name__ == "__main__":
    # Chạy toàn bộ bộ test và tự sinh đầy đủ các báo cáo
    run_all_members(headless=True)
