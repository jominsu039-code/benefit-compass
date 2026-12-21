# -*- coding: utf-8 -*-
"""혜택나침반 (BenefitCompass) 정적 사이트 빌더.

정적 HTML을 페이지별 실제 텍스트와 함께 생성한다(애드센스 크롤러 대응).
실행:  python3 build.py
출력:  이 폴더 루트(index.html, guides/, en/, ads.txt ...)
"""
import json
import os
import re
import shutil

import content_ko
import content_en
import content_transit_ko
import content_transit_en

BASE = os.environ.get("BASE_URL", "https://benefit-compass.vercel.app")
ADS_CLIENT = "ca-pub-9322237054308441"
ADS_TXT = "google.com, pub-9322237054308441, DIRECT, f08c47fec0942fa0\n"
DATE = "2026-12-14"
SITEMAP_LASTMOD = "2026-12-21"
ROOT = os.path.dirname(os.path.abspath(__file__))

KO_KEEP = [
    "youth-monthly-rent-2026",
    "earned-income-tax-credit-2026",
    "four-insurances-2026",
    "jeonse-vs-monthly",
    "small-business-funds-2026",
]
EN_KEEP = [
    "take-home-pay-guide",
    "freelance-margin-guide",
    "rent-vs-buy-breakeven",
    "korea-health-insurance-expats",
    "korea-tax-refund-guide",
]

KO_GUIDES = list(content_transit_ko.GUIDES) + [g for g in content_ko.GUIDES if g["slug"] in KO_KEEP]
EN_GUIDES = list(content_transit_en.GUIDES) + [g for g in content_en.GUIDES if g["slug"] in EN_KEEP]

FAVICON = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
    "%3Crect width='32' height='32' rx='8' fill='%230d2740'/%3E"
    "%3Cpath d='M16 7l7 4v6c0 4-3 7-7 8-4-1-7-4-7-8v-6z' fill='%230a6b52'/%3E"
    "%3Cpath d='M12 15h8' stroke='%23ffffff' stroke-width='2'/%3E%3C/svg%3E"
)


def canonical_path(path):
    # 디렉터리 인덱스는 /index.html 대신 디렉터리 URL을 canonical로 쓴다.
    if path.endswith("/index.html"):
        return path[: -len("index.html")]
    return path


def head(lang, title, desc, path, script, extra=""):
    canonical = BASE + canonical_path(path)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#0d2740">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="혜택나침반 BenefitCompass">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="{'ko_KR' if lang == 'ko' else 'en_US'}">
<meta name="twitter:card" content="summary">
<meta name="google-adsense-account" content="{ADS_CLIENT}">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADS_CLIENT}" crossorigin="anonymous"></script>
<link rel="stylesheet" href="/assets/style.css">
<link rel="icon" href="{FAVICON}">
<script src="/assets/{script}" defer></script>
{extra}</head>
<body>
<a class="skip" href="#main">본문으로 건너뛰기</a>
"""


def header(lang, active=""):
    if lang == "ko":
        links = [
            ("/index.html#pass", "교통패스"),
            ("/index.html#duty", "관부가세"),
            ("/index.html#finder", "지원금"),
            ("/index.html#calc", "계산기"),
            ("/guides/", "가이드"),
            ("/about.html", "소개"),
        ]
        home = "/index.html"
        brand = '혜택나침반<span>BenefitCompass</span>'
        lang_html = '<div class="hdr__lang"><span class="on">KO</span><a href="/en/index.html" hreflang="en" lang="en">EN</a></div>'
    else:
        links = [
            ("/en/index.html#pass", "Pass optimizer"),
            ("/en/index.html#refund", "Tax refund"),
            ("/en/index.html#expat", "Benefits"),
            ("/en/index.html#calc", "Calculators"),
            ("/en/guides/", "Guides"),
            ("/en/about.html", "About"),
        ]
        home = "/en/index.html"
        brand = 'BenefitCompass<span>Global</span>'
        lang_html = '<div class="hdr__lang"><a href="/index.html" hreflang="ko" lang="ko">KO</a><span class="on">EN</span></div>'
    nav = "".join(f'<a href="{u}">{t}</a>' for u, t in links)
    return f"""<header class="hdr">
  <div class="wrap hdr__in">
    <a class="hdr__brand" href="{home}">{brand}</a>
    <nav class="hdr__nav" aria-label="주요 메뉴">{nav}</nav>
    {lang_html}
  </div>
</header>
<main id="main">
"""


def footer(lang):
    if lang == "ko":
        links = [
            ("/index.html#pass", "교통패스"),
            ("/index.html#duty", "관부가세"),
            ("/index.html#finder", "지원금"),
            ("/index.html#calc", "계산기"),
            ("/guides/", "가이드"),
            ("/about.html", "소개"),
            ("/terms.html", "이용약관"),
            ("/privacy.html", "개인정보처리방침"),
            ("/contact.html", "문의"),
            ("/en/index.html", "English"),
        ]
        note = ("혜택나침반은 공개된 정부·공공기관 자료를 정리해 계산과 판독을 돕는 정보 서비스입니다. "
                "계산 결과는 참고용이며 실제 지원 여부와 세액은 담당 기관의 심사·판단에 따릅니다. "
                "제도와 요금은 바뀔 수 있으므로 신청 전에 공식 누리집에서 다시 확인하세요. "
                "© 2026 혜택나침반 BenefitCompass")
        brand = '혜택나침반<span>BenefitCompass</span>'
    else:
        links = [
            ("/en/index.html#pass", "Pass optimizer"),
            ("/en/index.html#refund", "Tax refund"),
            ("/en/index.html#expat", "Benefits"),
            ("/en/index.html#calc", "Calculators"),
            ("/en/guides/", "Guides"),
            ("/en/about.html", "About"),
            ("/en/terms.html", "Terms"),
            ("/en/privacy.html", "Privacy"),
            ("/en/contact.html", "Contact"),
            ("/index.html", "한국어"),
        ]
        note = ("BenefitCompass summarises publicly available Korean government and public-agency sources. "
                "All figures are estimates for planning; eligibility and tax amounts are decided by the relevant authority. "
                "Rates and rules change, so confirm on the official site before you apply. "
                "© 2026 BenefitCompass")
        brand = 'BenefitCompass<span>Global</span>'
    linkhtml = "".join(f'<a href="{u}">{t}</a>' for u, t in links)
    return f"""</main>
<footer class="ftr">
  <div class="wrap ftr__in">
    <div class="ftr__brand">{brand}</div>
    <div class="ftr__links">{linkhtml}</div>
    <p class="ftr__note">{note}</p>
  </div>
</footer>
</body>
</html>
"""


def page(lang, path, title, desc, body, active="", extra_head="", script=None):
    script = script or ("app.js" if lang == "ko" else "en.js")
    notice = ('<div class="notice"><div class="wrap"><span>기준 2026. 12. 14 · <b>국토교통부 · 서울시 · 국세청 · 관세청</b> 공개 자료</span><span>계산 결과는 참고용, 신청 전 공식 누리집 확인</span></div></div>'
              if lang == "ko" else
              '<div class="notice"><div class="wrap"><span>Reference date 14 Dec 2026 · <b>Korean government sources</b></span><span>Estimates only — confirm on the official site</span></div></div>')
    return head(lang, title, desc, path, script, extra_head) + notice + header(lang, active) + body + footer(lang)


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return rel


def article_jsonld(title, desc, path, lang):
    data = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": title,
        "description": desc,
        "datePublished": DATE,
        "dateModified": DATE,
        "inLanguage": "ko" if lang == "ko" else "en",
        "mainEntityOfPage": BASE + path,
        "author": {"@type": "Organization", "name": "혜택나침반 BenefitCompass"},
        "publisher": {"@type": "Organization", "name": "혜택나침반 BenefitCompass"},
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>\n"


def add_heading_ids(html):
    counter = [0]

    def repl(m):
        counter[0] += 1
        text = re.sub(r"<[^>]+>", "", m.group(1)).strip()
        slug = "s" + str(counter[0])
        return f'<h2 id="{slug}">{m.group(1)}</h2>'

    return re.sub(r"<h2>(.*?)</h2>", repl, html)


def toc_of(html):
    items = re.findall(r'<h2 id="(s\d+)">(.*?)</h2>', html)
    if len(items) < 3:
        return ""
    lis = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items)
    return f'<ol>{lis}</ol>'


# ──────────────────────────────────────────────────────────────
# 한국어: 메인
# ──────────────────────────────────────────────────────────────

def ko_pass_panel():
    types = [
        ("general", "일반(만 35~64세)"),
        ("youth", "청년(만 19~34세)"),
        ("senior", "어르신(만 65세 이상)"),
        ("multi2", "2자녀 가구"),
        ("multi3", "3자녀 이상"),
        ("low", "저소득(수급·차상위)"),
    ]
    opts = "".join(f'<option value="{v}">{t}</option>' for v, t in types)
    return f"""
