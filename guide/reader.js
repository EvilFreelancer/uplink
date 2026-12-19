const header = document.querySelector('.reader-bar');
const menu = header.querySelector('.menu-button');
menu.hidden = false;
function setMenu(open) {
  menu.setAttribute('aria-expanded', String(open));
  header.classList.toggle('expanded', open);
}
menu.addEventListener('click', () => setMenu(!header.classList.contains('expanded')));
document.addEventListener('click', event => {
  if (!menu.contains(event.target)) setMenu(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && header.classList.contains('expanded')) {
    setMenu(false);
    menu.focus();
  }
});
function revealSource() {
  const panel = document.getElementById(location.hash.slice(1));
  if (panel?.matches('details.evidence')) panel.open = true;
}
window.addEventListener('hashchange', revealSource);
revealSource();
