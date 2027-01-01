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
  const modal = document.getElementById('a05-scheme-modal');
  if (!modal || typeof modal.showModal !== 'function') return;
  const view = modal.querySelector('.a05-scheme-dialog-view');
  const reset = modal.querySelector('[data-zoom="0"]');
  const close = modal.querySelector('.a05-scheme-close');
  let opener, image, scale, drag;
  function resize(next, x = view.clientWidth / 2, y = view.clientHeight / 2) {
    const rect = image.getBoundingClientRect();
    const left = (x + view.getBoundingClientRect().left - rect.left) / rect.width;
    const top = (y + view.getBoundingClientRect().top - rect.top) / rect.height;
    scale = Math.min(3, Math.max(.5, next));
    image.style.width = image.getAttribute('width') * scale + 'px';
    view.scrollTo(left * image.offsetWidth - x, top * image.offsetHeight - y);
    reset.textContent = Math.round(scale * 100) + '%';
    modal.querySelector('[data-zoom="-1"]').disabled = scale <= .5;
    modal.querySelector('[data-zoom="1"]').disabled = scale >= 3;
  }
  for (const preview of document.querySelectorAll('.a05-scheme-preview')) {
    preview.setAttribute('aria-haspopup', 'dialog');
    preview.setAttribute('aria-controls', modal.id);
    preview.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      opener = preview;
      document.getElementById('a05-scheme-modal-title').textContent = preview.dataset.title;
      image = preview.querySelector('img').cloneNode();
      image.draggable = false;
      view.replaceChildren(image);
      modal.showModal();
      resize(1);
      const pan = preview.querySelector('.a05-scheme-pan');
      view.scrollTo(pan.scrollLeft * image.offsetWidth / pan.scrollWidth, 0);
      view.focus({preventScroll: true});
    });
  }
  for (const btn of modal.querySelectorAll('[data-zoom]')) {
    const step = Number(btn.dataset.zoom);
    btn.addEventListener('click', () => resize(step ? scale * 1.25 ** step : 1));
  }
  view.addEventListener('wheel', event => {
    if (!event.deltaY || event.ctrlKey || event.shiftKey) return;
    event.preventDefault();
    const box = view.getBoundingClientRect();
    resize(scale * 1.15 ** -Math.sign(event.deltaY), event.clientX - box.left, event.clientY - box.top);
  }, {passive: false});
  // Keep native touch panning and momentum on small screens.
  view.addEventListener('pointerdown', event => {
    if (event.pointerType !== 'mouse' || event.button || event.target !== image) return;
    view.setPointerCapture(event.pointerId);
    drag = {x: event.clientX + view.scrollLeft, y: event.clientY + view.scrollTop};
  });
  view.addEventListener('pointermove', event => {
    if (drag && view.hasPointerCapture(event.pointerId)) {
      view.scrollTo(drag.x - event.clientX, drag.y - event.clientY);
    }
  });
  view.addEventListener('lostpointercapture', () => { drag = null; });
  close.addEventListener('click', () => modal.close());
  close.addEventListener('touchend', event => {
    if (event.touches.length || event.changedTouches.length !== 1) return;
    const {clientX, clientY} = event.changedTouches[0];
    if (document.elementFromPoint(clientX, clientY) !== close) return;
    event.preventDefault();
    modal.close();
  }, {passive: false});
  modal.addEventListener('click', event => {
    if (event.target !== modal) return;
    const box = modal.getBoundingClientRect();
    if (event.clientX < box.left || event.clientY < box.top ||
        event.clientX > box.right || event.clientY > box.bottom) modal.close();
  });
  modal.addEventListener('close', () => opener.focus({preventScroll: true}));
})();

