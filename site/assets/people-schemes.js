(() => {
  const dialog = document.querySelector('.people-scheme-dialog');
  if (!dialog || typeof dialog.showModal !== 'function') return;

  const heading = dialog.querySelector('h2');
  const viewer = dialog.querySelector('.people-scheme-view');
  let opener;

  for (const link of document.querySelectorAll('.people-scheme-preview')) {
    link.setAttribute('aria-haspopup', 'dialog');
    link.setAttribute('aria-controls', dialog.id);
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;

      event.preventDefault();
      opener = link;
      heading.textContent = link.dataset.title;
      const image = link.querySelector('img').cloneNode();
      image.removeAttribute('loading');
      viewer.replaceChildren(image);
      dialog.showModal();
      viewer.scrollTo(0, 0);
    });
  }

  dialog.addEventListener('close', () => opener.focus({preventScroll: true}));
})();
