# earnings-reports

미국 상장사 이름이나 티커를 넣으면 최근 3년 실적을 차트와 엑셀로 보여 주는 웹 서비스입니다.
Anthropic(ANT)은 상장 분석과 Claude 2026 기능까지 담은 확장판 결과를 함께 제공합니다.
교육용이며 투자 권유가 아닙니다.

**웹에서 보기:** https://earnings-reports-viewer.vercel.app

| 화면 | 주소 |
|---|---|
| 과제 소개 (첫 화면) | https://earnings-reports-viewer.vercel.app |
| 기업 실적 조회 | https://earnings-reports-viewer.vercel.app/#lookup |
| 로드맵 | https://earnings-reports-viewer.vercel.app/#roadmap |

**쓰는 사람:** 보고서를 작성하는 직장인, 미국 주식에 관심 있는 사람들

## 서비스 구성

네 화면이 모두 `app/index.html` 한 파일에 들어 있습니다.

| 구분 | 입력 | 결과 |
|---|---|---|
| **소개** 과제 소개 | 없음 (사이트를 열면 처음 나옴) | 누가 쓰는지, 지금 불편한 점, 바뀌는 숫자. "시연 시작"을 누르면 기본 화면으로 이동 |
| **기본** 기업 실적 조회 | 한글 이름, 영어 이름, 티커 (예: 애플, Tesla, NVDA) | 매출·영업이익·순이익 3개년 차트, 쉬운 문장 요약, 상세 표, 엑셀 내려받기 |
| **확장판** Anthropic IPO | 앤트로픽 또는 ANT 검색, 왼쪽 메뉴의 확장판 | 기본 결과와 17개 분석 화면 (상장 일정, 공모, 주가, 계산기, 기능 DB, 영상 등) |
| **계획** 로드맵 | 없음 | 일주일 뒤, 한 달 뒤, 세 달 뒤에 할 일과 달라지는 점. 맨 아래에 간단 회고 |

- 소개와 로드맵은 발표용 전체 화면입니다. 1280×720 이상의 가로 화면에서 스크롤 없이 들어가고, 가장 작은 글자가 24px입니다.
- 소개의 "18개 → 0개, 27개 → 0개"는 앱이 만든 엔비디아 엑셀에서 센 개수입니다. 걸린 시간을 잰 값이 아닙니다.
- 조회 결과 화면은 주소로 바로 열고 공유할 수 있습니다. 예: `/#lookup?t=AAPL`
- 엑셀은 브라우저에서 바로 만듭니다. 원자료, 계산식, 차트, SEC 원문 링크가 들어 있습니다.

### 데이터 기준

| 항목 | 기본 (기업 실적 조회) | 확장판 (Anthropic IPO) |
|---|---|---|
| 기준일 | 2026-12-28 | 2026-12-25 (최종 거래일 2026-12-24 종가) |
| 출처 | SEC XBRL 재무 데이터 | SEC 424B4 투자설명서 등 |
| 범위 | 7,940개 회사 가운데 실적이 있는 5,463개 | Anthropic 1개 |
| 원화 환산 | 모든 연도에 1,338.20원/USD 적용 | 1,338.20원/USD |

- 실적은 실시간 조회가 아니라 미리 받아 둔 자료입니다. SEC가 Vercel 서버의 접속을 차단해(403) 자료를 저장소에 넣었습니다.
- 달러가 아닌 통화로 보고하는 회사는 그 통화 그대로 표시합니다.
- 한국 회사의 미국 상장 주식과 TSMC는 2024년 12월까지의 자료입니다. SK하이닉스는 SEC에 연간 실적이 아직 없습니다.
- 379개 회사는 일부 연도의 순이익이 반올림된 값일 수 있습니다. 해당 회사 화면에 안내가 나옵니다.
- 순이익은 다른 주주의 몫(소수주주지분)을 뺀 값입니다.

### 입력을 이해하는 방법

