# Chatbot tạo video lời chúc v2

Gói đóng gói chatbot và plan 14 ngày cho kênh TikTok, cập nhật ngày 30/12/2026.

## Nội dung gói

- `SKILL.md` và `skill.yaml`: kỹ năng vận hành chatbot.
- `dac-ta-chatbot-v2.md`: đặc tả đầy đủ và căn cứ dữ liệu kênh.
- `lich-dang-14-ngay.md`: 42 video từ 28/12/2026 đến 10/01/2027, ba video mỗi ngày lúc 06:00, 12:00 và 19:30.
- `video-log.md`: nhật ký video đã sản xuất (9/42 video lịch chính tính đến 30/12/2026, cộng ba video bổ sung) và mẫu ghi số liệu 24 giờ/72 giờ.
- `ngan-hang-y-tuong-loi-chuc.md`: tám trục ý chúc, năm cách mở đầu và quy tắc chống lặp trong chín video gần nhất.
- `TRANG-THAI.md`: ô đã làm và ô tiếp theo, dùng để tránh sản xuất trùng khi chuyển tài khoản.
- `prompt-kich-hoat.txt`: câu lệnh dán vào tài khoản Muse khác để cài đặt từ repo.
- `box-video-*.md`: box của từng video đã sản xuất (khung giờ, hook, lời thoại, caption, bình luận ghim, mốc giây cần xem lại), gồm cả ba video tài lộc bổ sung ngoài lịch chính.
- `format-mau/`: hai ảnh mẫu format hook/phụ đề đã duyệt ngày 28/12/2026 và script render overlay (`dung-overlay.py` dùng chung theo file cấu hình; `render_format.py` là bản đã dùng cho ba video bổ sung).

## Trạng thái hiện tại (30/12/2026)

- Đã sản xuất 9/42 video lịch chính: cả ba video các ngày 28/12, 29/12 và 30/12/2026, chưa ghi nhận đã đăng. Ba video bổ sung ngoài lịch chính cũng đã sản xuất.
- Ô tiếp theo chưa sản xuất: 31/12/2026 06:00, “GỬI NGƯỜI ĐÃ VẤT VẢ SUỐT NĂM QUA” (Thần Tài, CTA gửi lời chúc).
- Video 30/12/2026 19:30 đang chờ làm lại bản hoàn chỉnh hơn khi giới hạn tạo video mở lại; chi tiết trong `TRANG-THAI.md` và `box-video-2026-12-30-1930.md`.
- Chi tiết từng video (lời thoại, caption, bình luận ghim, mốc giây cần xem lại) nằm trong các file `box-video-*.md`; trục ý chúc và cụm từ đã dùng để chống lặp nằm trong `video-log.md`.

## Cài vào tài khoản Muse khác

1. Đưa toàn bộ thư mục này lên một repo GitHub. Repo public thì tài khoản Muse khác đọc bằng link dễ hơn. Không đưa mật khẩu, token, khóa truy cập hay thông tin cá nhân vào repo.
2. Mở tài khoản Muse đích và gửi link repo kèm toàn bộ nội dung trong `prompt-kich-hoat.txt`.
3. Kiểm tra câu xác nhận của Muse đích: ô tiếp theo phải khớp `TRANG-THAI.md`.
4. Chat `Tạo video lời chúc` để sản xuất ô tiếp theo.

Nếu Muse đích không đọc được link repo, tải file ZIP của repo từ GitHub rồi đính kèm ZIP vào cuộc trò chuyện, kèm nội dung `prompt-kich-hoat.txt`. Nếu vẫn không đọc được, gửi link raw của từng file Markdown và TXT.

## Đồng bộ khi chuyển tài khoản

GitHub chỉ lưu chatbot, plan và nhật ký. Video, ảnh và voice tạo ở tài khoản nào vẫn nằm ở tài khoản đó, trừ khi bạn tải xuống và lưu riêng.

Sau mỗi video, cập nhật `video-log.md`, `TRANG-THAI.md` và file `box-video-*.md` của video đó trên GitHub. Chỉ chuyển tài khoản sau khi các file đã đồng bộ, nếu không tài khoản mới có thể sản xuất trùng ô. Tạo video từ tác vụ theo lịch có thể bị dịch vụ từ chối tùy gói đăng ký (đã gặp lỗi 403 ngày 28/12/2026); sản xuất bằng lệnh chat trực tiếp.

## Quy tắc chính

- Khán giả lõi: phụ nữ 25–44 tuổi tại Việt Nam, nhóm phụ từ 45 tuổi trở lên.
- Thần Tài khoảng 60% video, Bà Chúa Tài Lộc khoảng 30%, nhân vật khác khoảng 10%.
- Hook và câu đầu gọi đúng người nhận, không dùng hook chung như “TA LÀ THẦN TÀI”.
- Lời thoại 40–45 từ, video khoảng 12–13 giây, một CTA duy nhất.
- CTA luân phiên bốn mục đích theo dõi, bình luận, gửi lời chúc và lưu lại theo chu kỳ hai ngày; theo dõi chiếm khoảng 50%, ba loại còn lại mỗi loại khoảng 17%, không nêu thời gian hay nội dung của video tiếp theo.
- Ba video cùng ngày phải khác trục ý chúc, hình ảnh đời sống và cách mở đầu; cụm sáo mòn như “ăn ngon, ngủ yên” chỉ dùng tối đa một lần trong chín video.
- Format chữ đã duyệt ngày 28/12/2026: hook trong banner đỏ sẫm bo góc lớn, viền vàng mỏng, gần trọn chiều rộng ở sát phía trên, chữ vàng in hoa đậm căn giữa tối đa hai dòng; phụ đề trong hộp đen/nâu đen bán trong suốt bo góc nhẹ, gần trọn chiều rộng ở phần dưới trên vùng khay vàng, chữ trắng đậm căn giữa tối đa hai dòng mỗi cụm, chạy theo nhịp voice; chiều cao hộp đen tự co theo số dòng của từng cụm, cụm một dòng thấp hơn rõ rệt so với cụm hai dòng. Ảnh mẫu ở `format-mau/`; không đưa giờ, pin hay nút tạm dừng trong ảnh chụp màn hình mẫu vào video.
- Không hứa chắc chắn tài lộc, sức khỏe hay thành công, không dọa xui, không mồi tương tác. Giữ nhãn nội dung AI trên TikTok.
