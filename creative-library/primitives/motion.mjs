export const clamp = (value, min = 0, max = 1) => Math.max(min, Math.min(max, value));
export function scrollProgress(top, height, stageHeight, inset = 0) {
  return clamp((inset - top) / Math.max(1, height - stageHeight));
}
export function pointerAngles(x, y, bounds, max = 8) {
  if (bounds.width <= 0 || bounds.height <= 0) return [0, 0];
  return [(0.5 - clamp((y - bounds.top) / bounds.height)) * 2 * max,
          (clamp((x - bounds.left) / bounds.width) - 0.5) * 2 * max];
}
function frameScheduler(draw) {
  let frame = null;
  return { schedule() { if (frame === null) frame = requestAnimationFrame(() => { frame = null; draw(); }); },
    cancel() { if (frame !== null) cancelAnimationFrame(frame); frame = null; } };
}
export function mountScrollProgress(section, stage, { inset = 0 } = {}) {
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const draw = () => {
    if (reduced.matches) { stage.style.removeProperty('--progress'); return; }
    const b = section.getBoundingClientRect();
    if (b.bottom < 0 || b.top > innerHeight) return;
    stage.style.setProperty('--progress', String(scrollProgress(b.top, b.height, stage.offsetHeight, inset)));
  };
  const frame = frameScheduler(draw);
  const schedule = () => frame.schedule();
  addEventListener('scroll', schedule, { passive: true });
  addEventListener('resize', schedule); reduced.addEventListener('change', schedule);
  const observer = typeof ResizeObserver === 'function' ? new ResizeObserver(schedule) : null;
  observer?.observe(section); observer?.observe(stage); schedule();
  return () => { frame.cancel(); observer?.disconnect(); removeEventListener('scroll', schedule); removeEventListener('resize', schedule); reduced.removeEventListener('change', schedule); stage.style.removeProperty('--progress'); };
}
export function mountTilt(element, { max = 8 } = {}) {
  const media = matchMedia('(hover: hover) and (pointer: fine) and (prefers-reduced-motion: no-preference)');
  let point = null;
  const reset = () => { point = null; frame.cancel(); element.style.removeProperty('--tilt-x'); element.style.removeProperty('--tilt-y'); };
  const frame = frameScheduler(() => {
    if (!point || !media.matches) return;
    const [x, y] = pointerAngles(point.clientX, point.clientY, element.getBoundingClientRect(), clamp(max, 0, 12));
    element.style.setProperty('--tilt-x', `${x}deg`); element.style.setProperty('--tilt-y', `${y}deg`);
  });
  const move = e => { if (media.matches && e.pointerType !== 'touch') { point = e; frame.schedule(); } };
  element.addEventListener('pointermove', move, { passive: true });
  for (const event of ['pointerleave', 'pointercancel', 'blur']) element.addEventListener(event, reset);
  media.addEventListener('change', reset);
  return () => { reset(); element.removeEventListener('pointermove', move); for (const event of ['pointerleave', 'pointercancel', 'blur']) element.removeEventListener(event, reset); media.removeEventListener('change', reset); };
}
export function mountReveal(elements, { duration = 700 } = {}) {
  const media = matchMedia('(prefers-reduced-motion: reduce)');
  if (!('IntersectionObserver' in window)) return () => {};
  const animations = new Set();
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) if (entry.isIntersecting) {
      observer.unobserve(entry.target);
      if (media.matches || !entry.target.animate) continue;
      const animation = entry.target.animate([{ opacity: .25, transform: 'translateY(16px)' }, { opacity: 1, transform: 'none' }], { duration, easing: 'cubic-bezier(.2,.8,.2,1)' });
      animations.add(animation); animation.finished.catch(() => {}).finally(() => animations.delete(animation));
    }
  }, { threshold: .15 });
  const cancel = () => { for (const animation of animations) animation.cancel(); animations.clear(); };
  media.addEventListener('change', cancel);
  for (const element of elements) observer.observe(element);
  return () => { observer.disconnect(); cancel(); media.removeEventListener('change', cancel); };
}
