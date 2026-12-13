# -*- coding: utf-8 -*-
"""BenefitCompass Global — English content (8 expat cards + 10 guides)"""

EXPAT_BENEFITS = [
    {
        "id": "kpass",
        "title": "K-Pass transit refund",
        "amount": "20–30% of transit spend back",
        "summary": "Ride buses or subway 15+ times a month and the government refunds 20% (30% for ages 19–34) of what you spend, paid the following month. Foreign residents with an ARC can join.",
        "conds": ["ARC and Korean phone or certificate verification", "15+ rides a month (transfers count once)", "Register your card before you ride"],
        "tag": "Transit",
    },
    {
        "id": "climate",
        "title": "Seoul Climate Card",
        "amount": "Unlimited rides, or 1–7 day passes",
        "summary": "A flat-rate pass for Seoul buses and subway. Visitors can buy a short-term pass at a station kiosk; residents use the monthly unlimited option and can top it up with a foreign card since March 2026.",
        "conds": ["Seoul only (short-term pass for visitors)", "Seoul resident address for the monthly pass", "Register the physical card for refunds and Ttareungyi bikes"],
        "tag": "Transit",
    },
    {
        "id": "nhis",
        "title": "National Health Insurance",
        "amount": "Avg. 158,630 KRW/month (regional)",
        "summary": "Health insurance is mandatory for foreign residents. Employees are enrolled by their employer; everyone else pays a regional premium. The 2026 average regional premium is about 158,630 KRW a month.",
        "conds": ["Stay of six months or more", "Employer enrolment or regional subscriber status", "Dependants can be registered"],
        "tag": "Health",
    },
    {
        "id": "vat",
        "title": "VAT refund at departure",
        "amount": "Up to 10% of purchase price",
        "summary": "Non-resident visitors can claim VAT back on purchases at participating stores. Spend at least 15,000 KRW at one store, keep the receipt, and claim at the airport kiosk before departure.",
        "conds": ["Tourist or short-term visitor status", "Participating 'Tax Free' store", "Goods exported within 3 months"],
        "tag": "Travel",
    },
    {
        "id": "yearend",
        "title": "Year-end tax settlement refund",
        "amount": "Often 100,000–500,000 KRW",
        "summary": "If you are a salaried employee, your employer recalculates your tax every February. Submit receipts for rent, medical costs, pensions and dependants in January and the difference lands with your February pay.",
        "conds": ["Salaried employee with Korean payroll withholding", "Receipts submitted by your employer's deadline", "Resident status for the tax year"],
        "tag": "Tax",
    },
    {
        "id": "freelance",
        "title": "3.3% withholding refund",
        "amount": "Most of the 3.3% back for low earners",
        "summary": "Freelance and part-time service income is paid with 3.3% withheld (3% income tax plus 0.3% local tax). File a global income tax return in May and you usually get most of it back if your annual income is small.",
        "conds": ["3.3% withholding receipts from each payer", "Global income tax return filed 1–31 May", "Tax resident (183+ days) for full deductions"],
        "tag": "Tax",
    },
    {
        "id": "pension",
        "title": "National Pension lump-sum refund",
        "amount": "Contributions + 2.2% interest",
        "summary": "Most foreign workers can claim their Korean pension contributions back when they leave for good. E-8, E-9 and H-2 visa holders qualify regardless of nationality, as do nationals of 50+ countries with agreements.",
        "conds": ["Contributions paid as a workplace or regional subscriber", "Departing Korea for good", "Claim within 5 years of becoming eligible"],
        "tag": "Leaving Korea",
    },
    {
        "id": "hug",
        "title": "Deposit guarantee (HUG / HF)",
        "amount": "Deposit protected up to the guarantee cap",
        "summary": "Jeonse and wolse deposits are large sums. Guarantee products protect part of your deposit if the landlord cannot return it. Check the landlord's tax arrears and mortgage before you sign.",
        "conds": ["Registered lease and residence (jeonip singo)", "Deposit within the product limit", "Property and landlord pass the eligibility check"],
        "tag": "Housing",
    },
]

