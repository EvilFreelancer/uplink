const menu = document.querySelector('#menu');
const toggle = document.querySelector('.mobile');
toggle.hidden = false;
function openMenu(open) {
  toggle.setAttribute('aria-expanded', String(open));
  menu.classList.toggle('open', open);
}
toggle.addEventListener('click', () => openMenu(!menu.classList.contains('open')));
document.addEventListener('click', event => {
  if (!toggle.contains(event.target)) openMenu(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.classList.contains('open')) {
    openMenu(false);
    toggle.focus();
  }
});
const filters = document.querySelector('.filters');
filters.hidden = false;
filters.addEventListener('click', event => {
  const selected = event.target.closest('button');
  if (!selected) return;
  for (const button of filters.querySelectorAll('button')) {
    button.setAttribute('aria-pressed', String(button === selected));
  }
  const topic = selected.dataset.show;
  for (const card of document.querySelectorAll('[data-topic]')) {
    card.hidden = topic !== 'all' && card.dataset.topic !== topic;
  }
});

const sourcePanel = document.querySelector('#code');
function showCode() {
  sourcePanel.open = true;
}
function followFragment() {
  if (['#code', '#code-title'].includes(location.hash)) showCode();
}
menu.querySelector('[href="#code"]').addEventListener('click', showCode);
window.addEventListener('hashchange', followFragment);
followFragment();
