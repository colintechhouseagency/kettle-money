# Credit, savings and insurance pillars. Loaded by build.py after content.py.
DAY='2026-12-27'   # set to the go-live date when these pages are approved
S.update({
'cfpbscore':('CFPB: How do I get and keep a good credit score?','https://www.consumerfinance.gov/ask-cfpb/how-do-i-get-and-keep-a-good-credit-score-en-318/'),
'inq':('CFPB: What’s a credit inquiry?','https://www.consumerfinance.gov/ask-cfpb/whats-a-credit-inquiry-en-1317/'),
'stl':('Federal Reserve Bank of St. Louis: The truth about common credit score myths','https://www.stlouisfed.org/open-vault/2026/sep/truth-about-common-credit-score-myths'),
'expf':('Experian: What affects your credit scores?','https://www.experian.com/blogs/ask-experian/credit-education/score-basics/what-affects-your-credit-scores/'),
'cred':('Credible: Personal loan rates by credit score, December 2025 to November 2026','https://www.credible.com/personal-loan/best-personal-loan-rates'),
'brscore':('Bankrate: How to apply for a personal loan','https://www.bankrate.com/loans/personal-loans/average-credit-score-for-personal-loans/'),
'efund':('CFPB: An essential guide to building an emergency fund','https://www.consumerfinance.gov/an-essential-guide-to-building-an-emergency-fund/'),
'fdic':('FDIC: Understanding deposit insurance','https://www.fdic.gov/resources/deposit-insurance/understanding-deposit-insurance'),
'nwavg':('NerdWallet: Average bank interest rates, using FDIC data','https://www.nerdwallet.com/banking/learn/average-rates-for-deposit-accounts'),
'brsav':('Bankrate: Savings account rates, December 15, 2026','https://www.bankrate.com/banking/savings/rates-new/'),
'irsint':('IRS: Topic 403, Interest received','https://www.irs.gov/taxtopics/tc403'),
'hoi':('CFPB: What is homeowner’s insurance, and why is it required?','https://www.consumerfinance.gov/ask-cfpb/what-is-homeowners-insurance-why-is-homeowners-insurance-required-en-162/'),
'force':('CFPB: Force-placed homeowner’s insurance','https://www.consumerfinance.gov/ask-cfpb/what-can-i-do-if-my-mortgage-lender-servicer-is-charging-me-for-force-placed-homeowners-insurance-en-219/'),
'regx':('CFPB: Regulation X, treatment of escrow account balances','https://www.consumerfinance.gov/rules-policy/regulations/1024/34'),
'iii':('Insurance Information Institute: How to save money on homeowners insurance','https://www.iii.org/article/how-to-save-money-on-your-homeowners-insurance'),
'naic':('NAIC: Life insurance buyer’s guide','https://content.naic.org/sites/default/files/publication-lig-lp-consumer-life.pdf'),
'naiccr':('NAIC: Credit-based insurance scores','https://content.naic.org/cipr-topics/credit-based-insurance-scores'),
'naict':('NAIC: What type of life insurance is right for you?','https://content.naic.org/article/consumer_insight_what_type_life_insurance_right_you.htm'),
})

# ---------- worked examples ----------
for k,apr in (('a',9.59),('b',12.45),('c',19.50),('d',28.34),('e',29.99)):
    p=pmt(15000,apr,36); N[f'sp{k}']=usd(p); N[f'si{k}']=usd(p*36-15000)
N['sgap']=usd((pmt(15000,28.34,36)-pmt(15000,12.45,36))*36)
def plan(split,buffer=0,card=6000,rate=22.36,total=400,apy=4.0,floor=150):
    """split = share of the budget sent to savings every month; buffer = savings built first, paying the card `floor`."""
    g=(1+apy/100)**(1/12)-1; sav=0.;m=0;it=0.
    while card>.005:
        m+=1; i=card*rate/1200; it+=i; card+=i; sav*=1+g
        tosave=min(total-floor,buffer-sav) if sav<buffer-.005 else total*split
        pay=min(card,total-tosave); card-=pay; sav+=tosave+(total-tosave-pay if card<=.005 else 0)
    return m,it,sav
