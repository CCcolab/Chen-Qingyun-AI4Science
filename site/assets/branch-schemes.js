(() => {
  const links = document.querySelectorAll('.branch-zoom');
  if (!links.length || typeof HTMLDialogElement === 'undefined') return;

  const viewer = document.createElement('dialog');
  viewer.className = 'branch-dialog';
  viewer.setAttribute('aria-labelledby', 'branch-title');
  viewer.innerHTML = `
    <div class="branch-tools">
      <strong id="branch-title"></strong>
      <button type="button" data-zoom="-1" aria-label="缩小图解">−</button>
      <output aria-label="缩放比例"></output>
      <button type="button" data-zoom="1" aria-label="放大图解">＋</button>
      <button type="button" data-fit>适宽</button>
      <button type="button" data-close autofocus>关闭</button>
    </div>
    <div class="branch-scroll" tabindex="0" role="region" aria-label="放大图解，可上下左右滚动"><img alt=""></div>
    <div class="branch-hint">滑动或用方向键移动图解，选择“适宽”查看全图</div>`;
  document.body.append(viewer);
  const panel = viewer.querySelector('.branch-scroll');
  const art = panel.querySelector('img');
  const smaller = viewer.querySelector('[data-zoom="-1"]');
  const bigger = viewer.querySelector('[data-zoom="1"]');
  const original = 1120;
  let opener;

  function scale(width, reset = false) {
    const x = (panel.scrollLeft + panel.clientWidth / 2) / (art.clientWidth || 1);
    const y = (panel.scrollTop + panel.clientHeight / 2) / (art.clientHeight || 1);
    const min = panel.clientWidth;
    const max = Math.max(3 * original, min * 2);
    art.style.width = Math.round(Math.max(min, Math.min(width, max))) + 'px';
    panel.scrollLeft = reset ? 0 : x * art.clientWidth - panel.clientWidth / 2;
    panel.scrollTop = reset ? 0 : y * art.clientHeight - panel.clientHeight / 2;
    smaller.disabled = art.clientWidth <= min;
    bigger.disabled = art.clientWidth >= max;
    viewer.querySelector('output').value = Math.round(100 * art.clientWidth / original) + '%';
  }

  for (const link of links) {
    link.setAttribute('aria-haspopup', 'dialog');
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      opener = link;
      const fig = link.closest('figure');
      viewer.querySelector('strong').textContent = fig.querySelector('strong').textContent;
      art.alt = fig.querySelector('img').alt;
      art.src = link.href;
      viewer.showModal();
      scale(Math.max(original * 1.2, panel.clientWidth * 1.15), true);
      panel.focus({preventScroll:true});
    });
  }
  bigger.addEventListener('click', () => scale(art.clientWidth * 1.25));
  smaller.addEventListener('click', () => scale(art.clientWidth / 1.25));
  viewer.querySelector('[data-fit]').addEventListener('click', () => scale(panel.clientWidth, true));
  viewer.querySelector('[data-close]').addEventListener('click', () => viewer.close());
  viewer.addEventListener('click', e => { if (e.target === viewer) viewer.close(); });
  viewer.addEventListener('close', () => opener?.focus({preventScroll:true}));
  window.addEventListener('resize', () => { if (viewer.open) scale(art.clientWidth); });
})();
