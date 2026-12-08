const story = document.querySelector('.story');
const stage = document.querySelector('.stage');
const visual = document.querySelector('.stage-inner');
const progressLabel = document.querySelector('#progress');
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const shortLandscape = matchMedia('(max-height: 520px) and (orientation: landscape)');
let frame = 0;
function draw() {
  frame = 0;
  if (reduced.matches || shortLandscape.matches) {
    for (const key of ['--rotation','--scale','--lift','--halo']) visual.style.removeProperty(key);
    progressLabel.textContent = 'STATIC'; return;
  }
  const bounds = story.getBoundingClientRect();
  const top = parseFloat(getComputedStyle(stage).top) || 0;
  if (bounds.bottom < top || bounds.top > innerHeight) return;
  const range = Math.max(1, bounds.height - stage.offsetHeight);
  const p = Math.max(0, Math.min(1, (top - bounds.top) / range));
  visual.style.setProperty('--rotation', `${-12 + p*32}deg`);
  visual.style.setProperty('--scale', `${.86 + Math.sin(p*Math.PI)*.34}`);
  visual.style.setProperty('--lift', `${Math.sin(p*Math.PI)*-14}px`);
  visual.style.setProperty('--halo', `${1+p*.3}`);
  progressLabel.textContent = `0${Math.min(3, Math.floor(p*3)+1)} / 03`;
}
function schedule(){if (!frame) frame=requestAnimationFrame(draw);}
addEventListener('scroll',schedule,{passive:true});addEventListener('resize',schedule);reduced.addEventListener('change',schedule);shortLandscape.addEventListener('change',schedule);schedule();
