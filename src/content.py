def card(slug,h,p,cls='item',go=''): return f'<a class="{cls}" href="{slug}.html"><h3>{h}</h3><p>{p}</p>{go}</a>'
def home():
    go=lambda t:f'<span class="go">{t}</span>'
    rng=lambda i,l,mn,mx,st,v:f'<div class="range"><div class="t"><label for="{i}">{l}</label><output id="{i}o" for="{i}"></output></div><input id="{i}" type="range" min="{mn}" max="{mx}" step="{st}" value="{v}"></div>'
    return f'''<section class="hero"><div class="wrap"><div>
<h1>What’s the smartest way to pay off your debt?</h1>
<p>Start with what it costs you now. Move the sliders and watch how much interest fills the kettle.</p>
{rng('hb','What you owe',1000,60000,500,15000)}{rng('ha','Interest rate (APR)',5,36,.5,22.5)}{rng('hp','What you pay each month',50,2500,25,400)}
<a class="btn" href="debt-payoff-calculator.html">Compare it at a lower rate</a><p class="fine">Free, no sign-up. The starting numbers are an example.</p></div>
<div><svg class="kettle" viewBox="0 0 460 380" role="img" aria-label="An enamel kettle showing your payoff time and total interest">
<defs><clipPath id="kc"><path d="M104 150H330L362 330Q364 346 348 346H86Q70 346 72 330Z"/></clipPath></defs>
<ellipse cx="217" cy="352" rx="176" ry="12" fill="#092b31"/>
<path d="M118 150C118 40 316 40 316 150" fill="none" stroke="#ffc533" stroke-width="16" stroke-linecap="round"/>
<path d="M336 214L420 150L438 166L356 292Z" fill="#dff0f1"/><path d="M420 150L438 166L430 178L410 158Z" fill="#a9cdd1"/>
<g clip-path="url(#kc)"><rect x="60" y="140" width="320" height="220" fill="#f7fcfc"/>
<g id="level"><path d="M40 190Q90 176 140 190T240 190T340 190T440 190V560H40Z" fill="#ffc533"/></g>
<path d="M326 140L362 346H330L300 140Z" fill="#0f3d45" opacity=".1"/></g>
<path d="M104 150H330L362 330Q364 346 348 346H86Q70 346 72 330Z" fill="none" stroke="#a9cdd1" stroke-width="5"/>
<rect x="130" y="126" width="174" height="26" rx="12" fill="#dff0f1"/><circle cx="217" cy="114" r="13" fill="#ffc533"/>
<rect x="96" y="204" width="242" height="106" rx="16" fill="#0f3d45"/>
<text x="217" y="232" text-anchor="middle" font-size="17" fill="#cfe3e6" style="font-weight:500">Debt-free in</text>
<text id="k1" x="217" y="268" text-anchor="middle" font-size="34" fill="#fff">–</text>
<text id="k2" x="217" y="295" text-anchor="middle" font-size="17" fill="#ffc533" style="font-weight:500">–</text></svg></div></div></section>
<section class="s tint" id="calculators"><div class="wrap"><h2>Run your own numbers</h2><p class="lead">Every calculator shows its result right away. We don’t ask for your email or save what you type.</p><div class="g3">
{card('debt-payoff-calculator','Debt payoff','When you’ll be debt-free, what the interest costs, and what a lower rate would change.','tile',go('Open calculator'))}
{card('heloc-vs-personal-loan-calculator','HELOC vs. personal loan','The full cost of each one, fees included, and what happens if the HELOC rate climbs.','tile',go('Open calculator'))}
{card('refinance-break-even-calculator','Refinance break-even','How long you’d need to stay in your home before a new mortgage pays for itself.','tile',go('Open calculator'))}
{card('credit-utilization-calculator','Credit utilization','How much of your card limits you’re using, and what to pay to get under 30%.','tile',go('Open calculator'))}
{card('emergency-fund-calculator','Emergency fund','What to aim for, and how long it takes to get there.','tile',go('Open calculator'))}
{card('life-insurance-calculator','Life insurance','What your family would need, minus what they’d already have.','tile',go('Open calculator'))}
</div></div></section>
<section class="s" id="guides"><div class="wrap"><h2>Understand your options</h2><p class="lead">Each guide starts with the short answer, shows the math, and lists its sources.</p><h3 class="topic">Debt and home loans</h3><div class="g2">
{''.join(card(P['slug'],P['h1'],P['desc']) for P in ARTICLES if not P.get('hub'))}
</div>{''.join(f'<h3 class="topic"><a href="{H["slug"]}.html">{H["name"]}</a></h3><div class="g2">'+''.join(card(P['slug'],P['h1'],P['desc']) for P in ARTICLES if P.get('hub')==H['slug'])+'</div>' for H in HUBS)}</div></section>
<section class="s tint"><div class="wrap"><div class="g2"><div><h2>Sometimes the answer is no new loan</h2></div><div><p style="margin-top:0">Borrowing to pay off debt only works if the new loan costs less and the old balances stay at zero. If you’re missing payments or can’t see a way through, a nonprofit credit counselor may be a better first call than any lender.</p><p style="margin-bottom:0"><a href="{S['couns'][1]}">See how the CFPB compares credit counseling with debt settlement</a></p></div></div></div></section>'''

