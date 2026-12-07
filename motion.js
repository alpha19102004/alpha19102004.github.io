(() => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Stagger the first-screen entrance of the profile and the About section.
  document.querySelectorAll('.profile > *, .about > *').forEach(el => {
    el.style.setProperty('--i', [...el.parentElement.children].indexOf(el));
  });

  // Reading progress bar, header shadow and back-to-top button.
  const bar = document.createElement('div');
  bar.className = 'progress';
  bar.setAttribute('aria-hidden', 'true');
  document.body.prepend(bar);
  const topbar = document.querySelector('.topbar');
  const toTop = document.querySelector('.to-top');
  let ticking = false;
  function onScroll() {
    const max = document.documentElement.scrollHeight - innerHeight;
    bar.style.transform = `scaleX(${max > 0 ? Math.min(scrollY / max, 1) : 0})`;
    topbar.classList.toggle('scrolled', scrollY > 8);
    if (toTop) toTop.classList.toggle('show', scrollY > innerHeight * 0.8);
    ticking = false;
  }
  addEventListener('scroll', () => {
    if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
  }, { passive: true });
  onScroll();

  // Highlight the nav link of the section in view.
  const links = [...document.querySelectorAll('.topbar nav a')];
  const sections = links.map(a => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  const navObserver = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      links.forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#' + entry.target.id));
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  sections.forEach(s => navObserver.observe(s));

  // Reveal blocks as they scroll into view, staggered within each group.
  const targets = document.querySelectorAll(
    '.section-heading, .section-subtitle, .publication-tabs, .news-list li, .publication, ' +
    '.background-row, .contact-section > p, .contact-link, footer');
  if (reduce || !('IntersectionObserver' in window)) {
    targets.forEach(el => el.classList.add('in'));
  } else {
    targets.forEach(el => {
      el.classList.add('reveal');
      const siblings = [...el.parentElement.children].filter(c => c.matches(el.tagName.toLowerCase()));
      el.style.setProperty('--i', Math.min(siblings.indexOf(el), 5));
    });
    const io = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) { entry.target.classList.add('in'); io.unobserve(entry.target); }
      });
    }, { rootMargin: '0px 0px -40px 0px', threshold: 0 });
    targets.forEach(el => io.observe(el));
    // Blocks at the very end of the page may never cross the trigger line: reveal them at the bottom.
    addEventListener('scroll', () => {
      if (innerHeight + scrollY >= document.documentElement.scrollHeight - 60) {
        document.querySelectorAll('.reveal:not(.in)').forEach(el => el.classList.add('in'));
      }
    }, { passive: true });
  }

  // Cycle the research-area words under the portrait.
  const rotator = document.querySelector('.rotator[data-words]');
  if (rotator && !reduce) {
    const words = rotator.dataset.words.split('|');
    let i = 0;
    setInterval(() => {
      i = (i + 1) % words.length;
      rotator.innerHTML = '';
      const span = document.createElement('span');
      span.className = 'eyebrow-word';
      span.textContent = words[i];
      rotator.append(span);
    }, 2800);
  }
})();
