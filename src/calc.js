/* Loan math shared by every calculator. Plain functions, no libraries. */
const KM = {
  pmt(P, apr, n) { const r = apr / 1200; return r === 0 ? P / n : P * r / (1 - Math.pow(1 + r, -n)); },
  payoff(B, apr, p) {
    const r = apr / 1200; let bal = B, months = 0, interest = 0;
    if (p <= 0 || p <= B * r) return null;
    while (bal > 0.005) {
      const i = bal * r; interest += i; bal = bal + i - Math.min(p, bal + i); months++;
      if (months > 1200) return null;
    }
    return { months, interest };
  },
  balance(P, apr, n, k) {
    if (k >= n) return 0;
    const r = apr / 1200, p = KM.pmt(P, apr, n);
    return r === 0 ? P - p * k : P * Math.pow(1 + r, k) - p * (Math.pow(1 + r, k) - 1) / r;
  },
  /* What each mortgage has cost after k months: payments made + balance still owed + closing costs */
  refi(o) {
    const n0 = Math.round(o.yearsLeft * 12), n1 = Math.round(o.newTerm * 12), costs = o.balance * o.costPct / 100;
    const p0 = KM.pmt(o.balance, o.rate, n0), p1 = KM.pmt(o.balance, o.newRate, n1);
    const at = k => ({
      keep: p0 * Math.min(k, n0) + KM.balance(o.balance, o.rate, n0, k),
      swap: p1 * Math.min(k, n1) + KM.balance(o.balance, o.newRate, n1, k) + costs
    });
    let trueBE = null;
    for (let k = 1; k <= Math.max(n0, n1); k++) { const a = at(k); if (a.swap <= a.keep) { trueBE = k; break; } }
    return { p0, p1, costs, simple: p0 > p1 ? Math.ceil(costs / (p0 - p1)) : null, trueBE, at };
  },
  loan(amount, apr, years, feePct) {
    const n = Math.round(years * 12), borrowed = amount / (1 - feePct / 100), p = KM.pmt(borrowed, apr, n);
    return { p, cost: p * n - amount };
  },
  /* HELOC paid off on a level schedule; optional rate change after month 12 */
  heloc(amount, apr, years, fees, bump) {
    const n = Math.round(years * 12), p = KM.pmt(amount, apr, n);
    if (!bump || n <= 12) return { p, after: p, cost: p * n - amount + fees };
    const p2 = KM.pmt(KM.balance(amount, apr, n, 12), apr + bump, n - 12);
    return { p, after: p2, cost: p * 12 + p2 * (n - 12) - amount + fees };
  },
  usd: n => (n < 0 ? '-$' : '$') + Math.abs(Math.round(n)).toLocaleString('en-US'),
  span(m) { const y = Math.floor(m / 12), r = m % 12; return [y ? y + (y === 1 ? ' year' : ' years') : '', r || !y ? r + (r === 1 ? ' month' : ' months') : ''].filter(Boolean).join(' '); }
};
if (typeof module !== 'undefined') module.exports = KM;