ARTICLES=[
dict(slug='personal-loans-for-debt-consolidation',title='Personal Loans for Debt Consolidation: When They Save Money',h1='Personal loans for debt consolidation: when they save you money',
desc='A personal loan can replace several card payments with one. Here’s when it lowers your total cost, and when it quietly raises it.',
short='A personal loan is worth it when its APR is clearly lower than what your cards charge, you can afford a payment that clears it in about three years or less, and you stop adding to the cards. If the only thing that drops is your monthly payment, you may end up paying more.',
src=['cons','g19','preq','couns'],body='''
<h2>How it works</h2>
<p>You borrow a fixed amount, use it to pay off your cards, then make one payment a month until the loan ends. Most personal loans are unsecured, which means no house or car backs them. The rate is usually fixed, so the payment stays the same.</p>
<p>The appeal is the gap in rates. In the third quarter of 2026, credit card accounts being charged interest averaged 22.36%, while two-year personal loans from banks averaged 11.90%, according to the Federal Reserve. Those are averages. Your rate depends on your credit, income and lender, and it could be well above that.</p>
<h2>What it looks like with $15,000</h2>
<p>Say you owe $15,000 at 22.36% and pay $500 a month. We compared that with a loan at 11.90% that takes a 5% origination fee out of the amount you borrow. You’d need to borrow {{lb}} to walk away with $15,000.</p>
'''+tbl(['Option','Per month','Months','Interest and fees'],[['Keep the cards','$500','{{cm}}','{{ci}}'],['3-year loan','{{lp36}}','36','{{lc36}}'],['5-year loan','{{lp60}}','60','{{lc60}}']])+'''
<p class="note">Illustration only, not an offer. Assumes no new card charges.</p>
<p>The three-year loan costs about {{save36}} less for nearly the same payment. The five-year loan frees up far more cash each month but gives back most of the savings. Same debt, same rate; the longer term is what costs you.</p>
<p>Weighing a 0% balance transfer card too? See <a href="balance-transfer-vs-personal-loan.html">how the two compare</a>.</p>
'''+trycalc('See what a different rate would do to your own balance.','debt-payoff-calculator.html','Open the calculator')+'''
<h2>Check these before you sign</h2>
<ul><li><strong>APR, not just the interest rate.</strong> APR folds in the origination fee, so it’s the fair way to compare two loans.</li>
<li><strong>Total cost.</strong> Multiply the payment by the number of months, then subtract what you owe today.</li>
<li><strong>Whether the rate can change.</strong> The CFPB warns that some low rates are temporary and rise later.</li>
<li><strong>Prepayment penalty.</strong> You want to be able to pay it off early for free.</li></ul>
<h2>Shopping without hurting your credit</h2>
<p>Many lenders let you prequalify with a soft credit check, which doesn’t affect your score. A full application usually means a hard check, which can lower it a little for a while. Confirm which one you’re agreeing to, compare a few prequalified offers, then apply for one. See <a href="credit-score-for-personal-loan.html">what each score range tends to pay</a>.</p>
<h2>When to skip it</h2>
<ul><li>The APR you’re offered is close to what your cards charge now.</li><li>You could clear the cards within a year by paying more each month.</li><li>Spending is still higher than income. The CFPB is blunt about this: consolidating may only postpone the problem.</li><li>You’re already behind. Talk to a nonprofit credit counselor first.</li></ul>
<p>Be careful with ads for “debt consolidation” that are really debt settlement. Those companies often charge up front and may tell you to stop paying your creditors, which is a very different and riskier thing.</p>
<h2>After the loan pays off your cards</h2>
<p>Set the loan payment to autopay, take saved cards out of your browser and phone, and check a month later that each card shows a zero balance. The loan did its job only if those balances stay there.</p>'''),

dict(slug='heloc-to-pay-off-debt',title='Using a HELOC to Pay Off Debt: Costs and Risks',h1='Using a HELOC to pay off debt: the real trade-off',
desc='A HELOC often has a lower rate than a credit card. In exchange, your home backs the debt. Here’s how to weigh it.',
short='A HELOC can cut your interest bill, but it turns card debt into debt secured by your house. It makes sense mainly if your income is steady, you have a plan to pay it off in a set number of years, and you could still handle the payment if the rate went up.',
src=['heloc','ftche','cons','irs'],body='''
<h2>What a HELOC is</h2>
<p>A home equity line of credit works a bit like a credit card with your home as the guarantee. You get a limit and can borrow against it, repay it and borrow again during the draw period, which might last 10 years. After that comes the repayment period, when borrowing stops and the balance has to be paid back.</p>
<p>A home equity loan is the simpler cousin: one lump sum, usually a fixed rate, and equal payments. If you know exactly how much debt you’re paying off, it’s worth pricing both. If a lender suggests replacing your whole mortgage instead, see <a href="heloc-vs-cash-out-refinance.html">HELOC vs. cash-out refinance</a>.</p>
<h2>The trade you’re making</h2>
<p>If you stop paying a credit card, your credit suffers and you may be sued. If you stop paying a HELOC, the lender can foreclose. That’s why the rate is usually lower: the lender is taking less risk, and you’re taking more.</p>
<h2>Why the first payments can mislead you</h2>
<p>During the draw period you may only have to pay interest. That feels easy, and it doesn’t shrink the debt at all. Most HELOCs also have a variable rate. Here’s $30,000 at two rates:</p>
'''+tbl(['Rate','Interest-only','Paid off over 10 years'],[['8%','{{io8}} a month','{{rp8}} a month'],['10%','{{io10}} a month','{{rp10}} a month']])+'''
<p class="note">Illustration only. The rates are examples, not offers.</p>
<p>Budget for the right-hand column from the first month. If that number doesn’t fit, the HELOC doesn’t fit.</p>
'''+trycalc('Compare the full cost of both, including a rate increase.','heloc-vs-personal-loan-calculator.html','HELOC vs. personal loan')+'''
<h2>Costs to ask about</h2>
<ul><li>Application, appraisal, credit report and attorney fees</li><li>Annual or per-transaction fees</li><li>Fees for closing the line early</li><li>How high the rate can go, and how often it can change</li><li>Whether a large lump sum, called a balloon payment, is due at the end</li></ul>
<h2>Two rules worth knowing</h2>
<p><strong>You can change your mind.</strong> When your main home secures the HELOC, you generally have three business days to cancel in writing, for any reason, without penalty. The FTC lists some exceptions, and the right doesn’t cover second or vacation homes.</p>
<p><strong>The interest probably isn’t deductible.</strong> The IRS allows the deduction only for money used to buy, build or substantially improve the home that secures the loan. Paying off credit cards doesn’t count. A tax professional can tell you how this applies to you.</p>
<h2>A HELOC is a poor fit if</h2>
<ul><li>Your income is uncertain or you expect a job change</li><li>You plan to sell soon, since the line has to be paid off at closing</li><li>You’d be using the last of your equity, leaving nothing for a repair or an emergency</li><li>The cards are likely to fill up again. Then you’d owe both, with your house behind one of them</li></ul>'''),

dict(slug='when-does-refinancing-make-sense',title='When Does Refinancing Your Mortgage Make Sense?',h1='When does refinancing your mortgage make sense?',
desc='A lower payment isn’t the same as saving money. How to find your real break-even point before you pay closing costs.',
short='Refinancing makes sense when the new rate is meaningfully lower than yours and you’ll stay long enough to earn back the closing costs. With 30-year rates averaging 7.21% in late December 2026, that mostly means people whose current rate is well above that. If yours is lower, leave it alone.',
src=['pmms','fedrefi'],body='''
<h2>Start with today’s rate against yours</h2>
<p>Freddie Mac’s survey put the average 30-year fixed rate at 7.21% on December 24, 2026, up from 6.18% a year earlier. That survey covers purchase loans for borrowers with excellent credit and 20% down, so a refinance quote may come in higher.</p>
<p>If your mortgage is at 3%, 5% or even 6.5%, replacing it to save on interest won’t work right now. You can still have other reasons, such as leaving an adjustable rate or removing someone from the loan, but be clear that it will cost you.</p>
<h2>Then find the break-even point</h2>
<p>A refinance isn’t free. The Federal Reserve’s consumer guide says fees of 3% to 6% of what you still owe are not unusual. The quick test is:</p>
<p><strong>Closing costs ÷ monthly savings = months to break even</strong></p>
<p>Take a $300,000 balance at 8% with 28 years left, and $9,000 in closing costs. The payment is {{ra}} a month. A new 30-year loan at 7.21% would be {{rb}}, saving {{rs}} a month. That breaks even in about {{rbe}} months. Sell before then and, by this test, you’ve lost money.</p>
<h2>The trap in the quick test</h2>
<p>It ignores that you’re restarting the clock. Now suppose the best rate you can get is 7.75%:</p>
'''+tbl(['','Payment','Interest left to pay'],[['Keep 8%, 28 years left','{{ra}}','{{ria}}'],['New 30-year at 7.21%','{{rb}}','{{rib}}'],['New 30-year at 7.75%','{{rc}}','{{ric}}']])+'''
<p class="note">Illustration only. Principal and interest, before closing costs, if you keep each loan to the end.</p>
<p>At 7.75% your payment falls by {{rcs}} a month, which looks like a win. But two extra years of payments mean {{rcx}} more over the life of the loan, plus the $9,000 to close. A lower payment and a lower cost are two different things.</p>
'''+trycalc('Our version counts the restarted clock as well as the closing costs.','refinance-break-even-calculator.html','Find your break-even')+'''
<h2>How to keep the savings</h2>
<ul><li><strong>Match the years you have left.</strong> Ask for a 25-year or 20-year term, or keep making your old payment on the new loan.</li><li><strong>Get several quotes on the same day.</strong> Rates move, so compare lenders at the same moment.</li><li><strong>Read “no closing cost” carefully.</strong> The costs are usually in a higher rate or a bigger balance.</li><li><strong>Check your current loan for a prepayment penalty.</strong></li><li><strong>Plan for your insurance and escrow.</strong> Here’s <a href="home-insurance-when-you-refinance.html">what happens to your home insurance when you refinance</a>.</li></ul>
<h2>Refinancing to pay off other debt</h2>
<p>That’s a cash-out refinance, and it’s a different decision, because you change the rate on your whole mortgage to deal with a much smaller debt. We cover it in <a href="heloc-vs-cash-out-refinance.html">HELOC vs. cash-out refinance</a>.</p>'''),

dict(slug='heloc-vs-cash-out-refinance',title='HELOC vs. Cash-Out Refinance for Paying Off Debt',h1='HELOC vs. cash-out refinance: which one for paying off debt?',
desc='One adds a second payment. The other replaces your whole mortgage. Your current mortgage rate usually decides it.',
short='Look at your current mortgage rate. If it’s lower than today’s rates, a HELOC or home equity loan lets you keep it. If it’s higher than what you’d get now, a cash-out refinance could lower your rate and pay off debt in one step. Both put your home at risk.',
src=['ftche','pmms','fedrefi','irs'],body='''
<h2>The core difference</h2>
<p>A <strong>cash-out refinance</strong> pays off your mortgage with a new, larger one and hands you the difference. You have one payment, and a new rate on everything you owe.</p>
<p>A <strong>HELOC</strong> sits next to your mortgage. Your first loan stays exactly as it is, and you make a second payment on what you borrow.</p>
<div class="scroll"><table><thead><tr><th></th><th>HELOC</th><th>Cash-out refinance</th></tr></thead><tbody>
<tr><td>Current mortgage</td><td>Stays the same</td><td>Replaced</td></tr>
<tr><td>Rate</td><td>Usually variable</td><td>Fixed or adjustable</td></tr>
<tr><td>Payments</td><td>Two</td><td>One</td></tr>
<tr><td>Closing costs</td><td>Usually based on a smaller loan</td><td>Based on the whole new mortgage</td></tr>
<tr><td>How you get the money</td><td>As you need it</td><td>All at once</td></tr>
<tr><td>Home at risk</td><td>Yes</td><td>Yes</td></tr></tbody></table></div>
<h2>Why your current rate usually decides it</h2>
<p>With a cash-out refinance, the new rate applies to the entire balance. If you owe $280,000 at 3% and need $30,000, you aren’t borrowing $30,000 at today’s rate. You’re borrowing $310,000 at today’s rate. We worked through that exact case in <a href="should-you-give-up-a-3-percent-mortgage.html">Should you give up a 3% mortgage to pay off credit cards?</a></p>
<p>It flips if your mortgage is at 8% and you qualify for less. Then the refinance might help twice, though you still need to stay past the break-even point.</p>
<h2>Which fits your situation</h2>
<h3>A HELOC may fit better if</h3>
<ul><li>Your mortgage rate is below today’s average</li><li>You’re borrowing a small amount compared with your mortgage</li><li>You’ll pay it off in a few years and could absorb a rate increase</li></ul>
<h3>A cash-out refinance may fit better if</h3>
<ul><li>Your mortgage rate is above what you’d qualify for now</li><li>You want one fixed payment</li><li>You’ll stay in the home well past break-even</li></ul>
<h3>Neither may fit if</h3>
<ul><li>You could clear the debt with a <a href="personal-loans-for-debt-consolidation.html">personal loan</a> in three years or so, without involving your home</li></ul>
'''+trycalc('Already have quotes? Test the refinance against keeping your loan.','refinance-break-even-calculator.html','Refinance break-even')+'''
<h2>Don’t count on a tax break</h2>
<p>Whichever you pick, interest on money used to pay off cards generally isn’t deductible. The IRS limits the deduction to money that bought, built or substantially improved the home securing the loan.</p>'''),

dict(slug='should-you-give-up-a-3-percent-mortgage',title='Should You Give Up a 3% Mortgage to Pay Off Credit Cards?',h1='Should you give up a 3% mortgage to pay off credit cards?',
desc='Trading a 3% mortgage for today’s rate to clear card debt can cost far more than the cards. Here’s the math.',
short='Almost never. Rolling $30,000 of card debt into a new mortgage means paying today’s rate on your entire home loan, not just the $30,000. Keeping the mortgage and handling the cards separately usually costs far less.',
src=['pmms','cons','ftche'],body='''
<h2>The situation</h2>
<p>You owe $280,000 on your home at 3%, with 25 years left. You also owe $30,000 on credit cards. A lender offers to fold it all into one new 30-year mortgage at 7.21%, the average rate in late December 2026.</p>
<p>The pitch is simple: get rid of 22% debt with a 7% loan. The cards do get cheaper. Everything else gets more expensive.</p>
<h2>Three ways to handle the same $30,000</h2>
'''+tbl(['Option','Monthly total','Total interest'],[['New $310,000 mortgage at 7.21%','{{rp}}','{{ri}}'],['Keep 3%, add a 10-year home equity loan at 8.5%','{{ht}}','{{hti}}'],['Keep 3%, add a 5-year personal loan at 11.9%','{{plt}}','{{plti}}']])+'''
<p class="note">Illustration only, not offers. Interest on the mortgage and the new debt together, if each is kept to the end. Closing costs and fees not included; the new mortgage would likely have the largest.</p>
<p>The new mortgage costs roughly {{rdiff}} more in interest than keeping the old one and adding a home equity loan. It also has the highest monthly payment of the three. The 3% loan is the most valuable thing in this picture, and it’s the one thing the refinance throws away.</p>
<h2>What to do first instead</h2>
<ol><li><strong>Call your card companies.</strong> The CFPB suggests asking for a lower rate, waived fees or a due date that matches your payday. It costs nothing.</li>
<li><strong>See what your current payment can do.</strong> A bit more each month may clear the cards sooner than you’d guess.</li>
<li><strong>Price a <a href="personal-loans-for-debt-consolidation.html">personal loan</a>.</strong> The payment is higher, but it ends in a few years and your home isn’t involved.</li>
<li><strong>Consider a <a href="heloc-to-pay-off-debt.html">home equity loan or HELOC</a> last.</strong> It’s cheaper each month, and it puts your house behind what used to be card debt.</li></ol>
'''+trycalc('Compare the two options that leave your mortgage alone.','heloc-vs-personal-loan-calculator.html','HELOC vs. personal loan')+'''
<h2>When giving it up could still be right</h2>
<p>There are rare cases. Several separate payments may truly be unaffordable while one is not, or you may need to refinance anyway because of a divorce or a co-owner leaving the loan. Notice that in our example the new mortgage payment is higher, so “it lowers my payment” is a claim to check, not assume.</p>
<p>If you’re falling behind on the mortgage itself, talk to your servicer or a housing counselor before you sign up for a bigger loan.</p>'''),

dict(slug='balance-transfer-vs-personal-loan',title='Balance Transfer vs. Personal Loan: Which Is Cheaper?',h1='Balance transfer vs. personal loan: which one is cheaper?',
desc='A 0% card wins if you can finish before the offer ends. If you can’t, a fixed loan may be the safer choice.',
short='Divide your balance, plus the transfer fee, by the number of 0% months. If you can pay that amount every month, the balance transfer is usually cheaper. If you can’t, a personal loan with a fixed end date is often the safer bet.',
src=['terms','intro','cons','g19'],body='''
<h2>How a balance transfer works</h2>
<p>You move debt from one card to another that charges little or no interest for a set time. There’s usually a fee, charged as a percentage of what you move or a flat minimum, whichever is more. When the offer ends, whatever is left starts growing at the card’s regular rate.</p>
<p>Under federal rules, an introductory rate has to last at least six months unless you fall more than 60 days behind.</p>
<h2>The same $8,000, three ways</h2>
<p>We assumed a 3% transfer fee, 15 months at 0%, a regular rate of 22.36%, and a two-year loan at 11.90% with a 5% origination fee.</p>
'''+tbl(['Option','Per month','Cost'],[['Transfer, paid off in 15 months','{{btm}}','$240'],['Two-year personal loan','{{btq}}','{{btc}}'],['Transfer, paying only $300','$300','{{btx}}'],['Keep the card, paying $300','$300','{{ki}}']])+'''
<p class="note">Illustration only, not offers. Cost means interest plus fees.</p>
<p>The finished transfer is the clear winner. Even the slow transfer does well here: {{btl}} is left when the 0% ends, and it takes {{btxm}} months in all. But that result depends on never missing a payment and never adding a purchase. The loan costs more and asks less of you, because the end date is built in.</p>
<p>To see how long your own balance would take at a different rate or payment, use the <a href="debt-payoff-calculator.html">debt payoff calculator</a>.</p>
<h2>What goes wrong with transfers</h2>
<ul><li><strong>New purchases get expensive.</strong> The CFPB notes you lose the grace period on new purchases until the whole balance is paid, including the transfer. Don’t shop on that card.</li><li><strong>A late payment can end the deal.</strong> Go more than 60 days late and the issuer can raise the rate on everything.</li><li><strong>Your limit may be too low.</strong> You often don’t learn it until you’re approved.</li></ul>
<h2>Pick the transfer if</h2>
<ul><li>You can pay it off inside the 0% window, with autopay on</li><li>Your credit is good enough to be approved for a useful limit</li></ul>
<h2>Pick the loan if</h2>
<ul><li>You need two years or more</li><li>You’d like one fixed payment and no open card to tempt you</li><li>You owe more than one new card would cover</li></ul>
<p>Still deciding on a loan? Read <a href="personal-loans-for-debt-consolidation.html">when personal loans save you money</a>.</p>'''),

dict(slug='debt-snowball-vs-avalanche',title='Debt Snowball vs. Avalanche: Which Pays Off Faster?',h1='Debt snowball vs. avalanche: which should you use?',
desc='Two ways to pay off several debts without a new loan. One costs less. The other is easier to stick with.',
short='The avalanche pays the highest rate first and costs the least. The snowball pays the smallest balance first and gives you an early win. The gap is often smaller than people expect, so choose the one you’ll keep doing.',
src=['cfpbdebt','ftcdebt'],body='''
<h2>How they work</h2>
<p>Both start the same way. Pay the minimum on everything, then put all your extra money toward one debt. When it’s gone, roll that whole payment into the next.</p>
<ul><li><strong>Avalanche:</strong> the next target is the debt with the highest interest rate.</li><li><strong>Snowball:</strong> the next target is the debt with the smallest balance.</li></ul>
<h2>Side by side</h2>
<p>Say you have $600 a month for these three debts:</p>
'''+tbl(['Debt','Balance','Rate','Minimum'],[['Store card','$1,200','18%','$40'],['Card B','$4,500','27%','$135'],['Card C','$7,300','21%','$180']])+'''
<h3>The result</h3>
'''+tbl(['','Snowball','Avalanche'],[['First debt gone','Month {{s1}}','Month {{a1}}'],['Debt-free','Month {{sm}}','Month {{am}}'],['Total interest','{{si}}','{{ai}}']])+'''
<p class="note">Illustration only. Minimums held steady, no new charges.</p>
<p>The avalanche saves {{sd}} and finishes a month sooner. The snowball clears its first debt in month {{s1}} instead of month {{a1}}. That’s the choice in one line: a modest saving, or an early win you can feel within a few months.</p>
<h2>Which to choose</h2>
<p><strong>Go avalanche</strong> if one debt has a much higher rate than the rest, or if watching the total interest fall is what keeps you going.</p>
<p><strong>Go snowball</strong> if you’ve started and stopped before, or if fewer bills each month would take a weight off.</p>
<p>You can also mix them. Clear one tiny balance for the quick win, then switch to the highest rate.</p>
'''+trycalc('See what an extra $50 a month does to one balance.','debt-payoff-calculator.html','Debt payoff calculator')+'''
<h2>Make it automatic</h2>
<ol><li>List each debt with its balance, rate and minimum.</li><li>Put every minimum on autopay so nothing goes late.</li><li>Set the extra payment for the day after payday.</li><li>When a debt hits zero, change that autopay to the next one the same day.</li></ol>
<h2>If there’s nothing extra to pay with</h2>
<p>Neither method works without room in the budget. Ask your creditors for a lower rate or a hardship plan, and consider a nonprofit credit counselor. The FTC’s advice is to find a different counselor if one pushes a debt management plan as your only choice without a detailed look at your finances.</p>'''),
]

