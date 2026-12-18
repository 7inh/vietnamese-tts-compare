# So sánh giọng TTS tiếng Việt

Cùng một đoạn văn khó, đọc bằng 19 giọng tiếng Việt: model mở (open-source) và dịch vụ trả phí (bản dùng thử/demo, đánh dấu 💲).

**▶ Nghe thử trực tiếp:** https://7inh.github.io/vietnamese-tts-compare/

## Đoạn văn thử ([`test.txt`](test.txt))

10 đoạn (~1.300 ký tự) cố tình gây khó:

- **Tiếng Anh chen giữa**: *“Please confirm the meeting at 2:30 PM, thanks!”*, MacBook, Google Meet, order, size L, shot espresso, check-in…
- **Số & đơn vị**: ngày 05/01/2026, 7h45, 12,5 tỷ, 18,7%, 1/3, 4.166.000.000đ, 24°C, 29.990.000 VNĐ, 0,05%/ngày
- **Ký tự đặc biệt / viết tắt**: email `support@abc-shop.vn`, URL, `#hashtag`, `&`, TP.HCM, UBND, quý IV, điều 2.1 khoản (a)
- **Câu trúc trắc**: *Nồi đồng nấu ốc, nồi đất nấu ếch…*, *Buổi trưa ăn bưởi chua…*, *Luộc lá lốt… lọ lem lấm lét lần lượt lách luồn*
- **Hội thoại, dấu ba chấm, gạch ngang**

## Kết quả

**WER** = tỉ lệ lỗi từ khi cho Whisper `large-v3-turbo` nghe lại và so với cách đọc chuẩn ([`test.spoken.txt`](test.spoken.txt)); chữ số trong transcript được đổi sang chữ trước khi chấm. Với đoạn văn này Whisper cũng tự nghe sai tiếng Anh, tên riêng, email… nên **sàn WER khoảng 15%**: chênh vài điểm giữa các giọng tốt là không đáng kể, hãy nghe trực tiếp.
**Tốc độ** = thời gian sinh / thời lượng audio (RTF, thấp = nhanh), đo trên Colab T4.

| Mẫu | Engine | Giọng | Clone | WER | Độ dài | RTF | License |
|---|---|---|---|---|---|---|---|
| [edge-namminh](docs/audio/edge-namminh.mp3) | Microsoft Edge TTS | NamMinh (nam) | ❌ | **17.5%** | 1:55 | online | dịch vụ |
| [gemini-flash-tts-fola](docs/audio/gemini-flash-tts-fola.mp3) | Google Gemini 3.8 Flash TTS (AI Studio) | Fola | ❌ | 17.8% | 1:42 | online | 💲 trả phí (free tier) |
| [zerotts-kimoanh](docs/audio/zerotts-kimoanh.mp3) | ZeroTTS | Kim Oanh | ❌ | 18.6% | 1:50 | 8.7 (CPU) | MIT |
| [vieneu3-quynhanh](docs/audio/vieneu3-quynhanh.mp3) | VieNeu-TTS v3 Turbo | Quỳnh Anh | ❌ | 19.2% | 1:48 | 0.21 | Apache-2.0 |
| [vieneu3-thienminh](docs/audio/vieneu3-thienminh.mp3) | VieNeu-TTS v3 Turbo | Thiện Minh (nam) | ❌ | 20.0% | 1:38 | 0.31 | Apache-2.0 |
| [f5-vivoice](docs/audio/f5-vivoice.mp3) | F5-TTS Vietnamese ViVoice | nữ, clone | ✅ | 21.6% | 1:48 | 2.8 | CC-BY-NC |
| [edge-hoaimy](docs/audio/edge-hoaimy.mp3) | Microsoft Edge TTS | HoaiMy (nữ) | ❌ | 22.2% | 1:54 | online | dịch vụ |
| [vieneu3-clone-nucalm](docs/audio/vieneu3-clone-nucalm.mp3) | VieNeu-TTS v3 Turbo | nữ, clone | ✅ | 22.2% | 1:53 | 0.64 | Apache-2.0 |
| [fpt-banmai](docs/audio/fpt-banmai.mp3) | FPT.AI `FPT.TTS-ultra` | Ban Mai (nữ, Bắc) | ❌ | 22.5% | 1:33 | online | 💲 trả phí (dùng thử) |
| [gtts-vi](docs/audio/gtts-vi.mp3) | Google Translate TTS (gTTS) | mặc định | ❌ | 23.0% | 2:27 | online | dịch vụ |
| [zerotts-maichi](docs/audio/zerotts-maichi.mp3) | ZeroTTS | Mai Chi | ❌ | 23.6% | 1:37 | 10 (CPU) | MIT |
| [viettel-quynhanh](docs/audio/viettel-quynhanh.mp3) | Viettel AI TTS | Quỳnh Anh (nữ, Bắc) | ❌ | 24.7% | 1:34 | online | 💲 trả phí (demo) |
| [vbee-ngochuyen](docs/audio/vbee-ngochuyen.mp3) | Vbee AIVoice | HN - Ngọc Huyền | ❌ | 26.3% | 1:44 | online | 💲 trả phí (dùng thử) |
| [fpt-vietkhoa](docs/audio/fpt-vietkhoa.mp3) | FPT.AI `FPT.TTS-ultra` | Việt Khoa (nam, Bắc) | ❌ | 26.8% | 1:24 | online | 💲 trả phí (dùng thử) |
| [f5-zalopay](docs/audio/f5-zalopay.mp3) | F5-TTS `zalopay/vietnamese-tts` | nữ, clone | ✅ | 37.5% | 1:48 | 2.6 | CC-BY-4.0 |
| [piper-vais1000](docs/audio/piper-vais1000.mp3) | Piper `vi_VN-vais1000-medium` | preset | ❌ | 37.5% | 1:27 | 0.12 | MIT |
| [mms-tts-vie](docs/audio/mms-tts-vie.mp3) | Meta MMS-TTS `facebook/mms-tts-vie` | preset | ❌ | 64.1% | 1:35 | 0.03 | CC-BY-NC 4.0 |
| [piper-25hours-single](docs/audio/piper-25hours-single.mp3) | Piper `vi_VN-25hours_single-low` | preset | ❌ | 66.0% | 1:55 | 0.09 | MIT |
| [piper-vivos](docs/audio/piper-vivos.mp3) | Piper `vi_VN-vivos-x_low` | preset | ❌ | 67.1% | 2:04 | 0.07 | MIT |

