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
    frame_margin = float(tokens["layout"]["frame_margin"])
    margin_req = float(tokens["layout"]["label_safe_padding"])

    labels = []
    leader_lines = []
    for elem in root.iter():
        tag = elem.tag.split("}")[-1]
        if elem.attrib.get("class") == "map-label" and "data-box" in elem.attrib:
            x, y, w, h = [float(v) for v in elem.attrib["data-box"].split(",")]
            text = elem.attrib.get("data-text", "")
            labels.append((text, x, y, w, h))
        elif tag == "line" and elem.attrib.get("stroke") == tokens["palette"]["ink_black"]:
            x1 = float(elem.attrib["x1"])
            y1 = float(elem.attrib["y1"])
            x2 = float(elem.attrib["x2"])
            y2 = float(elem.attrib["y2"])
            leader_lines.append((x1, y1, x2, y2))

    all_ok = True
    # Check 1: No orphan leader lines (every leader endpoint near a label box must have a matching label)
    for x1, y1, x2, y2 in leader_lines:
        matched = False
        for text, x, y, w, h in labels:
            cx = x + w / 2.0
            if abs(x1 - cx) <= 2.0 and (abs(y1 - y) <= 2.0 or abs(y1 - (y + h)) <= 2.0):
                matched = True
                break
        if not matched:
            print(f"  [TRƯỢT] Đường dẫn mồ côi thiếu nhãn tại ({x1},{y1}) -> ({x2},{y2})")
            all_ok = False

    for z in zoom_levels:
        tx = (vw - cw * z) / 2.0
        ty = (vh - ch * z) / 2.0
        cov_pct = ((cw * z) * (ch * z)) / (vw * vh) * 100.0
        eff_primary = tokens["strokes"]["primary"]
        fits_viewport = (cw * z <= vw) and (ch * z <= vh)

        print(f"--- Mức zoom z={z:.4f} (độ phủ khung ~{cov_pct:.1f}%, nét bù={eff_primary:.1f}px) ---")
        if not fits_viewport:
            print(f"  [LƯU Ý] Trạng thái pan/crop (canvas {cw*z:.0f}x{ch*z:.0f} > viewport {vw:.0f}x{vh:.0f}); bỏ qua kiểm tra căn giữa toàn cảnh.")
        elif tx < 0 or ty < 0:
            print(f"  [TRƯỢT] Canvas tràn viewport: tx={tx:.1f}, ty={ty:.1f}")
            all_ok = False
        else:
            print(f"  [ĐẠT] Căn giữa viewport: tx={tx:.1f}, ty={ty:.1f}")

        # Frame border in canvas coordinates
        fx1, fy1 = frame_margin, frame_margin
        fx2, fy2 = cw - frame_margin, ch - frame_margin

        for text, x, y, w, h in labels:
            est_text_w = len(text) * (tokens["typography"]["label_size"] * 0.54) * z + 24 * z
            if est_text_w > w * z:
                print(f"  [TRƯỢT] Chữ '{text}' có nguy cơ tràn hộp ({est_text_w:.0f}px > {w*z:.0f}px)")
                all_ok = False
            # Check inside frame border with >= margin_req at all zoom levels
            if x < fx1 + margin_req or y < fy1 + margin_req or (x + w) > fx2 - margin_req or (y + h) > fy2 - margin_req:
                print(f"  [TRƯỢT] Nhãn '{text}' vượt/sát viền khung ở z={z:.4f} ({x:.1f}..{x+w:.1f}, khung {fx1}..{fx2})")
                all_ok = False
            if fits_viewport:
                sx1, sy1 = tx + x * z, ty + y * z
                sx2, sy2 = tx + (x + w) * z, ty + (y + h) * z
                if sx1 < margin_req or sy1 < margin_req or sx2 > vw - margin_req or sy2 > vh - margin_req:
                    print(f"  [TRƯỢT] Nhãn '{text}' sát/vượt mép màn hình ({sx1:.0f}..{sx2:.0f})")
                    all_ok = False


    # Check overview_label_boxes screen-space right edge <= 1766 at z=0.6171 if present
    ov_boxes = tokens.get("motion", {}).get("overview_label_boxes", {})
    z_ov = 0.6171
    tx_ov = (vw - cw * z_ov) / 2.0
    ty_ov = (vh - ch * z_ov) / 2.0
    for mid, box in ov_boxes.items():
        sx1 = tx_ov + box["x"] * z_ov
        sx2 = tx_ov + (box["x"] + box["w"]) * z_ov
        sy1 = ty_ov + box["y"] * z_ov
        sy2 = ty_ov + (box["y"] + box["h"]) * z_ov
        if sx2 > 1766 or sx1 < margin_req or sy1 < margin_req or sy2 > vh - margin_req:
            print(f"  [TRƯỢT] Overview label '{mid}' screen box ({sx1:.1f}..{sx2:.1f}) vi phạm giới hạn <= 1766 hoặc lề {margin_req}px")
            all_ok = False

    if not all_ok:
        sys.exit(1)
    print("[PASS] Kiểm tra đa mức zoom đạt.")


if __name__ == "__main__":
    svg_p = sys.argv[1] if len(sys.argv) > 1 else "frames/frame1_austronesia.svg"
    tok_p = sys.argv[2] if len(sys.argv) > 2 else "config/style-tokens.json"
    validate_zoom(svg_p, tok_p)
