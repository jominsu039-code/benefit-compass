/* 혜택나침반 — 판독기·계산기 동작 (라이브러리 없음, DOM 직접 조작) */
(function () {
  "use strict";

  var doc = document;
  function $(sel, root) { return (root || doc).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || doc).querySelectorAll(sel)); }
  function num(v) { var n = parseFloat(v); return isFinite(n) ? n : 0; }
  function fmt(n) { return Math.round(n).toLocaleString("ko-KR"); }
  function won(n) { return fmt(n) + "원"; }
  function manwon(n) { return fmt(n) + "만원"; }
  function clamp(v, lo, hi) { return Math.min(hi, Math.max(lo, v)); }
  function setText(id, value) { var el = doc.getElementById(id); if (el) el.textContent = value; }

  /* ── 탭 ─────────────────────────────────────────── */
  function initTabs() {
    var tabs = $$(".tab");
    if (!tabs.length) return;
    function activate(id, moveFocus) {
      var found = false;
      tabs.forEach(function (t) {
        var on = t.getAttribute("data-tab") === id;
        if (on) found = true;
        t.setAttribute("aria-selected", on ? "true" : "false");
        t.setAttribute("tabindex", on ? "0" : "-1");
        var panel = doc.getElementById("panel-" + t.getAttribute("data-tab"));
        if (panel) panel.hidden = !on;
        if (on && moveFocus) t.focus();
      });
      if (!found) return false;
      return true;
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () {
        var id = t.getAttribute("data-tab");
        if (activate(id)) {
          if (history.replaceState) history.replaceState(null, "", "#" + id);
          else location.hash = id;
        }
      });
      t.addEventListener("keydown", function (e) {
        var next = null;
        if (e.key === "ArrowRight") next = tabs[(i + 1) % tabs.length];
        if (e.key === "ArrowLeft") next = tabs[(i - 1 + tabs.length) % tabs.length];
        if (e.key === "Home") next = tabs[0];
        if (e.key === "End") next = tabs[tabs.length - 1];
        if (next) {
          e.preventDefault();
          activate(next.getAttribute("data-tab"), true);
        }
      });
    });
    var hash = (location.hash || "").replace("#", "");
    if (hash && doc.getElementById("panel-" + hash)) activate(hash);
    window.addEventListener("hashchange", function () {
      var h = (location.hash || "").replace("#", "");
      if (h && doc.getElementById("panel-" + h)) activate(h);
    });
  }

  /* ── 지원금 판독기 ──────────────────────────────── */
  var BENEFIT_RULES = {
    "young-rent": function (p) {
      if (p.age < 19 || p.age > 34) return { ok: false, why: "만 19~34세만 신청할 수 있습니다." };
      if (p.housing === "own") return { ok: false, why: "무주택자만 해당됩니다." };
      if (p.housing !== "monthly") return { ok: false, why: "월세(보증부 월세) 거주자만 해당됩니다." };
      if (p.income > 260) return { ok: false, why: "청년가구 소득이 기준 중위 60%(1인 약 256만원)를 넘습니다." };
      return { ok: true, why: "2026년 접수는 5월 29일에 마감되었고, 다음 정기 접수는 2027년 봄입니다." };
    },
    "kpass": function (p) {
      if (p.age < 19) return { ok: false, why: "만 19세 이상부터 가입할 수 있습니다." };
      return { ok: true, why: "월 15회 이상 대중교통 이용 시 다음 달에 환급됩니다." };
    },
    "eitc": function (p) {
      if (p.job === "seeker") return { ok: false, why: "근로·사업·종교인 소득이 있어야 합니다." };
      var cap = p.household === "single" ? 2200 : 3200;
      if (p.income > cap) return { ok: false, why: "부부합산 연 소득 기준(" + fmt(cap) + "만원)을 넘습니다." };
      return { ok: true, why: "2026년 5월 정기 신청은 끝났고, 2027년 3월 반기 신청과 5월 정기 신청이 열립니다." };
    },
    "child-credit": function (p) {
      if (p.children === "0") return { ok: false, why: "18세 미만 부양자녀가 있어야 합니다." };
      if (p.household === "single") return { ok: false, why: "홑벌이·맞벌이 가구만 해당됩니다." };
      if (p.income > 7000) return { ok: false, why: "부부합산 연 소득 7,000만원 미만이어야 합니다." };
      return { ok: true, why: "자녀 1인당 최대 100만원, 최소 50만원이 지급됩니다." };
    },
    "youth-savings": function (p) {
      if (p.age < 19 || p.age > 34) return { ok: false, why: "만 19~34세 청년만 가입할 수 있습니다." };
      if (p.job === "seeker") return { ok: false, why: "직전 연도 소득 확인이 가능해야 합니다." };
      if (p.income > 625) return { ok: false, why: "총급여 7,500만원(월 약 625만원) 이하만 가입할 수 있습니다." };
      return { ok: true, why: "가입 신청은 반기별로 열립니다(2026년 6월·10월 접수)." };
    },
    "job-program": function (p) {
      if (p.job !== "seeker") return { ok: false, why: "미취업 구직자·학생이 대상입니다." };
      return { ok: true, why: "Ⅰ유형은 소득·재산 요건을 함께 봅니다." };
    },
    "housing-dream": function (p) {
      if (p.age < 19 || p.age > 34) return { ok: false, why: "만 19~34세 청년만 가입할 수 있습니다." };
      if (p.housing === "own") return { ok: false, why: "무주택 세대만 가입할 수 있습니다." };
      if (p.income > 416) return { ok: false, why: "연 소득 5,000만원(월 약 416만원) 이하만 가입할 수 있습니다." };
      return { ok: true, why: "청약통장 납입액은 연말정산 소득공제 대상입니다." };
    },
    "sbc-loan": function (p) {
      if (p.job !== "business") return { ok: false, why: "사업자등록을 한 소상공인만 신청할 수 있습니다." };
      return { ok: true, why: "자금별 예산 소진 시 마감되므로 접수 시작 시각을 확인하세요." };
    },
    "yellow-umbrella": function (p) {
      if (p.job !== "business") return { ok: false, why: "사업자(개인·법인)만 가입할 수 있습니다." };
      return { ok: true, why: "폐업·노령·사망 시 목돈을 지급하는 공제입니다." };
    },
    "energy-voucher": function (p) {
      if (p.welfare === "none") return { ok: false, why: "생계·의료·주거·교육급여 수급자만 신청할 수 있습니다." };
      return { ok: true, why: "세대원 중 노인·영유아·장애인·임산부 등 특성 요건을 함께 확인해야 합니다." };
    },
    "culture-card": function (p) {
      if (p.welfare === "none") return { ok: false, why: "기초생활수급자·차상위계층만 발급됩니다." };
      if (p.age < 6) return { ok: false, why: "만 6세 이상부터 발급됩니다." };
      return { ok: true, why: "주민센터·누리집에서 연중 신청할 수 있습니다." };
    },
    "training-card": function (p) {
      if (p.age < 15 || p.age > 69) return { ok: false, why: "만 15~69세가 대상입니다." };
      if (p.income > 700) return { ok: false, why: "고소득자는 지원이 제한될 수 있습니다." };
      return { ok: true, why: "훈련 과정과 소득에 따라 지원 한도가 달라집니다." };
    },
    "youth-account": function (p) {
      if (p.age < 19 || p.age > 34) return { ok: false, why: "만 19~34세가 대상입니다." };
      if (p.welfare === "none") return { ok: false, why: "차상위 이하 저소득 가구 청년만 가입할 수 있습니다." };
      return { ok: true, why: "3년 만기 적립식이며 정부지원금이 매칭됩니다." };
    },
    "unemployment": function (p) {
      if (p.job !== "employee") return { ok: false, why: "고용보험에 가입한 근로자가 실직했을 때 받는 급여입니다." };
      return { ok: true, why: "이직·퇴사 전 18개월 중 피보험 단위기간 180일 이상이어야 합니다." };
    },
    "jeonse-loan": function (p) {
      if (p.housing === "own") return { ok: false, why: "무주택 세대주만 신청할 수 있습니다." };
      if (p.income > 500) return { ok: false, why: "부부합산 연 소득 기준을 넘으면 일반 상품으로 넘어갑니다." };
      return { ok: true, why: "보증금의 일부를 연 1.8~2.7%대 저리로 빌려주는 상품입니다." };
    }
  };

  function readProfile() {
    var by = parseInt(($("#f-birth") || {}).value || "0", 10);
    var band = parseInt(($("#f-income") || {}).value || "0", 10);
    return {
      age: by ? (2026 - by) : 0,
      region: ($("#f-region") || {}).value || "",
      household: ($("#f-household") || {}).value || "single",
      children: ($("#f-children") || {}).value || "0",
      job: ($("#f-job") || {}).value || "employee",
      income: band,
      housing: ($("#f-housing") || {}).value || "monthly",
      welfare: ($("#f-welfare") || {}).value || "none"
    };
  }

  function runFinder() {
    var p = readProfile();
    var cards = $$("[data-benefit]");
    var shown = 0;
    var total = 0;
    cards.forEach(function (card) {
      var id = card.getAttribute("data-benefit");
      var rule = BENEFIT_RULES[id];
      var res = rule ? rule(p) : { ok: true, why: "" };
      if (res.ok) {
        card.hidden = false;
        shown += 1;
        total += num(card.getAttribute("data-annual"));
        var why = $(".why", card);
        if (why && res.why) why.textContent = res.why;
      } else {
        card.hidden = true;
      }
    });
    setText("finder-count", String(shown));
    setText("finder-total", shown ? fmt(total) + "만원" : "0원");
    var empty = $("#finder-empty");
    if (empty) empty.classList.toggle("on", shown === 0);
    var summary = $("#finder-summary");
    if (summary) summary.hidden = false;
  }

  function initFinder() {
    var form = $("#finder-form");
    if (!form) return;
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      runFinder();
      var out = $("#finder-results");
      if (out) out.scrollIntoView({ behavior: "smooth", block: "start" });
    });
    var reset = $("#finder-reset");
    if (reset) reset.addEventListener("click", function () {
      form.reset();
      runFinder();
    });
    runFinder();
  }

  /* ── 계산기 1: 실수령액 ─────────────────────────── */
  function incomeTax(base) {
    var t = [
      [1400, 0.06, 0],
      [5000, 0.15, 126],
      [8800, 0.24, 576],
      [15000, 0.35, 1544],
      [30000, 0.38, 1994],
      [50000, 0.40, 2594],
      [100000, 0.42, 3594],
      [Infinity, 0.45, 6594]
    ];
    for (var i = 0; i < t.length; i++) {
      if (base <= t[i][0]) return Math.max(0, base * t[i][1] - t[i][2]);
    }
    return 0;
  }
  function earnedDeduction(gross) {
    if (gross <= 500) return gross * 0.7;
    if (gross <= 1500) return 350 + (gross - 500) * 0.5;
    if (gross <= 4500) return 750 + (gross - 1500) * 0.15;
    if (gross <= 10000) return 1200 + (gross - 4500) * 0.05;
    return 1475 + (gross - 10000) * 0.02;
  }
  function calcSalary() {
    var annual = num(($("#s-annual") || {}).value) * 10000;
    var meal = clamp(num(($("#s-meal") || {}).value), 0, 20) * 10000;
    var deps = clamp(num(($("#s-deps") || {}).value), 1, 10);
    var kids = clamp(num(($("#s-kids") || {}).value), 0, 6);
    var monthlyGross = annual / 12;
    var taxableMonth = Math.max(0, monthlyGross - meal);
    var pensionBase = clamp(taxableMonth / 10000, 41, 659) * 10000;
    var pension = pensionBase * 0.0475;
    var health = taxableMonth * 0.03595;
    var ltc = health * 0.1314;
    var employ = taxableMonth * 0.009;
    var insurance = pension + health + ltc + employ;
    var taxableYear = taxableMonth * 12;
    var earned = Math.min(taxableYear, earnedDeduction(taxableYear / 10000) * 10000);
    var incomeAmount = Math.max(0, taxableYear - earned);
    var personal = Math.min(deps, 8) * 1500000 + Math.min(kids, 4) * 250000;
    var pensionYear = pension * 12;
    var base = Math.max(0, incomeAmount - personal - pensionYear);
    var tax = incomeTax(base / 10000) * 10000;
    var credit = Math.min(tax * 0.55, 740000) + 130000;
    var finalTax = Math.max(0, tax - credit);
    var local = finalTax * 0.1;
    var netMonth = monthlyGross - insurance - (finalTax + local) / 12;
    var rate = monthlyGross ? (netMonth / monthlyGross) * 100 : 0;
    setText("s-net", won(netMonth));
    setText("s-net-year", won(netMonth * 12));
    setText("s-rate", rate.toFixed(1) + "%");
    setText("s-gross", won(monthlyGross));
    setText("s-pension", won(pension));
    setText("s-health", won(health + ltc));
    setText("s-employ", won(employ));
    setText("s-tax", won((finalTax + local) / 12));
    setText("s-insurance-total", won(insurance));
    var note = $("#s-note");
    if (note) note.hidden = false;
  }

  /* ── 계산기 2: 근로·자녀장려금 ───────────────────── */
  function eitcAmount(type, income) {
    var s = 0, table = {
      single: { inc: 400, flat: 900, cap: 2200, max: 165 },
      single2: { inc: 700, flat: 1400, cap: 3200, max: 285 },
      dual: { inc: 800, flat: 1700, cap: 4400, max: 330 }
    }[type];
    if (income >= table.cap) return 0;
    if (income <= table.inc) s = table.max * (income / table.inc);
    else if (income <= table.flat) s = table.max;
    else s = table.max * (table.cap - income) / (table.cap - table.flat);
    return s;
  }
  function calcEitc() {
    var household = ($("#e-household") || {}).value || "single";
    var income = num(($("#e-income") || {}).value);
    var asset = ($("#e-asset") || {}).value || "low";
    var kids = parseInt(($("#e-kids") || {}).value || "0", 10);
    var type = household === "single" ? "single" : (household === "dual" ? "dual" : "single2");
    var amount = eitcAmount(type, income);
    if (asset === "mid") amount *= 0.5;
    if (asset === "high") amount = 0;
    var child = 0;
    if (kids > 0 && household !== "single" && income < 7000) {
      var per = income <= 2100 ? 100 : Math.max(50, 100 - (income - 2100) * (50 / 4900));
      if (asset === "mid") per *= 0.5;
      if (asset === "high") per = 0;
      child = per * kids;
    }
    setText("e-total", won((amount + child) * 10000));
    setText("e-work", won(amount * 10000));
    setText("e-child", won(child * 10000));
    setText("e-monthly", amount + child > 0 ? won((amount + child) * 10000 / 12) + " (12개월 환산)" : "해당 없음");
    var note = $("#e-note");
    if (note) note.hidden = false;
  }

  /* ── 계산기 3: 마진 ─────────────────────────────── */
  function calcMargin() {
    var price = num(($("#m-price") || {}).value);
    var cost = num(($("#m-cost") || {}).value);
    var ship = num(($("#m-ship") || {}).value);
    var feeRate = num(($("#m-feerate") || {}).value);
    var ad = num(($("#m-ad") || {}).value);
    var returnRate = clamp(num(($("#m-return") || {}).value), 0, 50) / 100;
    var vat = ($("#m-vat") || {}).checked;
    var fee = price * feeRate / 100;
    var vatAmount = vat ? price / 1.1 * 0.1 : 0;
    var netRevenue = price - vatAmount;
    var returnCost = (cost + ship) * returnRate;
    var profit = netRevenue - fee - cost - ship - ad - returnCost;
    var margin = netRevenue > 0 ? (profit / netRevenue) * 100 : 0;
    var breakEven = 0;
    var rate = feeRate / 100 + (vat ? 0.1 / 1.1 : 0);
    if (rate < 1) breakEven = (cost + ship + ad + returnCost) / (1 - rate);
    setText("m-profit", won(profit));
    setText("m-margin", margin.toFixed(1) + "%");
    setText("m-revenue", won(netRevenue));
    setText("m-fees", won(fee));
    setText("m-vatamount", won(vatAmount));
    setText("m-costtotal", won(cost + ship + ad + returnCost));
    setText("m-breakeven", won(breakEven));
    var status = $("#m-status");
    if (status) {
      status.textContent = margin >= 20 ? "건강한 마진 구간입니다(20% 이상)." : (margin >= 8 ? "마진이 얇습니다. 광고비와 수수료를 다시 점검하세요." : "원가 이하이거나 위험 구간입니다. 판매가를 올리거나 원가를 낮춰야 합니다.");
    }
  }

  /* ── 계산기 4: 전세 vs 월세 ─────────────────────── */
  function calcHousing() {
    var depositM = num(($("#h-deposit-m") || {}).value) * 10000;
    var rent = num(($("#h-rent") || {}).value) * 10000;
    var depositJ = num(($("#h-deposit-j") || {}).value) * 10000;
    var loanRate = num(($("#h-loan") || {}).value) / 100;
    var yieldRate = num(($("#h-yield") || {}).value) / 100;
    var years = clamp(num(($("#h-years") || {}).value), 1, 20);
    var monthlyCostM = rent + depositM * yieldRate / 12;
    var monthlyCostJ = depositJ * Math.max(yieldRate, loanRate) / 12;
    var diff = monthlyCostM - monthlyCostJ;
    var conv = (depositJ - depositM) > 0 ? (rent * 12) / (depositJ - depositM) * 100 : 0;
    setText("h-monthly", won(monthlyCostM));
    setText("h-jeonse", won(monthlyCostJ));
    setText("h-diff", (diff > 0 ? "+" : "") + won(diff) + " / 월");
    setText("h-total", won(Math.abs(diff) * 12 * years));
    setText("h-conv", conv ? conv.toFixed(2) + "%" : "계산 불가");
    var verdict = $("#h-verdict");
    if (verdict) {
      if (Math.abs(diff) < 30000) verdict.textContent = "두 선택의 월 비용이 거의 같습니다. 보증금 마련 난이도와 계약 기간으로 결정하세요.";
      else if (diff > 0) verdict.textContent = "같은 기간을 산정하면 전세가 월 " + won(Math.abs(diff)) + " 더 저렴합니다. 다만 전세보증금 마련 비용과 보증금 반환 위험을 함께 보세요.";
      else verdict.textContent = "같은 기간을 산정하면 월세가 월 " + won(Math.abs(diff)) + " 더 저렴합니다. 전세대출 이자와 기회비용이 큰 경우입니다.";
    }
  }

  /* ── 계산기 5: 대출 vs 적금 ─────────────────────── */
  function loanInterest(balance, rate, months, method) {
    var r = rate / 100 / 12;
    if (r <= 0) return 0;
    if (method === "equal") {
      var pay = balance * r / (1 - Math.pow(1 + r, -months));
      return pay * months - balance;
    }
    return balance * r * months;
  }
  function savingsMaturity(monthly, rate, months, taxRate) {
    var r = rate / 100 / 12;
    var principal = monthly * months;
    var interest = 0;
    for (var i = 0; i < months; i++) interest += monthly * r * (months - i);
    var tax = interest * taxRate;
    return { principal: principal, interest: interest, tax: tax, total: principal + interest - tax };
  }
  function calcLoan() {
    var balance = num(($("#l-balance") || {}).value) * 10000;
    var rate = num(($("#l-rate") || {}).value);
    var months = clamp(num(($("#l-months") || {}).value), 1, 480);
    var method = ($("#l-method") || {}).value || "equal";
    var extra = num(($("#l-extra") || {}).value) * 10000;
    var saveRate = num(($("#l-save") || {}).value);
    var saveMonths = clamp(num(($("#l-save-months") || {}).value), 1, 120);
    var interest = loanInterest(balance, rate, months, method);
    var save = savingsMaturity(extra, saveRate, saveMonths, 0.154);
    var paydownSave = loanInterest(balance, rate, months, method) - loanInterest(Math.max(0, balance - extra * months), rate, months, method);
    setText("l-interest", won(interest));
    setText("l-total", won(balance + interest));
    setText("l-save-total", won(save.total));
    setText("l-save-interest", won(save.interest - save.tax));
    setText("l-save-tax", won(save.tax));
    var verdict = $("#l-verdict");
    if (verdict) {
      if (rate > saveRate) verdict.textContent = "대출 금리(" + rate + "%)가 적금 금리(" + saveRate + "%)보다 높습니다. 같은 금액이면 대출을 갚는 쪽의 확정 수익이 더 큽니다.";
      else verdict.textContent = "적금 금리(" + saveRate + "%)가 대출 금리(" + rate + "%)보다 높습니다. 다만 적금 이자는 15.4% 과세되고 대출 이자 절감은 비과세입니다.";
    }
  }

  function bindCalc(id, fn, inputs) {
    var form = doc.getElementById(id);
    if (!form) return;
    inputs.forEach(function (sel) {
      $$(sel, form).forEach(function (el) {
        el.addEventListener("input", fn);
        el.addEventListener("change", fn);
      });
    });
    fn();
  }

  function initCalculators() {
    bindCalc("calc-salary", calcSalary, ["input", "select"]);
    bindCalc("calc-eitc", calcEitc, ["input", "select"]);
    bindCalc("calc-margin", calcMargin, ["input", "select"]);
    bindCalc("calc-housing", calcHousing, ["input", "select"]);
    bindCalc("calc-loan", calcLoan, ["input", "select"]);
  }

  /* ── 1순위 도구: 교통패스 손익 판독기 ─────────────── */
  var PASS_RATE = { general: 0.20, youth: 0.30, senior: 0.30, multi2: 0.30, multi3: 0.50, low: 0.533 };
  var PASS_THRESHOLD = { general: 62000, youth: 55000, senior: 55000, multi2: 55000, multi3: 45000, low: 45000 };
  var PASS_PRICE = { general: 62000, youth: 55000, senior: 55000, multi2: 55000, multi3: 45000, low: 45000 };
  var PASS_WIDE = { general: 100000, youth: 90000, senior: 90000, multi2: 90000, multi3: 80000, low: 80000 };

  function calcPass() {
    var region = ($("#p-region") || {}).value || "seoul";
    var type = ($("#p-type") || {}).value || "general";
    var trips = clamp(num(($("#p-trips") || {}).value), 0, 200);
    var fare = clamp(num(($("#p-fare") || {}).value), 100, 10000);
    var wide = !!($("#p-wide") || {}).checked;
    var bike = !!($("#p-bike") || {}).checked;
    var rides = trips * 2;
    var spend = rides * fare;

    var rate = PASS_RATE[type];
    var threshold = (wide ? PASS_WIDE[type] : PASS_THRESHOLD[type]);
    var capped = Math.min(rides, 60) * fare;
    var pct = rides >= 15 ? capped * rate : 0;
    var flat = rides >= 15 ? Math.max(0, spend - threshold) : 0;
    var refund = Math.max(pct, flat);
    var kpassCost = spend - refund;

    var bikeCost = bike ? 7000 : 0;
    var passPrice = (wide ? PASS_WIDE[type] : PASS_PRICE[type]) + bikeCost;
    var passAvailable = region === "seoul";
    var passCost = passAvailable ? passPrice : Infinity;

    var options = [
      { key: "base", name: "일반 교통카드", cost: spend, refund: 0 },
      { key: "kpass", name: "K-패스(모두의카드)", cost: kpassCost, refund: refund },
      { key: "pass", name: wide ? "기후동행패스 플러스" : "기후동행패스", cost: passCost, refund: 0 }
    ];
    var best = options[0];
    options.forEach(function (o) { if (o.cost < best.cost) best = o; });

    setText("p-spend", fmt(spend) + "원");
    setText("p-rides", fmt(rides) + "회");
    setText("p-best", best.name);
    setText("p-best-cost", fmt(best.cost) + "원");
    setText("p-best-year", fmt(best.cost * 12) + "원");
    setText("p-save", fmt(spend - best.cost) + "원");
    setText("p-save-year", fmt((spend - best.cost) * 12) + "원");
    setText("p-save-rate", spend > 0 ? (((spend - best.cost) / spend) * 100).toFixed(1) + "%" : "0%");
    setText("p-krefund", fmt(refund) + "원");
    setText("p-kcost", fmt(kpassCost) + "원");
    setText("p-pcost", passAvailable ? fmt(passCost) + "원" : "서울 거주자만");
    setText("p-basecost", fmt(spend) + "원");
    setText("p-threshold", fmt(threshold) + "원");
    setText("p-rate", Math.round(rate * 1000) / 10 + "%");

    $$("[data-pass-cost]").forEach(function (cell) {
      var key = cell.getAttribute("data-pass-cost");
      var opt = null;
      options.forEach(function (o) { if (o.key === key) opt = o; });
      cell.textContent = opt ? (isFinite(opt.cost) ? fmt(opt.cost) + "원" : "—") : "—";
      cell.classList.toggle("is-best", !!opt && opt.key === best.key);
    });
    $$("[data-pass-diff]").forEach(function (cell) {
      var key = cell.getAttribute("data-pass-diff");
      var opt = null;
      options.forEach(function (o) { if (o.key === key) opt = o; });
      if (!opt || !isFinite(opt.cost)) { cell.textContent = "—"; return; }
      var d = spend - opt.cost;
      cell.textContent = Math.abs(d) < 1 ? "기준" : (d > 0 ? "−" + fmt(d) + "원" : "+" + fmt(-d) + "원");
    });
    $$("[data-pass-year]").forEach(function (cell) {
      var key = cell.getAttribute("data-pass-year");
      var opt = null;
      options.forEach(function (o) { if (o.key === key) opt = o; });
      cell.textContent = opt && isFinite(opt.cost) ? fmt(opt.cost * 12) + "원" : "—";
    });

    var verdict = $("#p-verdict");
    if (verdict) {
      if (rides < 15) verdict.textContent = "월 15회 미만이라 K-패스 환급은 없습니다. 이번 달은 일반 교통카드가 가장 저렴합니다. 15회를 넘기면 결과가 달라집니다.";
      else if (best.key === "pass") verdict.textContent = "같은 이용 패턴이면 " + best.name + "가 월 " + fmt(spend - best.cost) + "원, 연 " + fmt((spend - best.cost) * 12) + "원 더 쌉니다. 서울시 거주자만 가입할 수 있습니다.";
      else if (best.key === "kpass") verdict.textContent = "K-패스가 월 " + fmt(spend - best.cost) + "원 더 쌉니다. 환급액은 다음 달 카드사로 지급됩니다.";
      else verdict.textContent = "이용량이 적어 일반 교통카드가 가장 저렴합니다. 정액권은 기준선을 넘길 때만 이득입니다.";
    }
  }

  /* ── 1순위 도구: 해외직구 관부가세·환율 계산기 ──── */
  function calcDuty() {
    var price = num(($("#d-price") || {}).value);
    var ship = num(($("#d-ship") || {}).value);
    var fx = clamp(num(($("#d-fx") || {}).value), 500, 2500);
    var origin = ($("#d-origin") || {}).value || "us";
    var clearance = ($("#d-clearance") || {}).value || "list";
    var ratePct = num(($("#d-rate") || {}).value);
    var limit = origin === "us" && clearance === "list" ? 200 : 150;
    var taxableKRW = (price + ship) * fx;
    var duty = 0, vat = 0, total = 0, free = price <= limit;
    if (!free) {
      duty = taxableKRW * ratePct / 100;
      vat = (taxableKRW + duty) * 0.10;
      total = duty + vat;
    }
    setText("d-limit", "$" + limit);
    setText("d-status", free ? "면세 (한도 이내)" : "과세 (한도 초과)");
    setText("d-taxable", fmt(taxableKRW) + "원");
    setText("d-duty", fmt(duty) + "원");
    setText("d-vat", fmt(vat) + "원");
    setText("d-total", fmt(total) + "원");
    setText("d-grand", fmt(price * fx + total) + "원");
    setText("d-total-usd", "$" + fmt(total / fx));
    var note = $("#d-verdict");
    if (note) {
      if (free) note.textContent = "물품가격 $" + fmt(price) + "은 면세 한도 $" + limit + " 이내입니다. 다만 같은 판매자에게 같은 날 산 물건은 합산될 수 있습니다.";
      else note.textContent = "한도를 " + fmt(price - limit) + "달러 넘었습니다. 초과분만이 아니라 물품가격 전체에 관세와 부가세가 붙습니다.";
    }
  }

  function initHeroTools() {
    var pf = $("#pass-form");
    if (pf) {
      pf.addEventListener("submit", function (e) { e.preventDefault(); calcPass(); var out = $("#pass-result"); if (out) out.scrollIntoView({ behavior: "smooth", block: "start" }); });
      $$("input,select", pf).forEach(function (el) { el.addEventListener("input", calcPass); el.addEventListener("change", calcPass); });
      calcPass();
    }
    var df = $("#duty-form");
    if (df) {
      $$("input,select", df).forEach(function (el) { el.addEventListener("input", calcDuty); el.addEventListener("change", calcDuty); });
      calcDuty();
    }
  }

  function init() {
    initTabs();
    initHeroTools();
    initFinder();
    initCalculators();
    setText("calc-status", "계산 결과를 불러왔습니다. 입력을 바꾸면 즉시 다시 계산됩니다.");
  }

  if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", init);
  else init();
})();
