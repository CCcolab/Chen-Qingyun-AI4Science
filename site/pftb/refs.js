// Build these controls before reader.js positions a deep-linked record.
for (const item of document.querySelectorAll('.records > li')) {
  const citation = item.querySelector('.bibliography');
  const button = document.createElement('button');
  button.type = 'button';
  button.className = 'copy-citation';
  button.textContent = '复制书目';
  button.setAttribute('aria-label', '复制书目 · ' + item.querySelector('h2').textContent);
  const message = document.createElement('span');
  message.setAttribute('role', 'status');
  item.querySelector('.source-links').append(button, message);

  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(citation.textContent);
      message.textContent = '书目已复制';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(citation);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      message.textContent = '已选中书目，请手动复制';
    }
  });
}