CALCS=[
dict(slug='debt-payoff-calculator',calc='debt',title='Debt Payoff Calculator: See Your Debt-Free Date',h1='Debt payoff calculator',desc='See how long your debt will take to pay off, what the interest costs, and how much a lower rate or an extra $50 a month would save.',
lead='Enter what you owe and what you pay. You’ll see when it ends and what it costs.',k='At this pace you’ll be debt-free in',
fields=field('bal','What you owe',500,100000,500,15000,'$')+field('apr','Interest rate (APR)',1,36,.1,22.4,'','%','Use the average if you have several cards.')+field('pay','What you pay each month',25,5000,25,400,'$')+field('alt','Compare with a rate of',1,36,.1,12,'','%','A rate you choose for comparison, not an offer.'),
bars=bar(1,'Interest at your current rate')+bar(2,'Interest at the lower rate',' alt'),note='Assumes the same payment every month and no new charges. Doesn’t include loan fees.',src=['g19','cons'],
body='''<h2 style="margin-top:0">How to read your result</h2><p>The top number is how long your current payment takes. The two bars use the same payment at two different rates, so the difference is purely interest.</p><p>If it says “Never,” your payment is smaller than the interest added each month. Even a small increase past that point starts to bring the balance down.</p><h2>What rate should I compare with?</h2><p>For context, the Federal Reserve put the average for card accounts charged interest at 22.36% in the third quarter of 2026, and two-year bank personal loans at 11.90%. Yours could be higher or lower. If you’ve been quoted a rate, use its APR so fees are counted.</p><h2>What to do next</h2><ul><li>If the extra $50 result looks good, try that before any new loan.</li><li>If the lower rate saves a lot, read <a href="personal-loans-for-debt-consolidation.html">when a personal loan saves you money</a>.</li><li>If you have several debts, see <a href="debt-snowball-vs-avalanche.html">snowball vs. avalanche</a>.</li></ul>'''),
dict(slug='refinance-break-even-calculator',calc='refi',title='Refinance Break-Even Calculator (Counts the Restarted Clock)',h1='Refinance break-even calculator',desc='Find out how long you’d need to stay in your home for a refinance to pay off, counting closing costs and the new loan term.',
lead='Compare your mortgage with a new one, including closing costs and the years you’d add.',k='A refinance starts to pay off after',
fields=field('bal','What you owe on your mortgage',20000,1500000,5000,300000,'$')+field('rate','Current rate',1,14,.05,8,'','%')+field('left','Years left on your loan',1,30,1,28,'','yrs')+field('nrate','New rate',1,14,.05,7.21,'','%','Starts at the late December 2026 average. Use your own quote.')+field('nterm','New loan term',5,30,1,30,'','yrs')+field('cost','Closing costs',0,8,.1,3,'','%','Percent of the loan. The Fed’s guide says 3% to 6% is not unusual.')+field('stay','Years you plan to stay',1,30,1,7,'','yrs'),
bars=bar(1,'Keep your mortgage')+bar(2,'Refinance',' alt'),extra='<p class="note" id="n1"></p>',note='Cost means interest paid by that point, plus closing costs. Principal and interest only; taxes and insurance aren’t included.',src=['fedrefi','pmms'],
body='''<h2 style="margin-top:0">Why this differs from other calculators</h2><p>Most tools divide closing costs by your monthly savings. That’s a fair first look, but it misses something: a new 30-year loan pays down more slowly than one you’ve been paying for years. We compare what each loan has cost you and how much you’d still owe, month by month.</p><h2>If the answer is “Never”</h2><p>The new loan never catches up. That usually means the new rate is too close to your current one, or the new term adds too many years. Try a shorter new term and watch what changes.</p><h2>What to do next</h2><ul><li>Read <a href="when-does-refinancing-make-sense.html">when refinancing makes sense</a>.</li><li>Want cash out for other debt? See <a href="heloc-vs-cash-out-refinance.html">HELOC vs. cash-out refinance</a> first.</li></ul>'''),
dict(slug='heloc-vs-personal-loan-calculator',calc='versus',title='HELOC vs. Personal Loan Calculator for Paying Off Debt',h1='HELOC vs. personal loan calculator',desc='Compare the full cost of a HELOC and a personal loan, fees included, and see what a rate increase would do.',
lead='Put in your quotes. We’ll compare the total cost, and test what happens if the HELOC rate goes up.',k='Cheaper overall',
fields=field('amt','Debt you want to pay off',1000,200000,1000,30000,'$')+field('yrs','Years to pay it off',1,20,1,5,'','yrs')+field('plr','Personal loan rate',1,36,.1,11.9,'','%')+field('fee','Personal loan origination fee',0,12,.5,5,'','%','Taken out of the loan, so you borrow a little more to cover it.')+field('hr','HELOC rate',1,20,.1,8.5,'','%')+field('hc','HELOC closing costs and fees',0,10000,50,500,'$')+field('bump','HELOC rate increase after one year',0,8,.25,2,'','pts'),
bars=bar(1,'Personal loan')+bar(2,'HELOC, rate stays put',' alt')+bar(3,'HELOC if its rate rises',' alt'),note='Cost means interest plus fees. Starting numbers are examples, not offers. Assumes you pay the HELOC down evenly, not interest-only.',src=['heloc','ftche','cons'],
body='''<h2 style="margin-top:0">Cheaper isn’t the whole answer</h2><p>A HELOC often wins on cost. It’s also secured by your home, so falling behind can lead to foreclosure. With a typical personal loan, no home backs the debt. Ask yourself whether the saving shown above is worth that difference.</p><h2>Getting honest numbers</h2><ul><li>Use the personal loan’s interest rate here, not the APR, because the fee is entered separately.</li><li>Ask the HELOC lender for every fee, including annual fees and early closing fees.</li><li>Use the same number of years for both. Stretching the HELOC makes the payment look better and the total look worse.</li></ul><h2>What to do next</h2><ul><li>Read <a href="heloc-to-pay-off-debt.html">using a HELOC to pay off debt</a>.</li><li>Read <a href="personal-loans-for-debt-consolidation.html">personal loans for debt consolidation</a>.</li></ul>'''),
]