<section class="tool" id="pass">
  <div class="wrap">
    <div class="tool__head">
      <h2><span class="n">01</span>교통패스 손익 판독기</h2>
      <p>월 왕복 횟수와 1회 요금을 넣으면 일반 교통카드·K-패스(모두의카드)·기후동행패스의 월·연 비용이 1원 단위로 나옵니다.</p>
    </div>
    <div class="tool__grid">
      <form class="form" id="pass-form" novalidate>
        <div class="field"><label for="p-trips">월 왕복 횟수</label><input type="number" id="p-trips" value="22" min="0" max="100" step="1" inputmode="numeric"><span class="hint">왕복 1회 = 탑승 2회</span></div>
        <div class="field"><label for="p-fare">1회 요금(원)</label><input type="number" id="p-fare" value="1500" min="100" max="10000" step="50" inputmode="numeric"><span class="hint">수도권 기본 1,500원</span></div>
        <div class="field"><label for="p-type">이용자 유형</label><select id="p-type">{opts}</select></div>
        <div class="field"><label for="p-region">거주 지역</label><select id="p-region"><option value="seoul">서울</option><option value="metro">경기·인천</option><option value="other">그 외</option></select></div>
        <label class="check"><input type="checkbox" id="p-wide"> 광역버스·GTX 이용</label>
        <label class="check"><input type="checkbox" id="p-bike"> 따릉이 이용(월 7,000원)</label>
        <div class="form__actions"><button type="submit" class="btn btn--block">비교하기</button></div>
      </form>
      <div class="out" id="pass-result">
        <div class="out__top"><span>가장 저렴</span><strong id="p-best">—</strong><em id="p-best-cost">—</em></div>
        <table class="cmp">
          <caption>월·연 비용 비교 (입력한 요금과 환급률 기준)</caption>
          <thead><tr><th>구분</th><th>일반 교통카드</th><th>K-패스</th><th>기후동행패스</th></tr></thead>
          <tbody>
            <tr><th>월 비용</th><td data-pass-cost="base">—</td><td data-pass-cost="kpass">—</td><td data-pass-cost="pass">—</td></tr>
            <tr><th>일반 대비</th><td data-pass-diff="base">기준</td><td data-pass-diff="kpass">—</td><td data-pass-diff="pass">—</td></tr>
            <tr><th>연 비용</th><td data-pass-year="base">—</td><td data-pass-year="kpass">—</td><td data-pass-year="pass">—</td></tr>
          </tbody>
        </table>
        <p class="out__note" id="p-verdict"></p>
        <p class="out__note" style="border-top:0;padding-top:0">월 이용액 <b id="p-spend">—</b> · 탑승 <b id="p-rides">—</b> · 환급률 <b id="p-rate">—</b> · 정액 기준 <b id="p-threshold">—</b></p>
        <p class="out__links"><a href="https://korea-pass.kr/info/intro.do" rel="noopener">K-패스 신청·확인</a><a href="https://news.seoul.go.kr/traffic/" rel="noopener">서울시 교통 안내</a></p>
      </div>
    </div>
  </div>
</section>
"""


def ko_duty_panel():
    items = [
        ("13", "의류·신발·가방 13%"),
        ("8", "가방·지갑·화장품·영양제 8%"),
        ("5", "생활용품·유모차·식품 5%"),
        ("0", "노트북·태블릿·책 0%"),
    ]
    opts = "".join(f'<option value="{v}">{t}</option>' for v, t in items)
    return f"""
<section class="tool tool--grey" id="duty">
  <div class="wrap">
    <div class="tool__head">
      <h2><span class="n">02</span>해외직구 관부가세 계산기</h2>
      <p>미국발 목록통관은 200달러, 그 외 국가는 150달러까지 면세입니다. 한도를 넘으면 초과분이 아니라 물품가격 전체에 세금이 붙습니다.</p>
    </div>
    <div class="tool__grid">
      <form class="form" id="duty-form" novalidate>
        <div class="field"><label for="d-price">상품가격(USD)</label><input type="number" id="d-price" value="250" min="0" step="1" inputmode="decimal"></div>
        <div class="field"><label for="d-ship">국제배송비(USD)</label><input type="number" id="d-ship" value="15" min="0" step="1" inputmode="decimal"></div>
        <div class="field"><label for="d-fx">과세환율(원/달러)</label><input type="number" id="d-fx" value="1340" min="500" max="2500" step="10" inputmode="numeric"><span class="hint">관세청 주간 고시</span></div>
        <div class="field"><label for="d-origin">발송 국가</label><select id="d-origin"><option value="us">미국</option><option value="other">그 외</option></select></div>
        <div class="field full"><label for="d-clearance">통관 방식</label><select id="d-clearance"><option value="list">목록통관(일반 소비재)</option><option value="general">일반 수입신고(식품·영양제 등)</option></select></div>
        <div class="field full"><label for="d-rate">품목 관세율</label><select id="d-rate">{opts}</select></div>
      </form>
      <div class="out">
        <div class="out__top"><span>예상 세액</span><strong id="d-total">—</strong><em id="d-status">—</em></div>
        <table class="cmp">
          <tbody>
            <tr><th>면세 한도</th><td id="d-limit">—</td></tr>
            <tr><th>과세가격</th><td id="d-taxable">—</td></tr>
            <tr><th>관세</th><td id="d-duty">—</td></tr>
            <tr><th>부가세</th><td id="d-vat">—</td></tr>
            <tr><th>총 결제 예상</th><td id="d-grand">—</td></tr>
          </tbody>
        </table>
        <p class="out__note" id="d-verdict"></p>
        <p class="out__note" style="border-top:0;padding-top:0">실제 세액은 HS 코드·원산지·FTA·관세청 고시 환율에 따라 달라집니다. 주류·담배·고가 사치품은 별도 세금이 붙습니다.</p>
      </div>
    </div>
  </div>
</section>
"""


def ko_finder_panel():
    regions = ["서울", "부산", "대구", "인천", "광주", "대전", "울산", "세종", "경기", "강원", "충북", "충남", "전북", "전남", "경북", "경남", "제주"]
    ropts = "".join(f'<option value="{r}">{r}</option>' for r in regions)
    rows = ""
    for b in content_ko.BENEFITS:
        conds = "".join(f"<li>{c}</li>" for c in b["conds"])
        rows += f"""
<article class="benefit" data-benefit="{b['id']}" data-annual="{b['annual']}">
  <div>
    <h4>{b['title']} <span class="tag">{b['tag']}</span></h4>
    <p>{b['summary']}</p>
    <ul>{conds}</ul>
    <p class="why" style="text-align:left;margin-top:4px">조건을 확인했습니다.</p>
  </div>
  <div class="benefit__side">
    <span class="benefit__amount">{b['amount']}</span>
    <a href="{b['link']}" rel="noopener">{b['link_label']}</a>
  </div>
</article>"""
    return f"""
<div class="tabpanel" role="tabpanel" id="finder" aria-labelledby="tab-finder">
  <div class="tabhead">
    <h2>1분 지원금 판독기</h2>
    <p>8가지만 고르면 2026~2027년 기준 지원금 15종 중 해당 가능 항목을 골라 줍니다.</p>
  </div>
  <form id="finder-form" class="form" novalidate style="max-width:720px">
    <div class="field"><label for="f-birth">출생연도</label><input type="number" id="f-birth" value="1998" min="1940" max="2010" step="1" inputmode="numeric"></div>
    <div class="field"><label for="f-region">거주 지역</label><select id="f-region">{ropts}</select></div>
    <div class="field"><label for="f-household">가구 형태</label><select id="f-household"><option value="single">1인 가구</option><option value="couple">배우자와 2인</option><option value="family">자녀 포함 3인 이상</option><option value="parents">부모와 함께</option></select></div>
    <div class="field"><label for="f-children">자녀</label><select id="f-children"><option value="0">없음</option><option value="1">1명</option><option value="2">2명 이상</option></select></div>
    <div class="field"><label for="f-job">현재 신분</label><select id="f-job"><option value="employee">직장인</option><option value="business">개인사업자</option><option value="freelance">프리랜서</option><option value="seeker">구직자·학생</option></select></div>
    <div class="field"><label for="f-income">월 소득</label><select id="f-income"><option value="100">100만원 이하</option><option value="200">100~200만원</option><option value="300" selected>200~300만원</option><option value="400">300~400만원</option><option value="500">400~500만원</option><option value="700">500~700만원</option><option value="1000">700만원 이상</option></select></div>
    <div class="field"><label for="f-housing">주거 형태</label><select id="f-housing"><option value="monthly">월세</option><option value="jeonse">전세</option><option value="own">자가</option><option value="parents">부모 집·기타</option></select></div>
    <div class="field"><label for="f-welfare">수급 여부</label><select id="f-welfare"><option value="none">해당 없음</option><option value="basic">기초생활수급</option><option value="nearpoor">차상위계층</option></select></div>
    <div class="form__actions"><button type="submit" class="btn">판독하기</button><button type="button" class="btn btn--ghost" id="finder-reset">초기화</button></div>
  </form>
  <div id="finder-results" class="mt-3">
    <p class="note" id="calc-status" role="status" aria-live="polite"></p>
    <div class="count" id="finder-summary"><span>내 조건에 맞는 지원금 <b id="finder-count">0</b>개 / 15개 중</span><span>예상 연간 합계(고정 지급분) <b id="finder-total">0원</b></span></div>
    <div class="benefits">{rows}</div>
    <div class="empty" id="finder-empty">조건에 맞는 항목이 없습니다. 소득 구간이나 주거 형태를 바꿔 다시 시도해 보세요.</div>
    <p class="note mt-2">표시 금액은 조건을 충족했을 때의 최대치입니다. 실제 지급액은 소득·재산 심사와 예산에 따라 달라집니다.</p>
  </div>
</div>"""


def ko_calc_panels():
    return f"""
<div class="tabpanel" role="tabpanel" id="panel-salary" aria-labelledby="tab-salary" hidden>
  <div class="tabhead"><h2>연봉·월급 실수령액 계산기</h2><p>2026년 4대보험 요율(국민연금 9.5%, 건강보험 7.19%, 장기요양 0.9448%)과 근로소득공제·세액공제를 반영한 간이 계산입니다.</p></div>
  <form id="calc-salary" class="form" style="max-width:720px" novalidate>
    <div class="field"><label for="s-annual">연봉(만원)</label><input type="number" id="s-annual" value="4000" min="0" step="100" inputmode="numeric"></div>
    <div class="field"><label for="s-meal">비과세 식대(월, 만원)</label><input type="number" id="s-meal" value="20" min="0" max="20" step="1" inputmode="numeric"></div>
    <div class="field"><label for="s-deps">부양가족 수(본인 포함)</label><input type="number" id="s-deps" value="1" min="1" max="8" step="1" inputmode="numeric"></div>
    <div class="field"><label for="s-kids">20세 이하 자녀 수</label><input type="number" id="s-kids" value="0" min="0" max="6" step="1" inputmode="numeric"></div>
  </form>
  <div class="res" style="max-width:720px">
    <h3>월 실수령액</h3>
    <p class="res__big" id="s-net">—</p>
    <div class="row"><span>연 실수령액</span><b id="s-net-year">—</b></div>
    <div class="row"><span>실수령률</span><b id="s-rate">—</b></div>
    <div class="row"><span>세전 월급</span><b id="s-gross">—</b></div>
    <div class="row"><span>국민연금(4.75%)</span><b id="s-pension">—</b></div>
    <div class="row"><span>건강보험+장기요양</span><b id="s-health">—</b></div>
    <div class="row"><span>고용보험(0.9%)</span><b id="s-employ">—</b></div>
    <div class="row"><span>소득세+지방소득세</span><b id="s-tax">—</b></div>
    <div class="row"><span>4대보험 합계</span><b id="s-insurance-total">—</b></div>
  </div>
  <p class="note mt-2" style="max-width:720px">의료비·기부금·연금저축 등 연말정산 공제는 반영하지 않은 근사치입니다.</p>