if (typeof document !== 'undefined') {
  const $ = id => document.getElementById(id), set = (id, t) => { $(id).textContent = t; }, wid = (id, v, max) => { $(id).style.width = (max > 0 ? Math.max(2, Math.min(100, v / max * 100)) : 0) + '%'; };
  /* number box and slider stay in step; the number box is the source of truth */
  const val = id => { const e = $(id), v = parseFloat(e.value); return Math.min(+e.max, Math.max(+e.min, isNaN(v) ? +e.min : v)); };
  const wire = draw => {
    document.querySelectorAll('.f').forEach(f => {
      const [box, sl] = [f.querySelector('.box input'), f.querySelector('input[type=range]')];
      box.addEventListener('input', () => { sl.value = val(box.id); draw(); });
      box.addEventListener('change', () => { box.value = val(box.id); sl.value = box.value; draw(); });
      sl.addEventListener('input', () => { box.value = sl.value; draw(); });
    });
    draw();
  };
  const pages = {
    home() {
      const draw = () => {
        const B = +$('hb').value, A = +$('ha').value, P = +$('hp').value, r = KM.payoff(B, A, P);
        set('hbo', KM.usd(B)); set('hao', A + '%'); set('hpo', KM.usd(P));
        set('k1', r ? KM.span(r.months).replace(/ years?/, ' yr').replace(/ months?/, ' mo') : 'Never');
        set('k2', r ? KM.usd(r.interest) + ' in interest' : 'Payment is below the interest');
        $('level').setAttribute('transform', 'translate(0 ' + (r ? 150 - Math.min(1, r.interest / B) * 130 : 10) + ')');
      };
      ['hb', 'ha', 'hp'].forEach(i => $(i).addEventListener('input', draw)); draw();
    },
    debt() {
      wire(() => {
        const B = val('bal'), A = val('apr'), P = val('pay'), L = val('alt'), a = KM.payoff(B, A, P), b = KM.payoff(B, L, P);
        set('v', a ? KM.span(a.months) : 'Never');
        set('p', a ? 'You’d pay ' + KM.usd(a.interest) + ' in interest on top of the ' + KM.usd(B) + ' you owe.' : 'This payment doesn’t cover the monthly interest of ' + KM.usd(B * A / 1200) + ', so the balance keeps growing.');
        set('l2', 'Interest at ' + L + '%');
        const m = Math.max(a ? a.interest : 0, b ? b.interest : 0);
        set('i1', a ? KM.usd(a.interest) : 'Keeps growing'); set('i2', b ? KM.usd(b.interest) : 'Keeps growing');
        wid('f1', a ? a.interest : m || 1, m || 1); wid('f2', b ? b.interest : m || 1, m || 1);
        const up = KM.payoff(B, A, P + 50);
        set('say', a && up ? 'Paying $50 more a month at your current rate would save ' + KM.usd(a.interest - up.interest) + ' and finish ' + KM.span(a.months - up.months) + ' sooner. No new loan needed.' : 'Raise the monthly payment until the balance starts to fall.');
      });
    },
    refi() {
      wire(() => {
        const stay = val('stay'), r = KM.refi({ balance: val('bal'), rate: val('rate'), yearsLeft: val('left'), newRate: val('nrate'), newTerm: val('nterm'), costPct: val('cost') });
        const x = r.at(Math.round(stay * 12)), net = x.keep - x.swap, d = r.p0 - r.p1;
        set('v', r.trueBE ? KM.span(r.trueBE) : 'Never');
        set('p', (d > 0 ? 'Your payment would drop ' + KM.usd(d) : 'Your payment would rise ' + KM.usd(-d)) + ' a month, from ' + KM.usd(r.p0) + ' to ' + KM.usd(r.p1) + ', and closing would cost ' + KM.usd(r.costs) + '.');
        set('l1', 'Keep your mortgage, cost after ' + stay + ' years'); set('l2', 'Refinance, cost after ' + stay + ' years');
        const base = val('bal'), a = x.keep - base, b = x.swap - base, m = Math.max(a, b);
        set('i1', KM.usd(a)); set('i2', KM.usd(b)); wid('f1', a, m); wid('f2', b, m);
        set('say', net > 0 ? 'If you stay ' + stay + ' years, refinancing comes out about ' + KM.usd(net) + ' ahead.' : 'If you stay ' + stay + ' years, refinancing leaves you about ' + KM.usd(-net) + ' behind.');
        set('n1', r.simple ? 'The quick rule (closing costs divided by monthly savings) says ' + KM.span(r.simple) + '. Ours also counts how fast each loan pays down, so the two can differ.' : 'Your payment wouldn’t drop, so the quick rule doesn’t apply. Ours compares the full cost of each loan.');
      });
    },
    versus() {
      wire(() => {
        const A = val('amt'), pl = KM.loan(A, val('plr'), val('yrs'), val('fee')), bump = val('bump');
        const h = KM.heloc(A, val('hr'), val('yrs'), val('hc'), 0), hb = KM.heloc(A, val('hr'), val('yrs'), val('hc'), bump), m = Math.max(pl.cost, h.cost, hb.cost);
        const d = pl.cost - h.cost, w = pl.cost - hb.cost;
        set('v', Math.abs(d) < 1 ? 'About even' : (d > 0 ? 'HELOC by ' : 'Personal loan by ') + KM.usd(Math.abs(d)));
        set('p', 'Monthly payment: ' + KM.usd(pl.p) + ' for the personal loan, ' + KM.usd(h.p) + ' to start for the HELOC.');
        set('i1', KM.usd(pl.cost)); set('i2', KM.usd(h.cost)); set('i3', KM.usd(hb.cost)); set('l3', 'HELOC if its rate rises ' + bump + ' points');
        wid('f1', pl.cost, m); wid('f2', h.cost, m); wid('f3', hb.cost, m);
        set('say', (w > 0 ? 'Even if the HELOC rate rises ' + bump + ' points after a year, it costs ' + KM.usd(w) + ' less.' : 'If the HELOC rate rises ' + bump + ' points after a year, the personal loan is cheaper by ' + KM.usd(-w) + '.') + ' Only the HELOC puts your home on the line.');
      });
    }
  };
  const k = document.body.dataset.calc; if (pages[k]) pages[k]();
}
