// Preserve the clicked reading position without changing legacy URLs or diagram history.
(() => {
  const byId = id => document.getElementById(id);
  const list = document.querySelector('ol.records');
  const scope = byId('source-scope');
  const query = byId('source-query');
  const local = byId('line-query');
  const stateKey = 'cqReading';
  const menus = ['#dir-to-heritage', '#a03-anion-salts a', '#a05-oil-outlook a', '#sheldon-crimmin-2022 a', '#wang-pftb-2021 a', '#wei-pftb-2022 a', '#warsame-2026 a','#topic-lines a[id]', '[data-topic-crosslink]', '#line-reading a', '#line-results a',
    '#line-companions a', '#research-lines a', '#guide-reception', '.line-connections a', '#guide-impact', '#line-impact', '#home-reference-topics-title + ul a'];
  const clean = s => {
    try { s = decodeURIComponent(s); } catch { /* Keep literal percent signs. */ }
    return s.normalize('NFKC').toLowerCase().replace(/[‐‑‒–—−]/g, '-').replace(/\s+/g,' ').trim();
  };
  const terms = value => clean(value).replace(/(?:https?:\/\/)?(?:dx\.)?doi\.org\/|doi\s*[:：]\s*/g,'')
    .replace(/(?:https?:\/\/)?pubs\.rsc\.org\/[^\s?#]*?\/([a-z]\d[a-z]{2}\d{5}[a-z])\b/g,'$1')
    .replace(/(10\.\d{4,9}\/[^\s?#]+)[?#]\S*/g,'$1').replace(/[.,;。]+$/,'').trim().split(/\s+/).filter(Boolean);
  const match = (hay, word) => hay.includes(word) ||
    (word.startsWith('10.1039/') && hay.includes(word.slice(8))) ||
    (/[\u3400-\u9fff]/.test(word) && hay.replace(/\s+/g,'').includes(word));
  const el = (tag, label) => {
    const node = document.createElement(tag);
    if (label) node.textContent = label;
    return node;
  };
  const onClick = e => {
    if (e.defaultPrevented || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
    const a = e.target.closest('a[href]');
    if (!a || a.target === '_blank' || a.origin !== location.origin) return;
    if (!a.matches(menus.join(',')) || a.id==='line-find') {
      if (history.state?.[stateKey]) {
        const rest={...history.state};
        delete rest[stateKey];
        history.replaceState(rest,'');
      }
      return;
    }
    const memo = {href:a.getAttribute('href'), id:a.id, y:scrollY, w:innerWidth,
      query:query?.value, scope:scope?.value, limit:shown, linkIndex:[...document.links].indexOf(a), target:a.href, source:location.href};
    const {lineView, ...rest} = history.state || {};
    history.replaceState({...rest,[stateKey]:memo}, '');
    if (a.closest('#line-results')) {
      try { sessionStorage.setItem('cqResult', JSON.stringify(memo)); } catch {}
    }
  };
  document.addEventListener('click', onClick);

  let shown = 12;
  const results = byId('line-results');
  if (scope && window.cqLiterature) {
    const {lines,dirs,records} = window.cqLiterature;
    const names = ['双酚 AF','含氟单体','全氟叔丁基','F-53','制冷剂','陈试剂','单电子转移','氟烷基卟啉'];
    const aliases = ['六氟丙酮 HFA BPAF','氟油 HFP VDF','PFtB perfluoro-tert-butyl','上海氟化学','冷冻机油','MFSDA TFDA','SET C–Cl 键活化','异卟啉'];
    lines.forEach((title,i) => scope.add(new Option(title,String(i))));
    const work = new Map();
    for (const [i,id,title,excerpt,text,identity] of records) {
      const key = identity || i + '/' + id;
      if (!work.has(key)) work.set(key,[]);
      const oldName = /化学学报|Acta Chimica Sinica/i.test(text) ? ' 化学学报 Acta Chimica Sinica Hua Hsueh Hsueh Pao Huaxue Xuebao' : '';
      work.get(key).push({i,id,title,excerpt,hay:clean([text,lines[i],aliases[i],oldName].join(' '))});
    }
    const more = byId('line-more');
    const box = byId('line-catalog');
    let matches = [];
    function draw(start) {
      if (!start) results.replaceChildren();
      for (const rows of matches.slice(start,shown)) {
        const first = rows[0], li = el('li');
        if (first.title) li.append(el('strong',first.title));
        li.append(el('p',first.excerpt));
        const refs = el('div');
        for (const {i,id} of rows) {
          const a = el('a',names[i] + ' · 查看资料');
          const sameLine = rows.filter(r => i===r.i);
          if (sameLine.length>1) a.textContent += ' ' + (sameLine.findIndex(r => r.id===id)+1);
          a.href = dirs[i] + '/references.html#' + id;
          a.id = 'entry-' + i + '-' + id;
          refs.append(a);
        }
        li.append(refs);
        results.append(li);
      }
      more.hidden = shown >= matches.length;
      more.textContent = '继续显示（还有 ' + Math.max(0,matches.length-shown) + ' 组）';
    }
    more.addEventListener('click', () => {
      const start = shown;
      shown += 12;
      draw(start);
      results.children[start]?.querySelector('a')?.focus();
    });
    window.cqLineSearch = (limit=12) => {
      const active = scope.value !== 'featured';
      box.hidden = !active;
      byId('source-quick-filters').hidden = active;
      if (!active) return false;
      const words = terms(query.value);
      const line = scope.value === 'all' ? -1 : Number(scope.value);
      matches = [];
      let n=0;
      for (const rows of work.values()) {
        const eligible = rows.filter(r => line<0 || r.i===line);
        const found = eligible.find(r => words.every(t => match(r.hay,t)));
        if (!found) continue;
        matches.push([found, ...eligible.filter(r => r !== found)]);
        n+=eligible.length;
      }
      byId('reference-reading').hidden = true;
      const companion = byId('line-companions');
      const linked = clean(companion.textContent + ' ' + companion.dataset.terms);
      companion.hidden = !words.length || ![-1,5,7].includes(line) || !words.every(t => match(linked,t));
      byId('source-empty').hidden = !!matches.length || !companion.hidden;
      const count = byId('source-count');
      count.hidden = false;
      count.textContent = '找到 ' + matches.length + ' 组资料，含 ' + n + ' 条专题记录' + (companion.hidden ? '' : '，另有小环研究的关联题录');
      shown = limit;
      draw(0);
      return true;
    };
    scope.hidden = false;
    byId('line-find').addEventListener('click', () => {
      scope.value='all';
      query.dispatchEvent(new Event('input'));
      query.focus({preventScroll:true});
    });
  }

  // Chapter filters and the text query are cumulative. A direct citation always wins.
  if (local && list) {
    const counter = byId('filter-count');
    const entries = [...list.children].map(item => {
      const clone = item.cloneNode(true);
      clone.querySelectorAll('details, .tfda-access, .app-access, .source-links, .a07-backlink, .a06-backlink').forEach(n=>n.remove());
      const links = [...item.querySelectorAll('a[href^="http"]')].map(a=>a.href);
      const lead = clone.querySelector('p')?.textContent;
      clone.querySelectorAll('p, :scope > strong:first-child').forEach(n => n.remove());
      const text = (clone.textContent.trim() || lead || '').replace(/\s+/g,' ').trim()
        .split(/(?<=。)(?:第\s*\d+\s*页|ACS 全文可能|开放全文第|第\s*\d+\s*卷第\s*\d+\s*期的|美国环保署|原刊 DOI|下载 ACS|另见 |ACS 正文|PubMed |全文链接|期刊 DOI|附录二|回看|Crossref |阅读原文)/)[0];
      const doi = text.match(/\b10\.\d{4,9}\/[-.()\w/:]+/i)?.[0]?.replace(/\.$/,'');
      const url = doi ? 'https://doi.org/'+doi : links.find(x=>x.includes('doi.org/')) || links[0] || location.href.split('#')[0]+'#'+item.id;
      const citation = (text || item.textContent.trim()) + '\n' + url;
      const b = el('button','复制书目');
      b.type='button';
      b.className='cite-copy';
      const status=el('span');
      status.setAttribute('role','status');
      b.addEventListener('click',async()=>{
        try {
          await navigator.clipboard.writeText(citation);
          status.textContent='已复制';
        } catch {
          const field=el('textarea');
          field.readOnly=true;
          field.value=citation;
          field.setAttribute('aria-label','可手动复制的书目');
          status.replaceChildren(field);
          field.select();
        }
      });
      const row = el('div');
      row.className='cite-action';
      row.append(b,status);
      item.append(row);
      return {item,hay:clean([item.textContent,...links].join(' '))};
    });
    function update(targetChanged=false) {
      const target=byId(location.hash.slice(1));
      const group=target?.dataset.filter || 'all';
      const card=target?.closest('ol.records > li');
      if (targetChanged && card) local.value='';
      const words=terms(local.value);
      let n=0;
      for (const {item,hay} of entries) {
        const included=group==='all' || item.dataset.chapters.split(' ').includes(group);
        item.hidden=!(included && words.every(t=>match(hay,t)));
        if (!item.hidden) n++;
      }
      counter.textContent=(group==='all'?'全部板块':target.textContent)+' · '+n+' 条资料'+(n?'':'，请调整关键词或筛选板块');
      if (targetChanged && card) (target.matches('span:empty')?card:target).scrollIntoView({block:'start'});
    }
    byId('local-literature').hidden=false;
    local.addEventListener('input',()=>update());
    byId('local-clear').addEventListener('click',()=>{local.value='';update();local.focus();});
    window.addEventListener('hashchange',()=>update(true));
    update(true);
  }

  if (list) {
    // Show a return link only on a card reached by a click in the joint index.
    let memo;
    try {
      memo=JSON.parse(sessionStorage.getItem('cqResult'));
      sessionStorage.removeItem('cqResult');
    } catch {}
    const card = byId(location.hash.slice(1));
    if (memo?.target===location.href && card && list.contains(card) &&
        document.referrer===memo.source.split('#')[0]) {
      const a=el('a','← 返回联合检索结果');
      a.className='catalog-return';
      a.href=new URL('index.html#source-index',new URL('../',document.currentScript.src));
      a.addEventListener('click',e=>{
        if (!e.metaKey && !e.ctrlKey && !e.shiftKey && !e.altKey && history.length>1) {
          e.preventDefault();
          history.back();
        }
      });
      card.prepend(a);
      window.addEventListener('hashchange', () => { a.hidden = location.href !== memo.target; });
    }
  }

  function restoreReading() {
    const saved=history.state?.[stateKey];
    if (!saved || saved.source!==location.href) return;
    if (query && scope && saved.scope && saved.scope!=='featured') {
      scope.value=saved.scope;
      query.value=saved.query;
      window.cqLineSearch?.(saved.limit);
    }
    const original=document.links[saved.linkIndex];
    const a=byId(saved.id) || (original?.href===saved.target && original) || [...document.querySelectorAll('a[href]')].find(x=>x.getAttribute('href')===saved.href);
    if (!a) return;
    const details=a.closest('details');
    if (details) details.open=true;
    requestAnimationFrame(()=>requestAnimationFrame(()=>{
      a.focus({preventScroll:true});
      if (innerWidth===saved.w) window.scrollTo({top:saved.y,behavior:'instant'});
      else a.scrollIntoView({block:'center',behavior:'instant'});
    }));
  }
  window.addEventListener('pageshow',event=>{
    if (event.persisted || performance.getEntriesByType('navigation')[0]?.type==='back_forward') restoreReading();
  });
  window.addEventListener('popstate',event=>{
    if (event.state?.[stateKey]?.id === 'dir-to-heritage') restoreReading();
  });
})();