</div>

<div class="tabpanel" role="tabpanel" id="panel-eitc" aria-labelledby="tab-eitc" hidden>
  <div class="tabhead"><h2>근로장려금·자녀장려금 판독기</h2><p>2026년 기준 단독 165만·홑벌이 285만·맞벌이 330만원, 자녀 1인당 최대 100만원으로 계산합니다.</p></div>
  <form id="calc-eitc" class="form" style="max-width:720px" novalidate>
    <div class="field"><label for="e-household">가구 유형</label><select id="e-household"><option value="single">단독</option><option value="single2">홑벌이</option><option value="dual">맞벌이</option></select></div>
    <div class="field"><label for="e-income">부부합산 연 소득(만원)</label><input type="number" id="e-income" value="1800" min="0" step="100" inputmode="numeric"></div>
    <div class="field"><label for="e-asset">재산 합계</label><select id="e-asset"><option value="low">1억 7,000만원 미만</option><option value="mid">1억 7,000만~2억 4,000만원</option><option value="high">2억 4,000만원 이상</option></select></div>
    <div class="field"><label for="e-kids">18세 미만 자녀 수</label><input type="number" id="e-kids" value="0" min="0" max="6" step="1" inputmode="numeric"></div>
  </form>
  <div class="res" style="max-width:720px">
    <h3>예상 지급액</h3>
    <p class="res__big" id="e-total">—</p>
    <div class="row"><span>근로장려금</span><b id="e-work">—</b></div>
    <div class="row"><span>자녀장려금</span><b id="e-child">—</b></div>
    <div class="row"><span>월 환산</span><b id="e-monthly">—</b></div>
  </div>
  <p class="note mt-2" style="max-width:720px">소득 구간별 점증·평탄·점감 구조를 단순화한 추정치입니다. 실제 금액은 홈택스 모의계산과 심사 결과로 확정됩니다.</p>
</div>

<div class="tabpanel" role="tabpanel" id="panel-margin" aria-labelledby="tab-margin" hidden>
  <div class="tabhead"><h2>마진·부가세 계산기</h2><p>판매가에서 수수료, 부가세, 원가, 광고비, 반품 비용을 뺀 실제 남는 돈을 계산합니다.</p></div>
  <form id="calc-margin" class="form" style="max-width:720px" novalidate>
    <div class="field"><label for="m-price">판매가(원)</label><input type="number" id="m-price" value="29900" min="0" step="100" inputmode="numeric"></div>
    <div class="field"><label for="m-cost">상품 원가(원)</label><input type="number" id="m-cost" value="12000" min="0" step="100" inputmode="numeric"></div>
    <div class="field"><label for="m-ship">배송비(판매자 부담, 원)</label><input type="number" id="m-ship" value="3000" min="0" step="100" inputmode="numeric"></div>
    <div class="field"><label for="m-feerate">플랫폼 수수료(%)</label><input type="number" id="m-feerate" value="10.8" min="0" max="50" step="0.1" inputmode="decimal"><span class="hint">쿠팡 10.8%, 스마트스토어 3~6%</span></div>
    <div class="field"><label for="m-ad">주문당 광고비(원)</label><input type="number" id="m-ad" value="2000" min="0" step="100" inputmode="numeric"></div>
    <div class="field"><label for="m-return">반품률(%)</label><input type="number" id="m-return" value="5" min="0" max="50" step="1" inputmode="numeric"></div>
    <label class="check"><input type="checkbox" id="m-vat" checked> 판매가에 부가세 10%가 포함되어 있다</label>
  </form>
  <div class="res" style="max-width:720px">
    <h3>건당 순이익</h3>
    <p class="res__big" id="m-profit">—</p>
    <div class="row"><span>마진율</span><b id="m-margin">—</b></div>
    <div class="row"><span>부가세 제외 매출</span><b id="m-revenue">—</b></div>
    <div class="row"><span>플랫폼 수수료</span><b id="m-fees">—</b></div>
    <div class="row"><span>부가세</span><b id="m-vatamount">—</b></div>
    <div class="row"><span>원가·배송·광고·반품</span><b id="m-costtotal">—</b></div>
    <div class="row"><span>손익분기 판매가</span><b id="m-breakeven">—</b></div>
  </div>
  <p class="note mt-2" style="max-width:720px" id="m-status"></p>
</div>

<div class="tabpanel" role="tabpanel" id="panel-housing" aria-labelledby="tab-housing" hidden>
  <div class="tabhead"><h2>전세 vs 월세 손익분기 계산기</h2><p>보증금의 기회비용과 전세대출 이자를 월 비용으로 환산해 비교합니다.</p></div>
  <form id="calc-housing" class="form" style="max-width:720px" novalidate>
    <div class="field"><label for="h-deposit-m">월세 보증금(만원)</label><input type="number" id="h-deposit-m" value="2000" min="0" step="100" inputmode="numeric"></div>
    <div class="field"><label for="h-rent">월세(만원)</label><input type="number" id="h-rent" value="60" min="0" step="5" inputmode="numeric"></div>
    <div class="field"><label for="h-deposit-j">전세 보증금(만원)</label><input type="number" id="h-deposit-j" value="20000" min="0" step="500" inputmode="numeric"></div>
    <div class="field"><label for="h-loan">전세대출 금리(%)</label><input type="number" id="h-loan" value="3.5" min="0" max="15" step="0.1" inputmode="decimal"></div>
    <div class="field"><label for="h-yield">예금·투자 수익률(%)</label><input type="number" id="h-yield" value="3.0" min="0" max="15" step="0.1" inputmode="decimal"></div>
    <div class="field"><label for="h-years">거주 예정(년)</label><input type="number" id="h-years" value="2" min="1" max="20" step="1" inputmode="numeric"></div>
  </form>
  <div class="res" style="max-width:720px">
    <h3>월 환산 비용</h3>
    <div class="row"><span>월세 총비용</span><b id="h-monthly">—</b></div>
    <div class="row"><span>전세 총비용</span><b id="h-jeonse">—</b></div>
    <div class="row"><span>월 차이</span><b id="h-diff">—</b></div>
    <div class="row"><span>거주 기간 총 차이</span><b id="h-total">—</b></div>
    <div class="row"><span>전월세전환율</span><b id="h-conv">—</b></div>
  </div>
  <p class="note mt-2" style="max-width:720px" id="h-verdict"></p>
</div>

<div class="tabpanel" role="tabpanel" id="panel-loan" aria-labelledby="tab-loan" hidden>
  <div class="tabhead"><h2>대출 이자 vs 적금 이자 비교기</h2><p>원리금균등·만기일시 상환의 총이자와 적금 만기 수령액(이자 15.4% 과세)을 비교합니다.</p></div>
  <form id="calc-loan" class="form" style="max-width:720px" novalidate>
    <div class="field"><label for="l-balance">대출 잔액(만원)</label><input type="number" id="l-balance" value="3000" min="0" step="100" inputmode="numeric"></div>
    <div class="field"><label for="l-rate">대출 금리(연 %)</label><input type="number" id="l-rate" value="5.5" min="0" max="30" step="0.1" inputmode="decimal"></div>
    <div class="field"><label for="l-months">남은 기간(개월)</label><input type="number" id="l-months" value="60" min="1" max="480" step="1" inputmode="numeric"></div>
    <div class="field"><label for="l-method">상환 방식</label><select id="l-method"><option value="equal">원리금균등</option><option value="bullet">만기일시</option></select></div>
    <div class="field"><label for="l-extra">월 여유자금(만원)</label><input type="number" id="l-extra" value="30" min="0" step="5" inputmode="numeric"></div>
    <div class="field"><label for="l-save">적금 금리(연 %)</label><input type="number" id="l-save" value="3.5" min="0" max="20" step="0.1" inputmode="decimal"></div>
    <div class="field"><label for="l-save-months">적금 기간(개월)</label><input type="number" id="l-save-months" value="36" min="1" max="120" step="1" inputmode="numeric"></div>
  </form>
  <div class="res" style="max-width:720px">
    <h3>비교 결과</h3>
    <div class="row"><span>대출 총이자</span><b id="l-interest">—</b></div>
    <div class="row"><span>원금+이자 합계</span><b id="l-total">—</b></div>
    <div class="row"><span>적금 만기 수령액</span><b id="l-save-total">—</b></div>
    <div class="row"><span>적금 세후 이자</span><b id="l-save-interest">—</b></div>
    <div class="row"><span>적금 이자 과세</span><b id="l-save-tax">—</b></div>
  </div>
  <p class="note mt-2" style="max-width:720px" id="l-verdict"></p>
</div>"""


def build_ko_index():
    tabs = [
        ("finder", "지원금 판독기"),
        ("salary", "실수령액"),
        ("eitc", "근로·자녀장려금"),
        ("margin", "마진·부가세"),
        ("housing", "전세 vs 월세"),
        ("loan", "대출 vs 적금"),
    ]
    tabhtml = "".join(
        f'<button class="tab" id="tab-{k}" role="tab" data-tab="{k}" aria-controls="panel-{k}" aria-selected="{"true" if k == "finder" else "false"}" tabindex="{"0" if k == "finder" else "-1"}">{t}</button>'
        for k, t in tabs
    )
    rows = "".join(
        f"""<div class="idx__item">
  <span class="idx__cat">{g['tag']}</span>
  <a href="/guides/{g['slug']}.html"><span class="idx__title">{g['title']}</span><span class="idx__desc">{g['desc']}</span></a>
  <span class="idx__meta">{g['read']}</span>
</div>""" for g in KO_GUIDES[:8]
    )
    body = f"""
<div class="wrap">
  <div class="intro">
    <p class="intro__kicker">2026. 12. 기준 · 교통비·세금 환급</p>
    <h1>교통패스·관부가세·지원금 계산</h1>
    <p class="intro__dek">값을 넣으면 바로 계산됩니다. 2026년 12월 요금과 요율을 쓰고, 각 결과에 공식 신청 링크를 붙였습니다.</p>
  </div>
  <nav class="toolbar" aria-label="도구 선택">
    <a href="#pass" class="is-on">교통패스</a><a href="#duty">관부가세</a><a href="#finder">지원금</a><a href="#calc">계산기</a>
    <span class="toolbar__meta">2026. 12. 기준 · 회원가입 없음</span>
  </nav>
