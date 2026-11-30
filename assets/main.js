(function () {
  'use strict';

  // Sticky header shadow
  var header = document.querySelector('.site-header');
  var onScroll = function () {
    if (header) header.classList.toggle('scrolled', window.scrollY > 8);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Mobile menu
  var toggle = document.querySelector('.nav-toggle');
  var links = document.getElementById('nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
    links.addEventListener('click', function (e) {
      if (e.target.closest('a')) {
        links.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  // "Our Solutions" menu: tap to open on touch / small screens
  document.querySelectorAll('.has-menu > button').forEach(function (b) {
    b.setAttribute('aria-expanded', 'false');
    b.addEventListener('click', function () {
      var open = b.parentElement.classList.toggle('open');
      b.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });

  // Contact page: preselect coverage type from ?interest=
  var want = new URLSearchParams(window.location.search).get('interest');
  var interestSel = document.getElementById('interest');
  if (want && interestSel) {
    Array.prototype.forEach.call(interestSel.options, function (o) {
      if (o.text === want || o.value === want) interestSel.value = o.value;
    });
  }

  // Reveal on scroll
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && items.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('in');
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  // Footer year
  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });

  // Contact form
  var form = document.getElementById('contact-form');
  if (!form) return;

  var loadedAt = Date.now();
  var statusEl = document.getElementById('form-status');
  var submitBtn = document.getElementById('submit-btn');
  var formArea = document.getElementById('form-area');
  var success = document.getElementById('success-state');
  var MIN_FILL_MS = 3000;
  var ENDPOINT = 'https://api.web3forms.com/submit';

  function showStatus(kind, msg) {
    statusEl.className = 'form-status show ' + kind;
    statusEl.textContent = msg;
  }
  function clearStatus() {
    statusEl.className = 'form-status';
    statusEl.textContent = '';
  }
  function showSuccess() {
    formArea.style.display = 'none';
    success.classList.add('show');
    success.focus();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }
  function resetCaptcha() {
    try { if (window.hcaptcha) window.hcaptcha.reset(); } catch (e) { /* ignore */ }
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    clearStatus();

    // 1. Honeypots: a person never sees these fields. Pretend it worked so bots move on.
    var botcheck = form.querySelector('[name="botcheck"]');
    var website = form.querySelector('[name="website"]');
    if ((botcheck && botcheck.checked) || (website && website.value.trim() !== '')) {
      showSuccess();
      return;
    }

    // 2. Required fields
    if (!form.checkValidity()) {
      form.reportValidity();
      showStatus('err', 'Please fill in the highlighted fields.');
      return;
    }

    // 3. Too fast to be a person
    if (Date.now() - loadedAt < MIN_FILL_MS) {
      showStatus('err', 'That was quick! Please wait a moment and press send again.');
      return;
    }

    var data = new FormData(form);

    // 4. Phone sanity check (10+ digits)
    var digits = String(data.get('phone') || '').replace(/\D/g, '');
    if (digits.length < 10 || digits.length > 15) {
      showStatus('err', 'Please enter a valid phone number, including area code.');
      return;
    }

    // 5. Link spam filter
    var msg = String(data.get('message') || '');
    var linkCount = (msg.match(/https?:\/\/|www\.|\[url|<a\s/gi) || []).length;
    if (linkCount > 0) {
      showStatus('err', 'Please remove any links from your message and try again.');
      return;
    }

    // 6. Human verification (hCaptcha)
    var captcha = String(data.get('h-captcha-response') || '');
    if (!captcha) {
      showStatus('err', 'Please complete the "I am human" check above the button.');
      return;
    }

    var key = String(data.get('access_key') || '');
    if (!key || key === 'WEB3FORMS_ACCESS_KEY') {
      showStatus('err', 'Our form is being set up. Please email us at info@sonaia.com in the meantime.');
      return;
    }

    var first = String(data.get('first_name') || '').trim();
    var last = String(data.get('last_name') || '').trim();
    var payload = {
      access_key: key,
      from_name: 'Sonaia Website',
      subject: 'New quote request: ' + first + ' ' + last + ' (' + (data.get('interest') || 'General') + ')',
      name: first + ' ' + last,
      email: String(data.get('email') || '').trim(),
      phone: String(data.get('phone') || '').trim(),
      state: data.get('state'),
      interest: data.get('interest'),
      best_time: data.get('best_time') || 'Any time',
      message: msg.trim() || '(no message)',
      consent_to_contact: data.get('consent') ? 'Yes' : 'No',
      page: window.location.href,
      'h-captcha-response': captcha,
      botcheck: false
    };

    submitBtn.disabled = true;
    submitBtn.querySelector('span').textContent = 'Sending...';

    fetch(ENDPOINT, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify(payload)
    })
      .then(function (r) { return r.json().catch(function () { return { success: false }; }); })
      .then(function (res) {
        if (res && res.success) {
          form.reset();
          showSuccess();
        } else {
          resetCaptcha();
          showStatus('err', 'Sorry, something went wrong sending your request. Please try again, or email us at info@sonaia.com.');
        }
      })
      .catch(function () {
        resetCaptcha();
        showStatus('err', 'We could not reach our server. Please check your connection and try again, or email us at info@sonaia.com.');
      })
      .then(function () {
        submitBtn.disabled = false;
        submitBtn.querySelector('span').textContent = 'Send my request';
      });
  });
})();
