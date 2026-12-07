"""이력서·자기소개서 HTML을 PDF로 만듭니다.

- 이력서(resume.pdf): 웹 화면과 같은 비율·줄바꿈을 유지하도록, 넓은 화면(1560px)으로
  렌더링한 뒤 가로 A4에 맞게 축소합니다.
- 자기소개서(cover-letter.pdf): 세로 A4 인쇄 스타일(style.css의 @media print)로 만듭니다.

포트폴리오 PDF(portfolio.pdf)는 노션에서 내보낸 파일을 그대로 쓰므로 여기서 만들지 않습니다.

사용법 (저장소 루트에서):
    pip install playwright
    python -m playwright install chromium
    python scripts/build_pdfs.py
"""
import os
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent

# 이력서 PDF는 어느 환경에서 빌드해도 같도록 Noto Sans CJK KR로 고정한다.
# Noto는 맥 기본 한글 폰트보다 글자 폭이 넓어서, 1640px에서 렌더링해야
# 웹(1560px, 맥 기본 폰트)과 줄바꿈이 같아진다.
RESUME_VIEWPORT = 1640
LANDSCAPE_MM = (297, 210)
MARGIN_MM = 12
PX_PER_MM = 96 / 25.4

# 화면 스타일 그대로 PDF로 옮길 때 덧붙이는 규칙
RESUME_PDF_CSS = f"""
@page {{ size: A4 landscape; margin: {MARGIN_MM}mm; }}
html {{ zoom: 1 !important; }}
.doc-nav, .pdf-notice {{ display: none !important; }}
.page {{ padding: 0 !important; }}
.wide-page {{ --page: {RESUME_VIEWPORT}px; }}
body {{ font-family: "Noto Sans CJK KR", sans-serif; }}
body {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
/* 쪽 나눔: 큰 블록은 나뉘어도 되고, 한 줄·한 카드는 잘리지 않게 */
.callout, li, .strengths, .row, h1, h2, h3 {{ break-inside: avoid; }}
h1, h2, h3, .tags {{ break-after: avoid; }}
"""


def build_resume(page) -> None:
    page.set_viewport_size({"width": RESUME_VIEWPORT, "height": 1000})
    page.goto((ROOT / "index.html").as_uri(), wait_until="networkidle")
    page.emulate_media(media="screen")
    page.add_style_tag(content=RESUME_PDF_CSS)
    content_px = page.evaluate("document.querySelector('main').getBoundingClientRect().width")
    printable_px = (LANDSCAPE_MM[0] - 2 * MARGIN_MM) * PX_PER_MM
    scale = round(printable_px / content_px, 3)
    page.pdf(
        path=str(ROOT / "resume.pdf"),
        format="A4",
        landscape=True,
        scale=scale,
        print_background=True,
        margin={side: f"{MARGIN_MM}mm" for side in ("top", "bottom", "left", "right")},
    )
    print(f"index.html -> resume.pdf (가로 A4, 축소 {scale})")


def build_cover_letter(page) -> None:
    page.set_viewport_size({"width": 1280, "height": 1000})
    page.goto((ROOT / "cover-letter.html").as_uri(), wait_until="networkidle")
    page.emulate_media(media="print")
    page.pdf(
        path=str(ROOT / "cover-letter.pdf"),
        format="A4",
        print_background=True,
        prefer_css_page_size=True,
    )
    print("cover-letter.html -> cover-letter.pdf")


def main() -> None:
    with sync_playwright() as p:
        # CHROME_PATH를 지정하면 설치된 크롬을 사용합니다 (예: /usr/bin/google-chrome)
        chrome = os.environ.get("CHROME_PATH")
        browser = p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()
        page = browser.new_page()
        build_resume(page)
        build_cover_letter(page)
        browser.close()


if __name__ == "__main__":
    main()