</div>

{ko_pass_panel()}

{ko_duty_panel()}

<section class="tool" id="calc">
  <div class="wrap">
    <div class="tool__head">
      <h2><span class="n">03</span>지원금 판독기와 머니 계산기</h2>
      <p>교통비를 줄였다면 다음은 고정비와 세금입니다. 조건을 넣으면 받을 수 있는 지원금과 실수령액, 마진, 주거비를 같은 화면에서 계산합니다.</p>
    </div>
    <div class="tabs" role="tablist" aria-label="절약 도구 선택">{tabhtml}</div>
    {ko_finder_panel()}
    {ko_calc_panels()}
  </div>
</section>

<section class="tool tool--grey" id="guides">
  <div class="wrap">
    <div class="tool__head">
      <h2><span class="n">04</span>가이드</h2>
      <p>2026년 공고와 법령을 기준으로 쓰고, 기준 시점을 본문에 적었습니다. 신청 전에는 공식 누리집에서 한 번 더 확인하세요.</p>
    </div>
    <div class="idx">{rows}</div>
    <p class="mt-3"><a href="/guides/">가이드 10편 전체 보기 →</a></p>
  </div>
</section>
"""
    extra = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "혜택나침반 BenefitCompass",
        "url": BASE + "/",
        "inLanguage": "ko",
        "description": "교통패스·관부가세·지원금을 숫자로 비교하는 무료 도구",
    }, ensure_ascii=False) + "</script>\n"
    return page("ko", "/index.html",
                "혜택나침반 — 교통패스·관부가세·지원금 1초 판독기",
                "K-패스·기후동행패스·일반 교통카드를 1원 단위로 비교하고, 해외직구 관부가세와 2026년 지원금 15종을 즉시 판독합니다. 무료, 회원가입 없음.",
                body, extra_head=extra)


def ko_guide_page(g):
    html = add_heading_ids(g["body"])
    toc = toc_of(html)
    related = """
<div class="callout">
  <p><strong>바로 계산:</strong> <a href="/index.html#pass">교통패스 판독기</a> · <a href="/index.html#duty">관부가세 계산기</a> · <a href="/index.html#finder">지원금 판독기</a> · <a href="/index.html#calc">머니 계산기</a></p>
</div>"""
    body = f"""
<article class="article">
  <div class="wrap">
    <div class="article__head">
      <span class="tag">{g['tag']}</span>
      <h1>{g['title']}</h1>
      <p class="dek">{g['desc']}</p>
      <div class="article__meta"><span>2026년 12월 14일 기준</span><span>{g['read']}</span><span>혜택나침반 편집팀</span></div>
    </div>
    <div class="article__grid">
      <div>
        <div class="prose">{html}</div>
        <div class="article__foot">{related}</div>
      </div>
      <aside class="rail">
        <div class="rail__box"><strong>목차</strong>{toc}</div>
        <div class="rail__box"><strong>바로 계산</strong><ul><li><a href="/index.html#pass">교통패스 판독기</a></li><li><a href="/index.html#duty">관부가세 계산기</a></li><li><a href="/index.html#finder">지원금 판독기</a></li><li><a href="/index.html#calc">머니 계산기 5종</a></li></ul></div>
        <div class="rail__box"><strong>가이드</strong><ul><li><a href="/guides/">전체 10편</a></li><li><a href="/guides/kpass-vs-climate-card.html">교통패스 비교</a></li><li><a href="/guides/overseas-direct-purchase-duty.html">관부가세</a></li></ul></div>
      </aside>
    </div>
    <p class="disclaimer">이 글은 공개된 정부·공공기관 자료를 정리한 정보이며 법률·세무 자문이 아닙니다. 제도와 요금은 바뀔 수 있으므로 신청·결제 전에 공식 누리집에서 최신 기준을 확인하세요.</p>
    <p class="mt-3"><a class="btn btn--ghost btn--sm" href="/guides/">가이드 목록</a></p>
  </div>
</article>
"""
    return page("ko", f"/guides/{g['slug']}.html", g["title"] + " | 혜택나침반",
                g["desc"], body, extra_head=article_jsonld(g["title"], g["desc"], f"/guides/{g['slug']}.html", "ko"))


def ko_guides_index():
    rows = ""
    for g in KO_GUIDES:
        rows += f"""<div class="idx__item">
  <span class="idx__cat">{g['tag']}</span>
  <a href="/guides/{g['slug']}.html"><span class="idx__title">{g['title']}</span><span class="idx__desc">{g['desc']}</span></a>
  <span class="idx__meta">{g['read']}</span>
</div>"""
    body = f"""
<div class="wrap">
  <div class="intro">
    <p class="intro__kicker">가이드</p>
    <h1>혜택나침반 가이드 10편</h1>
    <p class="intro__dek">교통패스와 관부가세, 지원금과 세금을 2026년 기준으로 정리했습니다. 기준 시점은 각 글 본문에 적었습니다.</p>
  </div>
  <div class="idx mt-4">{rows}</div>
</div>
<section class="tool" style="border-bottom:0">
  <div class="wrap">
    <p class="note">각 글은 공개된 정부·공공기관 자료를 정리한 정보이며 법률·세무 자문이 아닙니다.</p>
  </div>
</section>
"""
    return page("ko", "/guides/index.html", "가이드 전체 — 교통패스·관부가세·지원금 | 혜택나침반",
                "교통패스 비교, 해외직구 관부가세, 청년월세, 근로장려금, 4대보험, 전세·월세까지 2026년 기준으로 정리한 실전 가이드 10편.",
                body)


def simple_page(lang, path, title, desc, h1, body_html):
    body = f"""
<article class="article">
  <div class="wrap narrow">
    <h1>{h1}</h1>
    <div class="prose">{body_html}</div>
  </div>
</article>
"""
    return page(lang, path, title, desc, body)


# ──────────────────────────────────────────────────────────────
# English
# ──────────────────────────────────────────────────────────────

def en_pass_panel():
    return """
<section class="tool" id="pass">
  <div class="wrap">
    <div class="tool__head">
      <h2><span class="n">01</span>Korea Travel &amp; Expat Pass Optimizer</h2>
      <p>Four ways to pay for Korean transit. Enter your stay and rides per day to see the total cost of each card, including the airport leg.</p>
    </div>
    <div class="tool__grid">
      <form class="form" id="travel-form" novalidate>
        <div class="field"><label for="v-days">Days in Korea</label><input type="number" id="v-days" value="5" min="1" max="60" step="1" inputmode="numeric"></div>
        <div class="field"><label for="v-trips">Rides per day</label><input type="number" id="v-trips" value="4" min="0" max="20" step="1" inputmode="numeric"></div>
        <div class="field"><label for="v-fare">Fare per ride (KRW)</label><input type="number" id="v-fare" value="1500" min="100" max="5000" step="50" inputmode="numeric"></div>
        <div class="field"><label for="v-arc">Alien Registration Card</label><select id="v-arc"><option value="no">No (visitor)</option><option value="yes">Yes (resident / student)</option></select></div>
        <div class="field full"><label for="v-airport">Airport transfer</label><select id="v-airport"><option value="allstop">AREX all-stop (4,750)</option><option value="express">AREX express (13,000)</option><option value="bus">Limousine bus (17,000)</option><option value="none">Not needed</option></select></div>
        <label class="check"><input type="checkbox" id="v-bike"> Ttareungi bikes (separate 7,000/month)</label>
        <div class="form__actions"><button type="submit" class="btn btn--block">Compare</button></div>
      </form>
      <div class="out" id="travel-result">
        <div class="out__top"><span>Cheapest</span><strong id="v-best">—</strong><em id="v-best-cost">—</em></div>
        <table class="cmp">
          <caption>Cost for your stay (transit + airport leg)</caption>
          <thead><tr><th>Option</th><th class="num">Total</th></tr></thead>
          <tbody>
            <tr><td><strong>T-money</strong> <span class="note">pay per ride</span></td><td class="num" data-en-pass="tmoney" id="v-tmoney">—</td></tr>
            <tr><td><strong>WOWPASS</strong> <span class="note">6,000 card fee, no discount</span></td><td class="num" data-en-pass="wowpass" id="v-wowpass">—</td></tr>
            <tr><td><strong>Climate Card</strong> <span class="note">short-term pass combo</span></td><td class="num" data-en-pass="climate" id="v-climate">—</td></tr>
            <tr><td><strong>K-Pass</strong> <span class="note">ARC, 15+ rides a month</span></td><td class="num" data-en-pass="kpass" id="v-kpass">—</td></tr>
          </tbody>
        </table>
        <p class="out__note" id="v-verdict"></p>
        <p class="out__note" style="border-top:0;padding-top:0">Transit spending <b id="v-spend">—</b> · rides <b id="v-rides">—</b> · airport <b id="v-airport-cost">—</b> · savings vs T-money <b id="v-save">—</b></p>
        <p class="out__links"><a href="https://korea-pass.kr/info/intro.do" rel="noopener">K-Pass</a><a href="https://news.seoul.go.kr/traffic/" rel="noopener">Seoul transit</a></p>
      </div>
    </div>
    <p class="note mt-3">Climate Card short-term passes: 1 day 5,000 · 2 days 8,000 · 3 days 10,000 · 5 days 15,000 · 7 days 20,000 KRW. Seoul only. K-Pass refunds 20–30% the following month.</p>
  </div>
</section>"""


def en_refund_panel():
    return """
