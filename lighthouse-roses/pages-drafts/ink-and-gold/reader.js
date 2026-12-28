(() => {
  'use strict';
  const key = 'lighthouse-rose.illustrations';
  const root = document.documentElement;
  const styles = ['ink', 'color'];

  // Query parameters travel with a shared link. A local preference is optional.
  function requestedStyle() {
    const query = new URL(location.href).searchParams.get('style');
    if (styles.includes(query)) return query;
    try {
      const saved = localStorage.getItem(key);
      if (styles.includes(saved)) return saved;
    } catch { /* Private windows can forbid storage. */ }
    return 'ink';
  }

  // Do this in the head so even a large standalone file opens in the right style.
  if (requestedStyle() === 'color') root.setAttribute('data-loading-color', '');

  document.addEventListener('DOMContentLoaded', () => {
    const $ = (selector, parent = document) => parent.querySelector(selector);
    const $$ = selector => Array.from(document.querySelectorAll(selector));
    const pages = $$('.page');
    const images = $$('.illustration img');
    const text = $$('.text-pages section');
    const links = $$('.jump-nav a');
    const mast = $('.mast');
    function measureBar() {
      document.documentElement.style.setProperty('--bar-height', mast.offsetHeight + 'px');
    }
    measureBar();
    const dialogs = { contents: $('#contents'), zoom: $('#zoom'), transcript: $('#transcript') };
    const { contents, zoom, transcript } = dialogs;
    const canvas = $('#canvas');
    const enlarged = $('#canvas img');
    const last = pages.length - 1;
    const label = n => n ? 'Page ' + n : 'Cover';
    const clip = n => Math.max(0, Math.min(last, n));
    let current = -1;
    let scale = 1;
    let frame = 0;
    let pageOffset = 0;
    let geometry = '';
    let readingPanel = null;
    let returnToPicture = false;
    let openedPage = -1;
    let selectedStyle;

    function bookmark(writeStyle = false) {
      const url = new URL(location.href);
      if (writeStyle) url.searchParams.set('style', root.dataset.style);
      if (current > 0 || url.hash) url.hash = pages[current].id;
      if (url.href !== location.href) {
        try { history.replaceState(history.state, '', url); }
        catch { /* Embedded and local readers can forbid URL changes. */ }
      }
    }

    const sources = images.map(image => ({
      ink: image.getAttribute('src'),
      color: image.dataset.color
    }));
    function setStyle(style, save) {
      if (!styles.includes(style)) return;
      root.dataset.style = style;
      $$('button[data-style]').forEach(button => {
        button.setAttribute('aria-pressed', String(button.dataset.style === style));
      });
      // Both editions have identical dimensions. Keep the elements, scroll positions
      // and magnification in place. Browsers still lazy-load offscreen pictures.
      images.forEach((image, n) => {
        const source = sources[n][style];
        if (image.getAttribute('src') !== source) {
          $('.failed', pages[n]).hidden = true;
          image.setAttribute('src', source);
        }
      });
      if (zoom.open) loadEnlargement();
      if (save) {
        selectedStyle = style;
        try { localStorage.setItem(key, style); } catch { /* Optional. */ }
        bookmark(true);
        announce((style === 'ink' ? 'Ink and gold' : 'Color') + ', ' + label(current));
      }
    }

    function announce(words) {
      const status = readingPanel ? $('[role="status"]', readingPanel) : $('#announcement');
      status.textContent = words;
    }
    function disable(button, disabled, fallback) {
      if (disabled && button === document.activeElement) fallback.focus({ preventScroll: true });
      button.disabled = disabled;
    }
    function focusPicture() {
      $('.enlarge', pages[current]).focus({ preventScroll: true });
    }

    function updatePage(n, write = true) {
      n = clip(n);
      if (current === n) return;
      if (current >= 0) {
        links[current].removeAttribute('aria-current');
        text[current].hidden = true;
      }
      current = n;
      links[n].setAttribute('aria-current', 'page');
      text[n].hidden = false;
      root.style.setProperty('--progress', String(n / last));
      $$('.counter').forEach(button => {
        button.textContent = n ? n + ' / ' + last : 'Cover';
        button.setAttribute('aria-label', (n ? label(n) + ' of ' + last : 'Cover') + '. Go to a page');
      });
      $$('[data-turn]').forEach(button => {
        const end = Number(button.dataset.turn) < 0 ? n === 0 : n === last;
        disable(button, end, $('.counter', button.parentNode));
      });
      if (write) bookmark();
    }

    function pageInView() {
      // The active folio is the one under the upper half of the reading area.
      const top = mast.getBoundingClientRect().bottom;
      const line = top + (innerHeight - top) * .4;
      let lo = 0, hi = pages.length;
      while (lo < hi) {
        const mid = (lo + hi) >> 1;
        if (pages[mid].getBoundingClientRect().top <= line) lo = mid + 1;
        else hi = mid;
      }
      return clip(lo - 1);
    }
    function track() {
      if (frame) return;
      frame = requestAnimationFrame(() => {
        frame = 0;
        // Rotation changes how much vertical space every earlier page takes.
        // Restore the same point in the current sheet before observing the scroll.
        const layout = [mast.offsetHeight, pages[0].offsetHeight, pages[1].offsetHeight].join('/');
        if (geometry && geometry !== layout && current >= 0) {
          const bounds = pages[current].getBoundingClientRect();
          const by = bounds.top + pageOffset * bounds.height - mast.getBoundingClientRect().bottom;
          if (Math.abs(by) > 1) window.scrollBy({ top: by, behavior: 'instant' });
        }
        geometry = layout;
        if (!readingPanel && !$('dialog[open]')) {
          updatePage(pageInView());
          const bounds = pages[current].getBoundingClientRect();
          pageOffset = Math.max(0, (mast.getBoundingClientRect().bottom - bounds.top) / bounds.height);
        }
      });
    }
    function go(n) {
      const follow = document.activeElement.closest('.page, .ending');
      pageOffset = 0;
      updatePage(n);
      if (follow && !readingPanel) focusPicture();
      pages[current].scrollIntoView({ block: 'start', behavior: 'instant' });
      if (transcript.open) $('.text-pages').scrollTop = 0;
      if (zoom.open) {
        loadEnlargement();
        sizePage(scale, true);
      }
      announce(label(current));
    }

    function openPanel(name) {
      const panel = dialogs[name];
      if (!panel || panel.open) return;
      if (!readingPanel) openedPage = current;
      if (panel !== contents) readingPanel = panel;
      panel.showModal();
      if (panel === contents) {
        links[current].scrollIntoView({ block: 'nearest' });
        links[current].focus({ preventScroll: true });
      } else if (panel === transcript) {
        $('.text-pages').scrollTop = 0;
        announce(label(current));
      } else {
        loadEnlargement();
        sizePage(1, true);
        announce(label(current));
      }
    }
    function ready() {
      if (enlarged.complete) canvas.removeAttribute('aria-busy');
    }
    enlarged.addEventListener('load', ready);
    enlarged.addEventListener('error', ready);
    function loadEnlargement() {
      // On a page turn, never show the previous sheet under a new number.
      if (enlarged.dataset.page !== String(current)) {
        canvas.setAttribute('aria-busy', 'true');
        enlarged.dataset.page = String(current);
      }
      enlarged.alt = images[current].alt;
      const source = sources[current][root.dataset.style];
      if (enlarged.getAttribute('src') !== source) {
        $('.failed', zoom).hidden = true;
        enlarged.setAttribute('src', source);
        ready();
      }
    }

    // Scale about the centre of the current viewport, or start at the top of
    // a newly turned page. The native scrolling surface works on touch devices.
    function sizePage(next, reset = false, anchor = null) {
      if (!zoom.open) return;
      const midX = canvas.clientWidth / 2;
      const midY = canvas.clientHeight / 2;
      const rect = enlarged.getBoundingClientRect();
      const box = canvas.getBoundingClientRect();
      const x = anchor ? anchor[0] : (box.left + midX - rect.left) / rect.width;
      const y = anchor ? anchor[1] : (box.top + midY - rect.top) / rect.height;
      scale = Math.max(1, Math.min(4, next));
      const width = Math.min(canvas.clientWidth, canvas.clientHeight * .75);
      enlarged.style.width = Math.floor(width * scale) + 'px';
      canvas.toggleAttribute('data-pan', scale > 1);
      canvas.scrollLeft = reset ? 0 : x * enlarged.offsetWidth - midX;
      canvas.scrollTop = reset ? 0 : y * enlarged.offsetHeight - midY;
      disable($('#smaller'), scale <= 1, $('#fit'));
      disable($('#larger'), scale >= 4, $('#fit'));
      $('#fit').textContent = scale === 1 ? 'Fit' : Math.round(scale * 100) + '%';
      $('#fit').setAttribute('aria-label', 'Fit to screen. Current zoom ' + Math.round(scale * 100) + ' percent');
    }

    function recover(image, error, pageNumber) {
      const check = () => {
        error.hidden = !image.hasAttribute('src') || !image.complete || image.naturalWidth > 0;
      };
      image.addEventListener('error', check);
      image.addEventListener('load', check);
      $('button', error).addEventListener('click', () => {
        const n = pageNumber();
        const style = root.dataset.style;
        let src = sources[n][style];
        if (!src.startsWith('data:')) {
          const fresh = new URL(src, document.baseURI);
          fresh.searchParams.set('retry', Date.now());
          src = sources[n][style] = fresh.href;
        }
        const target = zoom.open ? canvas : $('.enlarge', pages[n]);
        target.focus({ preventScroll: true });
        error.hidden = true;
        $('.failed', pages[n]).hidden = true;
        images[n].src = src;
        if (zoom.open && n === current) enlarged.src = src;
      });
      check();
    }
    recover(enlarged, $('.failed', zoom), () => current);
    images.forEach((image, n) => {
      recover(image, $('.failed', pages[n]), () => n);
      const trigger = $('.enlarge', pages[n]);
      trigger.hidden = false;
      trigger.addEventListener('click', () => {
        updatePage(n);
        returnToPicture = true;
        openPanel('zoom');
      });
    });

    $$('button[data-style]').forEach(button => {
      button.addEventListener('click', () => setStyle(button.dataset.style, true));
    });
    $$('[data-turn]').forEach(button => {
      button.addEventListener('click', () => go(current + Number(button.dataset.turn)));
    });
    $$('[data-open]').forEach(button => {
      button.addEventListener('click', () => openPanel(button.dataset.open));
    });
    for (const panel of Object.values(dialogs)) {
      $('.dismiss', panel).addEventListener('click', () => panel.close());
      function outside(event) {
        if (event.target !== panel) return false;
        const rect = panel.getBoundingClientRect();
        return event.clientX < rect.left || event.clientX > rect.right ||
          event.clientY < rect.top || event.clientY > rect.bottom;
      }
      let onBackdrop = false;
      panel.addEventListener('pointerdown', event => { onBackdrop = outside(event); });
      panel.addEventListener('click', event => {
        if (onBackdrop && outside(event)) panel.close();
        onBackdrop = false;
      });
      panel.addEventListener('close', () => {
        if (panel.open) return;
        if (panel === zoom) {
          enlarged.removeAttribute('src');
          delete enlarged.dataset.page;
          canvas.removeAttribute('aria-busy');
          $('.failed', zoom).hidden = true;
        }
        if (panel === readingPanel) {
          readingPanel = null;
          if (returnToPicture) focusPicture();
          returnToPicture = false;
        }
        if (!$('dialog[open]')) {
          if (current !== openedPage && current !== pageInView()) go(current);
          else track();
          openedPage = -1;
        }
      });
    }
    links.forEach((link,n) => link.addEventListener('click', event => {
      if (event.ctrlKey || event.altKey || event.metaKey || event.shiftKey) return;
      event.preventDefault();
      contents.close();
      go(n);
      if (!readingPanel) focusPicture();
    }));

    $('#larger').addEventListener('click', () => sizePage(scale + .5));
    $('#smaller').addEventListener('click', () => sizePage(scale - .5));
    $('#fit').addEventListener('click', () => sizePage(1, true));
    canvas.addEventListener('dblclick', event => {
      if (scale === 1 && event.target !== enlarged) return;
      const rect = enlarged.getBoundingClientRect();
      sizePage(scale === 1 ? 2.5 : 1, false,
        [(event.clientX - rect.left) / rect.width, (event.clientY - rect.top) / rect.height]);
    });

    let drag;
    canvas.addEventListener('pointerdown', e => {
      if (e.pointerType !== 'mouse' || e.button !== 0 || scale === 1 || e.target !== enlarged) return;
      canvas.setPointerCapture(e.pointerId);
      drag = [e.clientX + canvas.scrollLeft, e.clientY + canvas.scrollTop];
      canvas.classList.add('dragging');
    });
    canvas.addEventListener('pointermove', e => {
      if (!drag) return;
      canvas.scrollLeft = drag[0] - e.clientX;
      canvas.scrollTop = drag[1] - e.clientY;
    });
    canvas.addEventListener('lostpointercapture', () => {
      drag = null;
      canvas.classList.remove('dragging');
    });

    document.addEventListener('keydown', event => {
      if (event.altKey || event.metaKey || event.ctrlKey || contents.open || event.defaultPrevented) return;
      const k = event.key;
      if (k === 'ArrowLeft' || k === 'ArrowRight') {
        if (event.shiftKey || (zoom.open && event.target === canvas &&
            canvas.scrollWidth > canvas.clientWidth)) return;
        event.preventDefault();
        const next = clip(current + (k === 'ArrowLeft' ? -1 : 1));
        if (next !== current) go(next);
      } else if (zoom.open && ['+', '=', '-', '0'].includes(k)) {
        event.preventDefault();
        sizePage(k === '0' ? 1 : scale + (k === '-' ? -.5 : .5));
      }
    });

    window.addEventListener('scroll', track, { passive: true });
    window.addEventListener('resize', () => {
      measureBar();
      if (zoom.open) sizePage(scale);
      track();
    });
    $('.skip').addEventListener('click', event => {
      event.preventDefault();
      go(current);
      focusPicture();
    });
    window.addEventListener('hashchange', () => {
      if (location.hash === '#reader') {
        go(current);
        focusPicture();
        return;
      }
      const n = location.hash ? pages.findIndex(page => '#' + page.id === location.hash) : 0;
      if (n >= 0) go(n);
    });
    window.addEventListener('popstate', () => {
      if (!selectedStyle) return;
      const url = new URL(location.href);
      if (url.searchParams.get('style') === selectedStyle) return;
      url.searchParams.set('style', selectedStyle);
      try { history.replaceState(history.state, '', url); } catch { /* Local file. */ }
    });

    text.forEach(section => { section.hidden = true; });
    const target = pages.findIndex(page => '#' + page.id === location.hash);
    setStyle(requestedStyle(), false);
    root.removeAttribute('data-loading-color');
    updatePage(Math.max(0, target), false);
    if (target >= 0) pages[target].scrollIntoView({ block: 'start' });
    window.addEventListener('pageshow', track);
  }, { once: true });
})();
