# 혜택나침반 (BenefitCompass)

한국 교통패스·택스리펀·정부 지원금을 숫자로 비교하는 정적 웹사이트입니다.
Google AdSense(`ca-pub-9322237054308441`) 승인을 목표로, 모든 페이지를 **정적 HTML로 프리렌더링**했습니다.

- 한국어: `/index.html` — K-패스·기후동행패스·일반 카드 손익 판독기 + 해외직구 관부가세 계산기, 지원금 판독기 15종, 머니 계산기 5종, 가이드 10편
- English: `/en/index.html` — Korea Travel & Expat Pass Optimizer (Climate Card · T-money · WOWPASS · K-Pass) + Tax Refund Calculator, expat benefit checker 8종, 계산기 4종, 가이드 10편

## 구조

```
build.py                 # 정적 사이트 생성기 (모든 HTML을 실제 텍스트로 출력)
content_ko.py            # 지원금 카드 15종 + 한국어 가이드 원문
content_transit_ko.py    # 교통패스·직구·공항 가이드 5편
content_en.py            # 영문 가이드 원문
content_transit_en.py    # 영문 교통·택스리펀 가이드 5편
assets/style.css         # 디자인 시스템 (토큰 기반, 외부 폰트 없음)
assets/app.js            # 한국어 판독기·계산기 (DOM 직접 조작, 라이브러리 없음)
assets/en.js             # 영문 계산기
index.html, guides/, en/ # 빌드 산출물 (직접 수정하지 말 것)
ads.txt, robots.txt, sitemap.xml
```

`index.html`·`guides/`·`en/`은 `build.py`가 생성합니다. 내용을 고칠 때는 `content_*.py`나 `build.py`를 수정하고 다시 빌드하세요.

## 빌드

```bash
python3 build.py
```

의존성 없음(파이썬 3.9+). 도메인이 `*.vercel.app` 기본값과 다르면:

```bash
BASE_URL="https://your-domain.com" python3 build.py
```

`BASE_URL`은 canonical, `og:url`, `sitemap.xml`, `robots.txt`에 들어갑니다.

## 검증

```bash
# UI 감사
python3 ../tools/ui-design-pack/audit_ui.py .

# 로컬 확인
python3 -m http.server 8000
```

모든 내부 링크 200 OK, `ads.txt` 200 OK, 브라우저 콘솔 오류 0을 확인했습니다.
계산 결과 검산 예시는 `_dev/e2e.py`(로컬 전용, 저장소에 포함하지 않음)에 있습니다.

## 데이터 기준

| 항목 | 기준 | 출처 |
|---|---|---|
| K-패스·모두의카드 | 2026년 10월 | 국토교통부 대도시권광역교통위원회, korea-pass.kr |
| 기후동행패스 | 2026년 9월 전환 | 서울시 교통실 |
| 근로·자녀장려금 | 2025년 귀속(2026년 지급) | 국세청 |
| 4대보험 | 2026년 1월 | 국민연금공단·국민건강보험공단 |
| 청년월세 | 2026년 사업 | 국토교통부, 복지로 |
| 관부가세 | 2026년 | 관세청 |
| 미국 소득세 | 2026년 | IRS Rev. Proc. 2025-32 |

요율이 바뀌면 `assets/*.js`의 상수와 해당 가이드를 함께 고쳐야 합니다.

## 배포

Vercel에 그대로 올리면 됩니다(빌드 단계 없음, 정적 파일 루트).

1. https://vercel.com/new → GitHub 저장소 `benefit-compass` 선택
2. Framework Preset: **Other**, Build Command: 비움, Output Directory: 비움
3. Deploy → `https://benefit-compass.vercel.app`

## 라이선스

코드와 글은 사이트 운영자 소유입니다. 인용 시 출처를 표시해 주세요.
