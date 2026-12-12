'use strict';
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
function revealSections(){
 if(reduced.matches || !('IntersectionObserver' in window))return;
 const observer=new IntersectionObserver(entries=>entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add('seen');observer.unobserve(entry.target)}}),{threshold:.08});
 document.querySelectorAll('.reveal').forEach(node=>observer.observe(node));
 document.documentElement.classList.add('motion-ready');
}
function setupChoices(){
 document.querySelectorAll('[data-choices]').forEach(group=>{
  const buttons=[...group.querySelectorAll('button[data-choice]')];
  const panels=[...document.querySelectorAll(`[data-group="${group.dataset.choices}"]`)];
  function select(id){buttons.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.choice===id)));panels.forEach(panel=>panel.hidden=panel.dataset.panel!==id)}
  buttons.forEach(button=>button.addEventListener('click',()=>select(button.dataset.choice)));
  if(buttons.length)select(buttons[0].dataset.choice);
 });
}
revealSections();setupChoices();
