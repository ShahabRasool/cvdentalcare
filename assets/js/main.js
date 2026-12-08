/* Canyon Vista Dental Care — site interactions (no dependencies). */
{
  document.body.classList.remove('no-js');

  // Mobile menu
  const btn = document.querySelector('[data-menu-btn]');
  const menu = document.querySelector('[data-menu]');
  if (btn && menu) {
    btn.addEventListener('click', () => {
      const open = menu.classList.toggle('hidden') === false;
      btn.setAttribute('aria-expanded', String(open));
      btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
  }

  // Header shadow on scroll
  const header = document.querySelector('[data-header]');
  const onScroll = () => header && header.classList.toggle('shadow-lg', window.scrollY > 10);
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Reveal on scroll: headings and grid items rise in, one after another
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!calm) {
    document.querySelectorAll('main section:not(:first-child) h2, main section:not(:first-child) .grid > *').forEach((el) => {
      if (!el.closest('form, aside, article, figure, .reveal, [data-spotlight] *')) el.classList.add('reveal');
    });
  }
  const io = new IntersectionObserver((entries) => {
    entries.filter((e) => e.isIntersecting).forEach((e, i) => {
      const el = e.target;
      const wait = Math.min(i, 5) * 90;
      el.style.setProperty('--d', `${wait}ms`);
      el.classList.add('is-in');
      io.unobserve(el);
      // then hand the element back to its own hover transitions
      setTimeout(() => el.classList.remove('reveal', 'is-in'), wait + 800);
    });
  }, { threshold: 0.05 });
  document.querySelectorAll('.reveal').forEach((el) => io.observe(el));

  // The $0 offer counts down from $100 when it comes into view
  const zero = document.querySelector('[data-countdown]');
  if (zero && !calm) {
    const seen = new IntersectionObserver((entries) => {
      if (!entries.some((e) => e.isIntersecting)) return;
      seen.disconnect();
      const start = performance.now();
      const tick = (t) => {
        const k = Math.min(1, Math.max(0, (t - start) / 1100));
        zero.textContent = '$' + Math.round(100 * (1 - k) ** 3);
        if (k < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    }, { threshold: 0.6 });
    seen.observe(zero);
  }

  // Office hours in Arizona time, whatever the visitor's clock says. [open, close] in 24h, Sunday first.
  const week = [null, [7, 19], [7, 19], [7, 19], [7, 16], [7, 16], [8, 13]];
  const h12 = (h) => `${h % 12 || 12}${h < 12 ? 'am' : 'pm'}`;
  const az = Object.fromEntries(new Intl.DateTimeFormat('en-US', { timeZone: 'America/Phoenix', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', hourCycle: 'h23' })
    .formatToParts(new Date()).map((p) => [p.type, +p.value]));
  const azToday = new Date(Date.UTC(az.year, az.month - 1, az.day));
  const day = azToday.getUTCDay();
  const hoursToday = week[day];
  let status = 'Closed now';
  if (hoursToday && az.hour < hoursToday[0]) status = `Opens today at ${h12(hoursToday[0])}`;
  else if (hoursToday && az.hour < hoursToday[1]) status = `Open now until ${h12(hoursToday[1])}`;
  document.querySelectorAll('[data-today]').forEach((el) => { el.textContent = status; });
  document.querySelectorAll(`[data-day="${(day + 6) % 7}"]`).forEach((li) => li.classList.add('text-coral-dark', 'font-bold'));

  // Year
  document.querySelectorAll('[data-year]').forEach((el) => { el.textContent = new Date().getFullYear(); });

  // Review spotlight
  document.querySelectorAll('[data-spotlight]').forEach((box) => {
    const quotes = [...box.querySelectorAll('[data-quote]')];
    let at = 0;
    const go = (d) => {
      at = (at + d + quotes.length) % quotes.length;
      quotes.forEach((q, i) => { q.classList.toggle('invisible', i !== at); q.classList.toggle('opacity-0', i !== at); q.classList.toggle('is-next', i === at); });
      box.style.setProperty('--from', `${d * 36}px`);
      box.querySelector('[data-count]').textContent = `${at + 1} of ${quotes.length}`;
    };
    box.querySelector('[data-prev]').addEventListener('click', () => go(-1));
    box.querySelector('[data-next]').addEventListener('click', () => go(1));
  });

  // Booking: three steps. Set data-endpoint on the form (Formspree, PHP, Drupal Webform…) to make it send.
  const form = document.querySelector('[data-booking]');
  if (form) {
    const $ = (q) => form.querySelector(q);
    const steps = [...form.querySelectorAll('[data-step]')];
    const marks = [...form.querySelectorAll('[data-progress] li')];
    const back = $('[data-back]');
    const next = $('[data-forward]');
    const submit = $('[data-submit]');
    const msg = $('[data-form-msg]');
    let step = 0;
    const say = (text) => { msg.textContent = text; msg.classList.toggle('hidden', !text); };

    // The next 12 days the office is open, starting tomorrow
    const fmt = (d, o) => d.toLocaleDateString('en-US', { timeZone: 'UTC', ...o });
    for (let n = 1, made = 0; made < 12; n++) {
      const d = new Date(azToday.getTime() + n * 864e5);
      if (!week[d.getUTCDay()]) continue;
      made++;
      const label = document.createElement('label');
      label.className = 'tile flex-col !gap-0 text-center';
      label.innerHTML = `<input type="radio" name="date" class="sr-only" value="${d.toISOString().slice(0, 10)}" data-dow="${d.getUTCDay()}" data-nice="${fmt(d, { weekday: 'long', month: 'long', day: 'numeric' })}"><span>${fmt(d, { weekday: 'short' })}</span><span class="font-display text-2xl font-bold">${d.getUTCDate()}</span><span class="text-sm text-muted">${fmt(d, { month: 'short' })}</span>`;
      $('[data-days]').append(label);
    }

    const sync = () => {
      const picked = $('[name=date]:checked');
      if (picked) {
        const close = week[+picked.dataset.dow][1];
        [['Afternoon', 13], ['Evening', 17]].forEach(([v, from]) => {
          const r = $(`[name=part][value="${v}"]`);
          r.disabled = close <= from;
          if (r.disabled && r.checked) $('[name=part][value="Any time"]').checked = true;
        });
      }
      const sum = { service: $('[name=service]:checked').value, date: picked ? picked.dataset.nice : 'Not chosen yet', part: $('[name=part]:checked').value };
      Object.entries(sum).forEach(([k, v]) => { document.querySelector(`[data-sum="${k}"]`).textContent = v; });
      return sum;
    };
    const show = (n) => {
      form.style.setProperty('--from', n < step ? '-36px' : '36px');
      steps[n].classList.toggle('is-next', n !== step);
      step = n;
      steps.forEach((s, i) => { s.hidden = i !== n; });
      marks.forEach((m, i) => {
        if (i === n) m.setAttribute('aria-current', 'step'); else m.removeAttribute('aria-current');
        m.toggleAttribute('data-done', i < n);
      });
      back.hidden = n === 0;
      next.hidden = n === 2;
      submit.hidden = n !== 2;
      say('');
    };
    const advance = () => {
      if (step === 1 && !$('[name=date]:checked')) { say('Please choose a day first.'); return; }
      show(step + 1);
      document.querySelector('#book-card').scrollIntoView({ block: 'start', behavior: calm ? 'auto' : 'smooth' });
    };
    next.addEventListener('click', advance);
    back.addEventListener('click', () => show(step - 1));
    form.addEventListener('change', () => {
      say('');
      if (sync().service.startsWith('Emergency') && step === 0) say('In pain now? Call 480-982-0782. It’s the fastest way to be seen today.');
    });
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      if (step < 2) { advance(); return; }
      const bad = steps[2].querySelector('input:invalid');
      if (bad) { say(bad.name === 'email' ? 'Please check the email address.' : 'Please add your name and phone number.'); bad.focus(); return; }
      const s = sync();
      if (!form.dataset.endpoint) {
        say(`Preview only, nothing was sent: ${s.service}, ${s.date}, ${s.part.toLowerCase()}. To book this visit, call 480-982-0782 or use “See live openings”.`);
        return;
      }
      submit.disabled = true;
      try {
        const res = await fetch(form.dataset.endpoint, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
        if (!res.ok) throw new Error(String(res.status));
        say(`Thank you! We’ll call to confirm ${s.date}.`);
      } catch {
        submit.disabled = false;
        say('That didn’t go through. Please call 480-982-0782.');
      }
    });

    // Choices carried over from the quick bar or a service page
    const q = new URLSearchParams(location.search);
    ['service', 'part', 'type'].forEach((k) => {
      const r = [...form.querySelectorAll(`[name=${k}]`)].find((x) => x.value === q.get(k));
      if (r) r.checked = true;
    });
    show(q.has('service') ? 1 : 0);
    sync();
  }
}
