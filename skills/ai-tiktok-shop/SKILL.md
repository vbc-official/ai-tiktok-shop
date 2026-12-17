---
name: ai-tiktok-shop
description: Viết kịch bản video ngắn bán hàng (30-45s) và kịch bản vận hành Livestream (Run-of-Show) trên TikTok Shop tối ưu tỷ lệ giữ chân, chốt đơn giỏ hàng vàng và tuân thủ nghiêm ngặt chính sách từ cấm của TikTok.
metadata:
  code: AI-23
  title: "AI TikTok Shop"
  group: "Việt Nam"
  priority: 9
  target_users: "Người bán trên TikTok"
  score: null
  menu_categories: ["Trending", "E-commerce", "Video & Audio", "Made for Vietnam"]
  version: "1.0.0"
---

# AI TikTok Shop - Kịch Bản Video Ngắn & Livestream Chốt Đơn

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.

Xây dựng kịch bản quay video gắn giỏ hàng (Shoppable Video) và khung chương trình Livestream (Run-of-Show) cho nhà bán hàng, KOC/Affiliate trên TikTok Shop, đảm bảo nhịp độ nhanh, đánh trúng tâm lý mua hàng cảm xúc và tránh bị bóp tương tác hoặc khóa phiên live vì vi phạm chính sách.

## Khi nào kích hoạt (When to Use)
- Người dùng cần viết kịch bản video ngắn 30-45 giây gắn giỏ hàng góc trái để chạy chuyển đổi tự nhiên hoặc chạy quảng cáo GMV Max.
- Người dùng cần lên lịch trình phiên Livestream (1-3 tiếng) gồm khung giờ vàng, mini-game giữ chân, thứ tự tung deal mồi/flash deal và lời thoại chốt đơn liên tục.
- Người dùng muốn rà soát (audit) và viết lại lời thoại cũ đang bị TikTok cảnh báo lỗi từ cấm, cam kết quá đà hoặc dính lỗi điều hướng nền tảng khác.
- Không dùng để tối ưu listing sàn Shopee (dùng `ai-shopee-seller` cho tiêu đề SEO và bộ 10 ảnh Shopee).

## Thông tin đầu vào & Khai thác ngữ cảnh (Inputs & Smart Defaults)
Nếu người dùng chưa cung cấp đủ bối cảnh, hỏi tối đa 3 câu ngắn hoặc áp dụng **Smart Defaults**:

| Thông tin | Bắt buộc? | Smart Default nếu thiếu |
| :--- | :---: | :--- |
| Sản phẩm & Giá bán / Deal | Có | Yêu cầu tên sản phẩm, công dụng chính và mức giá/ưu đãi |
| Định dạng cần viết | Không | Viết cả 1 kịch bản Video ngắn (45s) + 1 khung Livestream Run-of-Show |
| Chân dung người nói (Host) | Không | Chủ shop thân thiện hoặc KOC trải nghiệm thật, xưng hô "mình/các bạn" hoặc "em/anh chị" |
| Độ dài phiên Live | Không | Phiên Live tiêu chuẩn 120 phút (chia vòng lặp 20-30 phút/vòng) |
| Ngân sách Deal mồi / Quà tặng | Không | Đề xuất 1 Deal mồi giá sốc (giới hạn 5-10 suất) + 1 Mini-game tương tác |

## Quy trình thực hiện chuẩn (Step-by-Step Workflow)

### Bước 1: Viết Kịch bản Video Ngắn Chuẩn 4 Nhịp (30-45 giây)
Thiết kế nhịp độ nhanh, chuyển cảnh mỗi 2-3 giây để giữ chân người xem (*Retention Rate*):
- **0-3s (Hook - Giữ chân)**: Câu nói gây tò mò, đánh thẳng vào nỗi đau hoặc hình ảnh hành động bất ngờ (*Visual Hook* + *Text trên màn hình* ≤ 8 từ). Cung cấp 3 biến thể Hook để người dùng quay A/B test.
- **3-15s (Pain & Demo - Nỗi đau & Chứng minh)**: Nêu tình huống khó chịu thực tế → Quay cận cảnh sản phẩm giải quyết vấn đề ngay lập tức (Before/After, test độ bền, test thấm hút, test khử mùi...).
- **15-30s (Social Proof - Niềm tin)**: Đưa bằng chứng thực tế (lượt bán, đánh giá 5 sao, chứng nhận hợp lệ, phản hồi khách cũ) hoặc giải thích ngắn gọn 1-2 lý do tại sao sản phẩm đáng tiền.
- **30-45s (Giỏ hàng CTA - Thúc đẩy hành động)**: Báo giá ưu đãi/voucher TikTok đang trợ giá, chỉ tay trực tiếp xuống góc trái màn hình (*"Bấm ngay vào giỏ hàng góc trái..."*), tạo khan hiếm nhẹ hợp lệ.

