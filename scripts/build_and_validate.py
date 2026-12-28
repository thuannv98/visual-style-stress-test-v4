import json
import math
import os
import re
import sys
import xml.etree.ElementTree as ET


def project(lon, lat, proj):
    norm_lon = lon + 360.0 if (lon < 0 and proj["lon_max"] > 180) else lon
    margin = 60.0
    usable_w = proj["canvas_width"] - 2 * margin
    usable_h = proj["canvas_height"] - 2 * margin
    x = margin + ((norm_lon - proj["lon_min"]) / (proj["lon_max"] - proj["lon_min"])) * usable_w
    y = margin + ((proj["lat_max"] - lat) / (proj["lat_max"] - proj["lat_min"])) * usable_h
    return round(x, 1), round(y, 1)


def seg_intersects_box(p1, p2, box):
    bx1, by1, bx2, by2 = box
    for i in range(41):
        t = i / 40.0
        x = p1[0] + (p2[0] - p1[0]) * t
        y = p1[1] + (p2[1] - p1[1]) * t
        if bx1 <= x <= bx2 and by1 <= y <= by2:
            return True
    return False


def build_svg(tokens, map_data, out_svg_path):
    p = map_data["projection"]
    w, h = p["canvas_width"], p["canvas_height"]
    pal = tokens["palette"]
    st = tokens["strokes"]
    sea = tokens["sea_pattern"]
    wb = tokens["woodblock"]
    margin = tokens["layout"]["frame_margin"]

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">',
        "  <defs>",
        f'    <pattern id="sea_hatch" width="{sea["tile_size"]}" height="{sea["tile_size"]}" patternUnits="userSpaceOnUse">',
        f'      <line x1="0" y1="{sea["tile_size"]}" x2="{sea["tile_size"]}" y2="0" stroke="{pal[sea["color_key"]]}" stroke-width="{sea["stroke_width"]}" />',
        "    </pattern>",
        "  </defs>",
        f'  <rect x="0" y="0" width="{w}" height="{h}" fill="{pal["paper"]}" />',
        f'  <rect x="{margin}" y="{margin}" width="{w - 2*margin}" height="{h - 2*margin}" fill="url(#sea_hatch)" stroke="{pal["ink_black"]}" stroke-width="{st["primary"]}" />',
        f'  <g id="land_fills" transform="translate({wb["offset_x"]}, {wb["offset_y"]})" fill="{pal["shell_white"]}">',
    ]
    for lm in map_data["landmasses"]:
        pts = [project(lon, lat, p) for lon, lat in lm["coords"]]
        d = "M " + " L ".join(f"{x},{y}" for x, y in pts) + " Z"
        lines.append(f'    <path id="fill_{lm["id"]}" d="{d}" />')
    lines.append("  </g>")

    lines.append(f'  <g id="land_strokes" fill="none" stroke="{pal["ink_black"]}" stroke-linecap="round" stroke-linejoin="round">')
    for lm in map_data["landmasses"]:
        pts = [project(lon, lat, p) for lon, lat in lm["coords"]]
        d = "M " + " L ".join(f"{x},{y}" for x, y in pts) + " Z"
        sw = st["detail"] if lm.get("size") == "small" else st["primary"]
        lines.append(f'    <path id="land_{lm["id"]}" d="{d}" stroke-width="{sw}" />')
    lines.append("  </g>")

    lines.append(f'  <g id="routes" fill="none" stroke="{pal["vermilion"]}" stroke-width="{st["primary"]}" stroke-linecap="round" stroke-linejoin="round">')
    for rt in map_data["routes"]:
        pts = [project(lon, lat, p) for lon, lat in rt["waypoints"]]
        d = "M " + " L ".join(f"{x},{y}" for x, y in pts)
        dash = f' stroke-dasharray="{tokens["motion"]["dash_pattern"]}"' if rt.get("is_dashed", True) else ""
        lines.append(f'    <path id="{rt["id"]}" d="{d}"{dash} />')
    lines.append("  </g>")

    lines.append('  <g id="milestones">')
    for ms in map_data["milestones"]:
        cx, cy = project(ms["lon"], ms["lat"], p)
        lb = ms["label_box"]
        if "leader_to" in ms:
            lx = lb["x"] + lb["w"] / 2.0
            ly = lb["y"] if ms["leader_to"][1] < lb["y"] else lb["y"] + lb["h"]
            tx, ty = ms["leader_to"]
            lines.append(f'    <line x1="{lx:.1f}" y1="{ly:.1f}" x2="{tx}" y2="{ty}" stroke="{pal["ink_black"]}" stroke-width="{st["detail"]}" />')
        lines.append(f'    <circle id="{ms["id"]}" cx="{cx}" cy="{cy}" r="7" fill="{pal["paper"]}" stroke="{pal["ink_black"]}" stroke-width="{st["detail"]}" />')
    lines.append("  </g>")

    lines.append('  <g id="labels">')
    for ms in map_data["milestones"]:
        lb = ms["label_box"]
        fsize = tokens["typography"]["sub_label_size"] if ms.get("sub_label") else tokens["typography"]["label_size"]
        box_str = f'{lb["x"]},{lb["y"]},{lb["w"]},{lb["h"]}'
        lines.append(f'    <g class="map-label" data-text="{ms["label"]}" data-box="{box_str}">')
        lines.append(f'      <rect x="{lb["x"]}" y="{lb["y"]}" width="{lb["w"]}" height="{lb["h"]}" fill="{pal["paper"]}" stroke="{pal["ink_black"]}" stroke-width="{st["detail"]}" />')
        lines.append(f'      <text x="{lb["x"] + 14}" y="{lb["y"] + lb["h"] - 13}" font-family="Georgia, serif" font-size="{fsize}" font-weight="bold" fill="{pal["ink_black"]}">{ms["label"]}</text>')
        lines.append("    </g>")
    lines.append("  </g>")
    lines.append("</svg>")

    os.makedirs(os.path.dirname(out_svg_path), exist_ok=True)
    with open(out_svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def validate_svg(svg_path, tokens):
    tree = ET.parse(svg_path)
    root = tree.getroot()
    w = float(root.attrib["width"])
    h = float(root.attrib["height"])
    margin = tokens["layout"]["frame_margin"]
    pad = tokens["layout"]["label_safe_padding"]
    allowed_colors = {v.upper() for v in tokens["palette"].values()} | {"NONE", "TRANSPARENT"}
    allowed_strokes = {float(tokens["strokes"]["primary"]), float(tokens["strokes"]["detail"]), 0.0}

    errors = []
    route_segs, coast_segs, label_boxes = [], [], []
    red_length = 0.0

    for elem in root.iter():
        tag = elem.tag.split("}")[-1]
        eid = elem.attrib.get("id", "")
        if tag in {"linearGradient", "radialGradient", "filter", "image", "feGaussianBlur"}:
            errors.append(f"[THẺ CẤM] <{tag}>")

        sw = elem.attrib.get("stroke-width")
        if sw is not None and float(sw) not in allowed_strokes:
            errors.append(f"[ĐỘ DÀY NÉT] {sw}px trên <{tag} id='{eid}'>")

        for prop in ("stroke", "fill"):
            c = elem.attrib.get(prop)
            if c and not c.startswith("url(") and c.upper() not in allowed_colors:
                errors.append(f"[BẢNG MÀU] Màu ngoài bảng '{c}' trên <{tag} id='{eid}'>")

        if tag == "path":
            nums = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", elem.attrib.get("d", ""))]
            pts = [(nums[i], nums[i + 1]) for i in range(0, len(nums) - 1, 2)]
            if elem.attrib.get("d", "").endswith("Z") and pts:
                pts.append(pts[0])
            segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
            if eid.startswith("route_"):
                route_segs.extend((eid, s[0], s[1]) for s in segs)
                for p1, p2 in segs:
                    red_length += math.hypot(p2[0] - p1[0], p2[1] - p1[1])
            elif eid.startswith("land_"):
                coast_segs.extend((eid, s[0], s[1]) for s in segs)

        if elem.attrib.get("class") == "map-label":
            bx, by, bw, bh = [float(v) for v in elem.attrib["data-box"].split(",")]
            label_boxes.append((elem.attrib["data-text"], (bx, by, bx + bw, by + bh)))

    safe_x1, safe_y1 = margin + pad, margin + pad
    safe_x2, safe_y2 = w - margin - pad, h - margin - pad

    for text, (bx1, by1, bx2, by2) in label_boxes:
        if bx1 < safe_x1 or by1 < safe_y1 or bx2 > safe_x2 or by2 > safe_y2:
            errors.append(f"[NHÃN NGOÀI VÙNG AN TOÀN] '{text}' ({bx1},{by1}->{bx2},{by2})")
        for rid, p1, p2 in route_segs:
            if seg_intersects_box(p1, p2, (bx1, by1, bx2, by2)):
                errors.append(f"[NHÃN ĐÈ TUYẾN] '{text}' cắt qua '{rid}'")
        for cid, p1, p2 in coast_segs:
            if seg_intersects_box(p1, p2, (bx1, by1, bx2, by2)):
                errors.append(f"[NHÃN ĐÈ ĐẢO] '{text}' cắt qua '{cid}'")

    min_gap = tokens["layout"].get("label_min_gap", 12)
    for i in range(len(label_boxes)):
        t1, (ax1, ay1, ax2, ay2) = label_boxes[i]
        for j in range(i + 1, len(label_boxes)):
            t2, (bx1, by1, bx2, by2) = label_boxes[j]
            dx = max(0.0, bx1 - ax2, ax1 - bx2)
            dy = max(0.0, by1 - ay2, ay1 - by2)
            # If overlapping or gap in both axes is smaller than min_gap when boxes are near
            if ax1 < bx2 and ax2 > bx1:
                gap_y = max(0.0, by1 - ay2, ay1 - by2)
                if gap_y < min_gap:
                    errors.append(f"[KHOẢNG CÁCH NHÃN] '{t1}' và '{t2}' cách nhau {gap_y:.1f}px (< {min_gap}px)")
            elif ay1 < by2 and ay2 > by1:
                gap_x = max(0.0, bx1 - ax2, ax1 - bx2)
                if gap_x < min_gap:
                    errors.append(f"[KHOẢNG CÁCH NHÃN] '{t1}' và '{t2}' cách nhau {gap_x:.1f}px (< {min_gap}px)")
            else:
                dist = math.hypot(dx, dy)
                if dist < min_gap:
                    errors.append(f"[KHOẢNG CÁCH NHÃN] '{t1}' và '{t2}' cách nhau {dist:.1f}px (< {min_gap}px)")

    red_area_pct = ((red_length * (16.0 / 28.0) * tokens["strokes"]["primary"]) / (w * h)) * 100.0
    if red_area_pct > tokens["layout"]["max_red_area_percent"]:
        errors.append(f"[DIỆN TÍCH ĐỎ] {red_area_pct:.2f}% vượt ngưỡng")

    print(f"=== KẾT QUẢ KIỂM TRA: {svg_path} ===")
    print(f"  - Bảng màu: {'ĐẠT' if not any('[BẢNG MÀU]' in e for e in errors) else 'TRƯỢT'}")
    print(f"  - Độ dày nét (8px / 3px): {'ĐẠT' if not any('[ĐỘ DÀY NÉT]' in e for e in errors) else 'TRƯỢT'}")
    print(f"  - Diện tích màu đỏ: {red_area_pct:.2f}% -> {'ĐẠT' if red_area_pct <= tokens['layout']['max_red_area_percent'] else 'TRƯỢT'}")
    print(f"  - Nhãn nằm trọn trong khung (lề >= {pad}px): {'ĐẠT' if not any('[NHÃN NGOÀI' in e for e in errors) else 'TRƯỢT'}")
    print(f"  - Nhãn không cắt tuyến đỏ hay bờ đảo: {'ĐẠT' if not any('[NHÃN ĐÈ' in e for e in errors) else 'TRƯỢT'}")
    print(f"  - Khoảng cách tối thiểu giữa nhãn (>= {min_gap}px): {'ĐẠT' if not any('[KHOẢNG CÁCH NHÃN]' in e for e in errors) else 'TRƯỢT'}")

    if errors:
        for e in errors:
            print(f"  [LỖI] {e}")
        sys.exit(1)
    print("  => TỔNG KẾT: ĐẠT 100% TIÊU CHUẨN.\n")


if __name__ == "__main__":
    with open("config/style-tokens.json", encoding="utf-8") as f:
        tokens = json.load(f)
    for map_file, out_svg in [
        ("data/map_austronesia.json", "frames/frame1_austronesia.svg"),
        ("data/map_zheng_he.json", "frames/demo_zheng_he.svg"),
    ]:
        with open(map_file, encoding="utf-8") as f:
            mdata = json.load(f)
        build_svg(tokens, mdata, out_svg)
        validate_svg(out_svg, tokens)
