(function () {
  'use strict';
  var d = document, root = d.documentElement;
  root.classList.add('js');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  var wide = window.matchMedia('(min-width: 861px)');

  /* Nav appears once the hero has scrolled away */
  var nav = d.getElementById('nav'), hero = d.getElementById('top');
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (e) {
      nav.classList.toggle('on', !e[0].isIntersecting);
    }, { rootMargin: '-35% 0px 0px 0px' }).observe(hero);
  } else { nav.classList.add('on'); }

  var toggle = nav.querySelector('.navtoggle');
  toggle.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open);
    toggle.textContent = open ? 'Close' : 'Menu';
  });
  nav.querySelectorAll('ul a').forEach(function (a) {
    a.addEventListener('click', function () {
      nav.classList.remove('open'); toggle.setAttribute('aria-expanded', 'false'); toggle.textContent = 'Menu';
    });
  });
  d.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && nav.classList.contains('open')) { toggle.click(); toggle.focus(); }
  });

  /* Current section in the nav */
  var links = {};
  nav.querySelectorAll('ul a').forEach(function (a) { links[a.getAttribute('href').slice(1)] = a; });
  if ('IntersectionObserver' in window) {
    var cur = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        var a = links[e.target.id]; if (!a) return;
        if (e.isIntersecting) {
          Object.keys(links).forEach(function (k) { links[k].removeAttribute('aria-current'); });
          a.setAttribute('aria-current', 'true');
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    Object.keys(links).forEach(function (k) { var s = d.getElementById(k); if (s) cur.observe(s); });
  }

  /* Hero film: wider screens only, after load, never with reduced motion or Save-Data */
  var stage = d.querySelector('.stage'), ctl = d.getElementById('filmctl');
  var saveData = navigator.connection && navigator.connection.saveData;
  function loadFilm() {
    if (reduce.matches || saveData || !window.matchMedia('(min-width: 768px)').matches) return;
    var v = d.createElement('video');
    v.muted = true; v.loop = true; v.playsInline = true; v.setAttribute('playsinline', ''); v.setAttribute('aria-hidden', 'true');
    v.preload = 'auto'; v.poster = 'img/hero-960.webp';
    v.innerHTML = '<source src="film/hero.webm" type="video/webm"><source src="film/hero.mp4" type="video/mp4">';
    v.addEventListener('playing', function () { v.classList.add('live'); ctl.classList.add('show'); }, { once: true });
    stage.appendChild(v);
    var p = v.play(); if (p && p.catch) p.catch(function () {});
    ctl.addEventListener('click', function () {
      var paused = !v.paused;
      if (paused) { v.pause(); } else { v.play(); }
      ctl.setAttribute('aria-pressed', paused);
      ctl.querySelector('span').textContent = paused ? 'Play film' : 'Pause film';
    });
  }
  if (d.readyState === 'complete') setTimeout(loadFilm, 300);
  else window.addEventListener('load', function () { setTimeout(loadFilm, 300); });

  /* Gentle parallax on the hero object (one layer) */
  var heroImg = stage;
  var ticking = false;
  function onScroll() {
    if (ticking) return; ticking = true;
    requestAnimationFrame(function () {
      ticking = false;
      var y = window.scrollY;
      if (!reduce.matches && y < window.innerHeight * 1.2) {
        heroImg.style.transform = 'translate3d(0,' + (y * (wide.matches ? 0.18 : 0.08)) + 'px,0)';
      }
      pinStep();
      classStep();
    });
  }

  /* Classes: the sticky photo follows the row you are reading (the last row whose top has passed mid-screen) */
  var pics = d.querySelectorAll('.cl-pics img'), rows = d.querySelectorAll('.cl-list > li'), curK = 'taster';
  function classStep() {
    if (!wide.matches) return;
    var k = rows[0].getAttribute('data-k'), mid = window.innerHeight * 0.5;
    rows.forEach(function (li) { if (li.getBoundingClientRect().top < mid) k = li.getAttribute('data-k'); });
    if (k === curK) return; curK = k;
    pics.forEach(function (im) { im.classList.toggle('on', im.getAttribute('data-k') === k); });
  }
  /* Load all four class photos together so the swap never flashes empty */
  if (wide.matches) {
    var clio = new IntersectionObserver(function (es, o) {
      if (es[0].isIntersecting) { pics.forEach(function (im) { im.loading = 'eager'; }); o.disconnect(); }
    }, { rootMargin: '600px 0px' });
    clio.observe(d.querySelector('.classes'));
  }

  /* Gallery: vertical scroll drives the strip sideways on wide screens */
  var pin = d.getElementById('pin'), track = d.getElementById('track');
  var span = 0;
  function sizePin() {
    if (!wide.matches || reduce.matches) { pin.style.removeProperty('--pinH'); track.style.transform = ''; span = 0; return; }
    span = Math.max(0, track.scrollWidth - window.innerWidth);
    pin.style.setProperty('--pinH', (window.innerHeight + span) + 'px');
    pinStep();
  }
  function pinStep() {
    if (!span) return;
    var r = pin.getBoundingClientRect();
    var p = Math.min(1, Math.max(0, -r.top / (pin.offsetHeight - window.innerHeight)));
    track.style.transform = 'translate3d(' + (-p * span) + 'px,0,0)';
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', sizePin);
  window.addEventListener('load', sizePin);
  sizePin();
  /* keyboard users: focusing the strip and pressing arrows moves through it */
  var pinIn = pin.querySelector('.pin-in');
  pinIn.addEventListener('keydown', function (e) {
    if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
    e.preventDefault();
    stripStep(e.key === 'ArrowRight' ? 1 : -1);
  });

  /* Previous / Next for the recent-work strip */
  function stripStep(dir) {
    var figs = track.querySelectorAll('figure');
    if (span) {
      var per = (pin.offsetHeight - window.innerHeight) / Math.max(1, figs.length - 1);
      window.scrollBy({ top: dir * per, behavior: reduce.matches ? 'auto' : 'smooth' });
    } else {
      pinIn.scrollBy({ left: dir * figs[0].getBoundingClientRect().width * 1.1, behavior: reduce.matches ? 'auto' : 'smooth' });
    }
  }
  d.getElementById('prev').addEventListener('click', function () { stripStep(-1); });
  d.getElementById('next').addEventListener('click', function () { stripStep(1); });

  /* Image reveal, once */
  if ('IntersectionObserver' in window && !reduce.matches) {
    var rv = new IntersectionObserver(function (es, o) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); o.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -12% 0px' });
    d.querySelectorAll('.rv').forEach(function (el) { rv.observe(el); });
  } else {
    d.querySelectorAll('.rv').forEach(function (el) { el.classList.add('in'); });
  }

  /* Buttons that preselect the enquiry type */
  d.querySelectorAll('[data-want]').forEach(function (b) {
    b.addEventListener('click', function () {
      var v = b.getAttribute('data-want');
      var r = d.querySelector('input[name="want"][value="' + v + '"]');
      if (r) r.checked = true;
    });
  });

  /* Enquiry helper: checks the fields, then writes the email for the visitor to send */
  var form = d.getElementById('ask'), ready = d.getElementById('ready');
  d.getElementById('copy').addEventListener('click', function () {
    var out = d.getElementById('f-out'), sent = d.getElementById('sent');
    function done() { sent.textContent = 'Copied. Paste it into a new email to hello@marlpit.example.'; }
    function manual() { out.focus(); out.select(); sent.textContent = 'Your message is selected. Copy it, then paste it into a new email.'; }
    try { navigator.clipboard.writeText(out.value).then(done, manual); } catch (err) { manual(); }
  });
  d.getElementById('again').addEventListener('click', function () { ready.hidden = true; form.hidden = false; form.elements.name.focus(); });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var name = form.elements.name, email = form.elements.email, ok = d.getElementById('f-ok');
    var errs = [];
    function set(el, id, msg) {
      d.getElementById(id).textContent = msg;
      if (el) el.setAttribute('aria-invalid', msg ? 'true' : 'false');
      if (msg) errs.push(el);
    }
    set(name, 'e-name', name.value.trim() ? '' : 'Enter your name so we know who to reply to.');
    var em = email.value.trim();
    set(email, 'e-email', !em ? 'Enter your email address.' : (/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em) ? '' : 'Check your email address, for example name@example.com.'));
    set(ok, 'e-ok', ok.checked ? '' : 'Tick the box so we can use your details to reply.');
    if (errs.length) { errs[0].focus(); return; }
    var want = form.querySelector('input[name="want"]:checked').value;
    var msg = form.elements.msg.value.trim();
    var body = 'Hello Marlpit,\n\nI\'d like to: ' + want.toLowerCase() + '.\n\n' + (msg ? msg + '\n\n' : '') + 'Thanks,\n' + name.value.trim() + '\n' + em;
    var subject = want + ' - ' + name.value.trim();
    d.getElementById('f-out').value = 'To: hello@marlpit.example\nSubject: ' + subject + '\n\n' + body;
    d.getElementById('mailgo').href = 'mailto:hello@marlpit.example?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    d.getElementById('sent').textContent = '';
    form.hidden = true; ready.hidden = false; ready.focus();
  });
})();
