"""Play 스토어 그래픽 만들기: 앱 아이콘(512x512)과 그래픽 이미지(1024x500).

    python3 store/make_graphics.py

iOS 앱 아이콘(1024px)과 앱 글꼴(Pretendard GOV)에서 만들어요. 로고나 색을 바꾸면 다시 실행하세요.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ICON = next(ROOT.glob("iosApp/*/Assets.xcassets/AppIcon.appiconset/AppIcon.png"))
FONT = ROOT / "shared/res/font/pretendard_gov_variable.ttf"
OUT = ROOT / "store/graphics"
TOP_LEFT, BOTTOM_RIGHT = (0x11, 0x37, 0xAF), (0x07, 0x14, 0x48)  # ic_launcher_background.xml


def gradient(w: int, h: int) -> Image.Image:
    img = Image.new("RGB", (w, h))
    px = img.load()
    for y in range(h):
        for x in range(w):
            t = (x / w + y / h) / 2
            px[x, y] = tuple(round(a + (b - a) * t) for a, b in zip(TOP_LEFT, BOTTOM_RIGHT))
    return img


def font(size: int, weight: int) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONT), size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    icon = Image.open(ICON).convert("RGB")
    icon.resize((512, 512), Image.LANCZOS).save(OUT / "icon-512.png")

    # 로고(흰색 부분)만 떼어 내기
    mark = icon.crop((160, 160, 864, 864))
    alpha = mark.convert("L").point(lambda v: 255 if v > 200 else (0 if v < 90 else int((v - 90) * 255 / 110)))
    white = Image.new("RGBA", mark.size, (255, 255, 255, 0))
    white.putalpha(alpha)

    feature = gradient(1024, 500)
    logo = white.resize((300, 300), Image.LANCZOS)
    feature.paste(logo, (90, 100), logo)
    draw = ImageDraw.Draw(feature)
    draw.text((450, 150), "GCFL Archive", font=font(78, 800), fill="white")
    draw.text((454, 262), "급식·시간표·공지·기출을 한 곳에서", font=font(36, 500), fill=(220, 228, 255))
    draw.text((454, 318), "과천외고 학생과 선생님을 위한 학교생활 앱", font=font(28, 400), fill=(180, 194, 240))
    feature.save(OUT / "feature-graphic-1024x500.png")
    print("saved", *sorted(p.name for p in OUT.iterdir()))


if __name__ == "__main__":
    main()