<section class="tool tool--grey" id="refund">
  <div class="wrap">
    <div class="tool__head">
      <h2><span class="n">02</span>Korea Tax Refund Calculator</h2>
      <p>Korea charges 10% VAT on most goods and non-residents can reclaim most of it. The 15,000 KRW minimum applies per store, not per trip.</p>
    </div>
    <div class="tool__grid">
      <form class="form" id="refund-form" novalidate>
        <div class="field"><label for="v-shopping">Total shopping (KRW)</label><input type="number" id="v-shopping" value="300000" min="0" step="1000" inputmode="numeric"></div>
        <div class="field"><label for="v-perstore">Largest single-store receipt (KRW)</label><input type="number" id="v-perstore" value="150000" min="0" step="1000" inputmode="numeric"><span class="hint">Minimum 15,000 per store</span></div>
        <div class="field full"><label for="v-cur">Show refund in</label><select id="v-cur"><option value="USD">USD</option><option value="EUR">EUR</option><option value="JPY">JPY</option><option value="KRW">KRW</option></select></div>
      </form>
      <div class="out">
        <div class="out__top"><span>Estimated refund</span><strong id="v-refund">—</strong><em id="v-refund-cur">—</em></div>
        <table class="cmp">
          <tbody>
            <tr><th>In USD</th><td id="v-refund-usd">—</td></tr>
            <tr><th>In EUR</th><td id="v-refund-eur">—</td></tr>
            <tr><th>In JPY</th><td id="v-refund-jpy">—</td></tr>
          </tbody>
        </table>
        <p class="out__note" id="v-refund-note"></p>
        <p class="out__note" style="border-top:0;padding-top:0">Reference rates only (1 USD ≈ 1,340 KRW, 1 EUR ≈ 1,570 KRW, 100 JPY ≈ 890 KRW). Actual refunds depend on the operator and purchase tier.</p>
      </div>
    </div>
  </div>
</section>"""


def en_finder_panel():
    rows = ""
    for b in content_en.EXPAT_BENEFITS:
        conds = "".join(f"<li>{c}</li>" for c in b["conds"])
        rows += f"""
<article class="benefit" data-expat="{b['id']}">
  <div>
    <h4>{b['title']} <span class="tag">{b['tag']}</span></h4>
    <p>{b['summary']}</p>
    <ul>{conds}</ul>
    <p class="why" style="text-align:left;margin-top:4px">Check the conditions.</p>
  </div>
  <div class="benefit__side"><span class="benefit__amount">{b['amount']}</span></div>
</article>"""
    return f"""
<div class="tabpanel" role="tabpanel" id="expat" aria-labelledby="tab-expat">
  <div class="tabhead"><h2>Korea Expats &amp; Visitors Benefit Checker</h2><p>Five inputs, eight benefits. For residents, students and travellers in Korea.</p></div>
  <form id="expat-form" class="form" style="max-width:720px" novalidate>
    <div class="field"><label for="x-status">Status</label><select id="x-status"><option value="tourist">Tourist (under 90 days)</option><option value="student">Student (D-2 / D-4)</option><option value="worker" selected>Employee (E-7, E-9, F-visa…)</option><option value="freelancer">Freelancer / part-time</option><option value="resident">Long-term resident</option></select></div>
    <div class="field"><label for="x-age">Age</label><input type="number" id="x-age" value="27" min="10" max="90" step="1" inputmode="numeric"></div>
    <div class="field"><label for="x-months">Months in Korea</label><input type="number" id="x-months" value="12" min="0" max="240" step="1" inputmode="numeric"></div>
    <div class="field"><label for="x-region">Where you stay</label><select id="x-region"><option value="seoul">Seoul</option><option value="other">Outside Seoul</option></select></div>
    <div class="field"><label for="x-arc">Alien Registration Card</label><select id="x-arc"><option value="yes">Yes</option><option value="no">No</option></select></div>
    <div class="form__actions"><button type="submit" class="btn">Check benefits</button><button type="button" class="btn btn--ghost" id="expat-reset">Reset</button></div>
  </form>
  <div id="expat-results" class="mt-3">
    <p class="note" id="calc-status" role="status" aria-live="polite"></p>
    <div class="count" id="x-summary"><span>Benefits that may apply: <b id="x-count">0</b> of 8</span><span>Estimates only</span></div>
    <div class="benefits">{rows}</div>
    <div class="empty" id="x-empty">No match with these answers. Try changing your status or length of stay.</div>
  </div>
</div>"""


def en_calc_panels():
    return f"""
<div class="tabpanel" role="tabpanel" id="panel-salary" aria-labelledby="tab-salary" hidden>
  <div class="tabhead"><h2>Take-Home Salary &amp; Tax Estimator</h2><p>US federal 2026 brackets with FICA, or Korean 2026 insurance rates. State and local taxes are not included.</p></div>
  <form id="calc-salary" class="form" style="max-width:720px" novalidate>
    <div class="field"><label for="t-country">Country</label><select id="t-country"><option value="kr">South Korea (KRW)</option><option value="us">United States (USD)</option><option value="custom">Custom</option></select></div>
    <div class="field"><label for="t-gross">Gross annual salary</label><input type="number" id="t-gross" value="60000000" min="0" step="100000" inputmode="numeric"></div>
    <div class="field"><label for="t-status">Filing status (US)</label><select id="t-status"><option value="single">Single</option><option value="married">Married filing jointly</option></select></div>
    <div class="field"><label for="t-currency">Currency (custom)</label><select id="t-currency"><option value="USD">USD</option><option value="EUR">EUR</option><option value="KRW">KRW</option></select></div>
    <div class="field t-custom"><label for="t-customtax">Effective income tax % (custom)</label><input type="number" id="t-customtax" value="20" min="0" max="60" step="0.5" inputmode="decimal"></div>
    <div class="field t-custom"><label for="t-social">Social contribution % (custom)</label><input type="number" id="t-social" value="8" min="0" max="40" step="0.5" inputmode="decimal"></div>
  </form>
  <div class="res" style="max-width:720px">
    <h3>Net annual pay</h3>
    <p class="res__big" id="t-net">—</p>
    <div class="row"><span>Monthly net</span><b id="t-month">—</b></div>
    <div class="row"><span>Income tax</span><b id="t-tax">—</b></div>
    <div class="row"><span>Social contributions</span><b id="t-social-out">—</b></div>
    <div class="row"><span>Take-home rate</span><b id="t-rate">—</b></div>
  </div>
  <p class="note mt-2" style="max-width:720px" id="t-basis"></p>
</div>

<div class="tabpanel" role="tabpanel" id="panel-margin" aria-labelledby="tab-margin" hidden>
  <div class="tabhead"><h2>Freelancer &amp; E-commerce Margin Calculator</h2><p>Price, landed cost, marketplace fees, VAT and returns — the number that decides whether ads are affordable.</p></div>
  <form id="calc-margin" class="form" style="max-width:720px" novalidate>
    <div class="field"><label for="g-currency">Currency</label><select id="g-currency"><option value="USD">USD</option><option value="EUR">EUR</option><option value="KRW">KRW</option></select></div>
    <div class="field"><label for="g-price">Sale price</label><input type="number" id="g-price" value="40" min="0" step="1" inputmode="decimal"></div>
    <div class="field"><label for="g-cost">Product cost</label><input type="number" id="g-cost" value="12" min="0" step="1" inputmode="decimal"></div>
    <div class="field"><label for="g-ship">Shipping you pay</label><input type="number" id="g-ship" value="4" min="0" step="1" inputmode="decimal"></div>
    <div class="field"><label for="g-fee">Marketplace fee %</label><input type="number" id="g-fee" value="12" min="0" max="50" step="0.5" inputmode="decimal"></div>
    <div class="field"><label for="g-ad">Ad spend per order</label><input type="number" id="g-ad" value="3" min="0" step="0.5" inputmode="decimal"></div>
    <div class="field"><label for="g-return">Return rate %</label><input type="number" id="g-return" value="8" min="0" max="50" step="1" inputmode="numeric"></div>
    <div class="field"><label for="g-vat">VAT / GST %</label><input type="number" id="g-vat" value="20" min="0" max="30" step="1" inputmode="numeric"></div>
  </form>
  <div class="res" style="max-width:720px">
    <h3>Profit per order</h3>
    <p class="res__big" id="g-profit">—</p>
    <div class="row"><span>Margin</span><b id="g-margin">—</b></div>
    <div class="row"><span>Revenue net of VAT</span><b id="g-revenue">—</b></div>
    <div class="row"><span>Fees and VAT</span><b id="g-fees">—</b></div>
    <div class="row"><span>Cost, shipping, ads, returns</span><b id="g-cost">—</b></div>
    <div class="row"><span>Break-even price</span><b id="g-breakeven">—</b></div>
  </div>
  <p class="note mt-2" style="max-width:720px" id="g-status"></p>
</div>

<div class="tabpanel" role="tabpanel" id="panel-rentbuy" aria-labelledby="tab-rentbuy" hidden>
  <div class="tabhead"><h2>Rent vs Buy Breakeven Calculator</h2><p>Closing costs, maintenance, mortgage interest and rent growth — when does buying overtake renting?</p></div>
  <form id="calc-rentbuy" class="form" style="max-width:720px" novalidate>
    <div class="field"><label for="r-currency">Currency</label><select id="r-currency"><option value="USD">USD</option><option value="EUR">EUR</option><option value="KRW">KRW</option></select></div>
    <div class="field"><label for="r-price">Home price</label><input type="number" id="r-price" value="400000" min="0" step="1000" inputmode="numeric"></div>
    <div class="field"><label for="r-down">Down payment %</label><input type="number" id="r-down" value="20" min="0" max="100" step="1" inputmode="numeric"></div>
    <div class="field"><label for="r-rate">Mortgage rate %</label><input type="number" id="r-rate" value="6" min="0" max="20" step="0.1" inputmode="decimal"></div>
    <div class="field"><label for="r-term">Term (years)</label><input type="number" id="r-term" value="30" min="1" max="40" step="1" inputmode="numeric"></div>
    <div class="field"><label for="r-rent">Monthly rent</label><input type="number" id="r-rent" value="1800" min="0" step="50" inputmode="numeric"></div>
    <div class="field"><label for="r-growth">Rent growth % / yr</label><input type="number" id="r-growth" value="3" min="0" max="20" step="0.1" inputmode="decimal"></div>
    <div class="field"><label for="r-appr">Home appreciation % / yr</label><input type="number" id="r-appr" value="3" min="-5" max="20" step="0.1" inputmode="decimal"></div>
    <div class="field"><label for="r-maint">Maintenance % / yr</label><input type="number" id="r-maint" value="1" min="0" max="5" step="0.1" inputmode="decimal"></div>
    <div class="field"><label for="r-closing">Closing costs %</label><input type="number" id="r-closing" value="3" min="0" max="10" step="0.5" inputmode="decimal"></div>
  </form>
  <div class="res" style="max-width:720px">
    <h3>Monthly payment</h3>
    <p class="res__big" id="r-payment">—</p>
    <div class="row"><span>Maintenance per month</span><b id="r-upkeep">—</b></div>
    <div class="row"><span>Total owning cost (30 yr)</span><b id="r-total-own">—</b></div>
    <div class="row"><span>Total rent paid (30 yr)</span><b id="r-total-rent">—</b></div>
    <div class="row"><span>Equity after your term</span><b id="r-equity">—</b></div>
    <div class="row"><span>Break-even</span><b id="r-breakeven">—</b></div>
  </div>
  <p class="note mt-2" style="max-width:720px" id="r-verdict"></p>
