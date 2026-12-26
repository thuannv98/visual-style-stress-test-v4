import sys
import re
import math
import xml.etree.ElementTree as ET

ALLOWED_COLORS = {
    "#EFE6D2", "#231F20", "#C8372D", "#E0AE3A", "#2D4A7C", "#F8F3E8",
    "NONE", "TRANSPARENT", "WHITE", "BLACK"
}
ALLOWED_STROKES = {8.0, 3.0, 0.0}
FORBIDDEN_TAGS = {"linearGradient", "radialGradient", "filter", "image", "feGaussianBlur"}

FRAME_MARGIN = 60
SAFE_PADDING = 24  # Cách viền khung ít nhất 24px


def parse_number(val, default=0.0):
    if not val:
        return default
    m = re.search(r"-?\d+(\.\d+)?", str(val))
    return float(m.group(0)) if m else default


def get_attr(elem, name):
    # Hỗ trợ cả kebab-case (SVG) và camelCase
    val = elem.attrib.get(name)
    if val is not None:
        return val
    style = elem.attrib.get("style", "")
    m = re.search(rf"{name}\s*:\s*([^;]+)", style)
    return m.group(1).strip() if m else None


def extract_path_points(d):
    nums = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", d or "")]
    pts = []
    for i in range(0, len(nums) - 1, 2):
        pts.append((nums[i], nums[i + 1]))
    return pts


def seg_intersects_box(p1, p2, box):
    bx1, by1, bx2, by2 = box
    # Lấy mẫu 25 điểm trên đoạn thẳng để kiểm tra giao cắt chính xác
    for i in range(26):
        t = i / 25.0
        x = p1[0] + (p2[0] - p1[0]) * t
        y = p1[1] + (p2[1] - p1[1]) * t
        if bx1 <= x <= bx2 and by1 <= y <= by2:
            return True
    return False


def validate_svg(file_path):
    try:
        tree = ET.parse(file_path)
        root = tree.getroot()
    except Exception as e:
        print(f"[ERROR] Không đọc được tệp SVG: {e}")
        sys.exit(1)

    width = parse_number(root.attrib.get("width"), 2800)
    height = parse_number(root.attrib.get("height"), 1080)

    safe_x1 = FRAME_MARGIN + SAFE_PADDING
    safe_y1 = FRAME_MARGIN + SAFE_PADDING
    safe_x2 = width - FRAME_MARGIN - SAFE_PADDING
    safe_y2 = height - FRAME_MARGIN - SAFE_PADDING

    errors = []
    parent_map = {c: p for p in root.iter() for c in p}

    # 1. Quét toàn bộ cây (kể cả bên trong <defs> và <mask>)
    route_segments = []
    coast_segments = []
    label_boxes = []

    for elem in root.iter():
        tag = elem.tag.split("}")[-1]
        elem_id = elem.attrib.get("id", "")

        if tag in FORBIDDEN_TAGS:
            errors.append(f"[THẺ CẤM] Phát hiện <{tag}> (id='{elem_id}').")

        # Bỏ qua kiểm tra màu/nét bên trong <mask>
        ancestors = []
        curr = elem
        while curr in parent_map:
            curr = parent_map[curr]
            ancestors.append(curr.tag.split("}")[-1])
        if "mask" in ancestors:
            continue

        # Kiểm tra độ dày nét (bao gồm cả nét gạch biển trong <pattern>)
        sw_raw = get_attr(elem, "stroke-width")
        if sw_raw is not None:
            sw = parse_number(sw_raw, -1)
            if sw not in ALLOWED_STROKES:
                ctx = f" trong <{ancestors[0]}>" if ancestors else ""
                errors.append(
                    f"[NÉT] Độ dày nét không hợp lệ '{sw_raw}' trên <{tag} id='{elem_id}'>{ctx} (Chỉ cho phép 8px hoặc 3px)."
                )

        # Kiểm tra màu sắc
        for prop in ("stroke", "fill"):
            c = get_attr(elem, prop)
            if c and not c.startswith("url("):
                if c.strip().upper() not in ALLOWED_COLORS:
                    errors.append(
                        f"[MÀU] Màu ngoài bảng '{c}' ở '{prop}' trên <{tag} id='{elem_id}'>."
                    )

        # Thu thập tọa độ tuyến đỏ và bờ đảo
        if tag == "path":
            pts = extract_path_points(elem.attrib.get("d", ""))
            segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
            if "route" in elem_id:
                route_segments.extend((elem_id, s[0], s[1]) for s in segs)
            elif "land" in elem_id:
                coast_segments.extend((elem_id, s[0], s[1]) for s in segs)

        # Thu thập hộp nhãn (<g class="map-label" data-box="x,y,w,h">)
        if elem.attrib.get("class") == "map-label" and "data-box" in elem.attrib:
            bx, by, bw, bh = [float(v) for v in elem.attrib["data-box"].split(",")]
            label_text = elem.attrib.get("data-text", elem_id)
            label_boxes.append((label_text, (bx, by, bx + bw, by + bh)))

    # 2. Kiểm tra nhãn nằm gọn trong vùng an toàn và không đè tuyến/đảo
    for text, (bx1, by1, bx2, by2) in label_boxes:
        if bx1 < safe_x1 or by1 < safe_y1 or bx2 > safe_x2 or by2 > safe_y2:
            errors.append(
                f"[NHÃN NGOÀI VÙNG AN TOÀN] Nhãn '{text}' ({bx1:.0f},{by1:.0f} -> {bx2:.0f},{by2:.0f}) "
                f"vi phạm khoảng cách tối thiểu {SAFE_PADDING}px tới viền khung ({safe_x1:.0f},{safe_y1:.0f} -> {safe_x2:.0f},{safe_y2:.0f})."
            )

        for rid, p1, p2 in route_segments:
            if seg_intersects_box(p1, p2, (bx1, by1, bx2, by2)):
                errors.append(f"[VA CHẠM TUYẾN] Hộp nhãn '{text}' đè lên tuyến đường '{rid}'.")

        for cid, p1, p2 in coast_segments:
            if seg_intersects_box(p1, p2, (bx1, by1, bx2, by2)):
                errors.append(f"[VA CHẠM ĐẢO] Hộp nhãn '{text}' đè lên đường bờ biển '{cid}'.")

    if errors:
        print(f"[FAIL] Tệp {file_path} không đạt tiêu chuẩn:")
        for err in errors:
            print(f" - {err}")
        sys.exit(1)

    print(f"[PASS] Tệp {file_path} đạt 100% tiêu chuẩn luật v0.1 (Nét 3px/8px, màu chuẩn, {len(label_boxes)} nhãn an toàn).")
    sys.exit(0)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Sử dụng: python validate_svg.py <path_to_svg>")
        sys.exit(1)
    validate_svg(sys.argv[1])