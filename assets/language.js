// Keep the anchor when sharing or switching, even when the site runs from disk.
(() => {
  const link = document.querySelector('.languages a');
  const target = new URL(link.href);
  function update() {
    target.hash = location.hash;
    link.href = target.href;
  }
  function followReadingPosition() {
    update();
    const top = document.querySelector('header').getBoundingClientRect().bottom;
    const sections = document.querySelectorAll('main > h2[id], main > details.evidence[open], main > section[id], #code');
    let current;
    for (const section of sections) {
      const rect = section.getBoundingClientRect();
      if (rect.top > top + 60) break;
      if (section.matches('details') && rect.bottom < top) continue;
      current = section;
    }
    if (current) link.hash = current.id;
  }
  window.addEventListener('hashchange', update);
  for (const event of ['click', 'auxclick', 'contextmenu']) {
    link.addEventListener(event, followReadingPosition);
  }
  update();
})();
