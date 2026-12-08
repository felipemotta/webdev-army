const menu = document.querySelector('.menu');
const nav = document.querySelector('#nav');
if (menu && nav) {
  function closeMenu() { nav.classList.remove('open'); menu.setAttribute('aria-expanded', 'false'); }
  document.documentElement.classList.add('js-nav');
  menu.addEventListener('click', () => { const open = nav.classList.toggle('open'); menu.setAttribute('aria-expanded', String(open)); });
  nav.addEventListener('click', event => { if (event.target.closest('a')) closeMenu(); });
  document.addEventListener('keydown', event => { if (event.key === 'Escape' && nav.classList.contains('open')) { closeMenu(); menu.focus(); } });
}
if (!matchMedia('(prefers-reduced-motion: reduce)').matches && 'IntersectionObserver' in window) {
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) if (entry.isIntersecting) {
      entry.target.animate?.([{opacity:.65,transform:'translateY(10px)'},{opacity:1,transform:'none'}], {duration:420,easing:'ease-out'});
      observer.unobserve(entry.target);
    }
  }, {threshold:.08});
  document.querySelectorAll('.reveal').forEach(el => observer.observe(el));
}
