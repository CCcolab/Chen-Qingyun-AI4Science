// Preserve existing links from the homepage and other topics.
// The visible :target link is also usable when scripting is unavailable.
if (document.querySelector('.old-links')) {
  function followOriginalLink() {
    const link = document.getElementById(location.hash.slice(1));
    if (link?.dataset.chapter) {
      const url = new URL(link.href);
      url.search = location.search;
      location.replace(url.href);
    }
  }
  window.addEventListener('hashchange', followOriginalLink);
  followOriginalLink();
}

// Draw only the 24-atom macrocycle, using the deposited crystal coordinates
// of 2, 3 and 4 in the 2007 paper (CCDC 635042, 635044, 635043).
(() => {
  const crystal = document.getElementById('a08-crystal-view');
  if (!crystal) return;
  crystal.hidden = false;
  const views=[{"m": 2, "deposit": 635042, "atoms": {"C1": [1.1318, -2.74798, 0.64639], "C2": [1.96522, -2.90324, 1.72734], "C3": [2.97183, -1.85473, 1.6338], "C4": [2.72134, -1.11462, 0.50949], "C5": [3.41075, -0.0, -0.13394], "C6": [2.77903, 1.1682, -0.31285], "C7": [3.24823, 2.34887, -1.05735], "C8": [2.32593, 3.32197, -0.97048], "C9": [1.19017, 2.86398, -0.18746], "C10": [0.05404, 3.48681, 0.13362], "C11": [-1.10498, 2.73091, 0.64896], "C12": [-1.88725, 2.82527, 1.77136], "C13": [-2.85116, 1.8012, 1.66525], "C14": [-2.69214, 1.10262, 0.50935], "C15": [-3.42528, 0.00652, -0.1328], "C16": [-2.81567, -1.18197, -0.31377], "C17": [-3.22762, -2.37521, -1.05923], "C18": [-2.30042, -3.34169, -0.98938], "C19": [-1.19738, -2.85034, -0.18547], "C20": [-0.03951, -3.49333, 0.13312], "N1": [1.58248, -1.66302, -0.0741], "N2": [1.5099, 1.55367, 0.14276], "N3": [-1.60677, 1.70077, -0.09432], "N4": [-1.54213, -1.54489, 0.15398]}, "avg": "1.36", "nh": 4, "ids": {"C2": "C2", "C3": "C3", "C7": "C7", "C8": "C8", "C12": "C12", "C13": "C13", "C17": "C17", "C18": "C18"}}, {"m": 3, "deposit": 635044, "atoms": {"C1": [1.28184, -2.85528, 0.20694], "C2": [2.44984, -3.31453, 0.91865], "C3": [3.36838, -2.35676, 0.91659], "C4": [2.87543, -1.20293, 0.20203], "C5": [3.47062, 0.0, 0.0], "C6": [2.70337, 1.12852, -0.52586], "C7": [2.8235, 1.8748, -1.67516], "C8": [1.81601, 2.86167, -1.67516], "C9": [1.07238, 2.72613, -0.52586], "C10": [-0.07177, 3.46988, 0.0], "C11": [-1.26213, 2.84994, 0.20203], "C12": [-2.42591, 3.31893, 0.91659], "C13": [-3.36448, 2.38078, 0.91865], "C14": [-2.88118, 1.22253, 0.20694], "C15": [-3.47491, 0.0042, -0.0], "C16": [-2.67294, -1.10147, -0.55103], "C17": [-2.70158, -1.74346, -1.76577], "C18": [-1.68722, -2.73705, -1.76577], "C19": [-1.04596, -2.69515, -0.55103], "C20": [0.07606, -3.47408, -0.0], "N1": [1.58044, -1.54474, -0.16486], "N2": [1.62749, 1.6615, 0.15439], "N3": [-1.57709, 1.54816, -0.16486], "N4": [-1.65406, -1.68862, 0.17158]}, "avg": "1.32", "nh": 2, "ids": {"C2": "C2", "C3": "C3", "C7": "C7", "C8": "C7\u2032", "C12": "C3\u2032", "C13": "C2\u2032", "C17": "C10\u2032", "C18": "C10"}}, {"m": 4, "deposit": 635043, "atoms": {"C1": [1.08404, -2.73547, 0.56117], "C2": [1.78568, -2.85776, 1.72279], "C3": [2.777, -1.84279, 1.72567], "C4": [2.67758, -1.12483, 0.56227], "C5": [3.43924, 0.0, -0.00118], "C6": [2.83372, 1.20962, -0.23054], "C7": [3.22468, 2.27245, -1.1392], "C8": [2.28626, 3.2047, -1.14795], "C9": [1.23775, 2.85334, -0.2197], "C10": [0.05094, 3.47274, 0.00118], "C11": [-1.08375, 2.74764, 0.56744], "C12": [-1.86885, 2.92015, 1.70487], "C13": [-2.88175, 1.93733, 1.69479], "C14": [-2.70508, 1.14252, 0.57143], "C15": [-3.44088, 0.00903, -0.00118], "C16": [-2.82351, -1.19866, -0.21214], "C17": [-3.18623, -2.21996, -1.16602], "C18": [-2.25559, -3.16431, -1.18168], "C19": [-1.23682, -2.85269, -0.23857], "C20": [-0.04929, -3.48177, 0.00118], "N1": [1.64838, -1.69157, -0.14652], "N2": [1.61128, 1.62038, 0.34024], "N3": [-1.61081, 1.67484, -0.09098], "N4": [-1.61709, -1.61788, 0.35636]}, "avg": "1.44", "nh": 0, "ids": {"C2": "C2", "C3": "C3", "C7": "C7", "C8": "C8", "C12": "C12", "C13": "C13", "C17": "C17", "C18": "C18"}}],E=[["N1", "C1"], ["N1", "C4"], ["N2", "C9"], ["N2", "C6"], ["N3", "C11"], ["N3", "C14"], ["N4", "C19"], ["N4", "C16"], ["C1", "C2"], ["C1", "C20"], ["C2", "C3"], ["C3", "C4"], ["C4", "C5"], ["C5", "C6"], ["C6", "C7"], ["C7", "C8"], ["C8", "C9"], ["C9", "C10"], ["C10", "C11"], ["C11", "C12"], ["C12", "C13"], ["C13", "C14"], ["C14", "C15"], ["C15", "C16"], ["C16", "C17"], ["C17", "C18"], ["C18", "C19"], ["C19", "C20"]];let iView=0;
  const get=id=>document.getElementById(id), q=(c)=>Array.from(document.querySelectorAll(c))
  const R=Math.PI/180
  function render(){
   const v=views[iView],P=v.atoms
   get('deposit').textContent='CCDC '+v.deposit
   get('stat').textContent='化合物 '+v.m+'  ·  '+v.nh+' 个 N–H  ·  八个 β 碳的平均绝对离面距离 '+v.avg+' Å。'
   get('model').setAttribute('aria-label','化合物 '+v.m+' 的 24 原子大环，平均绝对离面距离 '+v.avg+' Å')
   q('[data-v]').forEach(b=>b.setAttribute('aria-pressed',Number(b.dataset.v)===iView))
   const x=Number(get("inc").value),y=Number(get("az").value)
   get("ix").value=x+'°';get("iy").value=y+'°'
   q('[data-x]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.x==x&&b.dataset.y==y))
   function project([a,b,c]){
     const t=a*Math.cos(y*R)-b*Math.sin(y*R),u=a*Math.sin(y*R)+b*Math.cos(y*R)
     return [t*47,(-u*Math.cos(x*R)+c*Math.sin(x*R))*47,u*Math.sin(x*R)+c*Math.cos(x*R)]
   }
   const points=Object.fromEntries(Object.entries(P).map(([a,b])=>[a,project(b)]))
   const plane=Array.from({length:90},(_,i)=>project([3.85*Math.cos(i*4*R),3.85*Math.sin(i*4*R),0]).slice(0,2).join(',')).join(' ')
   let layers=[], labels=[]
   function line(p1,p2,w,color,dash=''){const len=Math.hypot(p1[0]-p2[0],p1[1]-p2[1]);if(len<14)return;const l=p1,r=p2;const inset=6/len;p1=l.map((t,i)=>t+(r[i]-t)*inset);p2=r.map((t,i)=>t+(l[i]-t)*inset);
     layers.push([(p1[2]+p2[2])/2,'<line x1="'+p1[0]+'" x2="'+p2[0]+'" y1="'+p1[1]+'" y2="'+p2[1]+'" stroke="'+color+'" stroke-width="'+w+'" stroke-dasharray="'+dash+'" stroke-linecap="round"/>'])
   }
   E.forEach(([a,b])=>line(points[a],points[b],4.1,'#304843'))
   for(const [key,[a,b,c]] of Object.entries(points)){
     const isBeta=['C2','C3','C7','C8','C12','C13','C17','C18'].includes(key),N=key[0]=='N',z=P[key][2]
     const fill=N?'#3e62aa':!isBeta?'#455954':z>0?'#097869':'#b26022'
     let r=N?10:isBeta?9:6
     if(isBeta){
       line(points[key],project([P[key][0],P[key][1],0]),1.9,fill,'4 4')
       const d=Math.max(1,Math.hypot(a,b))
       labels.push({key,fill,X:Math.min(205,Math.max(-205,a+25*a/d)),Y:Math.min(207,Math.max(-207,b+26*b/d)),a,b})
     }
     layers.push([c+0.14,'<circle cx="'+a+'" cy="'+b+'" r="'+r+'" fill="'+fill+'" stroke="#fffefa" stroke-width="1.8"><title>'+key+'　'+z.toFixed(3)+' Å</title></circle>'])
   }
   let labelText='', placed=[]
   for(let p of labels){
     let good=Infinity,best;
     for(let j=0;j<6;j++)for(let i=0;i<24;i++){
       const angle=i*15*R,xx=p.a+(28+j*6)*Math.cos(angle),yy=p.b+(24+j*6)*Math.sin(angle)
       if(Math.abs(xx)>208||Math.abs(yy)>208)continue
       let score=Math.hypot(xx-p.X,yy-p.Y)+j*6
       for(let [a,b] of Object.values(points)){if(Math.abs(xx-a)<32&&Math.abs(yy-b)<20)score+=1000}
       for(let [a,b] of placed){if(Math.abs(xx-a)<39&&Math.abs(yy-b)<23)score+=1100}
       if(score<good){good=score;best=[xx,yy]}
     }
     const [xx,yy]=best;placed.push(best)
     labelText+='<path stroke="'+p.fill+'" stroke-width="1" d="M'+p.a+' '+p.b+'L'+xx+' '+yy+'"/><text text-anchor="middle" fill="'+p.fill+'" font-size="17" font-weight="bold" style="paint-order:stroke;stroke:#f5faf7;stroke-width:4" x="'+xx+'" y="'+(yy+6)+'">'+v.ids[p.key]+'</text>'
   }
   get("model").innerHTML='<polygon points="'+plane+'" fill="#4c978226" stroke="#8fb7aa" stroke-dasharray="6 5" stroke-width="1.6"/>'+layers.sort((a,b)=>a[0]-b[0]).map(x=>x[1]).join('')+labelText
  }
  q('[data-x]').forEach(b=>b.onclick=()=>{get("inc").value=b.dataset.x;get("az").value=b.dataset.y;render()})
  q('[data-v]').forEach(b=>b.onclick=()=>{iView=Number(b.dataset.v);render()})
  get("az").oninput=render;get("inc").oninput=render;render()
})();

(() => {
  function revealNote() {
    const target = document.getElementById(location.hash.slice(1));
    const note = target?.closest('details');
    if (note && !note.open) {
      note.open = true;
      target.scrollIntoView({block: 'start'});
    }
  }
  window.addEventListener('hashchange', revealNote);
  revealNote();
})();
(() => {
  const modal = document.getElementById('a08-scheme-modal');
  if (!modal || typeof modal.showModal !== 'function') return;
  const title = document.getElementById('a08-scheme-modal-title');
  const viewport = modal.querySelector('.a08-scheme-dialog-view');
  let opener;

  for (const preview of document.querySelectorAll('.a08-scheme-preview')) {
    preview.setAttribute('aria-haspopup', 'dialog');
    preview.setAttribute('aria-controls', modal.id);
    preview.addEventListener('keydown', event => {
      if (event.altKey || event.metaKey || event.ctrlKey || event.shiftKey) return;
      if (event.key !== 'ArrowRight' && event.key !== 'ArrowLeft') return;
      const pan = preview.querySelector('.a08-scheme-pan');
      if (pan.scrollWidth <= pan.clientWidth) return;
      event.preventDefault();
      pan.scrollBy({left: event.key === 'ArrowRight' ? 150 : -150});
    });
    preview.addEventListener('click', event => {
      if (event.defaultPrevented || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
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
  const closeButton = modal.querySelector('.a08-scheme-close');
  closeButton.addEventListener('touchend', event => {
    if (event.touches.length || event.changedTouches.length !== 1) return;
    const {clientX, clientY} = event.changedTouches[0];
    if (document.elementFromPoint(clientX, clientY) !== closeButton) return;
    event.preventDefault();
    modal.close();
  }, {passive: false});
  modal.addEventListener('close', () => {
    viewport.replaceChildren();
    opener?.focus({preventScroll: true});
  });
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
      const item = target.matches('span:empty') ? target.closest('.records > li') : target;
      item.scrollIntoView({block: 'start'});
    } else if (target?.dataset.filter) filters.scrollIntoView({block: 'start'});
  }

  filters.hidden = false;
  window.addEventListener('hashchange', showReferences);
  showReferences();
})();

// Reuse the preceding map view for direct chapter links and legacy overview
// fragments redirected to a chapter. Independent visits use the normal links.
document.addEventListener('click', event => {
  if (event.defaultPrevented || event.button || event.ctrlKey || event.metaKey ||
      event.altKey || event.shiftKey) return;
  const link = event.target.closest('a');
  const nav = window.navigation;
  if (!link || link.target || !nav?.currentEntry) return;
  if (!['../../index.html#line-a08', '../../index.html#achievement-lines-preview']
        .includes(link.getAttribute('href'))) return;
  const previous = nav.entries()[nav.currentEntry.index - 1];
  const view = previous?.getState()?.mapView;
  if (!previous?.url || !view?.href) return;
  const home = new URL(previous.url);
  // GitHub Pages serves the same map at the project root and at index.html.
  if (view.id !== 'case-porphyrin' || home.origin !== link.origin ||
      (home.pathname !== link.pathname && home.pathname !== new URL('.', link.href).pathname)) return;
  const expected = new URL(view.href, home);
  const legacy = expected.pathname === new URL('index.html', location.href).pathname &&
      expected.origin === location.origin && expected.hash === location.hash;
  if (expected.href === location.href || legacy) {
    event.preventDefault();
    history.back();
  }
});