### Bước 2: Thiết kế Livestream Run-of-Show (Kịch bản vận hành phiên Live)
Xây dựng kịch bản theo vòng lặp giữ chân thuật toán (mỗi vòng 20-30 phút):
- **Khung giờ vàng & Mở phiên (0-15 phút đầu)**: Khởi động tương tác, chào tên người xem mới, ghim sản phẩm mồi, kêu gọi thả tim/chia sẻ để mở khóa Flash Deal.
- **Mini-game giữ chân**: Đoán 2 số cuối tờ tiền, bình luận cú pháp nhận quà, hoặc thả tim đạt mốc (ví dụ đủ 5.000 tim tung mã giảm giá độc quyền).
- **Deal mồi / Flash Deal**: Tung sản phẩm giá rẻ (hòa vốn hoặc lỗ nhẹ) giới hạn số lượng trong 3-5 phút để kéo chỉ số chuyển đổi (*GPM*) và giữ mắt xem.
- **Sản phẩm chủ lực (Key SKU) & Combo**: Đẩy bán sản phẩm lợi nhuận cao ngay khi lượng mắt xem đạt đỉnh sau khi vừa tung deal mồi.
- **Kỹ thuật Chốt đơn liên tục (Looping CTA)**: Cứ mỗi 60-90 giây nhắc lại tên sản phẩm, số ghim, ưu đãi hiện tại và hướng dẫn thao tác đặt hàng (*"Ghim số 2 nha cả nhà, áp thêm mã Freeship..."*).

### Bước 3: Kiểm duyệt Chính sách TikTok Shop (Policy Compliance Guardrail)
Rà soát toàn bộ lời thoại và chữ hiển thị trên màn hình theo 4 nhóm quy tắc nghiêm ngặt:
- **Tránh từ cấm cam kết tuyệt đối**: Loại bỏ *"100% hiệu quả"*, *"Chắc chắn khỏi"*, *"Vĩnh viễn"*, *"Số 1 Việt Nam"*, *"Tốt nhất thị trường"*, *"Rẻ nhất"*. Thay bằng: *"Hỗ trợ..."*, *"Cảm nhận rõ rệt..."*, *"Được nhiều khách hàng tin dùng"*.
- **Tránh từ ngữ Y tế / Điều trị (đặc biệt mỹ phẩm, thực phẩm)**: Không dùng *"Chữa trị"*, *"Đặc trị"*, *"Thần dược"*, *"Giảm cân cấp tốc 5kg/tuần"*. Thay bằng *"Chăm sóc"*, *"Hỗ trợ cải thiện"*, *"Duy trì vóc dáng kết hợp ăn uống"*.
- **Tránh vi phạm Thương hiệu & Hàng giả**: Không bán hàng nhái logo, không đọc tên thương hiệu lớn để so sánh dìm hàng hoặc gắn mác *"Hàng xuất dư"*, *"Rep 1:1"*.
- **Tránh điều hướng ngoài nền tảng**: Không nhắc tên sàn đối thủ (Shopee, Lazada), không đọc số điện thoại, Zalo, Facebook hay chuyển khoản ngoài hệ thống TikTok Shop.

### Bước 4: Tối Ưu Chỉ Số Thuật Toán & Vận Hành Sau Quay/Live
- **Cho Video ngắn**:
  - Đặt âm lượng nhạc nền ở mức 10-15% để giọng nói Host rõ nét; bật phụ đề tự động (*Auto Captions*) cỡ chữ vừa phải, không bị che bởi mô tả góc dưới hoặc giỏ hàng góc trái.
  - Ghim bình luận điều hướng đầu tiên dưới video để trả lời sẵn câu hỏi phổ biến nhất (ví dụ: *"Link mua ở giỏ hàng góc trái, freeship toàn quốc nha cả nhà"*).
- **Cho Phiên Livestream**:
  - Chuẩn bị bảng ghim sản phẩm (*Pinboard*) theo thứ tự: Ghim 1 (Deal mồi) → Ghim 2 (Key SKU) → Ghim 3 (Combo bán kèm).
  - Bố trí 1 người hỗ trợ (*Moderator*) đọc bình luận hỏi size/giá, ghim comment hướng dẫn săn mã và cảnh báo kịp thời nếu Host lỡ nói nhầm từ nhạy cảm.
  - Sau mỗi 30 phút, kiểm tra nhanh tỷ lệ thoát phiên và điều chỉnh nhịp tung Flash Deal nếu mắt xem có dấu hiệu giảm.

