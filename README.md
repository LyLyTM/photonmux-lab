# photonmux-lab

Kiểm chứng số học chính xác (phân số `Fraction`, thư viện chuẩn thuần) các
con số trong abstract [arXiv:2612.44154](https://arxiv.org/abs/2612.44154)
— *Densely frequency-multiplexed nonclassical two-photon interference with
independent sources* (Kurama Hirano, Takashi Yamamoto, Rikizo Ikuta; nộp
28/12/2026). Chỉ đọc abstract chính thức; không tái lập thí nghiệm.

## Abstract công bố gì

- Giao thoa phi cổ điển giữa các nguồn photon độc lập trước đây chỉ chứng
  minh ở một mode (với nguồn cặp photon tăng cường hốc cộng hưởng).
- Bài này: photon viễn thông từ hai nguồn độc lập khớp phổ trên khoảng 80
  mode cách nhau 6,1 GHz — khoảng 1/8 khoảng cách trong các thí nghiệm đa
  kênh trước với nguồn độc lập.
- Đo Hong–Ou–Mandel ở kênh kề nhau và kênh cách xa cho visibility trung
  bình 0,85, trên cận cổ điển.
- Hậu chọn thời gian (temporal postselection) theo dạng sóng mũ của photon
  heralded tăng tỉ lệ trùng hợp mà vẫn giữ tính không phân biệt được theo
  thời gian; nền cho entanglement swapping ghép kênh dày.

Abstract không nêu: visibility từng kênh/phân phối/sai số, số kênh đo thật
(kề + cách xa là bao nhiêu trong ~80), tỉ lệ trùng hợp/heralding/hiệu suất
trước–sau hậu chọn, độ lệch tần khớp giữa hai hốc so với 6,1 GHz, độ rộng
vạch, bước sóng viễn thông cụ thể, hay tỉ lệ/fidelity entanglement swapping
suy ra được.

## Phát hiện kiểm chứng

1. **Hình học ghép kênh**: khoảng cách cũ hàm ý 6,1 × 8 = 48,8 GHz. 80 mode
   trải (80−1) × 6,1 = 481,9 GHz; cùng dải đó ở khoảng cách cũ chỉ chứa
   79/8 + 1 = 87/8 = 10,875 mode — mật độ kênh gấp 8 trong cùng băng thông.
   "Khoảng 80" không dung sai: đồ chơi 75–84 mode cho dải 451,4–506,3 GHz.
2. **Hai mốc so sánh khác nhau, đừng gộp**: so với chứng minh một mode trước
   đây là ~80× số mode; so với thí nghiệm đa kênh trước là 8× mật độ. Không
   suy ra "80× tốt hơn" hay "640×" từ hai con số này.
3. **Visibility 0,85**: hơn cận cổ điển 0,5 đúng 0,35, gấp 17/10 = 1,7× cận,
   đi được 7/10 quãng từ cận cổ điển tới hoàn hảo (1). Đồ chơi hõm HOM:
   trùng hợp tại trễ 0 còn 1 − 0,85 = 3/20 = 15%, thấp hơn sàn cổ điển 50%
   đúng 10/3 ≈ 3,33×. Không sai số kèm theo nên không tính được số sigma
   vượt cận.
4. **Trung bình che phân phối**: chỉ với trung bình 0,85, tối đa 3/10 = 30%
   kênh có thể nằm tại/dưới cận cổ điển (phần còn lại hoàn hảo), hoặc tối
   đa 3/20 = 15% kênh ở visibility 0 — abstract không loại trừ được vì
   không cho visibility từng kênh, kênh kém nhất, hay tách kênh kề vs kênh
   cách xa. 80 mode có C(80,2) = 3.160 cặp, cặp kề chỉ 79 = đúng 1/40 số
   cặp; abstract không nói đã đo bao nhiêu cặp.
5. **Khớp phổ là bài toán 160 cộng hưởng**: hai nguồn × ~80 mode phải khớp
   từng cặp; độ lệch cho phép không nêu — đồ chơi lệch 0,61 GHz đã bằng
   1/10 khoảng cách kênh. Không có độ rộng vạch nên không đánh giá được
   mức khó của việc khớp.
6. **Hậu chọn và swapping chưa định lượng**: "tăng tỉ lệ trùng hợp" không
   con số trước/sau, không hiệu suất heralding/mất mát; visibility HOM
   trung bình không tự nó cho fidelity hay tỉ lệ entanglement swapping —
   đó là hướng ứng dụng, chưa phải kết quả đo trong abstract.

## Chạy

```bash
python3 -m unittest discover -s tests -v   # 12 test
python3 benchmarks/census.py               # 3 bảng census
```

## English summary

Exact `Fraction` census of the arXiv:2612.44154 abstract (~80 modes at
6.1 GHz spacing, ~1/8 of previous multichannel spacing, average HOM
visibility 0.85). Implied previous spacing is 48.8 GHz; the comb spans
481.9 GHz where the old spacing fits only 10.875 modes. Visibility 0.85 is
1.7× the classical bound and 70% of the way to perfect, but an average alone
cannot rule out up to 30% of channels sitting at/below the classical bound;
per-channel values, error bars, coincidence rates and swapping fidelity are
not in the abstract. 12 tests, stdlib only.
