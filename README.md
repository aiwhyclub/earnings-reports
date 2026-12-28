# anthropic-ipo

Anthropic(ANT) 나스닥 상장 분석과 Claude 2026 기능 종합 프로젝트의 소스와 결과물입니다.
기준일은 2026-12-25입니다(미국·한국 휴장이라 최종 거래일 2026-12-24 종가 사용). 교육용 분석이며 투자 권유가 아닙니다.

## 폴더 구성

| 경로 | 내용 |
|---|---|
| `app/` | 웹에 배포되는 대시보드 앱 |
| `outputs/` | 엑셀, PPT, PDF, HTML, SVG, 문서, 영상 결과물 |
| `report/` | 데이터와 문서·앱 생성 스크립트 |
| `video/` | 영상 생성 스크립트 |
| `vercel.json` | Vercel 배포 설정 |

## 결과물 (`outputs/`)

| 파일 | 내용 |
|---|---|
| `Anthropic_IPO_분석.xlsx` | 엑셀 7개 시트, 수식 244개 (손익, 지표, 공모·밸류, 주가, 기능 DB 129건, 출처) |
| `Anthropic_IPO_리포트.pptx` / `.pdf` | 네오브루탈리즘 PPT 16장 |
| `PPT_템플릿_네오브루탈.zip` | 다이나믹 템플릿 (`deck_spec.json` + `render_deck.js`) |
| `Anthropic_IPO_인터랙티브.html` | 6탭 인터랙티브 HTML 리포트 |
| `Claude2026_3트랙_다이어그램.svg` | 모델 · 제품·플랫폼 · 자본시장 3트랙 다이어그램 |
| `Anthropic_IPO_핵심요약.md` | 핵심 요약 |
| `Anthropic_IPO_영상스토리보드.md` | 처음 기획한 10장면 스토리보드 |
| `Anthropic_IPO_모션그래픽_v3.mp4` | 최종 영상(기준일 2026-12-25): 16:9, 3분 15초, OmniVoice 나레이션 1.3배속, 숫자 자막 |

## 대시보드 앱 (`app/`)

`app/index.html`은 위 결과물 전체를 17개 화면으로 보여 주는 대시보드입니다.
달러 금액에는 원화를 함께 표시합니다(1,338.20원/USD, 서울외국환중개 매매기준율 2026-12-24).
`index.html`이 같은 폴더의 영상·슬라이드 이미지·다이어그램을 상대 경로로 읽으므로, 폴더째 정적 서버로 엽니다.

```bash
cd app && python3 -m http.server 8765
# 브라우저에서 http://localhost:8765/index.html
```

## 웹 배포 (Vercel)

`app/` 폴더를 정적 사이트로 배포합니다. 설정은 저장소 루트의 `vercel.json`에 있습니다.

| 설정 | 값 | 의미 |
|---|---|---|
| `framework` | `null` | 프레임워크 없음(Vercel의 "Other") |
| `installCommand`, `buildCommand` | 빈 문자열 | 설치·빌드 단계 없음. 빌드된 `app/`을 그대로 사용 |
| `outputDirectory` | `app` | 웹에 공개되는 폴더. `report/`, `video/`, `outputs/`는 사이트에 포함되지 않음 |

### 처음 연결할 때

1. [vercel.com/new](https://vercel.com/new)를 열고 GitHub 계정으로 로그인합니다.
2. **Import Git Repository**에서 `aiwhyclub/anthropic-ipo`를 찾아 **Import**를 누릅니다.
   목록에 없으면 Vercel GitHub 앱에 이 저장소 접근 권한을 줍니다.
3. 설정은 바꾸지 않고 **Deploy**를 누릅니다. `vercel.json` 값이 적용됩니다.

환경 변수와 API 키는 필요하지 않습니다.

### 연결한 뒤

- `main`에 푸시하면 운영 사이트가 자동으로 다시 배포됩니다.
- 다른 브랜치에 푸시하면 미리보기 주소가 만들어집니다.

### 데이터를 갱신할 때

1. `report/data.py`, `report/features.py`를 고칩니다.
2. `report/build_dash.py`를 실행해 `app/index.html`을 다시 만듭니다.
3. 바뀐 `app/`을 커밋하고 `main`에 푸시합니다.

### 배포 전에 로컬에서 확인

```bash
npx vercel build   # 결과: .vercel/output/static (app/과 같은 파일)
```

## 소스

### `report/` 데이터와 문서 생성

| 파일 | 역할 |
|---|---|
| `data.py` | SEC 424B4 손익, 공모 조건, 비공개 투자, 주가, Yahoo 시가총액 |
| `features.py` | 2026 기능 129건 (날짜, 분류, 기능, 단계, 출처) |
| `krw.py`, `krw_inject.html` | 달러 → 원화 변환 (Python / 브라우저) |
| `build_xlsx.py` | 엑셀 생성 (openpyxl, 이후 LibreOffice로 재계산) |
| `deck_spec.json`, `render_deck.js` | PPT 생성 (pptxgenjs) |
| `build_html.py` | 6탭 인터랙티브 HTML |
| `build_svg.py` | 3트랙 다이어그램 SVG |
| `build_dash.py`, `dash_template.html` | 대시보드 앱 빌드 (현재 버전) |
| `build_app.py`, `app_template.html` | 대시보드 이전의 한 페이지 앱 (이전 버전) |

### `video/` 모션그래픽 영상

| 파일 | 역할 |
|---|---|
| `script.py` | 나레이션 원고 16장면 (음성 합성용 한글 숫자 표기) |
| `captions.py` | 화면 자막 16장면 (숫자 표기, 원고와 문장 단위로 맞춤) |
| `engine.py`, `scenes.py`, `render.py` | PIL로 프레임을 그려 ffmpeg으로 장면별 mp4 인코딩 |
| `tts_mimic3.py`, `durs_v1.json` | v1 나레이션 (sherpa-onnx, mimic3 KSS) |
| `omnivoice/`, `post_v2.sh`, `durs_v2.json` | v2 나레이션 (OmniVoice, k2-fsa) 생성 → 1.3배속 → 재렌더링 → 합치기 |
| `omnivoice/gen_v3.py`, `post_v3.sh`, `durs_v3.json` | v3(기준일 12/25): 숫자가 바뀐 6장면만 다시 생성하고 전체 재렌더링 |

## 다시 실행할 때 주의

- 스크립트는 작업 당시 경로(`/home/claude/ant`, `/home/claude/vid`, `/home/claude/vid2`, `/home/claude/ov`, `/home/claude/app`)를 그대로 쓰고 있습니다. 다른 위치에서 실행하려면 경로를 바꿔야 합니다.
- 음성 모델(OmniVoice 약 3.1GB, mimic3)과 중간 파일(wav, 장면별 mp4)은 저장소에 넣지 않았습니다. `video/omnivoice/setup.sh`가 모델을 받습니다.
- 필요한 도구: Python 3 (openpyxl, Pillow, markdown, playwright), Node.js (pptxgenjs), ffmpeg, LibreOffice.

## 데이터 출처

- SEC 424B4 투자설명서, 공모가 확정 FWP (2026-11-18)
- Anthropic 뉴스룸, claude.com changelog
- Yahoo Finance (주가, 시가총액: 전체 클래스 포함 추정, 원문 미대조)
- 서울외국환중개 매매기준율 (원화 환산)