</div>

<div class="tabpanel" role="tabpanel" id="panel-loan" aria-labelledby="tab-loan" hidden>
  <div class="tabhead"><h2>Loan Payoff vs Savings Compound Calculator</h2><p>Compare interest saved by paying down debt with after-tax interest earned by saving.</p></div>
  <form id="calc-loan" class="form" style="max-width:720px" novalidate>
    <div class="field"><label for="l-currency">Currency</label><select id="l-currency"><option value="USD">USD</option><option value="EUR">EUR</option><option value="KRW">KRW</option></select></div>
    <div class="field"><label for="l-balance">Loan balance</label><input type="number" id="l-balance" value="25000" min="0" step="100" inputmode="numeric"></div>
    <div class="field"><label for="l-rate">Loan APR %</label><input type="number" id="l-rate" value="6.5" min="0" max="30" step="0.1" inputmode="decimal"></div>
    <div class="field"><label for="l-months">Remaining months</label><input type="number" id="l-months" value="60" min="1" max="480" step="1" inputmode="numeric"></div>
    <div class="field"><label for="l-extra">Monthly extra cash</label><input type="number" id="l-extra" value="300" min="0" step="10" inputmode="numeric"></div>
    <div class="field"><label for="l-sav">Savings APY %</label><input type="number" id="l-sav" value="3.5" min="0" max="20" step="0.1" inputmode="decimal"></div>
    <div class="field"><label for="l-sav-months">Savings months</label><input type="number" id="l-sav-months" value="60" min="1" max="120" step="1" inputmode="numeric"></div>
    <div class="field"><label for="l-taxrate">Tax on interest %</label><input type="number" id="l-taxrate" value="15.4" min="0" max="50" step="0.1" inputmode="decimal"></div>
  </form>
  <div class="res" style="max-width:720px">
    <h3>Comparison</h3>
    <div class="row"><span>Monthly payment</span><b id="l-payment">—</b></div>
    <div class="row"><span>Total interest</span><b id="l-interest">—</b></div>
    <div class="row"><span>Interest saved by prepaying</span><b id="l-saved">—</b></div>
    <div class="row"><span>Savings interest after tax</span><b id="l-save-int">—</b></div>
    <div class="row"><span>Savings balance</span><b id="l-save-total">—</b></div>
    <div class="row"><span>Tax paid on interest</span><b id="l-tax">—</b></div>
  </div>
  <p class="note mt-2" style="max-width:720px" id="l-verdict"></p>
</div>"""


def build_en_index():
    tabs = [
        ("expat", "Expat checker"),
        ("salary", "Take-home pay"),
        ("margin", "Margin"),
        ("rentbuy", "Rent vs buy"),
        ("loan", "Loan vs savings"),
    ]
    tabhtml = "".join(
        f'<button class="tab" id="tab-{k}" role="tab" data-tab="{k}" aria-controls="panel-{k}" aria-selected="{"true" if k == "expat" else "false"}" tabindex="{"0" if k == "expat" else "-1"}">{t}</button>'
        for k, t in tabs
    )
    rows = "".join(
        f"""<div class="idx__item">
  <span class="idx__cat">{g['tag']}</span>
  <a href="/en/guides/{g['slug']}.html"><span class="idx__title">{g['title']}</span><span class="idx__desc">{g['desc']}</span></a>
  <span class="idx__meta">{g['read']}</span>
</div>""" for g in EN_GUIDES[:8]
    )
    body = f"""
<div class="wrap">
  <div class="intro">
    <p class="intro__kicker">December 2026 · Korea money tools</p>
    <h1>Korea pass, tax refund and benefit calculators</h1>
    <p class="intro__dek">Enter your numbers; every tool uses 2026 Korean fares and rates, with official application links next to each result.</p>
  </div>
  <nav class="toolbar" aria-label="Tools">
    <a href="#pass" class="is-on">Pass optimizer</a><a href="#refund">Tax refund</a><a href="#expat">Benefits</a><a href="#calc">Calculators</a>
    <span class="toolbar__meta">December 2026 · no sign-up</span>
  </nav>
</div>

{en_pass_panel()}

{en_refund_panel()}

<section class="tool" id="calc">
  <div class="wrap">
    <div class="tool__head">
      <h2><span class="n">03</span>Expat benefits and four calculators</h2>
      <p>Transit is one line in your budget. Check what else you can claim, then model your salary, margin, housing and debt in the same currency.</p>
    </div>
    <div class="tabs" role="tablist" aria-label="Money tools">{tabhtml}</div>
    {en_finder_panel()}
    {en_calc_panels()}
  </div>
</section>

<section class="tool tool--grey" id="guides">
  <div class="wrap">
    <div class="tool__head">
      <h2>Guides</h2>
      <p>Every figure is tied to a 2026 source. Where a rate can change, the guide says when to re-check.</p>
    </div>
    <div class="idx">{rows}</div>
    <p class="mt-3"><a href="/en/guides/">All 10 guides →</a></p>
  </div>
</section>
"""
    extra = '<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "BenefitCompass Global",
        "url": BASE + "/en/",
        "inLanguage": "en",
        "description": "Korea transit pass optimizer, tax refund and expat money calculators",
    }, ensure_ascii=False) + "</script>\n"
    return page("en", "/en/index.html",
                "BenefitCompass — Korea Pass Optimizer & Tax Refund Calculator",
                "Compare Climate Card, T-money, WOWPASS and K-Pass, calculate your Korea tax refund in USD, EUR, JPY or KRW, and check eight expat benefits.",
                body, extra_head=extra)


def en_guide_page(g):
    html = add_heading_ids(g["body"])
    toc = toc_of(html)
    body = f"""
<article class="article">
  <div class="wrap">
    <div class="article__head">
      <span class="tag">{g['tag']}</span>
      <h1>{g['title']}</h1>
      <p class="dek">{g['desc']}</p>
      <div class="article__meta"><span>Updated 14 December 2026</span><span>{g['read']}</span><span>BenefitCompass editorial</span></div>
    </div>
    <div class="article__grid">
      <div>
        <div class="prose">{html}</div>
        <div class="article__foot">
      <div class="callout"><p><strong>Use the tools:</strong> <a href="/en/index.html#pass">pass optimizer</a> · <a href="/en/index.html#refund">tax refund calculator</a> · <a href="/en/index.html#expat">expat benefit checker</a></p></div>
        </div>
      </div>
      <aside class="rail">
        <div class="rail__box"><strong>On this page</strong>{toc}</div>
        <div class="rail__box"><strong>Calculators</strong><ul><li><a href="/en/index.html#pass">Pass optimizer</a></li><li><a href="/en/index.html#refund">Tax refund</a></li><li><a href="/en/index.html#expat">Benefit checker</a></li><li><a href="/en/index.html#calc">Money calculators</a></li></ul></div>
        <div class="rail__box"><strong>Guides</strong><ul><li><a href="/en/guides/">All 10 guides</a></li><li><a href="/en/guides/korea-pass-optimizer.html">Pass comparison</a></li><li><a href="/en/guides/korea-tax-refund-guide.html">Tax refunds</a></li></ul></div>
      </aside>
    </div>
    <p class="disclaimer">This article summarises public Korean government and public-agency sources. It is not legal or tax advice. Rules and fares change; confirm on the official site before you act.</p>
    <p class="mt-3"><a class="btn btn--ghost btn--sm" href="/en/guides/">All guides</a></p>
  </div>
</article>
"""
    return page("en", f"/en/guides/{g['slug']}.html", g["title"] + " | BenefitCompass",
                g["desc"], body, extra_head=article_jsonld(g["title"], g["desc"], f"/en/guides/{g['slug']}.html", "en"))


def en_guides_index():
    rows = ""
    for g in EN_GUIDES:
        rows += f"""<div class="idx__item">
  <span class="idx__cat">{g['tag']}</span>
  <a href="/en/guides/{g['slug']}.html"><span class="idx__title">{g['title']}</span><span class="idx__desc">{g['desc']}</span></a>
  <span class="idx__meta">{g['read']}</span>
</div>"""
    body = f"""
<div class="wrap">
  <div class="intro">
    <p class="intro__kicker">Guides</p>
    <h1>BenefitCompass guides</h1>
    <p class="intro__dek">Ten guides for people earning, spending or travelling in Korea, plus the personal-finance basics that apply anywhere.</p>
  </div>
  <div class="idx mt-4">{rows}</div>
</div>
<section class="tool" style="border-bottom:0">
  <div class="wrap">
    <p class="note">These guides summarise public Korean government sources and are not legal or tax advice.</p>
  </div>
</section>
"""
    return page("en", "/en/guides/index.html", "All guides — Korea passes, tax refunds and money | BenefitCompass",
                "Ten practical guides on Korean transit passes, tax refunds, customs, health insurance, freelance tax, pay and housing.",
                body)


def build_about_ko():
    body = """
