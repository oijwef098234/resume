# 김정욱 이력서 · 포트폴리오 · 자기소개서

GitHub Pages로 배포하는 정적 사이트입니다.

| 페이지 | 파일 | PDF로 저장 시 파일명 |
|---|---|---|
| 이력서 | `index.html` | `김정욱_이력서.pdf` (`resume.pdf`) |
| 포트폴리오 | `portfolio.html` | `김정욱_포트폴리오.pdf` (`portfolio.pdf`) |
| 자기소개서 | `cover-letter.html` | `김정욱_자기소개서.pdf` (`cover-letter.pdf`) |

## 처음 배포하기

1. GitHub에서 **`resume`** 이라는 이름으로 Public 저장소를 만듭니다.
2. 이 폴더의 파일을 전부 올리고 `main` 브랜치에 push합니다. (`.github` 폴더도 꼭 포함)
3. 저장소 **Settings → Pages → Build and deployment → Source** 를 **GitHub Actions** 로 바꿉니다.
4. **Actions** 탭에서 배포가 끝나면(1~2분) 아래 주소로 열립니다.
   - https://oijwef098234.github.io/resume/
   - https://oijwef098234.github.io/resume/portfolio.html
   - https://oijwef098234.github.io/resume/cover-letter.html

> 저장소 이름을 `resume`이 아닌 다른 이름으로 하면, `index.html` 안의 Portfolio·자기소개서 링크 주소도 같이 바꿔 주세요.

## 수정하기

- **이력서 · 자기소개서**: HTML을 고치고 push하면, GitHub Actions가 PDF를 다시 만들어 함께 배포합니다.
- **포트폴리오 PDF**: 노션 포트폴리오를 PDF로 내보낸 뒤 `portfolio.pdf`로 이름을 바꿔 덮어쓰고 push합니다.
  웹 화면(`portfolio.html`)은 노션과 별개라서, 내용을 바꿨다면 HTML도 같이 고쳐 주세요.

## 내 컴퓨터에서 PDF 만들기 (선택)

```bash
pip install playwright
python -m playwright install chromium
python scripts/build_pdfs.py
```