### Bước 5: Quy Trình Phản Hồi Khi Có Cảnh Báo Vi Phạm
- Nếu video hoặc phiên live bị gắn cờ (*Violation Warning*), dừng ngay từ khóa/cảnh quay gây lỗi, không tranh cãi trên sóng live.
- Sử dụng bảng từ thay thế an toàn để viết lại kịch bản quay mới hoàn toàn thay vì đăng lại video cũ (*re-up*).

| Nhóm lỗi hay gặp | Ví dụ bị đánh gậy | Cách diễn đạt thay thế an toàn |
| :--- | :--- | :--- |
| Cam kết tuyệt đối | "Hiệu quả 100%, dùng là khỏi" | "Hỗ trợ cải thiện rõ rệt khi dùng đều đặn" |
| Từ ngữ y tế | "Đặc trị mụn, diệt sạch vi khuẩn" | "Hỗ trợ làm dịu da mụn, giữ da sạch thoáng" |
| So sánh dìm hàng | "Tốt hơn hẳn hãng X, rẻ nhất sàn" | "Chất lượng vượt trội trong tầm giá, ưu đãi độc quyền" |
| Điều hướng ngoài sàn | "Inbox Zalo hoặc qua sàn S đặt" | "Bấm giỏ hàng góc trái hoặc nhắn Chat TikTok Shop" |

### Bước 6: Gợi Ý Khung Giờ Vàng & Nhịp Độ Đọc Thoại
- **Khung giờ vàng livestream phổ biến**:
  - **Trưa (11h30-13h30)**: Phù hợp tệp dân văn phòng, sản phẩm tiêu dùng nhanh, phụ kiện, làm đẹp.
  - **Tối (19h30-23h00)**: Tệp đại chúng đông nhất, phù hợp tung Combo và sản phẩm chủ lực (Key SKU).
  - **Đêm muộn (23h00-01h00)**: Tệp săn deal khuya có tỷ lệ chốt đơn nhanh khi dùng Flash Deal giới hạn.
- **Nhịp độ thoại**: Nói dứt khoát, nhấn mạnh vào con số ưu đãi và tên sản phẩm ở đầu mỗi chu kỳ 90 giây để người mới vào live nắm bắt ngay lập tức.
- **Chuyển tiếp giữa các mã**: Luôn giới thiệu ngắn gọn công dụng mã tiếp theo trước khi tắt ghim mã cũ để giữ chân mắt xem không bị tụt đột ngột.
- **Chuẩn bị trước khi bấm Live**: Kiểm tra ánh sáng chính diện, ghim sẵn tối thiểu 5-10 sản phẩm trong giỏ hàng và kiểm tra lại đường truyền mạng ổn định.

## Cấu trúc đầu ra (Output Deliverable Blueprint)
1. **Kịch bản Video Ngắn (30-45s)**: Trình bày dạng bảng 4 cột (`Thời gian` | `Góc quay & Hành động` | `Text trên màn hình` | `Lời thoại Host`), kèm 3 biến thể Hook 3 giây đầu để quay A/B test.
2. **Livestream Run-of-Show**: Bảng lịch trình theo mốc thời gian (Khởi động → Mini-game → Deal mồi → Sản phẩm chủ lực → Chốt phiên) kèm mẫu câu chốt đơn liên tục.
3. **Báo cáo Rà soát Từ cấm & Lưu ý Chính sách**: Liệt kê các từ nhạy cảm cần né cho riêng ngành hàng của sản phẩm và cách nói thay thế an toàn.

## Tiêu chuẩn chất lượng & Kiểm chứng (Validation Checklist)
- [ ] Kịch bản video có đủ 4 giai đoạn: 0-3s Hook, 3-15s Pain/Demo, 15-30s Social Proof, 30-45s Giỏ hàng CTA.
- [ ] Lời thoại tự nhiên theo văn nói, tốc độ vừa phải (~110-130 từ cho video 45 giây).
- [ ] Run-of-Show livestream có đủ Deal mồi, Mini-game giữ chân, Key SKU và nhịp nhắc CTA liên tục.
- [ ] Đã kiểm tra sạch 100% từ cấm (cam kết tuyệt đối, từ y tế/điều trị, điều hướng ngoài sàn, hàng giả).
- [ ] Đã chuẩn bị sẵn 3 biến thể Hook 3 giây đầu và kịch bản ghim bình luận điều hướng giỏ hàng.
- [ ] Đã tham chiếu mẫu và ví dụ tại [references/templates.md](./references/templates.md).