for k,a in (('x',(0,0)),('y',(0,1000)),('z',(.5,0))):
    m,i,s=plan(*a); N.update({f'p{k}m':m,f'p{k}i':usd(i),f'p{k}s':usd(s)}); N[f'_{k}']=i
N['pyx']=usd(N['_y']-N['_x']); N['pzx']=usd(N['_z']-N['_x'])
N['c1k']=usd(1000*.2236)
for y in (1,5):
    for k,r in (('l',.43),('h',4.0)): N[f'h{k}{y}']=usd(10000*(1+r/100)**y-10000)
N['hgap']=usd(10000*1.04-10000*1.0043)
N['dedy']='{:.1f}'.format(1500/200)

ARTICLES+=[
dict(slug='credit-score-for-personal-loan',hub='credit',published=DAY,updated='2026-12-30',title='What Credit Score Do You Need for a Personal Loan?',h1='What credit score do you need for a personal loan?',
desc='Some lenders accept scores under 600, but approval is only half of it. See what each score range tends to pay.',
short='Many lenders look for a score of at least 580, and some go lower. The bigger question is what you’d pay. Below about 670, the average rate can be higher than what a credit card charges, which defeats the point of consolidating.',
src=['cred','brscore','g19','inq','cfpbscore'],body='''
<h2>The minimum is lower than the useful number</h2>
<p>There’s no single cutoff. Bankrate puts the usual minimum around 580, and each lender sets its own. Income, existing debt and recent credit history count too, so a score above the line isn’t a yes.</p>
<p>What matters more is the rate. These are averages for loans closed through one marketplace, Credible, from December 2025 through November 2026. We added what each rate would cost on $15,000 over three years.</p>
'''+tbl(['FICO score','Average APR','Per month','Total interest'],[['800 to 850','9.59%','{{spa}}','{{sia}}'],['740 to 799','12.45%','{{spb}}','{{sib}}'],['670 to 739','19.50%','{{spc}}','{{sic}}'],['580 to 669','28.34%','{{spd}}','{{sid}}'],['Below 580','29.99%','{{spe}}','{{sie}}']])+'''
<p class="note">Illustration only, not offers. One marketplace’s customers, so other lenders will differ. Payment and interest are our math and treat the whole APR as interest.</p>
<p>In that data, only 23.3% of people scoring 580 to 669 prequalified, against 61.1% of those at 670 to 739.</p>
<h2>The line that matters for paying off cards</h2>
<p>Card accounts being charged interest averaged 22.36% in the third quarter of 2026, according to the Federal Reserve. Compare that with the table. With a good score or better, the average loan is cheaper than the average card. With a fair score, it’s more expensive. Someone at 28.34% would pay {{sgap}} more over three years than someone at 12.45%, on the same $15,000.</p>
<p>Your own card rates are the real test. If the loan’s APR isn’t clearly lower, skip it.</p>
'''+trycalc('Put your card rate next to a loan rate you’ve been quoted.','debt-payoff-calculator.html','Debt payoff calculator')+'''
<h2>How to find your rate without hurting your score</h2>
<p>Many lenders let you prequalify with a soft check, which doesn’t affect your score. A formal application usually brings a hard check, which can lower it. Read the wording before you submit, compare a few prequalified offers, then apply once.</p>
<h2>If your score isn’t there yet</h2>
<ul><li><strong>Bring card balances down first.</strong> How much of your limits you use is a big part of your score. The <a href="credit-utilization-calculator.html">utilization calculator</a> shows how far you are from 30%.</li>
<li><strong>Check your credit reports for errors</strong> and dispute anything wrong.</li>
<li><strong>Keep every payment on time.</strong> The CFPB calls repayment history the number one factor in most scores.</li>
<li><strong>Ask your card companies for a lower rate</strong> while you work on it.</li></ul>
<p>Waiting a few months and applying with a stronger score can save more than any comparison shopping. In the meantime, <a href="debt-snowball-vs-avalanche.html">snowball or avalanche</a> works at any score.</p>'''),

dict(slug='does-debt-consolidation-hurt-your-credit',hub='credit',published=DAY,title='Does Debt Consolidation Hurt Your Credit Score?',h1='Does debt consolidation hurt your credit?',
desc='Expect a small dip when you apply. What happens after that depends on the cards you just paid off.',
short='Applying usually causes a small, temporary dip. After that, moving card debt into a personal loan can help your score, because your cards show lower balances. The lasting damage comes from missed payments or from filling the cards up again.',
src=['stl','expf','inq','cfpbscore','couns'],body='''
<h2>What goes into the score</h2>
<p>A common breakdown, described by the Federal Reserve Bank of St. Louis, looks like this:</p>
'''+tbl(['Factor','Rough weight'],[['Payment history','35%'],['Amounts owed compared with limits','30%'],['Length of credit history','15%'],['New credit','10%'],['Types of credit','10%']])+'''
<p>A consolidation loan touches nearly all of these, some up and some down.</p>
<h2>What can lower it</h2>
<ul><li><strong>The hard check.</strong> Experian says a single one usually costs fewer than five points, and most scores recover within a few months if you keep paying on time.</li>
<li><strong>A brand-new account.</strong> It makes your credit history look younger on average.</li>
<li><strong>Several applications at once.</strong> The CFPB notes that a burst of applications can look like financial trouble. Prequalify first, then apply for one.</li></ul>
<h2>What can raise it</h2>
<p>Say you owe $12,000 on cards with $15,000 in total limits. You’re using 80%. If a loan pays the cards to zero and you leave them open, your card use falls to 0%. You owe the same amount overall, but a loan with fixed payments isn’t measured against a credit limit the way a card is.</p>
<p>The CFPB says many experts suggest staying under 30%, and that the highest scores tend to go with less than 10%.</p>
'''+trycalc('See where your cards stand today.','credit-utilization-calculator.html','Credit utilization calculator')+'''
<h2>Should you close the paid-off cards?</h2>
<p>Closing a card removes its limit, so any balance on your other cards counts for more. From a score point of view, leaving them open usually helps.</p>
<p>Your score isn’t the only thing that matters, though. If an open card means you’ll use it, closing it may be the better decision. A few points are cheaper than a second round of debt. If a card has an annual fee, that’s another fair reason to let it go.</p>
<h2>Consolidation and debt settlement are different</h2>
<p>With a consolidation loan, your old accounts are paid in full. With debt settlement, a company tries to get creditors to accept less, and may tell you to stop paying while it negotiates. Those missed payments can do serious harm to your credit. If a company calls its service “consolidation,” ask whether your creditors will be paid in full and on time.</p>
<h2>How to protect your score</h2>
<ol><li>Prequalify with soft checks and apply for one loan.</li><li>Keep paying the cards until you can see the zero balances.</li><li>Put the loan on autopay.</li><li>Leave the cards at zero.</li></ol>
<p>Not sure you’d get a good rate? See <a href="credit-score-for-personal-loan.html">what each score range tends to pay</a>.</p>'''),

dict(slug='save-or-pay-off-debt',hub='savings',published=DAY,title='Should You Save or Pay Off Debt First?',h1='Should you save or pay off debt first?',
desc='Card debt nearly always costs more than savings earn. But having no cushion can put you right back on the card.',
short='Build a small cushion first, then put everything extra toward high-rate debt, then finish your emergency fund. Paying the cards first wins on math. The cushion is there so the next car repair doesn’t go back on the card.',
src=['g19','brsav','efund'],body='''
<h2>The math is one-sided</h2>
<p>A year of carrying $1,000 on a card at 22.36%, the average for accounts charged interest in the third quarter of 2026, costs about {{c1k}}. The same $1,000 in a savings account paying 4% earns $40. No ordinary savings account comes close to matching a card’s rate.</p>
<h2>So why save anything?</h2>
<p>Because life doesn’t wait for you to finish. The CFPB points out that people without savings may lean on credit cards or loans after even a small financial shock, and that kind of debt can be harder to pay off. A cushion breaks that loop.</p>
<h2>Three ways to use $400 a month</h2>
<p>You owe $6,000 on a card at 22.36%, have no savings, and can spare $400 a month.</p>
'''+tbl(['Plan','Card gone','Card interest','Savings then'],[['Everything to the card','Month {{pxm}}','{{pxi}}','{{pxs}}'],['Save $1,000 first, then the card','Month {{pym}}','{{pyi}}','{{pys}}'],['Split it evenly','Month {{pzm}}','{{pzi}}','{{pzs}}']])+'''
<p class="note">Illustration only. The second plan pays $150 a month on the card until savings reach $1,000. Savings earn 4%. “Savings then” is the balance in the month the card is paid off.</p>
<p>The $1,000 cushion costs {{pyx}} in extra interest. Think of that as the price of not needing the card in an emergency. Splitting evenly costs {{pzx}} more than putting everything on the card, and you stay in debt much longer.</p>
<h2>A simple order to follow</h2>
<ol><li><strong>Pay every minimum on time.</strong> Always.</li><li><strong>Build a starter cushion.</strong> Think about the last few surprises you had and what they cost. That’s a better target than any rule.</li><li><strong>If your employer matches retirement contributions,</strong> look at whether you can contribute enough to get the match. It’s part of your pay.</li><li><strong>Put the rest toward your highest-rate debt.</strong></li><li><strong>Then build the full fund,</strong> using the money that used to go to the card.</li></ol>
'''+trycalc('Pick a target and see how long it takes.','emergency-fund-calculator.html','Emergency fund calculator')+'''
<h2>When to save more first</h2>
<ul><li>Your income is uneven, or you think a job change is coming</li><li>You’re the only earner in your home</li><li>Your debt has a low rate, such as many mortgages and some car loans</li></ul>
<h2>When to put debt first</h2>
<ul><li>You already have a month or more of expenses saved</li><li>Your balances are at card-level rates</li><li>A 0% offer is about to end</li></ul>
<p>Have more than one debt? <a href="debt-snowball-vs-avalanche.html">Snowball vs. avalanche</a> covers which one to hit first.</p>'''),

dict(slug='how-high-yield-savings-works',hub='savings',published=DAY,updated='2026-12-30',title='How High-Yield Savings Accounts Work',h1='How does a high-yield savings account work?',
desc='It’s a regular savings account with a better rate. What to check, what’s insured, and what the difference is worth.',
short='A high-yield savings account works like any other savings account and pays a much higher rate. The rate can change at any time. Look for federal insurance, no monthly fee and a rate that doesn’t depend on conditions you won’t meet.',
src=['nwavg','brsav','fdic','irsint'],body='''
<h2>What “high-yield” means</h2>
<p>It isn’t a legal category. It’s a label for savings accounts that pay well above average, often from online banks and credit unions. The national average savings rate is 0.43%, according to FDIC figures reported by NerdWallet on December 22, 2026. The highest rate on Bankrate’s list on December 15 was 4.60%.</p>
<h2>What the difference is worth</h2>
<p>Here’s the interest on $10,000 if you leave it alone:</p>
'''+tbl(['Rate (APY)','After 1 year','After 5 years'],[['0.43%','{{hl1}}','{{hl5}}'],['4.00%','{{hh1}}','{{hh5}}']])+'''
<p class="note">Illustration only. Assumes the rate never changes, which it will. Before taxes.</p>
<p>That’s {{hgap}} in the first year for moving money once. It won’t make you rich, but it’s one of the easier things to fix.</p>
<h2>Is it safe?</h2>
<p>At an FDIC-insured bank, deposits are covered up to $250,000 per depositor, per bank, for each ownership category. Federally insured credit unions have similar coverage through the NCUA. The FDIC says no one has lost a penny of insured money since it was founded in 1933.</p>
<p>Some savings apps aren’t banks themselves and hold your money at a partner bank. Find out which bank it is and look it up with the FDIC’s BankFind tool before you move money.</p>
<h2>What to check before you open one</h2>
<ul><li><strong>Conditions on the rate.</strong> Some top rates need direct deposit or a minimum balance, or apply only up to a limit.</li><li><strong>Teaser rates.</strong> Ask what the rate becomes after a promotion ends.</li><li><strong>Fees.</strong> A small monthly fee can cancel out the interest.</li><li><strong>How fast you can get your money.</strong> Transfers to another bank can take a few days. That matters for an emergency fund.</li></ul>
<h2>Two things people miss</h2>
<p><strong>The rate moves.</strong> Banks can raise or lower it whenever they like. If you want a rate that stays put, a certificate of deposit locks it in, and usually charges you for taking money out early.</p>
<p><strong>The interest is taxable.</strong> The IRS generally counts it as income in the year you can withdraw it.</p>
'''+trycalc('See how long your cushion would take to build.','emergency-fund-calculator.html','Emergency fund calculator')+'''
<h2>When it’s not the first move</h2>
<p>If you’re paying card interest, a 4% savings rate can’t keep up. Keep a small cushion and send the rest to the card. We did the math in <a href="save-or-pay-off-debt.html">save or pay off debt first?</a></p>'''),

dict(slug='home-insurance-when-you-refinance',hub='insurance',published=DAY,title='What Happens to Home Insurance When You Refinance?',h1='What happens to your home insurance when you refinance?',
desc='You can usually keep your policy, but your new lender needs to be on it, and your escrow money takes a detour.',
short='You can usually keep the policy you have. Your new lender will want proof of coverage and to be named on it. If you pay through escrow, expect to fund a new account at closing and get the old balance back afterward.',
src=['hoi','regx','force','iii'],body='''
<h2>Why the lender cares</h2>
<p>Your home is what secures the loan, so lenders generally require proof of homeowner’s insurance before they close. That’s as true for a refinance as it was when you bought the place.</p>
<h2>What needs to change on your policy</h2>
<p>Your policy lists your lender. When the loan moves, that listing has to move too. Call your insurer once you have a closing date and ask them to:</p>
<ul><li>Replace the old lender with the new one, using the exact name, address and loan number the new lender gives you</li><li>Send proof of coverage to the new lender</li><li>Confirm your coverage amount meets the new lender’s requirement</li></ul>
<h2>The escrow detour</h2>
<p>Many people pay insurance and property taxes through an escrow account along with the mortgage. When you refinance, the old account closes and a new one usually opens.</p>
<p>The timing can pinch. You often put money into the new account at closing, before the old balance comes back. Federal rules generally give the old servicer 20 days, not counting weekends and legal holidays, to return what’s left after the loan is paid off. If your lender or servicer stays the same, you may be able to agree to have the old balance moved over instead.</p>
<p>That money isn’t a refinancing cost, because it’s yours either way. You still need to have it on closing day.</p>
<h2>If a bill is due around closing</h2>
<p>This is where people get caught. Ask both lenders, in writing, who is paying any insurance bill due within a couple of months of closing. Then check with your insurer that it was paid.</p>
<p>If coverage lapses, the servicer may buy a policy and charge you for it. The CFPB says this force-placed insurance usually costs more than a policy you find yourself, and often protects only the lender.</p>
<h2>Is this a good time to shop?</h2>
<p>It can be, since you’re handling the paperwork anyway. The Insurance Information Institute suggests getting at least three quotes. If you switch, start the new policy before you cancel the old one, and tell your new lender early, because a last-minute change can hold up closing.</p>
<p>You’re free to choose your own insurer. A lender or its partner may offer you a quote, and you can compare it with others.</p>
<h2>Keep it out of your break-even math</h2>
<p>A cheaper policy is a real saving, but you could have it without refinancing. Don’t let it make a weak refinance look good.</p>
'''+trycalc('Test the loan on its own first.','refinance-break-even-calculator.html','Refinance break-even')+'''
<h2>Homeowner’s insurance isn’t mortgage insurance</h2>
<p>Homeowner’s insurance covers your home and belongings. Mortgage insurance protects the lender if you stop paying. A refinance can add or remove mortgage insurance depending on your equity, so ask about it separately.</p>'''),

dict(slug='how-to-lower-home-insurance',hub='insurance',published=DAY,title='How to Lower Your Home Insurance Without Losing Coverage',h1='How to lower your home insurance without losing coverage',
desc='Shop, bundle and rethink your deductible. The one place not to cut is the amount it would take to rebuild.',
short='Get at least three quotes for the same coverage, ask about bundling and discounts, and consider a higher deductible if you have the cash to cover it. Don’t save money by insuring your home for less than it would cost to rebuild.',
src=['iii','hoi','naiccr'],body='''
<h2>Start with matching quotes</h2>
<p>A lower price means nothing if the coverage is smaller. Take your current policy’s summary page, and ask at least three insurers to quote the same limits and the same deductible. Then you’re comparing price, not guessing.</p>
<h2>Do the math on your deductible</h2>
<p>The deductible is what you pay before insurance does. Raising it usually lowers your premium. Whether that’s a good trade is simple to check:</p>
<p><strong>Extra deductible ÷ yearly savings = years to come out ahead</strong></p>
<p>Say going from a $1,000 to a $2,500 deductible saves $200 a year. You’d take on $1,500 more risk, so you’d need {{dedy}} years without a claim to come out ahead. If it saved $500 a year, it would take three.</p>
<p class="note">Illustration only. Your savings will depend on your insurer and home.</p>
<p>Only raise it to an amount you have in savings. If you’d have to put the deductible on a card, it’s too high. Check, too, whether wind, hail or hurricane damage has its own deductible, since that one may be a percentage of your coverage.</p>
'''+trycalc('Working on that cushion?','emergency-fund-calculator.html','Emergency fund calculator')+'''
<h2>Ask about discounts</h2>
<ul><li><strong>Bundling</strong> home and auto with one company. Compare the bundle with the best separate prices, because it doesn’t always win.</li><li><strong>Safety and security,</strong> such as smoke detectors, deadbolts and monitored alarms.</li><li><strong>Repairs that lower risk,</strong> such as a newer roof or updated wiring, plumbing or heating.</li><li><strong>Being retired or a long-time customer.</strong> Ask what applies to you.</li></ul>
<h2>Insure the house, not the land</h2>
<p>What you paid for your home includes the land, and land doesn’t burn down. Your coverage should be based on the cost to rebuild. That can be lower than your home’s market value, or higher.</p>
<p>It works in both directions. Don’t pay to insure the land, and don’t shrink the coverage because home prices in your area fell. Ask your insurer how it worked out the rebuilding cost and when it last updated it.</p>
<h2>Keep your credit in shape</h2>
<p>Insurance companies often look at credit information when they set home insurance prices, according to the NAIC, the group of state insurance regulators. Some states limit or ban it. Our <a href="credit.html">credit guides</a> cover what moves the needle.</p>
<h2>Know what isn’t covered</h2>
<p>Standard policies don’t cover floods or earthquakes, according to the CFPB. If either is a real risk where you live, price that coverage separately before you decide how much you’ve saved.</p>
<h2>A yearly 20-minute check</h2>
<ol><li>Read the renewal notice, and see what changed besides the price.</li><li>Tell your insurer about repairs and upgrades.</li><li>Drop extra coverage on things you no longer own.</li><li>Every couple of years, or after a big increase, get fresh quotes.</li></ol>'''),
]

