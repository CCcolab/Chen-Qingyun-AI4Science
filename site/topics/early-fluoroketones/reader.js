// Preserve existing links from the homepage and other topics.
// The visible :target link is also usable when scripting is unavailable.
if (document.querySelector('.old-links')) {
  function followOriginalLink() {
    const link = document.getElementById(location.hash.slice(1));
    if (link?.dataset.chapter) location.replace(link.dataset.chapter + location.search + location.hash);
  }
  window.addEventListener('hashchange', followOriginalLink);
  followOriginalLink();
}

(() => {
  function revealNote() {
    const target = document.getElementById(location.hash.slice(1));
    if (!target || target.dataset.chapter) return;
    let opened = false;
    for (let p = target.tagName === 'DETAILS' ? target : target.parentElement; p; p = p.parentElement) {
      if (p.tagName === 'DETAILS' && !p.open) {
        p.open = true;
        opened = true;
      }
    }
    if (opened) target.scrollIntoView({ block: 'start' });
  }
  window.addEventListener('hashchange', revealNote);
  revealNote();
})();
(() => {
  const modal = document.getElementById('a01-scheme-modal');
  if (!modal || typeof modal.showModal !== 'function') return;
  const title = document.getElementById('a01-scheme-modal-title');
  const viewport = modal.querySelector('.a01-scheme-dialog-view');
  let opener;

  for (const preview of document.querySelectorAll('.a01-scheme-preview')) {
    preview.setAttribute('aria-haspopup', 'dialog');
    preview.setAttribute('aria-controls', modal.id);
    preview.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      opener = preview;
      title.textContent = preview.dataset.title;
      const image = preview.querySelector('img').cloneNode();
      image.removeAttribute('loading');
      viewport.replaceChildren(image);
      modal.showModal();
      viewport.scrollTo(0, 0);
    });
  }
  // A tap during inertial scrolling can stop the scroll without firing click.
  const closeButton = modal.querySelector('.a01-scheme-close');
  closeButton.addEventListener('click', () => modal.close());
  closeButton.addEventListener('touchend', event => {
    if (event.touches.length || event.changedTouches.length !== 1) return;
    const {clientX, clientY} = event.changedTouches[0];
    if (document.elementFromPoint(clientX, clientY) !== closeButton) return;
    event.preventDefault();
    modal.close();
  }, {passive: false});
  modal.addEventListener('close', () => opener.focus({preventScroll: true}));
})();

// One bibliography for all four chapters. A record can belong to more than one.
(() => {
  const filters = document.getElementById('reference-filters');
  if (!filters) return;
  const controls = [...filters.querySelectorAll('[data-filter]')];
  const entries = [...document.querySelectorAll('.records > li')];
  const count = document.getElementById('filter-count');

  function showReferences() {
    const target = document.getElementById(location.hash.slice(1));
    const filter = target?.dataset.filter || 'all';
    let visible = 0;
    for (const entry of entries) {
      entry.hidden = filter !== 'all' && !entry.dataset.chapters.split(' ').includes(filter);
      if (!entry.hidden) visible++;
    }
    for (const link of controls) {
      if (link.dataset.filter === filter) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    }
    count.textContent = filter === 'all' ? '全部 ' + visible + ' 条资料' : target.textContent + ' · ' + visible + ' 条资料';
    // A link to a source or to an individual page guide must also work
    // after a different chapter was selected in this tab.
    if (target?.closest('.records')) {
      const item = target.matches('span:empty') ? target.closest('li') : target;
      item.scrollIntoView({block: 'start'});
    } else if (target?.dataset.filter) filters.scrollIntoView({block: 'start'});
  }

  filters.hidden = false;
  window.addEventListener('hashchange', showReferences);
  showReferences();
})();

// A chapter alias replaces the old overview URL. When it was opened directly
// from the research map, go back to its saved viewport, zoom and focus.
for (const link of document.querySelectorAll('a[href="../../index.html#line-a01"],a[href="../../index.html#achievement-lines-preview"]')) {
  link.addEventListener('click', event => {
    if (event.defaultPrevented || event.button || event.ctrlKey || event.metaKey ||
        event.shiftKey || event.altKey || !window.navigation?.currentEntry) return;
    const previous = navigation.entries()[navigation.currentEntry.index - 1];
    const map = previous?.getState()?.mapView;
    if (!map?.href || !previous.url) return;
    const original = new URL(map.href, previous.url);
    const overview = new URL('index.html', location.href);
    if (original.pathname !== overview.pathname || original.hash !== location.hash ||
        new URL('index.html', previous.url).pathname !== new URL(link.href).pathname) return;
    event.preventDefault();
    history.back();
  });
}