Các mẫu "clone" dùng chung một đoạn giọng nữ tham chiếu ~10 s (từ bộ mẫu demo viXTTS; không kèm trong repo).
Transcript Whisper của từng mẫu: [`asr/`](asr) · bảng WER thô (sub/del/ins): [`asr/wer.tsv`](asr/wer.tsv).

## Nhận xét nhanh

- **Nhóm dẫn đầu** (Edge, ZeroTTS, VieNeu v3, F5 ViVoice) chênh nhau trong khoảng nhiễu của Whisper; khác biệt thật nằm ở độ tự nhiên — nên nghe.
- **VieNeu-TTS v3 Turbo**: Apache-2.0, clone được, 48 kHz, nhanh nhất trong nhóm chất lượng cao (T4: ~0.2× thời lượng với giọng preset); xử lý khá tốt tiếng Anh chen giữa.
- **F5 ViVoice**: clone tự nhiên nhưng chậm (~2.7× trên T4) và license phi thương mại; số/ký hiệu phụ thuộc bộ chuẩn hoá `vinorm`.
- **ZeroTTS**: MIT, chỉ giọng preset, chạy ONNX CPU rất chậm (trên Colab CPU ~9× thời lượng).
- **Edge TTS / gTTS**: miễn phí, không cần máy, nhưng phụ thuộc dịch vụ. Edge có bộ lọc nội dung: ở vòng thử trước, giọng NamMinh từ chối đọc câu *"…vuốt ve khắp cơ thể hắn"*.
- **Dịch vụ trả phí** (💲): Gemini Flash TTS gần như đứng đầu, câu tiếng Anh được Whisper nghe lại gần như đúng. Viettel AI và Vbee chuẩn hoá giờ tốt ("7 giờ 45 phút", "2 giờ 30 phút"); FPT.AI đọc "2:30 PM" lệch. Nhìn chung các dịch vụ trả phí không hơn các model mở hàng đầu trên đoạn văn này.
- **F5 zalopay**: sai dấu thanh nhiều.
- **Piper / MMS**: cực nhanh, nhẹ, nhưng giọng robot, sai thanh điệu (Piper thiếu ký hiệu thanh trong phoneme espeak-ng); MMS không đọc chữ số và ký hiệu.

VieNeu-TTS 0.3B (bản cũ, có ở vòng trước) không chạy lại được: codec ONNX nay bị gated trên Hugging Face và `neucodec` không tương thích PyTorch mới.

## Cách tạo

- Mỗi đoạn (theo dòng) được đọc riêng, ghép với 0.5 s im lặng, xuất MP3 128 kbps.
- Model chạy trên Google Colab T4, mỗi engine một venv riêng: [`scripts/run_all.sh`](scripts/run_all.sh) → `gen_*.py` (helper [`common.py`](scripts/common.py)).
- Dịch vụ online (Edge, gTTS): [`scripts/online.py`](scripts/online.py).
- Dịch vụ trả phí: tạo thủ công qua giao diện web bằng gói miễn phí/demo (18/12/2026), cùng văn bản, thiết lập mặc định. Viettel AI demo giới hạn 300 ký tự/lần nên đọc từng đoạn rồi ghép. Google Cloud Chirp 3 HD (demo bắt reCAPTCHA) và ElevenLabs (free plan chỉ tạo được đoạn đầu) chưa có mẫu đầy đủ.
- WER: [`scripts/asr.py`](scripts/asr.py) (faster-whisper large-v3-turbo fp16, chữ thường, bỏ dấu câu, số → chữ bằng `num2words`).
- Tham số: F5 `nfe_step=32`, văn bản qua `vinorm`; VieNeu v3 mặc định; các engine khác nhận văn bản gốc.

Vòng thử đầu (trích truyện tiên hiệp, không có tiếng Anh/số) xem trong lịch sử commit.