| 입력 | 처리 |
|---|---|
| 한글 이름 (637개 회사 등록), 영어 이름, 티커 | 정확히 맞으면 바로 결과를 엽니다 |
| `테슬라 주가`, `$TSLA`, `NYSE:KO`, `MSFT.US` | 덧붙인 말과 기호를 빼고 찾습니다 |
| `dovmf`(애플), `ㅅㄴㅣㅁ`(tsla) | 한/영 자판을 바꿔 다시 찾습니다 |
| `테슬러`, `Nvdia` | 글자가 비슷한 회사를 추천하고 사용자가 고릅니다 |
| 등록되지 않은 한글 이름 (예: 플래그스타) | 소리가 비슷한 영어 이름을 추천하고 사용자가 고릅니다 |
| 삼성전자, 비트코인 | 미국 상장사 목록에 없는 이유를 알려 줍니다 |

이름이 정확하지 않으면 결과를 자동으로 열지 않습니다. 다른 회사의 숫자로 오해하지 않게 하기 위해서입니다.

### 검증 결과 (2026-12-28)

| 항목 | 결과 |
|---|---|
| 숫자 | 무작위 40개 회사의 매출·순이익 221개 중 220개가 Yahoo Finance와 0.5% 이내이거나 SEC 원자료와 같음 (표본에서 찾은 순이익 오류를 고친 뒤 기준) |
| 입력 | 개발에 쓰지 않은 입력 62개 중 53개에서 찾는 회사가 열리거나 추천에 나옴 (개선 전 1개) |
| 엑셀 | 실적이 있는 5,463개 회사 모두 파일 생성 성공 |

## 로드맵

| 시점 | 할 일 | 달라지는 점 |
|---|---|---|
| 일주일 뒤 | 빠진 한글 이름을 자동으로 찾아 채우기 | 큰 회사 67곳도 한글 이름으로 바로 열림 |
| 한 달 뒤 | 새 실적을 매주 자동으로 받아 검사하기 | 손으로 대조하지 않아도 틀린 숫자를 미리 찾음 |
| 세 달 뒤 | 확장판을 회사마다 자동으로 만들기 | 지금 1곳뿐인 심층 분석을 다른 회사에서도 봄 |

세 가지 모두 아직 만들지 않은 계획입니다.

- 일주일 뒤의 근거: 못 찾은 이유 가운데 가장 많은 것이 "등록되지 않은 한글 이름"입니다. 등록된 이름 602개를 하나씩 빼고 찾는 시험에서 271개(45%)를 찾지 못했습니다(2026-12-28).
- 67곳: SEC 회사 목록의 앞쪽 500곳 가운데 실적은 있지만 한글 이름이 없는 회사 수입니다.

## 폴더 구성

| 경로 | 내용 |
|---|---|
| `app/` | 웹에 배포되는 앱 (`index.html`: 소개 + 기본 + 확장판 + 로드맵) |
| `app/data/` | 기업 실적 자료: 회사 목록 `index.json`, 실적 `c/0.json` ~ `c/99.json` |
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

## 앱 (`app/`)

`app/index.html` 한 파일에 과제 소개, 기업 실적 조회, Anthropic 확장판 17개 화면, 로드맵이 들어 있습니다.
이 파일은 `report/build_dash.py`가 만듭니다. 직접 고치지 말고 `report/`의 원본을 고친 뒤 다시 만듭니다.
달러 금액에는 원화를 함께 표시합니다(1,338.20원/USD, 서울외국환중개 매매기준율 2026-12-24).
`index.html`이 같은 폴더의 실적 자료·영상·슬라이드 이미지·다이어그램을 상대 경로로 읽으므로, 폴더째 정적 서버로 엽니다.

```bash
cd app && python3 -m http.server 8765
# 브라우저에서 http://localhost:8765/index.html
```

## 웹 배포 (Vercel)

- 운영 주소: https://earnings-reports-viewer.vercel.app
- 이전 주소 https://anthropic-ipo-ten.vercel.app 은 새 주소로 이동합니다.
- 연결 상태: 이 저장소의 `main` 브랜치와 연결되어 있습니다.