<h2>혜택나침반이 하는 일</h2>
<p>혜택나침반은 한국의 교통패스·세금 환급·정부 지원금을 <strong>숫자로 비교</strong>하는 무료 도구 모음입니다. "K-패스가 유리한가, 정액권이 유리한가" 같은 질문에 감이 아니라 계산으로 답하기 위해 만들었습니다.</p>
<h2>왜 만들었나</h2>
<p>제도는 많은데 내 경우에 얼마가 남는지는 아무도 계산해 주지 않습니다. 기후동행카드가 기후동행패스로 바뀌고, 모두의카드 정액형이 추가되고, 4대보험 요율이 오르는 동안 기존 블로그 글은 그대로 남아 있습니다. 그래서 기준 시점을 본문에 적고, 계산기는 요율을 코드에 고정해 같은 결과가 나오도록 했습니다.</p>
<h2>데이터 출처</h2>
<ul>
<li>국토교통부·대도시권광역교통위원회, K-패스(모두의카드) 안내</li>
<li>서울시 교통실, 기후동행카드·기후동행패스 공지</li>
<li>국세청, 근로·자녀장려금 및 소득세 안내</li>
<li>국민연금공단·국민건강보험공단, 2026년 보험료율</li>
<li>관세청, 해외직구 통관·여행자 휴대품 안내</li>
<li>국토교통부, 청년월세 지원사업 매뉴얼(2026. 3.)</li>
<li>소상공인시장진흥공단, 2026년 정책자금 공고</li>
</ul>
<h2>운영 원칙</h2>
<ul class="list-check">
<li>기준 시점을 숨기지 않습니다. 모든 글에 "○○년 ○월 기준"을 적습니다.</li>
<li>확인하지 못한 숫자는 쓰지 않습니다. 확인이 안 되면 "공식 누리집에서 확인"이라고 적습니다.</li>
<li>계산 결과는 참고용입니다. 실제 지원 여부와 세액은 담당 기관이 결정합니다.</li>
<li>입력값은 서버로 보내지 않습니다. 모든 계산은 브라우저 안에서 끝납니다.</li>
</ul>
<h2>광고와 수익</h2>
<p>이 사이트는 구글 애드센스 광고로 운영됩니다. 광고는 콘텐츠와 분리되어 표시되며, 광고주가 계산 결과나 순위에 영향을 주지 않습니다. 일부 링크는 제휴 링크일 수 있고, 그 경우에도 이용자가 내는 금액은 같습니다.</p>
<h2>문의</h2>
<p>오류 제보나 제안은 <a href="/contact.html">문의 페이지</a>를 이용해 주세요. 숫자가 틀렸다는 제보를 가장 먼저 고칩니다.</p>
"""
    return simple_page("ko", "/about.html", "소개 | 혜택나침반", "혜택나침반은 교통패스·세금 환급·지원금을 숫자로 비교하는 무료 도구입니다. 데이터 출처와 운영 원칙을 공개합니다.", "혜택나침반 소개", body)


def build_privacy_ko():
    body = f"""
<p>혜택나침반(이하 "사이트")은 이용자의 개인정보를 최소한으로 수집하며, 계산을 위해 입력한 값은 서버로 전송되지 않습니다. 본 방침은 2026년 12월 14일부터 적용됩니다.</p>
<h2>1. 수집하는 정보</h2>
<ul>
<li><strong>계산기 입력값</strong>: 브라우저 메모리에서만 사용되고 저장·전송되지 않습니다.</li>
<li><strong>자동 수집 정보</strong>: 접속 기록, 브라우저 종류, 방문 페이지 등 통계 정보를 광고·분석 파트너가 수집할 수 있습니다.</li>
<li><strong>문의 시 제공 정보</strong>: 이용자가 문의 과정에서 자발적으로 제공한 내용.</li>
</ul>
<h2>2. 쿠키 및 제3자 광고</h2>
<p>이 사이트는 <strong>Google AdSense</strong> 광고를 게재합니다. Google을 포함한 제3자 광고 사업자는 쿠키를 사용하여 이용자가 이 사이트 또는 다른 사이트를 방문한 기록을 바탕으로 광고를 게재할 수 있습니다.</p>
<ul>
<li>Google은 광고 쿠키를 사용해 이용자에게 맞춤 광고를 제공합니다.</li>
<li>이용자는 <a href="https://www.google.com/settings/ads" rel="noopener">Google 광고 설정</a>에서 맞춤 광고를 사용 중지할 수 있습니다.</li>
<li>제3자 광고 사업자의 맞춤 광고는 <a href="https://www.aboutads.info/choices/" rel="noopener">www.aboutads.info</a>에서 일괄 중지할 수 있습니다.</li>
<li>쿠키를 차단해도 사이트의 계산 기능은 정상 동작합니다.</li>
</ul>
<h2>3. 정보의 이용 목적</h2>
<ul>
<li>서비스 제공 및 계산 결과 표시</li>
<li>사이트 품질 개선과 통계 분석</li>
<li>광고 게재 및 부정 이용 방지</li>
</ul>
<h2>4. 보관과 파기</h2>
<p>계산 입력값은 보관하지 않습니다. 문의 과정에서 받은 정보는 처리 목적이 달성되면 지체 없이 파기합니다. 관련 법령에 따라 보존이 필요한 경우 해당 기간 동안 보관합니다.</p>
<h2>5. 이용자의 권리</h2>
<p>이용자는 언제든지 자신의 정보에 대한 열람·정정·삭제를 요청할 수 있습니다. <a href="/contact.html">문의 페이지</a>로 요청해 주세요.</p>
<h2>6. 아동의 개인정보</h2>
<p>이 사이트는 만 14세 미만 아동을 주 대상으로 하지 않으며, 아동의 개인정보를 의도적으로 수집하지 않습니다.</p>
<h2>7. 방침의 변경</h2>
<p>법령이나 서비스 변경에 따라 본 방침이 바뀔 수 있으며, 변경 시 이 페이지에 게시합니다.</p>
<h2>8. 문의</h2>
<p>개인정보 관련 문의는 <a href="/contact.html">문의 페이지</a>에서 접수합니다.</p>
"""
    return simple_page("ko", "/privacy.html", "개인정보처리방침 | 혜택나침반", "혜택나침반의 개인정보처리방침. Google AdSense 제3자 쿠키와 맞춤 광고 안내, 계산 입력값의 비전송 원칙을 명시합니다.", "개인정보처리방침", body)


def build_terms_ko():
    body = f"""
<p>본 약관은 혜택나침반(이하 "사이트")이 제공하는 계산·판독·정보 서비스의 이용 조건을 정합니다. 사이트를 이용하면 본 약관에 동의한 것으로 봅니다.</p>
<h2>1. 서비스의 성격</h2>
<p>사이트는 공개된 정부·공공기관 자료를 정리해 <strong>참고용 계산과 정보</strong>를 제공합니다. 법률·세무·투자 자문이 아니며, 계산 결과와 실제 지원·세액은 담당 기관의 심사와 판단에 따릅니다.</p>
<h2>2. 정확성과 변경</h2>
<p>요율·한도·요금은 예고 없이 바뀝니다. 사이트는 기준 시점을 표시하지만 모든 변경을 실시간으로 반영하지는 못합니다. 중요한 결정 전에는 공식 누리집에서 최신 기준을 확인해야 합니다.</p>
<h2>3. 이용자의 책임</h2>
<ul>
<li>입력값은 이용자가 직접 확인하고 책임집니다.</li>
<li>계산 결과를 근거로 한 신청·결제·계약의 결과는 이용자에게 귀속됩니다.</li>
<li>사이트를 자동화 수단으로 과도하게 요청하거나 콘텐츠를 무단 복제·재배포해서는 안 됩니다.</li>
</ul>
<h2>4. 지식재산권</h2>
<p>사이트가 작성한 글과 계산 로직의 저작권은 사이트 운영자에게 있습니다. 출처를 밝히는 인용은 허용되나, 전체 복제와 상업적 재배포는 금지합니다.</p>
<h2>5. 외부 링크</h2>
<p>사이트는 정부 누리집, 카드사, 쇼핑몰 등 외부 사이트로 연결될 수 있습니다. 외부 사이트의 내용과 정책은 해당 운영자가 책임집니다.</p>
<h2>6. 광고</h2>
<p>사이트는 구글 애드센스 등 제3자 광고를 게재합니다. 광고 내용은 광고주가 제공하며, 사이트가 보증하지 않습니다.</p>
<h2>7. 책임의 한계</h2>
<p>사이트는 정보의 정확성을 위해 노력하지만, 계산 결과의 오류나 이용으로 발생한 손해에 대해 법령이 허용하는 범위에서 책임을 지지 않습니다.</p>
<h2>8. 준거법</h2>
<p>본 약관은 대한민국 법률에 따릅니다. 분쟁이 발생하면 관할 법원은 민사소송법에 따릅니다.</p>
<h2>9. 문의</h2>
<p>약관 관련 문의는 <a href="/contact.html">문의 페이지</a>를 이용해 주세요.</p>
"""
    return simple_page("ko", "/terms.html", "이용약관 | 혜택나침반", "혜택나침반 서비스 이용약관. 계산 결과의 참고용 성격, 정확성의 한계, 이용자 책임과 지식재산권을 정합니다.", "이용약관", body)


def build_contact_ko():
    body = f"""
<p>오류 제보, 제도 변경 알림, 제안을 받습니다. 특히 <strong>숫자가 틀렸다</strong>는 제보를 가장 먼저 확인합니다.</p>
<h2>문의 방법</h2>
<p>사이트의 공개 저장소에 이슈로 남겨 주세요. 익명으로도 작성할 수 있고, 처리 과정을 확인할 수 있습니다.</p>
<p><a class="btn" href="https://github.com/jominsu039-code/benefit-compass/issues" rel="noopener">GitHub 이슈로 문의하기</a></p>
<h2>이런 내용을 보내 주세요</h2>
<ul class="list-check">
<li>어느 페이지의 어떤 숫자가 틀렸는지 (가능하면 근거 링크)</li>
<li>제도가 바뀌었는데 반영되지 않은 항목</li>
<li>계산 결과가 이상하게 나오는 입력값</li>
<li>추가했으면 하는 계산기나 가이드 주제</li>
</ul>
<h2>답변 시간</h2>
<p>영업일 기준 3일 안에 확인을 목표로 합니다. 모든 제안을 반영하지는 못하지만, 오류 수정은 우선 처리합니다.</p>
<h2>광고·제휴 문의</h2>
<p>광고 게재나 제휴 제안도 같은 창구로 보내 주세요. 콘텐츠와 광고는 분리해 표시하며, 계산 결과에 영향을 주는 제안은 받지 않습니다.</p>
<div class="callout">
<p><strong>개인정보 관련 요청</strong>은 <a href="/privacy.html">개인정보처리방침</a>을 먼저 확인하시고, 같은 창구로 요청해 주세요.</p>
</div>
"""
    return simple_page("ko", "/contact.html", "문의 | 혜택나침반", "혜택나침반 오류 제보와 제안 창구. 숫자 오류, 제도 변경, 계산기 요청을 받습니다.", "문의", body)


def build_about_en():
    body = """
