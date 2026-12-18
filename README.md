# AI TikTok Shop

> **EN:** Write TikTok Shop sales and livestream scripts | **VI:** Viết kịch bản bán hàng và livestream
> **Target Users / Đối tượng:** TikTok Sellers / Người bán trên TikTok | **Group:** Priority #9 (AI Shopee & TikTok) | **Categories:** `Trending, E-commerce, Video & Audio, Made for Vietnam`

Write TikTok Shop sales and livestream scripts. Viết kịch bản bán hàng và livestream.

---

## When to Use / Khi nào sử dụng

- Người dùng cần viết kịch bản video ngắn 30-45 giây gắn giỏ hàng góc trái để chạy chuyển đổi tự nhiên hoặc chạy quảng cáo GMV Max.
- Người dùng cần lên lịch trình phiên Livestream (1-3 tiếng) gồm khung giờ vàng, mini-game giữ chân, thứ tự tung deal mồi/flash deal và lời thoại chốt đơn liên tục.
- Người dùng muốn rà soát (audit) và viết lại lời thoại cũ đang bị TikTok cảnh báo lỗi từ cấm, cam kết quá đà hoặc dính lỗi điều hướng nền tảng khác.
- Không dùng để tối ưu listing sàn Shopee (dùng `ai-shopee-seller` cho tiêu đề SEO và bộ 10 ảnh Shopee).

## Workflow / Quy trình thực hiện

1. Viết Kịch bản Video Ngắn Chuẩn 4 Nhịp (30-45 giây)
2. Thiết kế Livestream Run-of-Show (Kịch bản vận hành phiên Live)
3. Kiểm duyệt Chính sách TikTok Shop (Policy Compliance Guardrail)
4. Tối Ưu Chỉ Số Thuật Toán & Vận Hành Sau Quay/Live
5. Quy Trình Phản Hồi Khi Có Cảnh Báo Vi Phạm
6. Gợi Ý Khung Giờ Vàng & Nhịp Độ Đọc Thoại

## Inside This Skill / Tài liệu bên trong

- [skills/ai-tiktok-shop/SKILL.md](./skills/ai-tiktok-shop/SKILL.md) - Operating manual, Smart Defaults, output blueprint, and validation checklist.
- [skills/ai-tiktok-shop/references/templates.md](./skills/ai-tiktok-shop/references/templates.md) - Copy-ready English & Vietnamese templates and worked examples.

---

## Installation / Cài đặt

```bash
git clone https://github.com/vbc-official/ai-tiktok-shop.git
```

### Antigravity (Plugin)
Copy `ai-tiktok-shop/` into your plugins directory / Chép thư mục `ai-tiktok-shop/` vào:
- **Windows:** `%USERPROFILE%\.gemini\config\plugins\ai-tiktok-shop\`
- **macOS / Linux:** `~/.gemini/config/plugins/ai-tiktok-shop/`

### Antigravity / Gemini CLI / Claude Code / Codex / Cursor (Standalone Skill)
Copy `skills/ai-tiktok-shop/` into `~/.gemini/config/skills/`, `~/.claude/skills/`, or `.agents/skills/` in your project.

---

## Core Capabilities & Functional Overview / Chức năng Cốt lõi

1. **Structured AI Execution:** Loads the full operating manual in `skills/ai-tiktok-shop/SKILL.md` and bilingual templates in `skills/ai-tiktok-shop/references/templates.md`.
2. **Input Schema Validation:** Validates required context fields (`goal`, `context`, `audience`, `outputFormat`) before execution.

### Sample Prompts / Câu lệnh mẫu
- *"Người dùng cần viết kịch bản video ngắn 30-45 giây gắn giỏ hàng góc trái để chạy chuyển đổi tự nhiên hoặc chạy quảng cáo GMV Max"*
- *"Người dùng cần lên lịch trình phiên Livestream (1-3 tiếng) gồm khung giờ vàng, mini-game giữ chân, thứ tự tung deal mồi/flash deal và lời thoại chốt đơn liên tục"*
- *"Người dùng muốn rà soát (audit) và viết lại lời thoại cũ đang bị TikTok cảnh báo lỗi từ cấm, cam kết quá đà hoặc dính lỗi điều hướng nền tảng khác"*

## English Overview & Agent Prompts

- **Summary:** Write TikTok Shop sales and livestream scripts
- **Target Audience:** TikTok Sellers
- **Operating Manual:** See [skills/ai-tiktok-shop/SKILL.md](./skills/ai-tiktok-shop/SKILL.md) for full English/Vietnamese instructions, smart defaults, and validation checklists.
- **Sample English Prompts:**
- *"Use ai-tiktok-shop to write TikTok Shop sales and livestream scripts."*

---

## License / Giấy phép

Released under the **[MIT License](./LICENSE)** - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
Published by [Vietnam Enterprise Community Development Co., Ltd. (VBC)](https://github.com/vbc-official).
