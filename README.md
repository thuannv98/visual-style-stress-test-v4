# Visual Style Stress Test v7

## Các bước chạy
1. Cài phụ thuộc & SDL2 (nếu chưa có):
   ```bash
   brew install sdl2
   npm install
   ```
2. Sinh SVG & kiểm tra luật:
   ```bash
   python3 scripts/build_and_validate.py
   python3 validator/validate_zoom.py
   ```
3. Xuất khung giữa, khung cuối và video:
   ```bash
   npx remotion still remotion/index.ts Frame1 out/frame1_mid.png --frame=105
   npx remotion still remotion/index.ts Frame1 out/frame1_end.png --frame=209
   npx remotion render remotion/index.ts Frame1 out/frame1_austronesia.mp4
   ```
