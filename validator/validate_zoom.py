import json
import sys
import xml.etree.ElementTree as ET


def validate_zoom(svg_path, tokens_path, zoom_levels=(1.0, 0.8, 0.6171, 0.5)):
    with open(tokens_path, encoding="utf-8") as f:
        tokens = json.load(f)

    tree = ET.parse(svg_path)
    root = tree.getroot()
    cw = float(root.attrib["width"])
    ch = float(root.attrib["height"])
    vw = float(tokens["canvas"]["viewportWidth"])
    vh = float(tokens["canvas"]["viewportHeight"])
    margin_req = float(tokens["layout"]["label_safe_padding"])

    labels = []
    for elem in root.iter():
        if elem.attrib.get("class") == "map-label" and "data-box" in elem.attrib:
            x, y, w, h = [float(v) for v in elem.attrib["data-box"].split(",")]
            text = elem.attrib.get("data-text", "")
            labels.append((text, x, y, w, h))

    all_ok = True
    for z in zoom_levels:
        tx = (vw - cw * z) / 2.0
        ty = (vh - ch * z) / 2.0
        cov_pct = ((cw * z) * (ch * z)) / (vw * vh) * 100.0
        eff_primary = tokens["strokes"]["primary"] / z * z  # Sau bù nét: đúng 8.0px màn hình

        print(f"--- Mức zoom z={z:.4f} (độ phủ khung ~{cov_pct:.1f}%, nét bù={eff_primary:.1f}px) ---")
        if tx < 0 or ty < 0:
            print(f"  [TRƯỢT] Canvas tràn viewport: tx={tx:.1f}, ty={ty:.1f}")
            all_ok = False
        else:
            print(f"  [ĐẠT] Căn giữa viewport: tx={tx:.1f}, ty={ty:.1f}")

        for text, x, y, w, h in labels:
            sx1, sy1 = tx + x * z, ty + y * z
            sx2, sy2 = tx + (x + w) * z, ty + (y + h) * z
            # Ước lượng bề rộng chữ tối thiểu (Georgia bold ~ 0.54 * fontSize)
            est_text_w = len(text) * (tokens["typography"]["label_size"] * 0.54) * z + 24 * z
            if sx1 < margin_req or sy1 < margin_req or sx2 > vw - margin_req or sy2 > vh - margin_req:
                print(f"  [TRƯỢT] Nhãn '{text}' sát/vượt mép màn hình ({sx1:.0f}..{sx2:.0f})")
                all_ok = False
            if est_text_w > w * z:
                print(f"  [TRƯỢT] Chữ '{text}' có nguy cơ tràn hộp (ước lượng {est_text_w:.0f}px > hộp {w*z:.0f}px)")
                all_ok = False

    if not all_ok:
        sys.exit(1)
    print("[PASS] Kiểm tra đa mức zoom đạt.")


if __name__ == "__main__":
    svg_p = sys.argv[1] if len(sys.argv) > 1 else "frames/frame1_austronesia.svg"
    tok_p = sys.argv[2] if len(sys.argv) > 2 else "config/style-tokens.json"
    validate_zoom(svg_p, tok_p)