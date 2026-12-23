const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];

// Mobile menu
const toggle = $('.menu-toggle');
const nav = $('.site-nav');
const setMenu = open => {
  toggle.setAttribute('aria-expanded', String(open));
  nav.classList.toggle('is-open', open);
};
toggle?.addEventListener('click', () => setMenu(toggle.getAttribute('aria-expanded') !== 'true'));
nav?.addEventListener('click', event => event.target.closest('a') && setMenu(false));
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && toggle?.getAttribute('aria-expanded') === 'true') {
    setMenu(false);
    toggle.focus();
  }
});

// Looping clips: play only while visible, never for reduced-motion visitors unless they ask.
const clips = $$('video[data-loop]');
const motionButtons = $$('.motion-toggle');
let motionOn = !matchMedia('(prefers-reduced-motion: reduce)').matches;
const visible = new Set();
const syncClips = () => {
  clips.forEach(v => (motionOn && visible.has(v) ? v.play().catch(() => {}) : v.pause()));
  motionButtons.forEach(b => { b.textContent = motionOn ? 'Pause videos' : 'Play videos'; });
};
if (clips.length) {
  const watcher = new IntersectionObserver(entries => {
    entries.forEach(e => (e.isIntersecting ? visible.add(e.target) : visible.delete(e.target)));
    syncClips();
  }, { threshold: 0.2 });
  clips.forEach(v => watcher.observe(v));
  motionButtons.forEach(b => {
    b.hidden = false;
    b.addEventListener('click', () => { motionOn = !motionOn; syncClips(); });
  });
  syncClips();
}

// Only one course video plays at a time
const talks = $$('.videos video');
talks.forEach(v => v.addEventListener('play', () => talks.forEach(o => o !== v && o.pause())));

// Project filters
const filters = $$('[data-filter]');
filters.forEach(button => button.addEventListener('click', () => {
  filters.forEach(b => b.setAttribute('aria-pressed', String(b === button)));
  let shown = 0;
  $$('.index a').forEach(row => {
    row.hidden = button.dataset.filter !== 'all' && !row.dataset.tags.split(' ').includes(button.dataset.filter);
    if (!row.hidden) shown++;
  });
  $('[data-status]').textContent = `${shown} projects shown`;
}));

// Image viewer
const box = $('.lightbox');
$$('[data-image]').forEach(button => button.addEventListener('click', () => {
  const image = $('img', box);
  image.src = button.dataset.image;
  image.alt = button.dataset.caption;
  $('p', box).textContent = button.dataset.caption;
  box.showModal();
}));
$('.lightbox-close')?.addEventListener('click', () => box.close());
box?.addEventListener('click', event => event.target === box && box.close());
