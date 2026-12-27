# Chatbot tạo video lời chúc v2

Gói đóng gói chatbot và plan 14 ngày cho kênh TikTok @ha.hay.hoi0, cập nhật ngày 27/12/2026.

## Nội dung gói

- `SKILL.md` và `skill.yaml`: kỹ năng vận hành chatbot.
- `dac-ta-chatbot-v2.md`: đặc tả đầy đủ và căn cứ dữ liệu kênh.
- `lich-dang-14-ngay.md`: 42 video từ 28/12/2026 đến 10/01/2027, ba video mỗi ngày lúc 06:00, 12:00 và 19:30.
- `video-log.md`: nhật ký bảy video đầu, video đã sản xuất và mẫu ghi số liệu.
- `TRANG-THAI.md`: ô đã làm và ô tiếp theo, dùng để tránh sản xuất trùng khi chuyển tài khoản.
- `prompt-kich-hoat.txt`: câu lệnh dán vào tài khoản Muse khác để cài đặt từ repo.
- `box-video-2026-12-28-0600.md`: box của video đầu tiên đã sản xuất.

## Cài vào tài khoản Muse khác

1. Đưa toàn bộ thư mục này lên một repo GitHub. Repo public thì tài khoản Muse khác đọc bằng link dễ hơn. Không đưa mật khẩu, token, khóa truy cập hay thông tin cá nhân vào repo.
2. Mở tài khoản Muse đích và gửi link repo kèm toàn bộ nội dung trong `prompt-kich-hoat.txt`.
3. Kiểm tra câu xác nhận của Muse đích: ô tiếp theo phải khớp `TRANG-THAI.md`.
4. Chat `Tạo video lời chúc` để sản xuất ô tiếp theo.

Nếu Muse đích không đọc được link repo, tải file ZIP của repo từ GitHub rồi đính kèm ZIP vào cuộc trò chuyện, kèm nội dung `prompt-kich-hoat.txt`. Nếu vẫn không đọc được, gửi link raw của từng file Markdown và TXT.

## Đồng bộ khi chuyển tài khoản

GitHub chỉ lưu chatbot, plan và nhật ký. Video, ảnh và voice tạo ở tài khoản nào vẫn nằm ở tài khoản đó, trừ khi bạn tải xuống và lưu riêng.

Sau mỗi video, cập nhật `video-log.md` và `TRANG-THAI.md` trên GitHub. Chỉ chuyển tài khoản sau khi hai file đã đồng bộ, nếu không tài khoản mới có thể sản xuất trùng ô.

## Quy tắc chính

- Khán giả lõi: phụ nữ 25–44 tuổi tại Việt Nam, nhóm phụ từ 45 tuổi trở lên.
- Thần Tài khoảng 60% video, Bà Chúa Tài Lộc khoảng 30%, nhân vật khác khoảng 10%.
- Hook và câu đầu gọi đúng người nhận, không dùng hook chung như “TA LÀ THẦN TÀI”.
- Lời thoại 40–45 từ, video khoảng 12–13 giây, một CTA duy nhất.
- CTA theo dõi khoảng 70%, gửi đúng người 15%, lưu lại 10%, bình luận thật 5%.
- Không hứa chắc chắn tài lộc, sức khỏe hay thành công, không dọa xui, không mồi tương tác. Giữ nhãn nội dung AI trên TikTok.

## Prompt
Hãy đọc toàn bộ repo này, gồm README.md, SKILL.md, skill.yaml, dac-ta-chatbot-v2.md, lich-dang-14-ngay.md, video-log.md và TRANG-THAI.md. Cài SKILL.md và skill.yaml thành custom skill tao_video_loi_chuc, lưu lịch và nhật ký đúng đường dẫn trong README, tôn trọng TRANG-THAI.md để không làm trùng. Sau đó xác nhận ô tiếp theo là ngày giờ nào và hook là gì. Chưa sản xuất cho đến khi tôi chat “Tạo video lời chúc”.