<h2>What this site does</h2>
<p>BenefitCompass turns Korean transit passes, tax refunds and government benefits into <strong>comparable numbers</strong>. It exists because the rules are public but the arithmetic for your own case usually is not.</p>
<h2>Why it exists</h2>
<p>Seoul replaced the Climate Card with the Climate Pass in September 2026, the national flat-rate card was added in January, and Korean social insurance rates rose in the same year. Older guides still describe the previous system. This site dates every figure and keeps the rates in code so the calculators stay consistent.</p>
<h2>Sources</h2>
<ul>
<li>Ministry of Land, Infrastructure and Transport — K-Pass and flat-rate card notices</li>
<li>Seoul Metropolitan Government — Climate Card and Climate Pass announcements</li>
<li>National Tax Service — year-end settlement, withholding and refund rules</li>
<li>National Pension Service and NHIS — 2026 contribution rates</li>
<li>Korea Customs Service — traveller allowances and direct-purchase clearance</li>
<li>Korea Tourism Organization — airport access and visitor information</li>
</ul>
<h2>Principles</h2>
<ul class="list-check">
<li>Every article states its reference date.</li>
<li>Numbers we cannot verify are not published; the guide points to the official source instead.</li>
<li>Estimates are labelled as estimates. Eligibility and tax are decided by the authority.</li>
<li>Nothing you type is sent to a server. All calculations run in your browser.</li>
</ul>
<h2>Advertising</h2>
<p>The site is supported by Google AdSense. Ads are separated from editorial content and do not influence results. Some links may be affiliate links; you never pay more because of them.</p>
<h2>Contact</h2>
<p>Corrections are welcome on the <a href="/en/contact.html">contact page</a>. A wrong number is the first thing we fix.</p>
"""
    return simple_page("en", "/en/about.html", "About | BenefitCompass", "BenefitCompass is a free tool that compares Korean transit passes, tax refunds and benefits as numbers. Sources and principles are public.", "About BenefitCompass", body)


def build_privacy_en():
    body = f"""
<p>BenefitCompass ("the site") collects as little personal information as possible. Values you enter into the calculators stay in your browser and are not transmitted to a server. This policy applies from 14 December 2026.</p>
<h2>1. Information we handle</h2>
<ul>
<li><strong>Calculator inputs</strong>: used only in browser memory; never stored or sent.</li>
<li><strong>Automatic data</strong>: access logs, browser type and pages visited may be collected by advertising and analytics partners.</li>
<li><strong>Messages</strong>: whatever you choose to include when you contact us.</li>
</ul>
<h2>2. Cookies and third-party advertising</h2>
<p>This site displays advertising through <strong>Google AdSense</strong>. Google and other third-party vendors may use cookies to serve ads based on your prior visits to this site or other sites.</p>
<ul>
<li>Google uses advertising cookies to serve personalised ads.</li>
<li>You can opt out of personalised advertising in <a href="https://www.google.com/settings/ads" rel="noopener">Google Ads Settings</a>.</li>
<li>You can opt out of third-party vendor cookies at <a href="https://www.aboutads.info/choices/" rel="noopener">www.aboutads.info</a>.</li>
<li>Blocking cookies does not affect the calculators.</li>
</ul>
<h2>3. Purposes</h2>
<ul>
<li>Providing calculations and information</li>
<li>Improving quality and measuring traffic</li>
<li>Serving advertising and preventing abuse</li>
</ul>
<h2>4. Retention</h2>
<p>Calculator inputs are not retained. Messages are deleted once the request is handled, unless a law requires longer retention.</p>
<h2>5. Your rights</h2>
<p>You may request access, correction or deletion of your information at any time through the <a href="/en/contact.html">contact page</a>.</p>
<h2>6. Children</h2>
<p>The site is not directed at children under 14 and does not knowingly collect their data.</p>
<h2>7. Changes</h2>
<p>This policy may change with the law or the service. Updates are posted on this page.</p>
<h2>8. Contact</h2>
<p>Privacy questions go through the <a href="/en/contact.html">contact page</a>.</p>
"""
    return simple_page("en", "/en/privacy.html", "Privacy Policy | BenefitCompass", "How BenefitCompass handles data, including Google AdSense third-party cookies and personalised advertising, and why calculator inputs never leave your browser.", "Privacy Policy", body)


def build_terms_en():
    body = f"""
<p>These terms govern your use of BenefitCompass ("the site") and its calculators, checkers and guides. By using the site you accept them.</p>
<h2>1. Nature of the service</h2>
<p>The site provides <strong>estimates and information</strong> based on public Korean government sources. It is not legal, tax or investment advice. Eligibility and tax amounts are determined by the relevant authority.</p>
<h2>2. Accuracy and change</h2>
<p>Rates, thresholds and fares change without notice. The site states its reference dates but cannot reflect every change in real time. Confirm current rules on the official site before acting.</p>
<h2>3. Your responsibility</h2>
<ul>
<li>You are responsible for the values you enter.</li>
<li>Applications, payments and contracts made using the results are yours.</li>
<li>Do not scrape the site at scale or republish its content without permission.</li>
</ul>
<h2>4. Intellectual property</h2>
<p>Text and calculation logic written by the site belong to its operator. Short quotations with attribution are welcome; wholesale copying and commercial redistribution are not.</p>
<h2>5. External links</h2>
<p>The site links to government portals, card issuers and retailers. Their content and policies are their responsibility.</p>
<h2>6. Advertising</h2>
<p>The site displays third-party advertising, including Google AdSense. Advertisements are not endorsements.</p>
<h2>7. Limitation of liability</h2>
<p>The site works to keep information accurate but is not liable, to the extent permitted by law, for losses arising from use of the estimates.</p>
<h2>8. Governing law</h2>
<p>These terms are governed by the laws of the Republic of Korea.</p>
<h2>9. Contact</h2>
<p>Questions go through the <a href="/en/contact.html">contact page</a>.</p>
"""
    return simple_page("en", "/en/terms.html", "Terms of Use | BenefitCompass", "Terms for using BenefitCompass: estimates only, accuracy limits, user responsibility, intellectual property and advertising.", "Terms of Use", body)


def build_contact_en():
    body = f"""
<p>Corrections, rule changes and suggestions are welcome. A <strong>wrong number</strong> is the first thing we fix.</p>
<h2>How to reach us</h2>
<p>Open an issue on the public repository. A free GitHub account is needed to post, and the thread stays public so you can follow the fix.</p>
<p><a class="btn" href="https://github.com/jominsu039-code/benefit-compass/issues" rel="noopener">Open an issue</a></p>
<h2>What to include</h2>
<ul class="list-check">
<li>The page and the number you believe is wrong, with a source link if you have one</li>
<li>A rule that changed but is not reflected</li>
<li>Inputs that produce an odd result</li>
<li>A calculator or guide you would like to see</li>
</ul>
<h2>Response time</h2>
<p>We aim to reply within three business days. Not every suggestion can be implemented; corrections are prioritised.</p>
<h2>Advertising and partnerships</h2>
<p>Use the same channel. Editorial content and advertising are kept separate, and we do not accept changes that alter results.</p>
<div class="callout">
<p><strong>Privacy requests</strong>: read the <a href="/en/privacy.html">privacy policy</a> first, then send your request through the same page.</p>
</div>
"""
    return simple_page("en", "/en/contact.html", "Contact | BenefitCompass", "Report a wrong number, a changed rule or suggest a calculator for BenefitCompass.", "Contact", body)


def build_404():
    body = """
<div class="wrap">
  <div class="intro">
    <p class="intro__kicker">404</p>
    <h1>페이지를 찾을 수 없습니다</h1>
    <p class="intro__dek">주소가 바뀌었거나 삭제되었습니다. 아래에서 다시 찾아보세요.</p>
  </div>
  <div class="tool" style="border-bottom:0">
    <p><a class="btn" href="/index.html">교통패스 판독기</a> <a class="btn btn--ghost" href="/guides/">가이드</a></p>
  </div>
</div>
"""
    return page("ko", "/404.html", "페이지를 찾을 수 없습니다 | 혜택나침반", "요청한 페이지를 찾을 수 없습니다.", body)


def build_sitemap():
    urls = ["/", "/guides/", "/about.html", "/privacy.html", "/terms.html", "/contact.html"]
    urls += [f"/guides/{g['slug']}.html" for g in KO_GUIDES]
    urls += ["/en/", "/en/guides/", "/en/about.html", "/en/privacy.html", "/en/terms.html", "/en/contact.html"]
    urls += [f"/en/guides/{g['slug']}.html" for g in EN_GUIDES]
    items = ""
    for u in urls:
        loc = BASE + u
        items += f"  <url><loc>{loc}</loc><lastmod>{SITEMAP_LASTMOD}</lastmod><changefreq>weekly</changefreq></url>\n"
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + "</urlset>\n")


def build_robots():
    return f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n"


def main():
    # clean generated pages (keep sources/assets)
    for name in ("guides", "en"):
        p = os.path.join(ROOT, name)
        if os.path.isdir(p):
            shutil.rmtree(p)
    for f in ("index.html", "about.html", "privacy.html", "terms.html", "contact.html", "404.html", "ads.txt", "robots.txt", "sitemap.xml"):
        p = os.path.join(ROOT, f)
        if os.path.exists(p):
            os.remove(p)

    written = []
    written.append(write("index.html", build_ko_index()))
    written.append(write("guides/index.html", ko_guides_index()))
    for g in KO_GUIDES:
        written.append(write(f"guides/{g['slug']}.html", ko_guide_page(g)))
    written.append(write("about.html", build_about_ko()))
    written.append(write("privacy.html", build_privacy_ko()))
    written.append(write("terms.html", build_terms_ko()))
    written.append(write("contact.html", build_contact_ko()))

    written.append(write("en/index.html", build_en_index()))
    written.append(write("en/guides/index.html", en_guides_index()))
    for g in EN_GUIDES:
        written.append(write(f"en/guides/{g['slug']}.html", en_guide_page(g)))
    written.append(write("en/about.html", build_about_en()))
    written.append(write("en/privacy.html", build_privacy_en()))
    written.append(write("en/terms.html", build_terms_en()))
    written.append(write("en/contact.html", build_contact_en()))

    written.append(write("404.html", build_404()))
    written.append(write("ads.txt", ADS_TXT))
    written.append(write("robots.txt", build_robots()))
    written.append(write("sitemap.xml", build_sitemap()))

    print(f"built {len(written)} files")
    print("KO guides:", len(KO_GUIDES), "EN guides:", len(EN_GUIDES))


if __name__ == "__main__":
    main()
