const $$ = (q, r = document) => [...r.querySelectorAll(q)];
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;

// Keep the reader's place when switching language.
document.querySelector('.lang a').addEventListener('click', function () {
  let id = '';
  $$('section[id],footer[id]').forEach(s => { if (s.getBoundingClientRect().top < innerHeight / 3) id = s.id; });
  this.hash = id;
});

// The cat watches the pointer, and blinks when clicked.
const cats = $$('[data-cat]');
let queued = false;
addEventListener('pointermove', e => {
  if (queued) return;
  queued = true;
  requestAnimationFrame(() => {
    queued = false;
    cats.forEach(c => {
      const b = c.getBoundingClientRect();
      if (b.bottom < 0 || b.top > innerHeight) return;
      const x = e.clientX - (b.left + b.width / 2), y = e.clientY - (b.top + b.height * .6), d = Math.max(Math.hypot(x, y), 1);
      const k = Math.min(d / 160, 1);
      c.querySelector('.pupils').style.transform = `translate(${(x / d * 9 * k).toFixed(1)}px,${(y / d * 5 * k).toFixed(1)}px)`;
    });
  });
}, { passive: true });
const blink = c => { c.classList.remove('blink'); void c.getBoundingClientRect(); c.classList.add('blink'); };
cats.forEach(c => c.addEventListener('click', () => { blink(c); if (c.closest('.board')) pulseAll(); }));

// Signals run from the cat's whisker pins to the pads.
const pulse = n => { const p = document.querySelector(`.pulses [data-t="${n}"]`); p.classList.remove('go'); void p.getBoundingClientRect(); p.classList.add('go'); };
const pulseAll = () => { if (!calm) [1, 2, 3, 4, 5, 6].forEach((n, i) => setTimeout(pulse, i * 130, n)); };
$$('.pad').forEach(a => ['pointerenter', 'focus'].forEach(ev => a.addEventListener(ev, () => { if (!calm) pulse(a.dataset.t); })));
setTimeout(() => { pulseAll(); if (!calm && cats[0]) blink(cats[0]); }, 500);

// Small drawings play when they come into view, and again on hover.
const play = a => { a.classList.remove('on'); void a.getBoundingClientRect(); a.classList.add('on'); };
if (!calm) {
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { play(e.target); io.unobserve(e.target); } }), { threshold: .6 });
  $$('.art').forEach(a => { io.observe(a); a.closest('article').addEventListener('pointerenter', () => play(a)); });
}

// Before and after slider.
$$('.cmp').forEach(c => c.querySelector('input').addEventListener('input', e => c.style.setProperty('--p', e.target.value + '%')));

// EvidenceGuard: tag = HMAC(key, session, index, previous tag, frame). Change one bit and the chain breaks.
const box = document.querySelector('[data-chain]');
if (box && window.crypto && crypto.subtle) (async () => {
  const N = 6, t = box.dataset, session = crypto.getRandomValues(new Uint8Array(16));
  const key = await crypto.subtle.generateKey({ name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const frames = Array.from({ length: N }, () => crypto.getRandomValues(new Uint8Array(64)));
  const run = async () => {
    const tags = [];
    let prev = new Uint8Array(32);
    for (let i = 0; i < N; i++) {
      prev = new Uint8Array(await crypto.subtle.sign('HMAC', key, new Uint8Array([...session, 0, 0, 0, i, ...prev, ...frames[i]])));
      tags.push([...prev].map(b => b.toString(16).padStart(2, '0')).join(''));
    }
    return tags;
  };
  const stored = await run();
  const scene = i => `<svg viewBox="0 0 160 84" aria-hidden="true"><path fill="#9fc9d9" d="M0 0h160v40H0z"/><path fill="#5d9a6f" d="M0 34q40-12 80-4t80-2v56H0z"/><path fill="#4a5357" d="M70 34h20l56 50H14z"/><path stroke="#fff" stroke-width="3" stroke-dasharray="${8 + i} 9" stroke-dashoffset="${i * 5}" d="M80 38v46"/><g transform="translate(${88 + i * 5} ${40 + i * 4}) scale(${.55 + i * .13})"><path fill="#c8402f" d="M4 8L8 0h16l4 8 2 2v10H2V10z"/><path fill="#cfe6ee" d="M8 8l2-6h12l2 6z"/><path fill="#15191b" d="M4 20h6v4H4zM22 20h6v4h-6z"/></g></svg>`;
  const grid = document.createElement('div');
  grid.className = 'frames';
  grid.innerHTML = frames.map((_, i) => `<button type="button">${scene(i)}<div><strong>${t.frame} ${i + 1}</strong><code></code><em></em></div></button>`).join('');
  const say = document.createElement('div');
  say.className = 'say';
  say.innerHTML = `<p role="status"></p><button type="button" hidden>${t.reset}</button>`;
  box.querySelector('img').replaceWith(grid, say);
  let hit = -1;
  const draw = async () => {
    const now = await run();
    $$('button', grid).forEach((b, i) => {
      const ok = now[i] === stored[i];
      b.classList.toggle('bad', !ok);
      b.classList.toggle('hit', i === hit);
      b.querySelector('code').textContent = now[i].slice(0, 10);
      b.querySelector('em').textContent = ok ? t.ok : t.no;
    });
    say.querySelector('p').textContent = hit < 0 ? t.idle : t.bad.replace('#', hit + 1);
    say.querySelector('button').hidden = hit < 0;
  };
  const flip = i => { frames[i][0] ^= 1; };
  const set = i => { if (hit >= 0) flip(hit); hit = i === hit ? -1 : i; if (hit >= 0) flip(hit); draw(); };
  $$('button', grid).forEach((b, i) => b.addEventListener('click', () => set(i)));
  say.querySelector('button').addEventListener('click', () => { set(hit); grid.querySelector('button').focus(); });
  draw();
})();