GUIDES = [
    {
        "slug": "take-home-pay-guide",
        "title": "How to read a payslip: take-home pay in the US and Korea (2026)",
        "desc": "Gross salary is not what you spend. A line-by-line guide to US federal withholding and Korean 4-insurance deductions, with 2026 rates and worked examples.",
        "tag": "Pay",
        "read": "8 min",
        "body": """
<p>Two people can earn the same gross salary and take home very different amounts. The gap comes from three things: social insurance, income tax, and the deductions your tax code allows. This guide walks through both systems so you can sanity-check an offer or a payslip.</p>

<h2>1. The order of deductions</h2>
<p>Every payroll system follows the same logic, even if the labels differ:</p>
<ol class="steps">
<li>Start with gross pay for the period.</li>
<li>Remove non-taxable allowances (meal allowances, some travel reimbursements).</li>
<li>Apply social insurance on the taxable base.</li>
<li>Compute income tax on annualised taxable income after deductions.</li>
<li>Subtract tax credits, then add local tax where it applies.</li>
</ol>

<h2>2. United States (2026, federal only)</h2>
<p>For tax year 2026 the standard deduction is <strong>$16,100</strong> for single filers and <strong>$32,200</strong> for married couples filing jointly. Federal brackets start at 10% and rise to 37%. FICA (Social Security and Medicare) is 7.65% of wages for most employees.</p>
<div class="table-wrap">
<table>
<thead><tr><th>Single filer taxable income</th><th>Marginal rate</th></tr></thead>
<tbody>
<tr><td>Up to $12,400</td><td>10%</td></tr>
<tr><td>$12,400 – $50,400</td><td>12%</td></tr>
<tr><td>$50,400 – $105,700</td><td>22%</td></tr>
<tr><td>$105,700 – $201,775</td><td>24%</td></tr>
<tr><td>$201,775 – $256,225</td><td>32%</td></tr>
<tr><td>$256,225 – $640,600</td><td>35%</td></tr>
<tr><td>Over $640,600</td><td>37%</td></tr>
</tbody>
</table>
</div>
<p><strong>Example:</strong> $75,000 gross, single. Taxable income is $58,900 after the standard deduction. Federal tax is about $7,670; FICA is $5,738. Take-home before state tax and benefits is roughly <strong>$61,592</strong>, or about 82.1% of gross.</p>
<p>State tax is not included. Nine states have no income tax; others range from about 2.5% to 13.3%. If you live in a state with income tax, subtract another 4–9% for a realistic figure.</p>

<h2>3. Korea (2026)</h2>
<p>Korea's four social insurances changed in 2026. The national pension rate rose from 9% to 9.5%, and health insurance from 7.09% to 7.19%. Employees pay half of each.</p>
<div class="table-wrap">
<table>
<thead><tr><th>Item</th><th>Total rate</th><th>Employee share</th></tr></thead>
<tbody>
<tr><td>National Pension</td><td>9.5%</td><td>4.75%</td></tr>
<tr><td>Health Insurance</td><td>7.19%</td><td>3.595%</td></tr>
<tr><td>Long-term care</td><td>13.14% of health premium</td><td>6.57%</td></tr>
<tr><td>Employment Insurance</td><td>1.8%</td><td>0.9%</td></tr>
<tr><td>Industrial accident</td><td>By industry</td><td>0% (employer pays)</td></tr>
</tbody>
</table>
</div>
<p>Pension contributions are capped: the monthly standard income ceiling is 6.59 million KRW from July 2026. Health insurance has no ceiling.</p>
<p><strong>Example:</strong> 3,000,000 KRW a month. Pension 142,500, health 107,850, long-term care 7,086 and employment 27,000 come to about <strong>284,436 KRW</strong>. Income tax adds roughly 60,000–90,000 depending on dependants, so take-home is around <strong>2.48–2.51 million KRW</strong>.</p>

<h2>4. What changes your number most</h2>
<ul class="list-check">
<li><strong>Dependants.</strong> Each dependent reduces taxable income by 1.5 million KRW in Korea.</li>
<li><strong>Meal allowance.</strong> Up to 200,000 KRW a month is non-taxable in Korea, so it also lowers insurance premiums.</li>
<li><strong>Filing status.</strong> In the US, married filing jointly doubles the bracket widths and the standard deduction.</li>
<li><strong>Bonuses.</strong> A bonus can push you into a higher marginal bracket for that slice of income, but never taxes your whole salary at the top rate.</li>
</ul>

<h2>5. FAQ</h2>
<div class="faq">
<details><summary>Why is my first paycheck smaller?</summary><p>Mid-month starts, retroactive insurance adjustments and local tax surcharges often land in the first payroll. Check the next two payslips before assuming an error.</p></details>
<details><summary>Do foreigners pay the same tax in Korea?</summary><p>Residents are taxed on worldwide income with the same deductions. Foreign employees may instead elect a flat 19% rate for their first 20 years of Korean employment, but that option removes most deductions and is rarely better at low salaries.</p></details>
<details><summary>Is the 4-insurance deduction optional?</summary><p>No. Enrollment is mandatory for employees at covered workplaces. Freelancers and the self-employed pay regional premiums separately.</p></details>
</div>

<div class="callout">
<p>Run your own numbers in the <a href="/en/index.html#salary">take-home estimator</a>. It uses the 2026 US federal brackets and Korean insurance rates shown above.</p>
</div>
""",
    },
    {
        "slug": "freelance-margin-guide",
        "title": "Freelance and e-commerce margins: the math that decides your price",
        "desc": "Marketplace fees, VAT, ads, returns and shipping quietly eat the sticker price. A step-by-step margin model with worked examples for Etsy-style and Korean platforms.",
        "tag": "Business",
        "read": "9 min",
        "body": """
<p>A product that sells for $40 is not a $40 business. Between the platform, the tax authority, the courier and the customer who returns it, the amount that reaches your bank account can be less than half. Margin math is not accounting trivia; it decides whether you can afford ads.</p>

<h2>1. The five deductions</h2>
<ol class="steps">
<li><strong>Cost of goods.</strong> What you paid, including inbound freight and duties.</li>
<li><strong>Outbound shipping.</strong> What you pay, not what you charge.</li>
<li><strong>Platform and payment fees.</strong> Usually 3–15% of the sale price.</li>
<li><strong>Tax.</strong> VAT or GST, typically 10–20%, charged on the sale price.</li>
<li><strong>Marketing and returns.</strong> Ad spend per order plus the cost of refunded items.</li>
</ol>

<h2>2. Worked example</h2>
<p>Selling price $40, product cost $12, shipping $4, marketplace fee 12%, ad spend $3 per order, return rate 8%, VAT 20%.</p>
<div class="table-wrap">
<table>
<thead><tr><th>Line</th><th>Amount</th></tr></thead>
<tbody>
<tr><td>Sale price</td><td>$40.00</td></tr>
<tr><td>VAT (20% included in price)</td><td>−$6.67</td></tr>
<tr><td>Marketplace fee (12%)</td><td>−$4.80</td></tr>
<tr><td>Product + shipping</td><td>−$16.00</td></tr>
<tr><td>Ads</td><td>−$3.00</td></tr>
<tr><td>Returns (8% of $16)</td><td>−$1.28</td></tr>
<tr><td><strong>Profit</strong></td><td><strong>$8.25</strong></td></tr>
<tr><td>Margin on net revenue</td><td>24.5%</td></tr>
</tbody>
</table>
</div>
<p>That is a workable margin. Now raise the ad spend to $8 per order and the profit falls to $3.25, which is 9.6% — one bad month of returns wipes it out. This is why the same product can look profitable on one channel and hopeless on another.</p>

<h2>3. Break-even price</h2>
<p>The break-even price is the lowest price at which profit is zero:</p>
<p><strong>Break-even = (cost + shipping + ads + return cost) ÷ (1 − fee rate − VAT rate)</strong></p>
<p>With the numbers above, break-even is about $20.10 without VAT and $24.60 with VAT. Anything below that is a loss, even if the sale feels large.</p>

<h2>4. Freelance rates</h2>
<p>For services the model is simpler but the trap is the same: an hourly rate must cover non-billable time. If you bill 20 hours in a 40-hour week, your effective rate is half your quoted rate.</p>
<div class="table-wrap">
<table>
<thead><tr><th>Item</th><th>Monthly</th></tr></thead>
<tbody>
<tr><td>Target take-home</td><td>$4,000</td></tr>
<tr><td>Tax and social contributions (30%)</td><td>$1,715</td></tr>
<tr><td>Software, hardware, insurance</td><td>$350</td></tr>
<tr><td>Required gross</td><td>$6,065</td></tr>
<tr><td>Billable hours (85/month)</td><td>$71/hour</td></tr>
</tbody>
</table>
</div>
<p>If you quote $50/hour because that "feels normal", you are targeting about $2,800 a month, not $4,000. Start from the target and work backwards.</p>

<h2>5. Korea-specific notes</h2>
<p>On Korean marketplaces, the platform fee and the payment fee are separate, and VAT is 10%. A 3.3% withholding applies to service income paid to freelancers. If you sell through a smart store, budget for the sales-linked fee, the payment gateway fee, and the return shipping you absorb.</p>

<h2>6. FAQ</h2>
<div class="faq">
<details><summary>Should I include VAT in my margin?</summary><p>Yes, but as a pass-through. VAT is not your revenue; it is collected on behalf of the tax authority. Compute margin on revenue net of VAT.</p></details>
<details><summary>How do I treat free shipping?</summary><p>As a cost. If you "include" shipping in the price, your fee and VAT are charged on that shipping amount too, which makes free shipping more expensive than it looks.</p></details>
<details><summary>What return rate should I assume?</summary><p>Use your own 90-day average. New sellers should assume 5–10% for apparel and 1–3% for non-apparel.</p></details>
</div>

<div class="callout">
<p>Model your own price in the <a href="/en/index.html#margin">margin calculator</a>. It returns profit, margin and the break-even price in USD, EUR or KRW.</p>
</div>
""",
    },
    {
        "slug": "compound-interest-and-loans",
        "title": "Compound interest vs loan payoff: where the next dollar should go",
        "desc": "Paying down a loan and investing in savings both compound. Compare the after-tax return of each, with formulas and a worked example for a 25,000 loan at 6.5%.",
        "tag": "Money",
        "read": "8 min",
        "body": """
<p>Every extra dollar can do one of two things: reduce debt or earn a return. Both are compounding, and the comparison is simpler than most advice makes it sound. Compare the <strong>after-tax, risk-adjusted return</strong> of each option.</p>

<h2>1. The rule</h2>
<p>If your loan costs 6.5% and your savings account pays 3.5% before tax, saving earns about 2.96% after 15.4% tax. Repaying the loan is a guaranteed 6.5% return. In that case repayment wins by a wide margin.</p>
<p>The order flips when the loan is cheap and the savings rate is high, or when the loan interest is tax-deductible.</p>

<h2>2. Worked example</h2>
<p>A 25,000 loan at 6.5% over five years, with 300 a month of spare cash.</p>
<div class="table-wrap">
<table>
<thead><tr><th>Choice</th><th>Result after 5 years</th></tr></thead>
<tbody>
<tr><td>Minimum payments only</td><td>Total interest 4,895</td></tr>
<tr><td>Put 300 a month into the loan</td><td>Interest saved about 1,780</td></tr>
<tr><td>Put 300 a month into a 3.5% savings account</td><td>Interest earned about 1,270, about 1,075 after tax</td></tr>
</tbody>
</table>
</div>
<p>In this case the loan wins by roughly 700 over five years. That is not life-changing, but it is certain. Savings carry the risk that the rate falls or you need the money earlier.</p>

<h2>3. When saving wins</h2>
<ul class="list-check">
<li>You have no emergency fund. Liquidity has real value; a paid-off loan cannot cover a broken car.</li>
<li>The loan rate is below the after-tax savings rate (common with subsidised or 0% financing).</li>
<li>You are saving into a tax-advantaged account with an employer match.</li>
<li>The loan has a prepayment penalty that exceeds the interest saved.</li>
</ul>

<h2>4. The three-step order</h2>
<ol class="steps">
<li><strong>Capture free money.</strong> Any employer retirement match is an instant 50–100% return.</li>
<li><strong>Build a buffer.</strong> Three to six months of essential expenses in cash.</li>
<li><strong>Then compare rates.</strong> Pay down the highest-rate debt first, or invest if the after-tax return is higher.</li>
</ol>

<h2>5. Compound interest in one table</h2>
<div class="table-wrap">
<table>
<thead><tr><th>Monthly saving</th><th>10 years at 5%</th><th>20 years at 5%</th><th>30 years at 5%</th></tr></thead>
<tbody>
<tr><td>$200</td><td>$31,060</td><td>$82,070</td><td>$166,390</td></tr>
<tr><td>$500</td><td>$77,640</td><td>$205,170</td><td>$415,980</td></tr>
<tr><td>$1,000</td><td>$155,280</td><td>$410,340</td><td>$831,960</td></tr>
</tbody>
</table>
</div>
<p>Time does more work than the amount. Doubling the monthly saving doubles the result; doubling the years roughly quadruples it.</p>

<h2>6. FAQ</h2>
<div class="faq">
<details><summary>Should I pay off my mortgage early?</summary><p>Only after the emergency fund and any higher-rate debt. Mortgage rates are often lower than investment returns, and the interest may be deductible.</p></details>
<details><summary>Does inflation change the answer?</summary><p>It changes the real value of both. At 3% inflation, a 6.5% loan costs about 3.4% in real terms, while a 3.5% savings rate earns about 0.5% real.</p></details>
<details><summary>What about taxes on savings interest?</summary><p>Interest is taxed as ordinary income in most countries. In Korea, a 15.4% withholding applies to interest income for residents.</p></details>
</div>

<div class="callout">
<p>Compare your own figures in the <a href="/en/index.html#loan">loan vs savings calculator</a>.</p>
""",
    },
    {
        "slug": "rent-vs-buy-breakeven",
        "title": "Rent vs buy: finding your break-even year",
        "desc": "Buying has closing costs, maintenance and mortgage interest; renting has rent growth and no equity. A practical model for the break-even year, with a worked example.",
        "tag": "Housing",
        "read": "9 min",
        "body": """
<p>"Renting is throwing money away" is only half true. Buying also spends money you never see again: closing costs, interest, maintenance, taxes and selling fees. The right question is not which is better in general, but <strong>how many years you need to stay</strong> for buying to win.</p>

<h2>1. The costs on each side</h2>
<div class="table-wrap">
<table>
<thead><tr><th>Buying</th><th>Renting</th></tr></thead>
<tbody>
<tr><td>Down payment (opportunity cost)</td><td>Monthly rent</td></tr>
<tr><td>Mortgage interest</td><td>Rent increases</td></tr>
<tr><td>Property tax, insurance</td><td>No maintenance liability</td></tr>
<tr><td>Maintenance and repairs (1–2% of value a year)</td><td>Moving costs if the landlord sells</td></tr>
<tr><td>Closing costs (2–5%) and selling costs (5–6%)</td><td>No equity</td></tr>
<tr><td>Builds equity and gains from appreciation</td><td>Flexibility</td></tr>
</tbody>
</table>
</div>

<h2>2. Worked example</h2>
<p>A 400,000 home, 20% down, 30-year mortgage at 6%, rent 1,800 a month growing 3% a year, home appreciation 3%, maintenance 1% a year, closing costs 3%.</p>
<div class="table-wrap">
<table>
<thead><tr><th>Item</th><th>Value</th></tr></thead>
<tbody>
<tr><td>Loan amount</td><td>320,000</td></tr>
<tr><td>Monthly payment (principal + interest)</td><td>1,919</td></tr>
<tr><td>Monthly maintenance</td><td>333</td></tr>
<tr><td>Monthly cost of owning (year 1)</td><td>2,252</td></tr>
<tr><td>Rent (year 1)</td><td>1,800</td></tr>
<tr><td>Break-even year</td><td>About year 7</td></tr>
</tbody>
</table>
</div>
<p>The first years favour renting: you paid 12,000 in closing costs and most of the mortgage payment is interest. By year seven, equity growth and rent inflation flip the comparison. If you might move in three years, buying at these assumptions is a losing bet.</p>

<h2>3. The four numbers that matter</h2>
<ul class="list-check">
<li><strong>How long you will stay.</strong> Below five years, transaction costs usually dominate.</li>
<li><strong>Price-to-rent ratio.</strong> Home price divided by annual rent. Above 25 strongly favours renting; below 15 favours buying.</li>
<li><strong>Mortgage rate.</strong> Every 1% change moves the monthly payment by roughly 12% on a 30-year loan.</li>
<li><strong>Appreciation.</strong> Long-run real growth is usually close to inflation. Assuming 6% a year is a bet, not a plan.</li>
</ul>

<h2>4. Korea: jeonse changes the math</h2>
<p>In Korea, the choice is often three-way: jeonse (large deposit, no monthly rent), wolse (smaller deposit plus rent), or buying. Jeonse ties up capital but has no monthly payment; the opportunity cost of the deposit is the real rent. See the the <a href="/en/index.html#rentbuy">rent vs buy calculator</a> for the conversion formula.</p>

<h2>5. FAQ</h2>
<div class="faq">
<details><summary>Should I include tax deductions?</summary><p>Yes, if mortgage interest is deductible in your country. That lowers the effective mortgage rate and shortens the break-even period.</p></details>
<details><summary>What if I invest the down payment instead?</summary><p>Add the investment return to the rent side. If investments return 7% and the home appreciates 3%, renting and investing often wins over 10 years.</p></details>
<details><summary>Does a bigger down payment shorten break-even?</summary><p>It reduces interest, so yes, but it also increases the opportunity cost of the cash. The net effect is usually small.</p></details>
</div>

<div class="callout">
<p>Test your own numbers in the <a href="/en/index.html#rentbuy">rent vs buy calculator</a>.</p>
""",
    },
    {
        "slug": "currency-and-cross-border-money",
        "title": "USD, EUR and KRW: the hidden cost of moving money",
        "desc": "Exchange rate spreads, transfer fees and card FX markups can cost 3–6% a year. How to compare providers, when to convert, and what to watch in Korea.",
        "tag": "Money",
        "read": "8 min",
        "body": """
<p>If you earn in one currency and spend in another, the exchange rate is a recurring expense, not a one-time event. A 2% spread on 3,000 a month is 720 a year — more than most people save by switching phone plans.</p>

<h2>1. Where the cost hides</h2>
<div class="table-wrap">
<table>
<thead><tr><th>Cost</th><th>Typical size</th></tr></thead>
<tbody>
<tr><td>Bank transfer fee (fixed)</td><td>$15–$45 per transfer</td></tr>
<tr><td>FX spread vs mid-market rate</td><td>0.5–3%</td></tr>
<tr><td>Card foreign transaction fee</td><td>1.5–3%</td></tr>
<tr><td>ATM withdrawal fee abroad</td><td>$3–$7 plus 1–3%</td></tr>
<tr><td>Receiving bank fee</td><td>$0–$20</td></tr>
</tbody>
</table>
</div>
<p>The spread is the biggest and least visible item. A provider quoting "no fees" often makes its money on a rate 2% worse than the mid-market rate.</p>

<h2>2. How to compare providers</h2>
<ol class="steps">
<li>Look up the mid-market rate at the moment you compare.</li>
<li>Ask what rate you will actually get, including the fee.</li>
<li>Compute the all-in cost: (amount received ÷ (amount sent × mid-market rate)) − 1.</li>
<li>Compare on the amount you actually send, not a headline percentage.</li>
</ol>
<p>For a 1,000 transfer where the mid-market rate is 1,350 KRW per USD, receiving 1,323,000 KRW means an all-in cost of 2%. Receiving 1,340,000 is 0.74%. Same "zero fee" claim, very different outcome.</p>

<h2>3. When to convert</h2>
<p>Timing the market is a losing game for regular income. What works better:</p>
<ul class="list-check">
<li>Convert on a schedule (monthly or quarterly) rather than reacting to headlines.</li>
<li>Avoid converting at airports and hotel desks; spreads there can exceed 5%.</li>
<li>Keep a small buffer in the currency you spend most, so you are not forced to convert at a bad moment.</li>
<li>If a transfer is large, split it across two providers to compare live pricing.</li>
</ul>

<h2>4. Korea specifics</h2>
<p>Korean banks usually require you to use your own account for salary and remittances, and large outward transfers may need supporting documents. Foreign residents can open accounts with an ARC. Many fintech providers now send to Korean accounts at 0.5–1% all-in, well below a bank wire.</p>
<p>Wise, Revolut and similar services quote the mid-market rate plus a transparent fee. Traditional banks quote a round number that includes the spread. Compare the <strong>amount that lands</strong>, not the fee line.</p>

<h2>5. FAQ</h2>
<div class="faq">
<details><summary>Is it cheaper to use a debit card abroad?</summary><p>Often yes, if the card has no foreign transaction fee. Check the network rate: Visa and Mastercard use close to mid-market with a small markup.</p></details>
<details><summary>Do I need to report foreign accounts?</summary><p>Rules vary. Korea requires residents to report certain foreign financial accounts above a threshold. Ask a tax professional if you hold accounts abroad.</p></details>
<details><summary>Should I hold USD or KRW?</summary><p>Hold the currency of your future spending. Speculating on FX with your living expenses is a risk, not an investment.</p></details>
</div>

<div class="callout">
<p>Currency changes the inputs to every other calculator. Use the currency selector on the <a href="/en/index.html#margin">margin</a> and <a href="/en/index.html#rentbuy">rent vs buy</a> tools to keep the numbers in one currency.</p>
""",
    },
    {
        "slug": "korea-kpass-climate-card",
        "title": "K-Pass and the Climate Card for expats: how to actually get the refund",
        "desc": "Foreign residents with an ARC can join K-Pass and get 20–30% of transit spending back. Step-by-step registration, the 15-ride rule, and when the Seoul Climate Card is the better buy.",
        "tag": "Korea",
        "read": "8 min",
        "body": """
<p>Public transport in Korea is cheap and fast, and the government refunds part of what you spend. The catch is that you must register before you ride. Here is how the two main schemes work for foreign residents and visitors.</p>

<h2>1. K-Pass in one paragraph</h2>
<p>Ride a bus or subway 15 or more times in a calendar month and you get a percentage of that month's spending back, paid by your card issuer the following month. The rate is 20% for most adults, 30% for ages 19–34, and 53.3% for low-income households. A 3-ride trip with two transfers counts as one ride.</p>

<h2>2. Who can join</h2>
<ul class="list-check">
<li>Anyone 19 or older with a Korean transit card</li>
<li>Foreign residents with an Alien Registration Card (ARC) and Korean identity verification (phone, PASS, or certificate)</li>
<li>Visitors without an ARC cannot join K-Pass</li>
</ul>
<p>If verification fails, the K-Pass call centre (031-427-4415) can help. Some banks require an in-person visit to register a foreign ID.</p>

<h2>3. Registration steps</h2>
<ol class="steps">
<li>Get a K-Pass card from a card issuer (Shinhan, KB, NH, Woori, Hana and others).</li>
<li>Install the K-Pass app or use the website and sign up.</li>
<li>Register the card number and your refund account.</li>
<li>Ride normally. Check the refund estimate in the app mid-month.</li>
<li>Claim the multi-child or low-income rate separately in the MY menu — it is not automatic.</li>
</ol>

<h2>4. The 2026 flat-rate option</h2>
<p>From 2026 the scheme also calculates a flat-rate refund: once your monthly transit spending passes a threshold, everything above it is refunded in full. In the Seoul metropolitan area the threshold is 62,000 KRW for general users and 55,000 for youth. The system automatically pays whichever method gives you more, so you do not choose.</p>
<div class="table-wrap">
<table>
<thead><tr><th>Monthly transit spend</th><th>Percentage refund (20%)</th><th>Flat-rate refund</th></tr></thead>
<tbody>
<tr><td>40,000 KRW</td><td>8,000</td><td>0</td></tr>
<tr><td>60,000 KRW</td><td>12,000</td><td>0</td></tr>
<tr><td>80,000 KRW</td><td>16,000</td><td>18,000</td></tr>
<tr><td>120,000 KRW</td><td>24,000</td><td>58,000</td></tr>
</tbody>
</table>
</div>

<h2>5. Seoul Climate Card</h2>
<p>The Climate Card is a separate, Seoul-only product. Visitors can buy a short-term pass at a station kiosk or convenience store: 1 day 5,000, 2 days 8,000, 3 days 10,000, 5 days 15,000, 7 days 20,000 KRW. It covers Seoul subway and buses without a per-ride charge.</p>
<p>Residents can use the monthly unlimited pass. Foreign cards can be used to top up since March 2026, and registering the physical card on the Ttareungyi website enables bike rentals and refunds.</p>
<p><strong>Which is better?</strong> If you ride more than about 40 times a month inside Seoul, the Climate Card is simpler. If you travel across the metropolitan area or use GTX, K-Pass usually pays more.</p>

<h2>6. FAQ</h2>
<div class="faq">
<details><summary>Do I need a Korean bank account?</summary><p>For the refund, yes — a Korean account in your name. Some cards can credit the refund to the card statement instead.</p></details>
<details><summary>Does the airport bus count?</summary><p>No. Airport limousine buses, KTX and SRT are excluded because you buy a separate ticket.</p></details>
<details><summary>What if I leave Korea mid-year?</summary><p>Refunds are paid monthly, so you receive the previous month's amount before departure. Close the account after the final refund arrives.</p></details>
</div>

<div class="callout">
<p>Check what else applies to you with the <a href="/en/index.html#expat">Korea benefit checker</a> — it covers transit, health insurance, tax refunds and pension.</p>
""",
    },
    {
        "slug": "korea-tax-refund-guide",
        "title": "Korea tax refunds for visitors and workers: VAT, year-end settlement and the May filing",
        "desc": "Tourists can reclaim VAT at the airport; employees get a year-end settlement in February; freelancers file in May. A clear guide to each refund route and its deadlines.",
        "tag": "Korea",
        "read": "9 min",
        "body": """
<p>Korea has three separate refund routes, and people routinely miss one because they assume it does not apply. Which one is yours depends on why you are in the country.</p>

<h2>1. Visitors: VAT refund</h2>
<p>Non-resident tourists can reclaim VAT on goods bought at participating "Tax Free" stores. The rules:</p>
<ul class="list-check">
<li>Minimum 15,000 KRW per store (some stores require 30,000 KRW)</li>
<li>Goods must leave Korea within three months</li>
<li>Show your passport at purchase and keep the receipt</li>
<li>Claim at the airport kiosk or counter before check-in, or use an instant refund at the store</li>
</ul>
<p>The refund is the VAT (10%) minus a handling fee, so expect roughly 7–8% of the purchase price back. Luxury goods, tobacco and services are excluded.</p>

<h2>2. Employees: year-end settlement</h2>
<p>If you are on Korean payroll, your employer recalculates your tax every February and refunds any over-withholding. The steps:</p>
<ol class="steps">
<li>Download your deduction statements from Hometax from mid-January.</li>
<li>Submit receipts to your employer's HR by their deadline (usually late January or early February).</li>
<li>The refund appears with your February or March pay.</li>
</ol>
<p>Useful deductions for foreign employees include rent (월세), medical expenses, pension contributions, credit card spending and dependants. Only residents can claim the full set; non-residents are taxed on Korean-source income only.</p>

<h2>3. Freelancers: the May filing</h2>
<p>Service income is usually paid with 3.3% withheld. That is a prepayment, not a final tax. File a global income tax return between 1 and 31 May and the difference is settled. If your annual income is low, most of the 3.3% comes back.</p>
<p>Bring withholding receipts from every payer. If you leave Korea before the filing period, you must file by the day before departure for the income earned that year.</p>

<h2>4. Deadlines at a glance</h2>
<div class="table-wrap">
<table>
<thead><tr><th>Who</th><th>What</th><th>When</th></tr></thead>
<tbody>
<tr><td>Tourist</td><td>VAT refund</td><td>At departure</td></tr>
<tr><td>Employee</td><td>Year-end settlement</td><td>January–February</td></tr>
<tr><td>Freelancer / student</td><td>Global income tax return</td><td>1–31 May</td></tr>
<tr><td>Leaving Korea</td><td>Final return</td><td>Day before departure</td></tr>
</tbody>
</table>
</div>

<h2>5. Common mistakes</h2>
<ul>
<li>Assuming the 3.3% is final and never filing — that is money left behind.</li>
<li>Not requesting an ARC-based Hometax account, so no online filing.</li>
<li>Filing the income tax but forgetting the <strong>local income tax</strong> on WETAX. Since 2026 an unfiled local tax can attract a penalty.</li>
<li>Leaving Korea without claiming the pension lump sum.</li>
</ul>

<h2>6. FAQ</h2>
<div class="faq">
<details><summary>Can students claim the 3.3% back?</summary><p>Yes, if they are tax residents (183+ days) and file in May. Part-time work in Korea is typically paid as service income with 3.3% withheld.</p></details>
<details><summary>Is the 19% flat rate better?</summary><p>Only at high incomes. It replaces all deductions and credits, so lower earners usually pay more.</p></details>
<details><summary>Where can I get help in English?</summary><p>The National Tax Service runs an English line at 1588-0560, and Hometax has an English interface.</p></details>
</div>

<div class="callout">
<p>See which refund routes apply to your visa and length of stay in the <a href="/en/index.html#expat">Korea benefit checker</a>.</p>
""",
    },
    {
        "slug": "korea-health-insurance-expats",
        "title": "Korea's National Health Insurance for foreigners: costs, enrolment and what is covered",
        "desc": "Health insurance is mandatory for foreign residents after six months. 2026 premiums, employer vs regional enrolment, dependants, and how to avoid gaps in coverage.",
        "tag": "Korea",
        "read": "8 min",
        "body": """
<p>Korea's National Health Insurance (NHIS) is not optional for residents. Understanding how you are enrolled, and what you pay, prevents surprise bills and coverage gaps.</p>

<h2>1. Who is enrolled</h2>
<ul class="list-check">
<li><strong>Employees:</strong> enrolled by the employer from the first day of work. Half the premium is deducted from your pay.</li>
<li><strong>Regional subscribers:</strong> foreign residents staying six months or more who are not employed. Premium is based on income and property.</li>
<li><strong>Dependants:</strong> spouses and children can be registered under the employee's policy.</li>
<li><strong>Students:</strong> usually enrolled as regional subscribers, often at a reduced rate through the school.</li>
</ul>

<h2>2. What it costs in 2026</h2>
<p>The employee rate is 7.19% of monthly pay, split evenly, so 3.595% comes out of your salary. Long-term care insurance adds 13.14% of the health premium. For a regional subscriber, the 2026 average premium is about <strong>158,630 KRW a month</strong> (140,210 health plus 18,420 long-term care).</p>
<div class="table-wrap">
<table>
<thead><tr><th>Monthly salary</th><th>Employee health premium</th><th>With long-term care</th></tr></thead>
<tbody>
<tr><td>2,500,000 KRW</td><td>89,875</td><td>95,780</td></tr>
<tr><td>3,500,000 KRW</td><td>125,825</td><td>134,090</td></tr>
<tr><td>5,000,000 KRW</td><td>179,750</td><td>191,570</td></tr>
</tbody>
</table>
</div>

<h2>3. What is covered</h2>
<p>Coverage is broad: doctor visits, hospitalisation, prescriptions, prenatal care and cancer screening. You still pay a co-payment, typically 20–60% depending on the type of care and hospital level.</p>
<ul>
<li>Clinic visit: about 30% co-payment</li>
<li>Hospital admission: about 20% co-payment</li>
<li>Prescriptions: 30% co-payment</li>
<li>Cosmetic procedures and some check-ups: not covered</li>
</ul>

<h2>4. Enrolment steps</h2>
<ol class="steps">
<li>Get your ARC. The NHIS uses it as your identifier.</li>
<li>For employees, HR handles enrolment. Confirm the first payslip shows the deduction.</li>
<li>For regional subscribers, wait for the NHIS notice or visit a branch with your ARC.</li>
<li>Download the NHIS app (The건강보험) to see your status and pay bills.</li>
</ol>

<h2>5. Avoiding gaps</h2>
<p>If you change jobs, the new employer enrols you; there can be a one-month gap in deduction but not in coverage. If you become a regional subscriber, premiums are billed retroactively from your enrolment date, so a large first bill is normal. Leaving Korea? Notify NHIS and settle the final bill before departure — unpaid premiums can affect future visas.</p>

<h2>6. FAQ</h2>
<div class="faq">
<details><summary>Is private insurance needed on top?</summary><p>NHIS covers a lot, but co-payments and non-covered treatments add up. Many residents add a cheap private supplement for cancer or major illness.</p></details>
<details><summary>Can I add my spouse?</summary><p>Yes, if they hold a valid residence status and meet the dependant criteria. Apply at an NHIS branch with the family relationship certificate.</p></details>
<details><summary>Do visitors need NHIS?</summary><p>No. Short-term visitors should rely on travel insurance; NHIS applies to residents.</p></details>
</div>

<div class="callout">
<p>Health insurance is one of eight items in the <a href="/en/index.html#expat">Korea benefit checker</a>. Add your status and length of stay to see all of them.</p>
""",
    },
    {
        "slug": "korea-freelancer-tax-33",
        "title": "Freelancing in Korea: the 3.3% rule, invoices and the May refund",
        "desc": "How 3.3% withholding works for foreign freelancers and students, what to keep, how to register on Hometax, and how much typically comes back in May.",
        "tag": "Korea",
        "read": "8 min",
        "body": """
<p>If you freelance or work part-time in Korea, your payer usually deducts 3.3% before paying you. Many foreigners treat that as a tax and move on. It is actually a prepayment, and filing in May often returns most of it.</p>

<h2>1. What 3.3% is</h2>
<p>It is 3% income tax plus 0.3% local income tax, withheld on service income (business income for personal services). It applies to translation, tutoring, design, delivery-like platform work and similar arrangements where you are not an employee.</p>
<div class="table-wrap">
<table>
<thead><tr><th>Monthly payment</th><th>Withheld</th><th>You receive</th></tr></thead>
<tbody>
<tr><td>1,000,000 KRW</td><td>33,000</td><td>967,000</td></tr>
<tr><td>2,000,000 KRW</td><td>66,000</td><td>1,934,000</td></tr>
<tr><td>3,000,000 KRW</td><td>99,000</td><td>2,901,000</td></tr>
</tbody>
</table>
</div>

<h2>2. Why you usually get it back</h2>
<p>The withholding is applied to each payment with no deductions. When you file a global income tax return, you apply the basic deduction (1.5 million KRW per person), pension and insurance deductions, and the progressive rates. At an annual income of 20 million KRW, the actual tax is often far below the 660,000 KRW withheld, so the difference is refunded.</p>
<p>At higher incomes the gap narrows, and above roughly 30–35 million KRW you may owe additional tax.</p>

<h2>3. What to keep</h2>
<ul class="list-check">
<li>Withholding receipt (원천징수영수증) from each payer</li>
<li>Bank statements showing the net payments</li>
<li>Expense receipts you want to claim (software, equipment, transport)</li>
<li>Your ARC and Hometax login</li>
</ul>

<h2>4. Filing steps</h2>
<ol class="steps">
<li>Register for Hometax with your ARC (foreigner registration number).</li>
<li>In May, open the global income tax return and check the pre-filled income data.</li>
<li>Add deductions you are eligible for, including dependants and pension.</li>
<li>Submit, then file the local income tax on WETAX.</li>
<li>The refund arrives in your Korean bank account within a few weeks.</li>
</ol>

<h2>5. If you missed a year</h2>
<p>You can file late (with a penalty) or claim a correction within five years of the original deadline. The National Tax Service has run campaigns to refund unclaimed withholding for low-income freelancers, so it is worth checking older years.</p>

<h2>6. FAQ</h2>
<div class="faq">
<details><summary>Do I need a business registration?</summary><p>Not for withholding purposes, but if you invoice companies regularly they may ask for one. A simple sole-proprietor registration is cheap and makes invoicing easier.</p></details>
<details><summary>Does this apply to students?</summary><p>Yes. Part-time work paid as service income is subject to 3.3%, and students can file in May as residents if they stay 183 days or more.</p></details>
<details><summary>What if I leave before May?</summary><p>File by the day before departure for income earned that year. You can file online from abroad with a Hometax account.</p></details>
</div>

<div class="callout">
<p>Estimate your real hourly rate with the <a href="/en/index.html#margin">freelance margin calculator</a> — it accounts for tax withholding, non-billable hours and platform fees.</p>
""",
    },
    {
        "slug": "korea-jeonse-wolse",
        "title": "Jeonse vs wolse in Korea: deposit math for foreigners",
        "desc": "Jeonse ties up a large deposit; wolse costs monthly rent. The conversion formula, deposit guarantee options, and how to compare both on a monthly basis.",
        "tag": "Korea",
        "read": "9 min",
        "body": """
<p>Korean housing comes in two main rental forms. <strong>Jeonse</strong> is a large refundable deposit with no monthly rent. <strong>Wolse</strong> is a smaller deposit plus monthly rent. The choice is a financial one: how much does the deposit cost you compared with the rent?</p>

<h2>1. The conversion formula</h2>
<p>The jeonse-to-wolse conversion rate tells you what the deposit is "earning" for the landlord:</p>
<p><strong>Rate = (monthly rent × 12) ÷ (jeonse deposit − wolse deposit) × 100</strong></p>
<p>Example: jeonse deposit 200 million KRW, wolse deposit 20 million, rent 600,000. Rate = (600,000 × 12) ÷ 180,000,000 × 100 = <strong>4.0%</strong>.</p>
<p>Compare that rate with the return you could earn on the deposit, or the interest you would pay on a jeonse loan. If your money earns 3% and the conversion rate is 4%, jeonse is the better deal. If you must borrow at 5%, wolse is cheaper.</p>

<h2>2. Monthly comparison</h2>
<div class="table-wrap">
<table>
<thead><tr><th>Item</th><th>Wolse</th><th>Jeonse</th></tr></thead>
<tbody>
<tr><td>Deposit</td><td>20,000,000</td><td>200,000,000</td></tr>
<tr><td>Monthly rent</td><td>600,000</td><td>0</td></tr>
<tr><td>Opportunity cost (3% a year)</td><td>50,000</td><td>500,000</td></tr>
<tr><td>Loan interest (180m at 4%)</td><td>0</td><td>600,000</td></tr>
<tr><td><strong>Monthly cost</strong></td><td><strong>650,000</strong></td><td><strong>1,100,000</strong></td></tr>
</tbody>
</table>
</div>
<p>Here wolse is 450,000 KRW cheaper per month. Jeonse only wins if you have the full deposit in cash and your alternative return is below 4%.</p>

<h2>3. Deposit protection</h2>
<p>Jeonse deposits are large, so protection matters more than the rent difference.</p>
<ul class="list-check">
<li>Check the property register (등기부등본) for mortgages and seizures.</li>
<li>Ask the landlord for a tax payment certificate (국세·지방세 납세증명서).</li>
<li>Register your move-in (전입신고) and get a fixed date (확정일자) on the contract.</li>
<li>Buy a deposit guarantee from HUG or HF if the property qualifies.</li>
</ul>
<p>Foreign residents can register a lease with an ARC. Without 전입신고, your priority to recover the deposit in a dispute is much weaker.</p>

<h2>4. Loans for foreigners</h2>
<p>Jeonse loans are available to foreign residents with stable income, but requirements are stricter: a valid ARC, proof of employment, and often a Korean credit record. The Housing and Urban Fund (버팀목) products have income limits and are aimed at residents.</p>

<h2>5. Which to choose</h2>
<ol class="steps">
<li>Calculate the monthly cost of each using the formula above.</li>
<li>Add moving costs and agency fees, which are paid per contract.</li>
<li>Decide how long you will stay — under two years, wolse usually wins.</li>
<li>Only choose jeonse if the deposit is protected and you can afford to lock it up.</li>
</ol>

<h2>6. FAQ</h2>
<div class="faq">
<details><summary>Can foreigners sign a jeonse contract?</summary>
<p>Yes. You need an ARC, a bank account and usually a Korean guarantor or guarantee product. Some landlords ask for a higher deposit from foreign tenants.</p></details>
<details><summary>What is ban-jeonse?</summary><p>A middle form: a large deposit plus a small monthly rent. Compare it by adding the deposit's opportunity cost to the rent.</p></details>
<details><summary>Is the deposit returned in full?</summary><p>By contract, yes, unless there is damage beyond normal wear. The risk is the landlord's solvency, which is why registration and guarantees matter.</p></details>
</div>

<div class="callout">
<p>Run the comparison with your own deposit and rent in the <a href="/en/index.html#rentbuy">housing calculator</a>, or check <a href="/en/guides/korea-health-insurance-expats.html">health insurance costs</a> to complete your monthly budget.</p>
""",
    },
]
