(() => {
  const root = document.documentElement, ar = root.lang === 'ar';
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const WA = 'https://wa.me/9647854870424?text=', MAIL = 'ali.abbas.it630@gmail.com';

  // theme
  const dark = () => root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
  $('#theme')?.addEventListener('click', () => {
    root.dataset.theme = dark() ? 'light' : 'dark';
    try { localStorage.setItem('aa-theme', root.dataset.theme); } catch (e) {}
  });

  // mobile menu
  const mb = $('#menu'), nav = $('#nav');
  const menu = o => { nav.classList.toggle('open', o); mb.setAttribute('aria-expanded', o); };
  mb?.addEventListener('click', () => menu(!nav.classList.contains('open')));
  nav?.addEventListener('click', e => { if (e.target.closest('a')) menu(false); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && nav.classList.contains('open')) { menu(false); mb.focus(); } });

  // order receipt: both sets of checkboxes (hero and form) stay in sync
  const boxes = $$('input[name=k]'), items = $('#items'), paper = $('.paper');
  // on the home page the first receipt line is only an example: a visitor's own first pick replaces it
  let demo = !!paper;
  const picked = () => [...new Set(boxes.filter(b => b.checked).map(b => b.value))];
  const label = v => boxes.find(b => b.value === v).dataset;
  const text = (name, detail, plain) => {
    const list = (plain ? [] : picked()).map(v => label(v).name).join(ar ? '، ' : ', ');
    return [ar ? `مرحباً علي${name ? '، أنا ' + name : ''}.` : `Hi Ali${name ? ", I'm " + name : ''}.`,
      list && (ar ? `أحتاج: ${list}.` : `I need: ${list}.`), detail].filter(Boolean).join('\n');
  };
  const draw = () => {
    if (!items) return;
    const before = paper.offsetHeight;
    items.replaceChildren(...(picked().length ? picked().map(v => {
      const li = document.createElement('li'), b = document.createElement('b'), s = document.createElement('small');
      b.textContent = label(v).name; s.textContent = label(v).line; li.append(b, s); return li;
    }) : [Object.assign(document.createElement('li'), { className: 'none', textContent: items.dataset.none })]));
    const grew = paper.offsetHeight - before;
    paper.classList.add('fed');
    if (grew > 0 && paper.animate && !matchMedia('(prefers-reduced-motion: reduce)').matches)
      paper.animate([{ transform: `translateY(${-grew}px)` }, { transform: 'none' }], { duration: 420, easing: 'steps(9)' });
  };
  const links = () => $$('a.wa').forEach(a => a.href = WA + encodeURIComponent(text('', '', demo && !a.closest('.hero'))));
  boxes.forEach(b => b.addEventListener('change', () => {
    if (demo) { demo = false; boxes.forEach(o => { if (o.value !== b.value) o.checked = false; }); }
    boxes.forEach(o => { if (o.value === b.value) o.checked = b.checked; });
    draw(); links();
  }));
  links();
  paper?.addEventListener('animationend', () => paper.classList.add('fed'));

  const when = $('#when');
  if (when) try {
    when.textContent = new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Baghdad', day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit' }).format(new Date()).replace(',', '');
  } catch (e) {}

  // brief form
  const f = $('#brief');
  f?.addEventListener('submit', e => {
    e.preventDefault();
    const d = f.d.value.trim(), err = $('.err', f);
    if ((demo || !picked().length) && !d) { err.textContent = err.dataset.msg; return; }
    err.textContent = '';
    const t = encodeURIComponent(text(f.n.value.trim(), d, demo));
    if (e.submitter?.value === 'mail') location.href = `mailto:${MAIL}?subject=${encodeURIComponent(ar ? 'مشروع جديد' : 'New project')}&body=${t}`;
    else open(WA + t, '_blank', 'noopener');
  });
})();