CALCS+=[
dict(slug='credit-utilization-calculator',hub='credit',published=DAY,calc='util',title='Credit Utilization Calculator: How Far Are You From 30%?',h1='Credit utilization calculator',desc='See how much of your credit limits you’re using, card by card, and how much to pay to get under 30% or 10%.',
lead='Enter up to three cards. We’ll show how much of your limits you’re using and what it takes to bring it down.',k='You’re using',
fields=''.join(field(f'b{i}',f'Card {i} balance',0,50000,50,b,'$')+field(f'c{i}',f'Card {i} limit',0,50000,100,c,'$',note=n) for i,b,c,n in ((1,2400,3000,''),(2,900,6000,''),(3,0,0,'Leave the limit at 0 if you don’t have a third card.'))),
bars=bar(1,'All cards together')+bar(2,'Highest single card',' alt'),extra='<p class="note" id="n1"></p>',note='This shows your ratio, not your score. Scoring models weigh many other things, and nobody can promise a number of points.',src=['cfpbscore','stl'],
body='''<h2 style="margin-top:0">What the number means</h2><p>Credit utilization is your card balances divided by your card limits. It’s a large part of most credit scores. The CFPB says many experts suggest staying under 30%, and that the highest scores often go with less than 10%.</p><p>Neither figure is a cliff. Going from 80% to 50% is progress, even though it’s still above 30%.</p><h2>Why one card can matter</h2><p>Lenders and scoring models may look at each card as well as the total. If one is close to its limit, paying that one down first can be worth it, even when your overall number looks fine.</p><h2>Ways to lower it</h2><ul><li><strong>Pay before the statement closes.</strong> The balance on your statement is usually the one reported.</li><li><strong>Keep paid-off cards open,</strong> if you won’t be tempted to use them. Their limits still count.</li><li><strong>Ask for a higher limit</strong> only if you’re sure you won’t use it, and ask first whether it means a hard check.</li></ul><p>You don’t need to carry a balance to build credit. Paying in full every month is fine, and it’s free.</p><h2>What to do next</h2><ul><li>Read <a href="credit-score-for-personal-loan.html">what credit score you need for a personal loan</a>.</li><li>Read <a href="does-debt-consolidation-hurt-your-credit.html">does debt consolidation hurt your credit?</a></li></ul>'''),
dict(slug='emergency-fund-calculator',hub='savings',published=DAY,calc='fund',title='Emergency Fund Calculator: Your Target and Timeline',h1='Emergency fund calculator',desc='Turn your monthly essentials into a savings target, and see how long it takes to reach it.',
lead='Start with what you’d still have to pay if your income stopped.',k='You’d reach your goal in',
fields=field('ess','Monthly essentials',500,15000,50,3000,'$',note='Housing, food, utilities, insurance, transport and minimum debt payments.')+field('mon','Months you want covered',1,12,1,3,'','mo')+field('sav','Saved so far',0,100000,100,500,'$')+field('add','What you can add each month',0,5000,25,300,'$')+field('apy','Savings rate (APY)',0,6,.05,4,'','%','An example. Rates change, so check your account.'),
bars=bar(1,'Saved so far')+bar(2,'Your goal',' alt'),note='Assumes the same deposit every month and a steady rate, before taxes.',src=['efund','brsav'],
body='''<h2 style="margin-top:0">How much is enough?</h2><p>Three to six months of essentials is a common rule of thumb. The CFPB doesn’t give a fixed number. It suggests looking at the surprises you’ve had before and what they cost, and says even a small amount helps.</p><p>If the full goal looks far away, aim for the first month. It covers most of the small emergencies that would otherwise go on a card.</p><h2>Lean toward more if</h2><ul><li>Your income goes up and down</li><li>Your household depends on one paycheck</li><li>You own a home or an older car</li></ul><h2>Where to keep it</h2><p>Somewhere safe that you can reach within a few days. An insured savings account fits. Investments can drop just when you need the money.</p><h2>What to do next</h2><ul><li>Have card debt too? Read <a href="save-or-pay-off-debt.html">should you save or pay off debt first?</a></li><li>Read <a href="how-high-yield-savings-works.html">how high-yield savings accounts work</a>.</li></ul>'''),
dict(slug='life-insurance-calculator',hub='insurance',published=DAY,calc='life',title='Life Insurance Calculator: How Much Coverage Do You Need?',h1='How much life insurance do you need?',desc='Add up what your family would need, subtract what they’d already have, and see the gap.',
lead='Add up what your family would need without you, then subtract what’s already in place.',k='The gap to cover',
fields=field('inc','Income your family relies on, per year',0,500000,1000,60000,'$',note='Use the share of your pay that supports others.')+field('yrs','Years they’d need it',0,40,1,15,'','yrs')+field('mort','Debts to clear right away',0,1500000,5000,20000,'$',note='Include the mortgage only if the income above doesn’t already pay it.')+field('edu','Education and childcare',0,500000,5000,50000,'$')+field('fin','Final expenses',0,100000,1000,15000,'$')+field('have','Savings they could use',0,2000000,5000,40000,'$')+field('cov','Life insurance you already have',0,3000000,10000,60000,'$'),
bars=bar(1,'What they’d need')+bar(2,'Already in place',' alt'),note='A simple sum, not a recommendation. It leaves out inflation, investment growth, taxes and Social Security survivor benefits. Starting numbers are examples.',src=['naic','naict'],
body='''<h2 style="margin-top:0">First, do you need it at all?</h2><p>Life insurance is for people who depend on you. If nobody relies on your income and your debts wouldn’t land on anyone, you may need little or none.</p><h2>Avoid counting twice</h2><p>If the income you entered already pays the mortgage, adding the full mortgage on top overstates the need. Either lower the income figure or leave the mortgage out. It’s an easy way to end up with too much.</p><h2>Term or cash value</h2><p><strong>Term</strong> covers a set number of years, such as 10 or 20. The NAIC, the group of state insurance regulators, describes it as lower-cost coverage for a specific period. It usually has no cash value.</p><p><strong>Cash value</strong> policies can last your whole life and build value. They may suit a need that never ends.</p><p>A useful question is when the need stops. If the mortgage will be gone and the kids grown in 20 years, that points to a period, not a lifetime.</p><h2>Before you sign</h2><ul><li><strong>Don’t rely only on coverage from work.</strong> It often pays less than people need, and you may lose it with the job.</li><li><strong>Keep your old policy until the new one is in force.</strong></li><li><strong>Answer the application truthfully.</strong> False statements can lead the insurer to reduce or cancel coverage.</li><li><strong>Use the free look.</strong> You can usually return a new policy for a full refund within a set time, often 10 days.</li></ul><p>We don’t sell insurance or recommend policies. A licensed agent or your state insurance department can answer questions about a specific one.</p><h2>What to do next</h2><ul><li>Browse our <a href="insurance.html">insurance guides</a>.</li><li>Build the <a href="emergency-fund-calculator.html">emergency fund</a> that covers smaller surprises.</li></ul>'''),
]