PLAIN=[
dict(slug='about',title='About Kettle Money',h1='About Kettle Money',desc='Who runs Kettle Money, how our guides are made, and what we are not.',body=f'''
<p>Kettle Money helps people work out the cheapest safe way to pay off debt, and stay out of it with good credit, some savings and the right insurance. We write guides in plain English and build calculators that show the whole cost, including the parts that lenders’ ads tend to leave out.</p>
<p>{C['owner_line']}</p>
<h2>How we make our guides</h2>
<ul><li>We use AI tools to help research and draft. A person reviews every page before it’s published.</li><li>Facts come from primary sources where we can find them, such as the CFPB, the FTC, the IRS, the Federal Reserve and Freddie Mac. Every guide lists its sources.</li><li>Examples are worked out with the same formulas as our calculators and labeled as illustrations.</li><li>Rates change. Each page shows when it was last updated.</li></ul>
<h2>What we are not</h2>
<p>We’re not a lender, a loan broker, an insurance agency, a financial advisor, a tax advisor or a law firm, and nobody here claims to be one. Our guides are general education. For advice about your own situation, talk to a licensed professional or a nonprofit credit counselor.</p>
<h2>Found a mistake?</h2>
<p>We want to fix it. {'Email '+mail()+' with the page and what looks wrong.' if C['contact_email'] else 'We’re setting up a contact address and will list it here soon.'}</p>'''),
dict(slug='how-we-make-money',title='How Kettle Money Makes Money',h1='How we make money',desc='We don’t earn anything from this site today. Here’s what will change if that does.',body='''
<p><strong>Right now, we don’t.</strong> No lender, bank or insurer pays us, there are no affiliate links on this site, and nothing here is sponsored.</p>
<h2>What may change</h2>
<p>We plan to add links to partners later, such as lenders. If you click one, or apply after clicking, a partner may pay us. When that starts:</p>
<ul><li>This page will say who pays us and for what kind of action.</li><li>Paid links will be labeled right where they appear, not only here.</li><li>We’ll say plainly that we don’t cover every lender or every offer.</li></ul>
<h2>What won’t change</h2>
<ul><li>The calculators use the numbers you enter. Payment from a partner won’t change the math.</li><li>We’ll keep telling you when the best move is no new loan at all.</li><li>Lenders decide approvals, rates and terms. We never will.</li></ul>'''),
dict(slug='privacy',title='Privacy Policy | Kettle Money',h1='Privacy policy',desc='What Kettle Money does and doesn’t collect.',body=f'''
<p>This site is built to work without knowing who you are.</p>
<h2>What we collect</h2>
<p>We don’t ask for your name, email, phone number or address, and there are no accounts. The numbers you type into a calculator stay in your browser. They aren’t sent to us or saved.</p>
<h2>What our service providers may see</h2>
<ul><li>The company that hosts this site may log basic technical details such as your IP address, browser and the page requested, to deliver pages and keep them secure.</li><li>Our fonts load from Google Fonts, so Google receives a request from your browser when a page opens.</li></ul>
<h2>What we don’t do</h2>
<p>We don’t run ads or use tracking cookies, and we don’t sell personal information.</p>
<h2>If this changes</h2>
<p>If we add analytics, email sign-ups or partner links, we’ll update this page first and change the date at the top.</p>
<h2>Contact</h2>
<p>{' · '.join(x for x in ('Kettle Money',C['mailing_address'],mail()) if x)}{'' if C['contact_email'] else '. We’re setting up a contact address and will list it here soon.'}</p>'''),
]