`app/` 폴더를 정적 사이트로 배포합니다. 설정은 저장소 루트의 `vercel.json`에 있습니다.

| 설정 | 값 | 의미 |
|---|---|---|
| `framework` | `null` | 프레임워크 없음(Vercel의 "Other") |
| `installCommand`, `buildCommand` | 빈 문자열 | 설치·빌드 단계 없음. 빌드된 `app/`을 그대로 사용 |
| `outputDirectory` | `app` | 웹에 공개되는 폴더. `report/`, `video/`, `outputs/`는 사이트에 포함되지 않음 |
| `redirects` | `/intro.html`, `/roadmap.html` | 합치기 전 주소를 새 화면(`/#intro`, `/#roadmap`)으로 보냄 |

### 자동 배포

- `main`에 푸시하면 운영 사이트가 자동으로 다시 배포됩니다.
- 다른 브랜치에 푸시하면 미리보기 주소가 만들어집니다.

### 다른 Vercel 계정에 새로 연결할 때

1. [vercel.com/new](https://vercel.com/new)를 열고 GitHub 계정으로 로그인합니다.
2. **Import Git Repository**에서 `aiwhyclub/earnings-reports`를 찾아 **Import**를 누릅니다.
   목록에 없으면 Vercel GitHub 앱에 이 저장소 접근 권한을 줍니다.
3. 설정은 바꾸지 않고 **Deploy**를 누릅니다. `vercel.json` 값이 적용됩니다.

환경 변수와 API 키는 필요하지 않습니다.

### 기업 실적 자료를 갱신할 때

1. SEC에 접속할 수 있는 컴퓨터에서 실행합니다. SEC는 연락처가 적힌 `SEC_USER_AGENT`를 요구합니다.
   ```bash
   SEC_USER_AGENT="회사이름 담당자@회사도메인" node report/companies/build.js
   ```
2. 바뀐 `app/data/`를 커밋하고 `main`에 푸시합니다.

받은 원본은 `report/companies/.cache/`에 남고, 있으면 다시 받지 않습니다. 새 자료를 받으려면 이 폴더를 비우고 실행합니다.

### Anthropic 확장판을 갱신할 때

1. `report/data.py`, `report/features.py`를 고칩니다.
2. `report/build_dash.py`를 실행해 `app/index.html`을 다시 만듭니다.
3. 바뀐 `app/`을 커밋하고 `main`에 푸시합니다.

### 소개와 로드맵 문구를 고칠 때

1. `report/deck.html`을 고칩니다. 앞부분이 과제 소개(`#intro`), 뒷부분이 로드맵(`#roadmap`)입니다.
2. `report/build_dash.py`를 실행해 `app/index.html`을 다시 만듭니다.
3. 바뀐 `app/`을 커밋하고 `main`에 푸시합니다.

### 배포 전에 로컬에서 확인

```bash
npx vercel pull    # 처음 한 번: Vercel 로그인과 프로젝트 연결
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
| `build_dash.py`, `dash_template.html` | 앱 빌드 (현재 버전) |
| `deck.html` | 과제 소개와 로드맵 화면 (발표용 전체 화면) |
| `lookup.html`, `lookup_xlsx.js` | 기업 실적 조회 화면, 브라우저에서 엑셀을 만드는 코드 |
| `companies/build.js` | SEC 자료를 받아 `app/data/`를 만드는 스크립트 |
| `companies/extract.js` | 회사마다 다른 항목 이름을 맞추고 최근 3개 회계연도를 고르는 규칙 |
| `companies/aliases.js` | 한글 회사 이름과 티커 목록 (637개) |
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

## 데이터 출처

- SEC XBRL 재무 데이터 (기업 실적 조회)
- SEC 424B4 투자설명서, 공모가 확정 FWP (2026-11-18)
- Anthropic 뉴스룸, claude.com changelog
- Yahoo Finance (주가, 시가총액: 전체 클래스 포함 추정, 원문 미대조)
- 서울외국환중개 매매기준율 (원화 환산)
