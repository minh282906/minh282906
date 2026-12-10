import os
import re
import urllib.request

os.makedirs("icons", exist_ok=True)

HEADERS = {"User-Agent": "Mozilla/5.0"}

# (tên_file, [danh_sách_url_thử_theo_thứ_tự], màu_thay_thế_nếu_icon_đơn_sắc)
ICONS = [
    ("huggingface", [
        "https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/huggingface-color.svg",
        "https://cdn.simpleicons.org/huggingface/FFD21E",
    ], "#FFD21E"),
    ("onnx", [
        "https://cdn.simpleicons.org/onnx/4F9DFF",
    ], "#4F9DFF"),
    ("pandas", [
        "https://cdn.simpleicons.org/pandas/FFFFFF",
    ], "#FFFFFF"),
    ("numpy", [
        "https://cdn.simpleicons.org/numpy/4DABCF",
    ], "#4DABCF"),
    ("cuda", [
        "https://cdn.simpleicons.org/nvidia/76B900",
    ], "#76B900"),
    ("neo4j", [
        "https://cdn.simpleicons.org/neo4j/4581C3",
    ], "#4581C3"),
    ("uv", [
        "https://cdn.simpleicons.org/uv/DE5FE9",
    ], "#DE5FE9"),
    ("tampermonkey", [
        "https://cdn.simpleicons.org/tampermonkey/67D4F5",
    ], "#67D4F5"),
    ("claude", [
        "https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/claude-color.svg",
        "https://cdn.simpleicons.org/claude/D97757",
    ], "#D97757"),
    ("antigravity", [
        "https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/antigravity-color.svg",
        "https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/antigravity.svg",
    ], "#7DCFFF"),
    ("gemini", [
        "https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/gemini-color.svg",
        "https://cdn.simpleicons.org/googlegemini/8E75B2",
    ], "#8E75B2"),
    ("openai", [
        "https://raw.githubusercontent.com/lobehub/lobe-icons/master/packages/static-svg/icons/openai.svg",
    ], "#FFFFFF"),
]


def fetch_svg(urls):
    for url in urls:
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=15) as resp:
                return resp.read().decode("utf-8")
        except Exception:
            continue
    return None


def wrap_card(raw_svg, default_fill):
    m = re.search(r"<svg([^>]*)>(.*)</svg>", raw_svg, re.DOTALL | re.IGNORECASE)
    if not m:
        raise ValueError("Invalid SVG")
    attrs, inner = m.group(1), m.group(2)

    vb_m = re.search(r'viewBox\s*=\s*["\']([^"\']+)["\']', attrs, re.IGNORECASE)
    viewbox = vb_m.group(1) if vb_m else "0 0 24 24"

    inner = inner.replace("currentColor", default_fill)

    fill_m = re.search(r'\bfill\s*=\s*["\']([^"\']+)["\']', attrs, re.IGNORECASE)
    if fill_m:
        orig_fill = fill_m.group(1).replace("currentColor", default_fill)
        fill_attr = f' fill="{orig_fill}"'
    elif not re.search(r"\bfill\s*=", inner, re.IGNORECASE):
        fill_attr = f' fill="{default_fill}"'
    else:
        fill_attr = ""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">
  <rect width="256" height="256" fill="#242938" rx="60"/>
  <svg x="48" y="48" width="160" height="160" viewBox="{viewbox}"{fill_attr}>
    {inner.strip()}
  </svg>
</svg>
"""


for name, urls, color in ICONS:
    raw = fetch_svg(urls)
    if raw:
        with open(f"icons/{name}.svg", "w", encoding="utf-8") as f:
            f.write(wrap_card(raw, color))
        print(f"[OK] icons/{name}.svg")
    else:
        print(f"[FAIL] {name}")

# llama.cpp không có logo chuẩn trên Simple Icons/LobeHub nên tạo badge vector riêng đồng bộ khung
llamacpp_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">
  <rect width="256" height="256" fill="#242938" rx="60"/>
  <text x="128" y="118" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="52" font-weight="700" fill="#7DCFFF">llama</text>
  <text x="128" y="170" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="44" font-weight="700" fill="#FFFFFF">.cpp</text>
</svg>
"""
with open("icons/llamacpp.svg", "w", encoding="utf-8") as f:
    f.write(llamacpp_svg)
print("[OK] icons/llamacpp.svg")
