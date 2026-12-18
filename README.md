# So sánh giọng TTS tiếng Việt

Cùng một đoạn văn (~1.700 ký tự, trích chương truyện tiên hiệp dịch, có tên Hán Việt, hội thoại, số liệu) đọc bằng nhiều model TTS tiếng Việt khác nhau.

**▶ Nghe thử trực tiếp:** https://7inh.github.io/vietnamese-tts-compare/

Văn bản gốc: [`test.txt`](test.txt) · Audio: [`docs/audio/`](docs/audio)

## Kết quả

WER = tỉ lệ lỗi từ khi cho Whisper `large-v3-turbo` nghe lại audio và so với văn bản gốc (thấp hơn = đọc rõ, đúng hơn). Ngưỡng sàn khoảng ~11% do Whisper tự nghe sai tên Hán Việt, nên chênh lệch 1–2 điểm không có nhiều ý nghĩa.

| Mẫu | Model | Giọng | Clone giọng | WER | Độ dài | License model |
|---|---|---|---|---|---|---|
| [f5-vivoice](docs/audio/f5-vivoice.mp3) | F5-TTS Vietnamese (ViVoice) | nữ, clone từ mẫu tham chiếu | ✅ | **10.8%** | 1:29 | CC-BY-NC (phi thương mại) |
| [zerotts-maichi](docs/audio/zerotts-maichi.mp3) | ZeroTTS | Mai Chi (preset) | ❌ | 12.8% | 1:18 | MIT |
| [vieneu-nu-calm](docs/audio/vieneu-nu-calm.mp3) | VieNeu-TTS 0.3B | nữ, clone | ✅ | 13.2% | 1:21 | Apache-2.0 |
| [zerotts-kimoanh](docs/audio/zerotts-kimoanh.mp3) | ZeroTTS | Kim Oanh (preset) | ❌ | 13.2% | 1:31 | MIT |
| [edge-hoaimy](docs/audio/edge-hoaimy.mp3) | Microsoft Edge TTS | HoaiMy Neural | ❌ | 13.5% | 1:23 | dịch vụ online |
| [vieneu3-clone-nucalm](docs/audio/vieneu3-clone-nucalm.mp3) | VieNeu-TTS v3 Turbo | nữ, clone | ✅ | – | 1:24 | Apache-2.0 |
| [vieneu3-quynhanh](docs/audio/vieneu3-quynhanh.mp3) | VieNeu-TTS v3 Turbo | Quỳnh Anh (preset) | ❌ | – | 1:24 | Apache-2.0 |
| [vieneu3-thienminh](docs/audio/vieneu3-thienminh.mp3) | VieNeu-TTS v3 Turbo | Thiên Minh (preset) | ❌ | – | 1:14 | Apache-2.0 |
| [f5-zalopay](docs/audio/f5-zalopay.mp3) | F5-TTS `zalopay/vietnamese-tts` | nữ, clone | ✅ | 31% | 1:29 | xem HF |
| [f5-zalopay-lower](docs/audio/f5-zalopay-lower.mp3) | như trên, input viết thường | nữ, clone | ✅ | 37% | 1:29 | xem HF |

Các mẫu "clone" đều dùng chung một đoạn giọng nữ tham chiếu (~10 s, từ bộ mẫu demo viXTTS; không kèm trong repo).
VieNeu v3 chưa đo WER. Transcript Whisper của từng mẫu ở [`asr/`](asr).

## Nhận xét nhanh

- **F5 ViVoice**: đọc đúng nhất, ngữ điệu tự nhiên, nhưng license phi thương mại và cần GPU (T4: ~1.5× thời lượng audio).
- **VieNeu-TTS**: Apache-2.0, clone được giọng; bản 0.3B chạy được trên CPU (~1× realtime); bản v3 Turbo trên T4 rất nhanh (84 s audio trong ~12 s với giọng preset, 48 kHz).
- **ZeroTTS**: MIT, chỉ có giọng preset (không clone), CPU chậm (~2× thời lượng audio).
- **Edge TTS**: miễn phí, không cần máy, nhưng giọng "máy" hơn và phụ thuộc dịch vụ của Microsoft.
- **F5 zalopay**: sai dấu thanh nhiều → loại.

## Cách tạo

- Mỗi đoạn văn (theo dòng) được đọc riêng, ghép lại với 0.5 s im lặng, xuất MP3 128 kbps.
- F5-TTS & VieNeu v3: chạy trên Google Colab T4, `nfe_step=32`, số được chuẩn hoá bằng `vinorm`.
- VieNeu 0.3B, ZeroTTS: chạy CPU — xem [`scripts/`](scripts).
- WER: [`scripts/asr.py`](scripts/asr.py) (faster-whisper, chuẩn hoá chữ thường, bỏ dấu câu; câu chứa số được viết thành chữ trong bản tham chiếu).

Đoạn văn mẫu chỉ là trích dẫn ngắn dùng để thử nghiệm.
