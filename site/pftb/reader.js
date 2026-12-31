// Preserve existing links from the homepage and other topics.
// The visible :target link is also usable when scripting is unavailable.
if (document.querySelector('.old-links')) {
  function followOriginalLink() {
    const link = document.getElementById(location.hash.slice(1));
    if (link?.dataset.route) location.replace(link.dataset.route + location.search + location.hash);
  }
  window.addEventListener('hashchange', followOriginalLink);
  followOriginalLink();
}

(() => {
  function revealNote() {
    const target = document.getElementById(location.hash.slice(1));
    if (!target || target.dataset.route) return;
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
  const modal = document.getElementById('a03-scheme-modal');
  if (!modal || typeof modal.showModal !== 'function') return;
  const title = document.getElementById('a03-scheme-modal-title');
  const viewport = modal.querySelector('.a03-scheme-dialog-view');
  let opener;

  for (const preview of document.querySelectorAll('.a03-scheme-preview')) {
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
  const closeButton = modal.querySelector('.a03-scheme-close');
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

  const query = document.getElementById('ref-query');
  const normalize = value => value.normalize('NFKC').toLowerCase().trim();
  const texts = entries.map(entry => normalize(entry.textContent));

  function showReferences(typing = false) {
    const target = document.getElementById(location.hash.slice(1));
    const filter = target?.dataset.filter || 'all';
    if (!typing && (target?.closest('.records') || target?.dataset.filter === 'all')) {
      query.value = '';
    }
    const terms = normalize(query.value).split(/\s+/);
    let visible = 0;
    for (const [index, entry] of entries.entries()) {
      const inGroup = filter === 'all' || entry.dataset.chapters.split(' ').includes(filter);
      entry.hidden = !inGroup || !terms.every(term => texts[index].includes(term));
      if (!entry.hidden) visible++;
    }
    for (const link of controls) {
      if (link.dataset.filter === filter) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    }
    const group = filter === 'all' ? '全部' : target.textContent;
    count.textContent = group + (terms[0] ? ' · 匹配 ' : ' · ') + visible + ' 条资料';
    if (typing) return;
    // A link to a source or to an individual page guide must also work
    // after a different chapter was selected in this tab.
    if (target?.closest('.records')) {
      const item = target.matches('span:empty') ? target.closest('li') : target;
      item.scrollIntoView({block: 'start'});
    } else if (target?.dataset.filter) filters.scrollIntoView({block: 'start'});
  }

  filters.hidden = false;
  query.parentElement.hidden = false;
  query.addEventListener('input', () => showReferences(true));
  filters.addEventListener('click', event => {
    const link = event.target.closest('[data-filter]');
    if (link?.hash === location.hash) showReferences();
  });
  window.addEventListener('hashchange', () => showReferences());
  showReferences();
})();

// Return to the saved position and zoom of the originating map, including
// when a legacy URL has been replaced by a chapter URL.
for (const link of document.querySelectorAll('a[href="../index.html#line-a03"],a[href="../index.html#achievement-lines-preview"]')) {
  link.addEventListener('click', event => {
    if (event.defaultPrevented || event.button || event.ctrlKey || event.metaKey ||
        event.shiftKey || event.altKey || !window.navigation?.currentEntry) return;
    const previous = navigation.entries()[navigation.currentEntry.index - 1];
    if (!previous?.url) return;
    const map = previous.getState()?.mapView;
    if (!map?.href) return;
    const original = new URL(map.href, previous.url);
    const home = new URL(previous.url);
    if (new URL('index.html',home).pathname !== new URL(link.href).pathname ||
        original.pathname !== new URL('index.html',location.href).pathname ||
        original.hash !== location.hash) return;
    event.preventDefault();
    history.back();
  });
}
