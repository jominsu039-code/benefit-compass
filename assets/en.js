/* BenefitCompass Global — calculators and the Korea expat checker (no libraries) */
(function () {
  "use strict";

  var doc = document;
  function $(sel, root) { return (root || doc).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || doc).querySelectorAll(sel)); }
  function num(v) { var n = parseFloat(v); return isFinite(n) ? n : 0; }
  function clamp(v, lo, hi) { return Math.min(hi, Math.max(lo, v)); }
  function fmt(n) { return Math.round(n).toLocaleString("en-US"); }
  function setText(id, v) { var el = doc.getElementById(id); if (el) el.textContent = v; }
  function money(n, cur) {
    var symbols = { USD: "$", EUR: "€", KRW: "₩" };
    return (symbols[cur] || "") + fmt(n);
  }

  function initTabs() {
    var tabs = $$(".tab");
    if (!tabs.length) return;
    function activate(id, focus) {
      var ok = false;
      tabs.forEach(function (t) {
        var on = t.getAttribute("data-tab") === id;
        if (on) ok = true;
        t.setAttribute("aria-selected", on ? "true" : "false");
        t.setAttribute("tabindex", on ? "0" : "-1");
        var panel = doc.getElementById("panel-" + t.getAttribute("data-tab"));
        if (panel) panel.hidden = !on;
        if (on && focus) t.focus();
      });
      return ok;
    }
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () {
        if (activate(t.getAttribute("data-tab"))) {
          if (history.replaceState) history.replaceState(null, "", "#" + t.getAttribute("data-tab"));
        }
      });
      t.addEventListener("keydown", function (e) {
        var next = null;
        if (e.key === "ArrowRight") next = tabs[(i + 1) % tabs.length];
        if (e.key === "ArrowLeft") next = tabs[(i - 1 + tabs.length) % tabs.length];
        if (e.key === "Home") next = tabs[0];
        if (e.key === "End") next = tabs[tabs.length - 1];
        if (next) { e.preventDefault(); activate(next.getAttribute("data-tab"), true); }
      });
    });
    var hash = (location.hash || "").replace("#", "");
    if (hash && doc.getElementById("panel-" + hash)) activate(hash);
    window.addEventListener("hashchange", function () {
      var h = (location.hash || "").replace("#", "");
      if (h && doc.getElementById("panel-" + h)) activate(h);
    });
  }

  /* take-home pay */
  var US_BRACKETS = {
    single: [[12400, .10, 0], [50400, .12, 248], [105700, .22, 5288], [201775, .24, 7402], [256225, .32, 23544], [640600, .35, 31230.75], [Infinity, .37, 44042.75]],
    married: [[24800, .10, 0], [100800, .12, 496], [211400, .22, 10576], [403550, .24, 14804], [512450, .32, 47088], [768700, .35, 62461.5], [Infinity, .37, 77835.5]]
  };
  function bracketTax(income, table) {
    for (var i = 0; i < table.length; i++) if (income <= table[i][0]) return Math.max(0, income * table[i][1] - table[i][2]);
    return 0;
  }
  function krIncomeTax(base) {
    var t = [[1400, .06, 0], [5000, .15, 126], [8800, .24, 576], [15000, .35, 1544], [30000, .38, 1994], [50000, .40, 2594], [100000, .42, 3594], [Infinity, .45, 6594]];
    for (var i = 0; i < t.length; i++) if (base <= t[i][0]) return Math.max(0, base * t[i][1] - t[i][2]);
    return 0;
  }
  function krEarned(gross) {
    if (gross <= 500) return gross * 0.7;
    if (gross <= 1500) return 350 + (gross - 500) * 0.5;
    if (gross <= 4500) return 750 + (gross - 1500) * 0.15;
    if (gross <= 10000) return 1200 + (gross - 4500) * 0.05;
    return 1475 + (gross - 10000) * 0.02;
  }
  function calcSalary() {
    var country = ($("#t-country") || {}).value || "kr";
    var gross = num(($("#t-gross") || {}).value);
    var status = ($("#t-status") || {}).value || "single";
    var customTax = num(($("#t-customtax") || {}).value);
    var customSocial = num(($("#t-social") || {}).value);
    var cur = country === "kr" ? "KRW" : (country === "us" ? "USD" : (($("#t-currency") || {}).value || "USD"));
    var incomeTax = 0, social = 0, net = 0, marginal = "";
    if (country === "us") {
      var std = status === "married" ? 32200 : 16100;
      var taxable = Math.max(0, gross - std);
      incomeTax = bracketTax(taxable, US_BRACKETS[status] || US_BRACKETS.single);
      social = gross * 0.0765;
      marginal = status === "married" ? "Married filing jointly, standard deduction $32,200" : "Single, standard deduction $16,100";
    } else if (country === "kr") {
      var month = gross / 12;
      var pension = clamp(month / 10000, 41, 659) * 10000 * 0.0475 * 12;
      var health = month * 0.03595 * 12;
      var ltc = health * 0.1314;
      social = pension + health + ltc + month * 0.009 * 12;
      var earned = Math.min(gross, krEarned(gross / 10000) * 10000);
      var base = Math.max(0, gross - earned - 1500000 - pension);
      var tax = krIncomeTax(base / 10000) * 10000;
      var credit = Math.min(tax * 0.55, 740000) + 130000;
      incomeTax = Math.max(0, tax - credit) * 1.1;
      marginal = "2026 Korean national pension 9.5%, health 7.19% + long-term care";
    } else {
      incomeTax = gross * customTax / 100;
      social = gross * customSocial / 100;
      marginal = "Custom effective rates";
    }
    net = gross - incomeTax - social;
    setText("t-net", money(net, cur));
    setText("t-month", money(net / 12, cur));
    setText("t-tax", money(incomeTax, cur));
    setText("t-social-out", money(social, cur));
    setText("t-rate", gross ? ((net / gross) * 100).toFixed(1) + "%" : "0%");
    setText("t-basis", marginal);
    var note = $("#t-note");
    if (note) note.hidden = false;
  }

  /* margin */
  function calcMargin() {
    var cur = ($("#g-currency") || {}).value || "USD";
    var price = num(($("#g-price") || {}).value);
    var cost = num(($("#g-cost") || {}).value);
    var ship = num(($("#g-ship") || {}).value);
    var feePct = num(($("#g-fee") || {}).value);
    var ad = num(($("#g-ad") || {}).value);
    var returns = clamp(num(($("#g-return") || {}).value), 0, 50) / 100;
    var vatPct = num(($("#g-vat") || {}).value);
    var fee = price * feePct / 100;
    var vat = price * vatPct / (100 + vatPct);
    var netRev = price - vat;
    var returnCost = (cost + ship) * returns;
    var profit = netRev - fee - cost - ship - ad - returnCost;
    var margin = netRev > 0 ? (profit / netRev) * 100 : 0;
    var rate = feePct / 100 + vatPct / (100 + vatPct);
    var be = rate < 1 ? (cost + ship + ad + returnCost) / (1 - rate) : 0;
    setText("g-profit", money(profit, cur));
    setText("g-margin", margin.toFixed(1) + "%");
    setText("g-revenue", money(netRev, cur));
    setText("g-fees", money(fee + vat, cur));
    setText("g-cost", money(cost + ship + ad + returnCost, cur));
    setText("g-breakeven", money(be, cur));
    setText("g-perorder", money(profit, cur));
    var st = $("#g-status");
    if (st) st.textContent = margin >= 20 ? "Healthy margin (20%+)." : (margin >= 8 ? "Thin margin — watch ads and fees." : "Below target. Raise price or cut landed cost.");
  }

  /* rent vs buy */
  function calcRentBuy() {
    var cur = ($("#r-currency") || {}).value || "USD";
    var price = num(($("#r-price") || {}).value);
    var downPct = num(($("#r-down") || {}).value);
    var rate = num(($("#r-rate") || {}).value) / 100;
    var years = clamp(num(($("#r-term") || {}).value), 1, 40);
    var rent = num(($("#r-rent") || {}).value);
    var growth = num(($("#r-growth") || {}).value) / 100;
    var appr = num(($("#r-appr") || {}).value) / 100;
    var maintPct = num(($("#r-maint") || {}).value) / 100;
    var closingPct = num(($("#r-closing") || {}).value) / 100;
    var loan = price * (1 - downPct / 100);
    var r = rate / 12, n = years * 12;
    var pay = r > 0 ? loan * r / (1 - Math.pow(1 + r, -n)) : loan / n;
    var upkeep = price * maintPct / 12;
    var closing = price * closingPct / 100;
    var balance = loan;
    var cumOwn = closing, cumRent = 0;
    var rentNow = rent;
    var breakeven = 0;
    for (var y = 1; y <= 30; y++) {
      for (var m = 0; m < 12; m++) {
        var interest = balance * r;
        var principal = Math.min(pay - interest, balance);
        balance = Math.max(0, balance - principal);
        cumOwn += pay + upkeep;
        cumRent += rentNow;
      }
      var equity = price * Math.pow(1 + appr, y) - balance;
      if (!breakeven && (equity + cumRent - cumOwn) > 0 && y > 1) breakeven = y;
      rentNow *= (1 + growth);
    }
    var equityEnd = price * Math.pow(1 + appr, years) - balance;
    var ownCost = cumOwn - (equityEnd - (price - loan));
    setText("r-payment", money(pay, cur));
    setText("r-upkeep", money(upkeep, cur));
    setText("r-total-own", money(cumOwn, cur));
    setText("r-total-rent", money(cumRent, cur));
    setText("r-breakeven", breakeven ? String(breakeven) + " years" : "Beyond 30 years");
    setText("r-equity", money(equityEnd, cur));
    setText("r-net", money(ownCost, cur));
    var v = $("#r-verdict");
    if (v) v.textContent = breakeven && breakeven <= years
      ? "Buying overtakes renting in about " + breakeven + " years at these assumptions, before taxes and selling costs."
      : "At these assumptions renting stays cheaper within " + years + " years. Try a longer horizon or a lower purchase price.";
  }

  /* loan vs savings */
  function calcLoan() {
    var cur = ($("#l-currency") || {}).value || "USD";
    var bal = num(($("#l-balance") || {}).value);
    var rate = num(($("#l-rate") || {}).value) / 100;
    var months = clamp(num(($("#l-months") || {}).value), 1, 480);
    var extra = num(($("#l-extra") || {}).value);
    var savRate = num(($("#l-sav") || {}).value) / 100;
    var savMonths = clamp(num(($("#l-sav-months") || {}).value), 1, 120);
    var tax = clamp(num(($("#l-taxrate") || {}).value), 0, 50) / 100;
    var r = rate / 12;
    var pay = r > 0 ? bal * r / (1 - Math.pow(1 + r, -months)) : bal / months;
    var baseInterest = pay * months - bal;
    var newBal = Math.max(0, bal - extra * savMonths);
    var newPay = r > 0 ? newBal * r / (1 - Math.pow(1 + r, -months)) : newBal / months;
    var newInterest = newPay * months - newBal;
    var saved = baseInterest - newInterest;
    var sr = savRate / 12, grossInt = 0;
    for (var i = 0; i < savMonths; i++) grossInt += extra * sr * (savMonths - i);
    var netInt = grossInt * (1 - tax);
    setText("l-payment", money(pay, cur));
    setText("l-interest", money(baseInterest, cur));
    setText("l-saved", money(saved, cur));
    setText("l-save-int", money(netInt, cur));
    setText("l-save-total", money(extra * savMonths + netInt, cur));
    setText("l-tax", money(grossInt * tax, cur));
    var v = $("#l-verdict");
    if (v) v.textContent = saved > netInt
      ? "Putting the extra money into the loan saves more (" + money(saved, cur) + " vs " + money(netInt, cur) + " after tax)."
      : "Saving earns more after tax (" + money(netInt, cur) + " vs " + money(saved, cur) + " interest saved). Keep the emergency buffer in mind either way.";
  }

  /* expat checker */
  var EXPAT_RULES = {
    "kpass": function (p) {
      if (p.status === "tourist") return { ok: false, why: "Short-term visitors are not eligible for K-Pass refunds." };
      if (p.arc !== "yes") return { ok: false, why: "An Alien Registration Card and Korean identity verification are required." };
      if (p.age < 19) return { ok: false, why: "Available from age 19." };
      return { ok: true, why: "Ride 15+ times a month; the refund is paid the following month." };
    },
    "climate": function (p) {
      if (p.region !== "seoul") return { ok: false, why: "The Climate Card is a Seoul-only pass." };
      if (p.status === "tourist") return { ok: true, why: "Short-term passes: 1 day 5,000 / 2 days 8,000 / 3 days 10,000 / 5 days 15,000 / 7 days 20,000 KRW." };
      return { ok: true, why: "Monthly unlimited pass for Seoul buses and subway; foreign cards can top it up since March 2026." };
    },
    "nhis": function (p) {
      if (p.status === "tourist") return { ok: false, why: "Travel insurance covers visitors; NHIS is for residents." };
      if (p.months < 6) return { ok: false, why: "Enrolment generally starts after six months of residence." };
      return { ok: true, why: "Health insurance is mandatory for foreign residents; the 2026 average regional premium is about 158,630 KRW a month." };
    },
    "vat": function (p) {
      if (p.status !== "tourist") return { ok: false, why: "VAT refunds at departure are for non-resident visitors." };
      return { ok: true, why: "Spend at least 15,000 KRW at a participating store and claim at the airport kiosk." };
    },
    "yearend": function (p) {
      if (p.status !== "worker") return { ok: false, why: "Year-end settlement applies to salaried employees." };
      return { ok: true, why: "Submit receipts to your employer in January–February; refunds arrive with the February payroll." };
    },
    "freelance": function (p) {
      if (p.status !== "freelancer" && p.status !== "student") return { ok: false, why: "Applies to 3.3% withholding on freelance or part-time service income." };
      return { ok: true, why: "File a global income tax return in May to recover over-withheld tax." };
    },
    "pension": function (p) {
      if (p.status === "tourist") return { ok: false, why: "No Korean pension contributions as a visitor." };
      if (p.arc !== "yes") return { ok: false, why: "Requires a Korean pension record and an ARC." };
      return { ok: true, why: "E-8, E-9 and H-2 holders, plus nationals of 50+ agreement countries, can claim a lump-sum refund when leaving." };
    },
    "hug": function (p) {
      if (p.status === "tourist") return { ok: false, why: "Deposit guarantees cover registered residents who rent." };
      if (p.months < 3) return { ok: false, why: "You need a registered lease and residence record." };
      return { ok: true, why: "HUG and HF guarantee deposits for eligible leases; check the landlord's tax arrears first." };
    }
  };
  function runExpat() {
    var p = {
      status: ($("#x-status") || {}).value || "worker",
      age: num(($("#x-age") || {}).value),
      months: num(($("#x-months") || {}).value),
      region: ($("#x-region") || {}).value || "seoul",
      arc: ($("#x-arc") || {}).value || "yes"
    };
    var shown = 0;
    $$("[data-expat]").forEach(function (card) {
      var rule = EXPAT_RULES[card.getAttribute("data-expat")];
      var res = rule ? rule(p) : { ok: true, why: "" };
      card.hidden = !res.ok;
      if (res.ok) {
        shown++;
        var why = $(".why", card);
        if (why && res.why) why.textContent = res.why;
      }
    });
    setText("x-count", String(shown));
    var empty = $("#x-empty");
    if (empty) empty.classList.toggle("on", shown === 0);
    var summary = $("#x-summary");
    if (summary) summary.hidden = false;
  }
  function initExpat() {
    var form = $("#expat-form");
    if (!form) return;
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      runExpat();
      var out = $("#expat-results");
      if (out) out.scrollIntoView({ behavior: "smooth", block: "start" });
    });
    var reset = $("#expat-reset");
    if (reset) reset.addEventListener("click", function () { form.reset(); runExpat(); });
    runExpat();
  }

  function bind(id, fn) {
    var form = doc.getElementById(id);
    if (!form) return;
    $$("input,select", form).forEach(function (el) {
      el.addEventListener("input", fn);
      el.addEventListener("change", fn);
    });
    fn();
  }

  function initCountryLocks() {
    var c = $("#t-country"), cur = $("#t-currency");
    if (!c) return;
    function sync() {
      var v = c.value;
      if (cur) { cur.disabled = v !== "custom"; cur.value = v === "kr" ? "KRW" : (v === "us" ? "USD" : cur.value); }
      $$(".t-custom").forEach(function (el) { el.hidden = v !== "custom"; });
    }
    c.addEventListener("change", function () { sync(); calcSalary(); });
    sync();
  }

  /* Korea Travel & Expat Pass Optimizer */
  var SHORT_PASS = { 1: 5000, 2: 8000, 3: 10000, 5: 15000, 7: 20000 };
  function passCombo(days) {
    var best = { cost: Infinity, text: "" };
    var sizes = [7, 5, 3, 2, 1];
    function walk(rem, cost, parts) {
      if (rem <= 0) {
        if (cost < best.cost) best = { cost: cost, text: parts.join(" + ") };
        return;
      }
      for (var i = 0; i < sizes.length; i++) {
        var s = sizes[i];
        if (s <= rem) { parts.push(s + "-day"); walk(rem - s, cost + SHORT_PASS[s], parts); parts.pop(); }
      }
      if (rem === 4) { parts.push("5-day"); walk(-1, cost + SHORT_PASS[5], parts); parts.pop(); }
    }
    walk(days, 0, []);
    if (!isFinite(best.cost)) best = { cost: days * 5000, text: days + " single days" };
    return best;
  }
  function calcTravelPass() {
    var days = clamp(num(($("#v-days") || {}).value), 1, 60);
    var trips = clamp(num(($("#v-trips") || {}).value), 0, 20);
    var fare = clamp(num(($("#v-fare") || {}).value), 100, 5000);
    var arc = ($("#v-arc") || {}).value || "no";
    var airport = ($("#v-airport") || {}).value || "allstop";
    var bike = !!($("#v-bike") || {}).checked;
    var rides = days * trips;
    var spend = rides * fare;
    var airportCost = { none: 0, allstop: 4750, express: 13000, bus: 17000 }[airport] || 0;

    var tmoney = spend + airportCost;
    var wowpass = spend + airportCost + 6000;
    var combo = passCombo(days);
    var climate = combo.cost + bike * 3000 + airportCost;
    var krefund = 0;
    if (arc === "yes" && days >= 25) krefund = spend * 0.20;
    var kpass = spend - krefund + airportCost;

    var options = [
      { key: "tmoney", name: "T-money", cost: tmoney },
      { key: "wowpass", name: "WOWPASS", cost: wowpass },
      { key: "climate", name: "Climate Card (short-term)", cost: climate },
      { key: "kpass", name: "K-Pass", cost: kpass }
    ];
    var best = options[0];
    options.forEach(function (o) { if (o.cost < best.cost) best = o; });
    if (arc !== "yes") { /* K-Pass needs an ARC */ }

    $$("[data-en-pass]").forEach(function (cell) {
      cell.classList.toggle("is-best", cell.getAttribute("data-en-pass") === best.key);
    });
    setText("v-spend", "₩" + fmt(spend));
    setText("v-rides", String(rides));
    setText("v-best", best.name);
    setText("v-best-cost", "₩" + fmt(best.cost));
    setText("v-airport-cost", airport ? "₩" + fmt(airportCost) : "none");
    setText("v-climate", "₩" + fmt(climate) + " (" + combo.text + ")");
    setText("v-tmoney", "₩" + fmt(tmoney));
    setText("v-wowpass", "₩" + fmt(wowpass));
    setText("v-kpass", arc === "yes" ? "₩" + fmt(kpass) : "ARC required");
    setText("v-save", "₩" + fmt(tmoney - best.cost));
    var v = $("#v-verdict");
    if (v) {
      if (arc !== "yes") v.textContent = "Short-term visitors cannot join K-Pass. The cheapest option here is " + best.name + ", saving about ₩" + fmt(tmoney - best.cost) + " versus paying per ride.";
      else v.textContent = "With your ride pattern, " + best.name + " is cheapest by about ₩" + fmt(tmoney - best.cost) + ". K-Pass refunds are paid the following month.";
    }
    calcRefund();
  }

  var KRW_PER = { KRW: 1, USD: 1340, EUR: 1570, JPY: 8.9 };
  function calcRefund() {
    var shopping = num(($("#v-shopping") || {}).value);
    var perStore = num(($("#v-perstore") || {}).value);
    var cur = ($("#v-cur") || {}).value || "USD";
    var minPerStore = 15000;
    var eligible = perStore >= minPerStore;
    var refund = eligible ? shopping * 0.073 : 0;
    setText("v-refund", "₩" + fmt(refund));
    setText("v-refund-usd", "$" + fmt(refund / KRW_PER.USD));
    setText("v-refund-eur", "€" + fmt(refund / KRW_PER.EUR));
    setText("v-refund-jpy", "¥" + fmt(refund / KRW_PER.JPY));
    setText("v-refund-cur", (cur === "KRW" ? "₩" : cur === "EUR" ? "€" : cur === "JPY" ? "¥" : "$") + fmt(refund / KRW_PER[cur]));
    var note = $("#v-refund-note");
    if (note) note.textContent = eligible ? "Estimated at 7.3% of the purchase price after the handling fee. Actual refunds run 6.5–8% depending on the operator and amount tier." : "Each store must reach 15,000 KRW for a tax-free purchase. Split purchases at one store do not qualify.";
  }

  function initHeroTools() {
    var f = $("#travel-form");
    if (f) {
      f.addEventListener("submit", function (e) { e.preventDefault(); calcTravelPass(); var out = $("#travel-result"); if (out) out.scrollIntoView({ behavior: "smooth", block: "start" }); });
      $$("input,select", f).forEach(function (el) { el.addEventListener("input", calcTravelPass); el.addEventListener("change", calcTravelPass); });
      calcTravelPass();
    }
    var rf = $("#refund-form");
    if (rf) {
      $$("input,select", rf).forEach(function (el) { el.addEventListener("input", calcRefund); el.addEventListener("change", calcRefund); });
      calcRefund();
    }
  }

  function init() {
    initTabs();
    initHeroTools();
    initExpat();
    initCountryLocks();
    bind("calc-salary", calcSalary);
    bind("calc-margin", calcMargin);
    bind("calc-rentbuy", calcRentBuy);
    bind("calc-loan", calcLoan);
    setText("calc-status", "Results loaded instantly — every calculator runs in your browser, so no loading spinner appears.");
  }
  if (doc.readyState === "loading") doc.addEventListener("DOMContentLoaded", init);
  else init();
})();