HUBS=[
dict(slug='credit',name='Credit',published=DAY,title='Credit Scores and Borrowing: Plain-English Guides',h1='Credit: what your score does to your costs',
desc='How credit scores affect what you pay to borrow, and which moves are worth your time.',
lead='Your score helps decide whether you’re approved and what rate you’re offered. A few habits do most of the work.',src=['cfpbscore','stl'],
body='''<h2>What matters most</h2><ol><li><strong>Paying on time.</strong> It’s the largest factor in most scores, at roughly 35%.</li><li><strong>How much of your card limits you use.</strong> Roughly 30%. Lower is better.</li><li><strong>Time.</strong> A longer record of on-time payments helps, and there’s no shortcut.</li></ol><h2>What you can ignore</h2><ul><li><strong>Carrying a balance to build credit.</strong> You don’t need to. Paying in full is fine.</li><li><strong>Worrying about checking your own credit.</strong> That’s a soft check, and it doesn’t affect your score.</li><li><strong>Anyone who promises a certain number of points,</strong> or says they can remove accurate information. You can dispute real errors yourself for free.</li></ul>'''),
dict(slug='savings',name='Savings',published=DAY,title='Saving Money: Emergency Funds and High-Yield Accounts',h1='Savings: a cushion that keeps you off the card',
desc='How much to keep on hand, where to keep it, and how to balance saving with paying off debt.',
lead='Savings do one job especially well: they turn an emergency into an inconvenience.',src=['efund','fdic'],
body='''<h2>A sensible order</h2><ol><li><strong>Start small.</strong> Enough for a car repair or a medical bill.</li><li><strong>Clear high-rate debt.</strong> Card interest grows faster than savings can.</li><li><strong>Build the full fund.</strong> Send the old card payment to savings, so your budget doesn’t change.</li><li><strong>Get a fair rate on it.</strong> The gap between an average account and a good one can be several percentage points.</li></ol><h2>Make it automatic</h2><p>The CFPB suggests automatic transfers or splitting your direct deposit, so saving happens before you see the money. Watch your checking balance, so a transfer doesn’t trigger an overdraft fee.</p>'''),
dict(slug='insurance',name='Insurance',published=DAY,title='Home and Life Insurance Basics in Plain English',h1='Insurance: cover the big things, skip the rest',
desc='Plain-English help with home and life insurance: how much you need, and how to pay less for it.',
lead='Good insurance covers what you couldn’t pay for yourself. Your savings can handle the smaller stuff.',src=['hoi','naic','iii'],
body='''<h2>Three questions to start with</h2><ol><li><strong>What could I not afford to replace?</strong> That’s what to insure: your home, and the income your family depends on.</li><li><strong>How much could I pay myself?</strong> That’s your deductible. More savings can mean lower premiums.</li><li><strong>What isn’t covered?</strong> Read the exclusions. Standard home policies leave out floods and earthquakes.</li></ol><h2>What we do and don’t do</h2><p>We explain how insurance works in general. We don’t sell it, quote it or recommend a specific policy, and we’re not licensed agents. Rules differ by state. Your <a href="https://content.naic.org/state-insurance-departments">state insurance department</a> can answer questions and check that an agent or company is licensed.</p>'''),
]
