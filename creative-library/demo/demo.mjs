import { mountScrollProgress, mountTilt, mountReveal } from '../primitives/motion.mjs';
const cleanups = [mountScrollProgress(document.querySelector('.story'),document.querySelector('.stage')), mountTilt(document.querySelector('.hit')), mountReveal(document.querySelectorAll('[data-reveal]'))];
addEventListener('pagehide', event => { if (!event.persisted) for (const cleanup of cleanups) cleanup(); });
