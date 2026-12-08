const items = [["M01", "Lighting", "Halo lamp", "#b6794f"], ["M02", "Objects", "Contour bowl", "#809477"], ["M03", "Textiles", "Woven throw", "#9a7566"], ["M04", "Lighting", "Dune lamp", "#c3a46e"], ["M05", "Objects", "Pebble vase", "#74929a"], ["M06", "Textiles", "Linen cushion", "#a38b76"], ["M07", "Lighting", "Orbit lamp", "#746c99"], ["M08", "Objects", "Still tray", "#a68d55"], ["M09", "Textiles", "Ridge blanket", "#597d70"], ["M10", "Objects", "Loop vessel", "#a36c55"], ["M11", "Lighting", "Dawn lamp", "#7f8a68"], ["M12", "Textiles", "Soft grid", "#977e9d"], ["M13", "Objects", "Fold dish", "#9b8672"], ["M14", "Lighting", "Sol lamp", "#bd9053"], ["M15", "Textiles", "Coast cloth", "#698996"]];
const grid = document.querySelector('#items'); const pagination = document.querySelector('#pages'); const query = document.querySelector('#search'); const status = document.querySelector('#status'); const filters = document.querySelector('#filters'); const pageSize = 6;
let category='All', page=1;
const finePointer = matchMedia('(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)');
function attachHologram(card) {
  const reset = () => { card.style.removeProperty('--rx'); card.style.removeProperty('--ry'); card.style.removeProperty('--px'); card.style.removeProperty('--py'); card.classList.remove('active-holo'); };
  let rect;
  card.addEventListener('pointerenter', () => { if (finePointer.matches) rect = card.getBoundingClientRect(); });
  card.addEventListener('pointermove', event => {
    if (!finePointer.matches || event.pointerType === 'touch') return reset();
    rect ||= card.getBoundingClientRect();
    const clamp = n => Math.min(1, Math.max(0, n));
    const x = clamp((event.clientX - rect.left) / rect.width), y = clamp((event.clientY - rect.top) / rect.height);
    card.style.setProperty('--rx', `${(0.5-y)*12}deg`); card.style.setProperty('--ry', `${(x-0.5)*12}deg`);
    card.style.setProperty('--px', `${x*100}%`); card.style.setProperty('--py', `${y*100}%`); card.classList.add('active-holo');
  });
  card.addEventListener('pointerleave', () => { rect = undefined; reset(); });
  card.addEventListener('pointercancel', reset);
}

function filtered(){return items.filter(item=>(category==='All'||item[1]===category)&&item[2].toLowerCase().includes(query.value.trim().toLowerCase()));}
function button(label, handler){const el=document.createElement('button');el.type='button';el.textContent=label;el.addEventListener('click',handler);return el;}
function render(){grid.getAnimations?.().forEach(animation=>animation.cancel());const matches=filtered();const count=Math.max(1,Math.ceil(matches.length/pageSize));page=Math.min(page,count);grid.replaceChildren();pagination.replaceChildren();const start=(page-1)*pageSize;for(const item of matches.slice(start,start+pageSize)){const article=document.createElement('article');article.className='card holo-card';const art=document.createElement('div');art.className='art';art.style.setProperty('--art',item[3]);art.setAttribute('aria-hidden','true');const meta=document.createElement('p');meta.className='meta';meta.textContent=item[1]+' / '+item[0];const title=document.createElement('h3');title.textContent=item[2];article.append(art,meta,title);grid.append(article); attachHologram(article);}status.textContent=matches.length?`${start+1}–${Math.min(start+pageSize,matches.length)} of ${matches.length} objects`:'No objects match. Try another search.';
function selectPage(n){page=n;render();pagination.querySelector('[aria-current=page]')?.focus();if(!matchMedia('(prefers-reduced-motion: reduce)').matches)grid.animate?.([{opacity:.55,transform:'translateY(7px)'},{opacity:1,transform:'none'}],{duration:240,easing:'ease-out'});}const prev=button('Previous',()=>selectPage(page-1));prev.disabled=page===1;pagination.append(prev);for(let n=1;n<=count;n++){const el=button(String(n),()=>selectPage(n));el.setAttribute('aria-label',`Page ${n}`);if(n===page)el.setAttribute('aria-current','page');pagination.append(el);}const next=button('Next',()=>selectPage(page+1));next.disabled=page===count;pagination.append(next);}
for(const name of ['All','Lighting','Objects','Textiles']){const el=button(name,()=>{category=name;page=1;for(const btn of filters.querySelectorAll('button'))btn.setAttribute('aria-pressed',String(btn.textContent===category));render();});el.setAttribute('aria-pressed',String(name===category));filters.append(el);}query.addEventListener('input',()=>{page=1;render();});render();
