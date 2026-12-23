"""이력서·자기소개서 HTML을 세로 A4 PDF로 만듭니다. (바카티오 백엔드: resume-bct/, 바카티오 임팩트 주니어: resume-i/, 래티스 FDE: resume-rts/)

이력서는 웹 배치(본문 폭 1192px)를 그대로 축소해 A4 폭에 맞춥니다(style.css @media print).
화면 맞춤 확대(fit.js)는 인쇄에서 쓰지 않습니다.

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
# 지원처별 사이트 폴더. resume-bct/는 바카티오 백엔드, resume-i/는 바카티오 임팩트 주니어,
# resume-rts/는 래티스 FDE.
# 루트의 index.html 등은 예전 주소를 resume-bct/로 넘기는 이동 페이지다.
SITES = ["resume-bct/", "resume-i/", "resume-rts/"]
TARGETS = {}
for site in SITES:
    # 이력서는 웹과 같은 줄바꿈이 나오도록 맥(Apple SD Gothic Neo)에서 만들어 커밋한다.
    # CI(리눅스, Noto 폰트)에서는 글자 폭이 달라 줄바꿈이 바뀌므로 SKIP_RESUME=1로 건너뛴다.
    if os.environ.get("SKIP_RESUME") != "1":
        TARGETS[site + "index.html"] = site + "resume.pdf"
    TARGETS[site + "cover-letter.html"] = site + "cover-letter.pdf"
# ONLY_SITE=resume-i/ 처럼 지정하면 그 폴더만 만든다.
only = os.environ.get("ONLY_SITE")
if only:
    TARGETS = {h: f for h, f in TARGETS.items() if h.startswith(only)}


def main() -> None:
    with sync_playwright() as p:
        # CHROME_PATH를 지정하면 설치된 크롬을 사용합니다 (예: /usr/bin/google-chrome)
        chrome = os.environ.get("CHROME_PATH")
        browser = p.chromium.launch(executable_path=chrome) if chrome else p.chromium.launch()
        page = browser.new_page()
        for html, pdf in TARGETS.items():
            page.goto((ROOT / html).as_uri(), wait_until="networkidle")
            page.emulate_media(media="print")
            page.pdf(
                path=str(ROOT / pdf),
                format="A4",
                print_background=True,
                prefer_css_page_size=True,
            )
            print(f"{html} -> {pdf}")
        browser.close()


if __name__ == "__main__":
    main()
