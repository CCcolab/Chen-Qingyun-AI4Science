(() => {
  // Use the transcribed table as the single input for both comparisons.
  const section = document.getElementById('ai-a03');
  const controls = section.querySelector('.controls');
  const pairs = {ethanol: [0, 1], ether: [0, 2], switch: [2, 1]};
  const peaks = [...document.querySelectorAll('#a03-shift-results tbody tr')].map(row =>
    [...row.querySelectorAll('td')].slice(0, 3).map(cell => Number(cell.textContent))
  );
  function render() {
    const solvent = controls.querySelector('[data-solvent][aria-pressed=true]');
    const waveNumber = controls.querySelector('[data-scale=wn]').getAttribute('aria-pressed') === 'true';
    const unit = waveNumber ? 'cm⁻¹' : 'nm';
    const [from, to] = pairs[solvent.dataset.solvent];
    document.getElementById('chart-title').textContent = solvent.textContent + '的蓝移量（' + unit + '）';
    section.querySelectorAll('.shift-row').forEach(row => {
      const peak = peaks[Number(row.dataset.compound)];
      const h = peak[from], b = peak[to];
      const delta = waveNumber ? 1e7 * (1/b - 1/h) : h - b;
      const result = delta.toFixed(waveNumber ? 3 : 1);
      row.querySelector('.shift-value').textContent = result;
      row.querySelector('small').textContent = h.toFixed(1) + ' → ' + b.toFixed(1) + ' nm';
      row.querySelector('i').style.width = 100 * delta / (waveNumber ? 4000 : 30) + '%';
      if (row.dataset.compound === '2') {
        const calculation = waveNumber
          ? '10⁷ × (1/' + b.toFixed(1) + ' − 1/' + h.toFixed(1) + ') ≈ '
          : h.toFixed(1) + ' − ' + b.toFixed(1) + ' = ';
        document.getElementById('formula').textContent = calculation + result + ' ' + unit;
      }
    });
  }
  controls.addEventListener('click', event => {
    const button = event.target.closest('button');
    if (!button) return;
    button.parentElement.querySelectorAll('button').forEach(el => el.setAttribute('aria-pressed', String(el === button)));
    render();
  });
  render();
  controls.hidden = false;
})();