// Read the published rows so the table, calculation and comparison agree.
(() => {
  const byId = id => document.getElementById(id);
  const rows = id => Array.from(byId(id).closest('table').tBodies[0].rows,
    row => Array.from(row.cells, cell => cell.textContent.trim()));
  function activate(widget, update) {
    widget.addEventListener('change', update);
    window.addEventListener('pageshow', update);
    widget.hidden = false;
    update();
  }
  const calculator = byId('yield-widget');
  if (calculator) {
    const trials = rows('trial-data');
    const grams = value => String(Number(value.toFixed(3)));
    activate(calculator, () => {
      const [name, temp, time, mass, purity, remaining, reported] = trials[byId('trial').value];
      const product = mass * purity / 100;
      const recovered = mass * remaining / 100;
      const deduct = byId('basis').value === 'used';
      const feed = deduct ? 100 - recovered : 100;
      const percent = (product / 102.03) / (feed / 118.49) * 100;
      byId('trial-detail').textContent = '例' + name + '（' + temp + ' ℃，' + time + ' h）收集粗品 ' +
        mass + ' g，估计含产物 ' + grams(product) + ' g、未反应原料 ' + grams(recovered) + ' g。';
      byId('yield-name').textContent = deduct ? '扣除回收量估算' : '按全部投料估算';
      byId('estimate').textContent = percent.toFixed(1) + '%';
      byId('reported').textContent = reported + '%';
      byId('balance').textContent = '(' + grams(product) + ' ÷ 102.03) ÷ (' + grams(feed) +
        ' ÷ 118.49) × 100% ≈ ' + percent.toFixed(1) + '%';
      byId('yield-explain').textContent = deduct ?
        '从 100 g 投料中扣除估计回收的 ' + grams(recovered) + ' g，按净耗原料 ' + grams(feed) + ' g 折算。' :
        '以投入的全部 100 g 原料折算，未反应的部分也计入分母。';
    });
  }
  const comparison = byId('oil-widget');
  if (comparison) {
    const oils = rows('oil-data');
    const bars = comparison.querySelectorAll('.bar-row');
    activate(comparison, () => {
      const col = comparison.querySelector('input[name=temp]:checked').value;
      const samples = ['oil-a', 'oil-b'].map(id => oils[byId(id).value]);
      const values = samples.map(row => Number(row[col]));
      byId('oil-label').textContent = (col === '1' ? '40' : '100') + ' ℃ 运动黏度（mm²/s，0–10）';
      bars.forEach((bar, index) => {
        bar.querySelector('b').textContent = samples[index][0];
        bar.querySelector('span').style.width = values[index] * 10 + '%';
        bar.querySelector('strong').textContent = values[index].toFixed(2);
      });
      const diff = values[0] - values[1];
      const high = diff > 0 ? 0 : 1;
      byId('oil-result').textContent = diff === 0 ? '同一样品在同一温度下，差值为 0.00 mm²/s。' :
        samples[high][0] + '比' + samples[1 - high][0] + '的运动黏度高 ' + Math.abs(diff).toFixed(2) + ' mm²/s。';
    });
  }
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

// Return to the saved position and zoom of the originating map, including
// when a legacy URL has been replaced by a chapter URL.
for (const link of document.querySelectorAll('a[href="../../index.html#line-a05"],a[href="../../index.html#achievement-lines-preview"]')) {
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

// Restore open notes and horizontally scrolled content on a full history reload.
(() => {
  const notes = [...document.querySelectorAll('main details')];
  const pans = [...document.querySelectorAll('.a05-table, .a05-scheme-pan')];
  const links = [...document.querySelectorAll('main a[href]')];
  document.addEventListener('click', event => {
    const link = event.target.closest('a[href]');
    if (!link || event.defaultPrevented || event.button || event.ctrlKey || event.metaKey ||
        event.shiftKey || event.altKey || link.target === '_blank' || link.pathname === location.pathname) return;
    const position = {
      url: location.href, top: scrollY, focus: links.indexOf(link),
      notes: notes.map(note => note.open), pans: pans.map(pan => pan.scrollLeft)
    };
    history.replaceState({...history.state, a05Reading: position}, '');
  });
  window.addEventListener('pageshow', event => {
    const saved = history.state?.a05Reading;
    if (event.persisted || saved?.url !== location.href ||
        performance.getEntriesByType('navigation')[0]?.type !== 'back_forward') return;
    notes.forEach((note, i) => { note.open = saved.notes[i]; });
    requestAnimationFrame(() => {
      pans.forEach((pan, i) => { pan.scrollLeft = saved.pans[i]; });
      links[saved.focus]?.focus({preventScroll: true});
      window.scrollTo({top: saved.top, behavior: 'instant'});
    });
  });
})();
