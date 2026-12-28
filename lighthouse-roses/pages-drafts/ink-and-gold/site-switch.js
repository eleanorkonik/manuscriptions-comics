// The published reader keeps its own zoom, navigation, and color files.
// Use script IDs so that split sheets cannot drift to a neighboring page.
(() => {
  'use strict';
  const ink = new Map([
    ["1", ["page-01.webp?v=decd45c708f8", "9d51a6f10dd4"]],
    ["2", ["page-02.webp?v=0626b5d0d7ac", "9d49445b52b1"]],
    ["3", ["page-03.webp?v=317c9a881f89", "f1420a685af4"]],
    ["4.1-3", ["page-04-calendar.webp?v=31ecb61262c6", "df2a695e4d8e"]],
    ["4.4-5", ["page-04b.webp?v=1faf064eaf17", "6d69d071753c"]],
    ["5", ["page-05.webp?v=7f0562438f88", "b6c3faa17933"]],
    ["6", ["page-06-calendar.webp?v=6e02d341f23b", "cc6d75ec0c8b"]],
    ["7", ["page-07.webp?v=c1c114d25282", "2aef5fdb5d54"]],
    ["8", ["page-08.webp?v=0954e066fef6", "c602f6361371"]],
    ["9", ["page-09.webp?v=1c66c29dc6ee", "ba06f0caadeb"]],
    ["10", ["page-10.webp?v=dd202c839179", "c5a3f813c3cc"]],
    ["11", ["page-11.webp?v=08f8c30d9ad9", "070c33de701c"]],
    ["12", ["page-12.webp?v=762bfdeb9879", "d6d870161505"]],
    ["12A", ["page-12A.webp?v=d0e4401f6a8f", "d7c09d3457b0"]],
    ["13", ["page-13.webp?v=122eca81e67d", "4058a6ea6818"]],
    ["14", ["page-14.webp?v=58ac8bdbe53b", "c035c6629d4c"]],
    ["14A", ["page-14A.webp?v=e14f9cfe3a6c", "ece7516eb565"]],
    ["15", ["page-15.webp?v=34d68db5b8f0", "b3b6de3eb9a0"]],
    ["16.1-2", ["page-16a-calendar.webp?v=142258b1d5ed", "810a7858af5d"]],
    ["16.3-5", ["page-16b.webp?v=a0d2c38cbbfc", "b8913c795b63"]],
    ["17", ["page-17.webp?v=91a4a667498e", "6212030c6c76"]],
    ["17A", ["page-17A.webp?v=dadd5c7b4986", "19840b4b599c"]],
    ["17B", ["page-17B.webp?v=e61c73793099", "ef3f51fc8b9b"]],
    ["18.1-4", ["page-18a.webp?v=e77d5ed41dbc", "08fb63447094"]],
    ["18.5", ["page-18b.webp?v=05ab4939789d", "4e46e06f3a06"]],
    ["19.1-2", ["page-19-part1.webp?v=b26cc147b764", "b3742c9ba347"]],
    ["19.3-5", ["page-19-part2.webp?v=3fba66f4b3d3", "d7784a3765b7"]],
    ["19A", ["page-19A.webp?v=ed5d50be38c5", "a0e5359fd17b"]],
    ["21", ["page-21.webp?v=e8f5e178c943", "bfd1b8ef7325"]],
    ["22.1-3", ["page-22-1-3.webp?v=2d95ac8214e2", "9f82fa639343"]],
    ["22.4-6", ["page-22-4-6.webp?v=5f5a161942b6", "1b8300624cda"]],
    ["23", ["page-23.webp?v=fa4d7e6b71fe", "51c5a1dfb6fa"]],
    ["24", ["page-s24.webp?v=5411555feb34", "3b12d4a3d9d5"]],
    ["25", ["page-25.webp?v=e6a61c463008", "e151d314f1d2"]],
    ["26", ["page-26.webp?v=d9c2f36048bc", "e6621f706832"]],
    ["27", ["page-27.webp?v=32cb58f4c739", "9a5bb9fcdaeb"]],
    ["28", ["page-28.webp?v=49bf0a22dc19", "fca448611f95"]],
    ["29", ["page-29.webp?v=af711c280b1f", "8bc07dcb56ec"]],
    ["30", ["page-30.webp?v=505a08ba25d3", "31baf9fd7ee6"]],
    ["31", ["page-31.webp?v=5f4babc073d1", "0c0ff712d776"]],
    ["32", ["page-32.webp?v=70bb63cd3b29", "2b73a8ffb3ca"]],
    ["33", ["page-33.webp?v=e7e1fa8afe34", "cc6d432930ba"]],
    ["34", ["page-34.webp?v=7f664f06d6b9", "402df0d1c838"]],
    ["35", ["page-35.webp?v=36c6c2825acf", "6c892daec0e6"]],
    ["36", ["page-36.webp?v=fa75c4e887b5", "ba41ec435aaa"]],
    ["37", ["page-37.webp?v=2a42f6daf6ad", "102f8d12dc0e"]],
    ["38", ["page-38.webp?v=ecf35ba94e31", "c6070370190c"]],
    ["39", ["page-39.webp?v=f4326f7aaec4", "89669eea7400"]],
    ["40", ["page-40.webp?v=cc97d01dcef7", "d87aae93b1e3"]],
    ["41", ["page-41.webp?v=c7136f06de08", "a42ba2cc2235"]],
    ["42", ["page-42.webp?v=73f72cdd4d98", "c785fd73da97"]],
    ["43", ["page-43.webp?v=00c193b10317", "5163465ed856"]]
  ]);
  const key = 'lighthouse-rose.illustrations';
  const list = document.querySelector('.jump-nav');
  const overlay = document.getElementById('zoom-overlay');
  const bar = document.querySelector('.zoom-bar');
  const enlarged = document.getElementById('zoom-img');
  const sheets = Array.from(document.querySelectorAll('.reader .page'), page => {
    const image = page.querySelector('.comic-page img');
    const pair = ink.get(page.dataset.script);
    if (!image || !pair) return null;
    // The generator stamps each color image with its content hash. An edit
    // can change the dialogue while keeping the same script ID.
    const [file, version] = pair;
    if (new URL(image.src).searchParams.get('v') !== version) return null;
    return { image, color: image.src, ink: new URL(file, document.currentScript.src).href };
  });
  // Enable the choice only for a complete, one-to-one set of script IDs.
  // A new edition can add sheets before the matching ink pages are ready.
  if (!list || !overlay || !bar || !enlarged || !sheets.length || sheets.includes(null)) return;
  if (sheets.length !== ink.size || new Set(sheets.map(s => s.ink)).size !== ink.size) return;

  function menu(parent) {
    const wrap = document.createElement('label');
    wrap.className = 'art-choice';
    const select = document.createElement('select');
    select.setAttribute('aria-label', 'Illustration style');
    select.title = 'Illustration style';
    select.add(new Option('Color', 'color'));
    select.add(new Option('Ink & gold', 'ink'));
    let pointer = false;
    select.addEventListener('pointerdown', () => { pointer = true; });
    select.addEventListener('change', () => {
      choose(select.value, true);
      if (pointer && parent === bar) bar.querySelector('#zoom-close-btn')?.focus({ preventScroll: true });
      if (pointer && parent === list) select.blur();
      pointer = false;
    });
    // Arrow keys select an option. Keep the viewer’s zoom shortcuts available.
    select.addEventListener('keydown', event => {
      pointer = false;
      if (event.key.startsWith('Arrow')) event.stopPropagation();
    });
    wrap.append(select);
    parent.prepend(wrap);
    return select;
  }
  // Only the number strip scrolls horizontally. The style menu never
  // covers the focused link, even at the end of the strip on a phone.
  const links = document.createElement('div');
  links.className = 'folio-links';
  links.append(...list.childNodes);
  list.append(links);
  const menus = [menu(list), menu(bar)];
  // Keep the menu and the enabled zoom controls in the same tab cycle.
  document.addEventListener('keydown', event => {
    if (overlay.hidden || event.key !== 'Tab' || event.defaultPrevented) return;
    const controls = overlay.querySelectorAll('select, button:enabled');
    const first = controls[0];
    const last = controls[controls.length - 1];
    if (event.target === (event.shiftKey ? first : last) || !overlay.contains(event.target)) {
      event.preventDefault();
      (event.shiftKey ? last : first).focus();
    }
  });
  const notices = [document.body, overlay].map(parent => {
    const notice = document.createElement('p');
    notice.className = 'art-notice';
    notice.setAttribute('role', 'status');
    parent.append(notice);
    return notice;
  });
  let choice;
  let selection;
  let retry = false;
  let timer;

  function preference() {
    const requested = new URL(location.href).searchParams.get('style');
    if (requested === 'ink' || requested === 'color') return requested;
    try { return localStorage.getItem(key) === 'ink' ? 'ink' : 'color'; }
    catch { return 'color'; }
  }
  function visiblePage() {
    // A reader may have scrolled several sheets since using the jump links.
    const top = list.getBoundingClientRect().bottom;
    let best = 0;
    let page = null;
    for (const sheet of sheets) {
      const rect = sheet.image.getBoundingClientRect();
      const height = Math.min(rect.bottom, innerHeight) - Math.max(rect.top, top);
      if (height > best) {
        best = height;
        page = sheet.image.closest('.page');
      }
    }
    return page;
  }
  function zoomSheet() {
    return !overlay.hidden && sheets.find(sheet => sheet.image.src === enlarged.src);
  }
  function bookmark(page, style) {
    const url = new URL(location.href);
    if (style) url.searchParams.set('style', style);
    if (page) url.hash = page.id;
    if (url.href === location.href || !url.searchParams.has('style')) return;
    try { history.replaceState(history.state, '', url); } catch { /* Local file. */ }
  }
  function choose(style, save) {
    clearTimeout(timer);
    notices.forEach(notice => { notice.textContent = ''; });
    const open = zoomSheet();
    choice = style;
    // Several requests may have failed together. Bypass cached errors on retry.
    if (style === 'ink' && retry) {
      const time = Date.now();
      for (const sheet of sheets) {
        const url = new URL(sheet.ink);
        url.searchParams.set('retry', time);
        sheet.ink = url.href;
      }
      retry = false;
    }
    menus.forEach(select => {
      select.value = style;
      select.parentElement.dataset.style = style;
    });
    // Both images have the same dimensions. Reuse the elements and their
    // transform, so even a magnified detail stays in exactly the same place.
    for (const sheet of sheets) {
      if (sheet.image.src !== sheet[style]) sheet.image.src = sheet[style];
    }
    if (open && enlarged.src !== open[style]) enlarged.src = open[style];
    if (!save) return;
    selection = style;
    try { localStorage.setItem(key, style); } catch { /* Preference is optional. */ }
    bookmark(open ? open.image.closest('.page') : (scrollY > 0 ? visiblePage() : document.body), style);
  }

  function unavailable(event) {
    if (choice !== 'ink' || !sheets.some(sheet => sheet.ink === event.target.src)) return;
    // A network failure is temporary. Keep the reader's preference and link.
    retry = true;
    choose('color', false);
    const notice = notices[overlay.hidden ? 0 : 1];
    notice.textContent = 'An ink page could not load. Showing color. Select Ink & gold to retry.';
    timer = setTimeout(() => { notice.textContent = ''; }, 6500);
  }
  sheets.forEach(sheet => sheet.image.addEventListener('error', unavailable));
  enlarged.addEventListener('error', unavailable);
  // Keep shared edition links on the page currently being read.
  new MutationObserver(() => {
    const open = zoomSheet();
    if (open) bookmark(open.image.closest('.page'));
  }).observe(enlarged, { attributes: true, attributeFilter: ['src'] });
  function afterScroll() {
    if (overlay.hidden && new URL(location.href).searchParams.has('style')) {
      bookmark(scrollY > 0 ? visiblePage() : document.body);
    }
  }
  if ('onscrollend' in document) {
    document.addEventListener('scrollend', afterScroll);
  } else {
    let pending;
    document.addEventListener('scroll', () => {
      clearTimeout(pending);
      pending = setTimeout(afterScroll, 180);
    }, { passive: true });
  }
  // In-document history moves through pages. Never retry a failed download
  // or undo a selection because the reader used a page number or Back.
  window.addEventListener('popstate', () => {
    if (selection) bookmark(null, selection);
  });
  choose(preference(), false);
})();
