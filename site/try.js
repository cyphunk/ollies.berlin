// try.js
//
// A small menu at the bottom right of every page, only for trying things out:
//
//   menu:       mono, playfair          the font of the first line (ollie's karte wir <3)
//   menu case:  lower, Camel, UPPER     the first line in small letters, with a capital at the start of
//                                       every word, or all in capitals (then 1pt smaller)
//   text:       mono, playfair, sans    the font of all other text. sans = the plain font the phone or
//                                       computer already has (Roboto on Android, San Francisco on Apple)
//   size:       +0, +2, +3, +4          all text as it is, or 2pt, 3pt or 4pt bigger
//   image:      none, img1, img2 ...    a picture for the first page and for wir, and the other pictures
//                                       of a dish that has more than one (DISH_PICS in build.py)
//
// What you pick is kept in the browser (localStorage), so it stays while you click from page to page.
// Some browsers keep nothing between pages that are opened from a folder (not from a web server).
// So the picks are also written behind every link of the page, like karte/#menu=play&case=upper,
// and the next page reads them from its own address.
//
// TO SWITCH IT OFF: set TRY = False in build.py and run it again. Every page then loses its one
// <script src="try.js"> line and shows what is set in build.py. Then this file can be deleted.
// Nothing else on the site needs it.

(function () {
  var html = document.documentElement;

  function get(key) { try { return localStorage.getItem(key) || ''; } catch (e) { return ''; } }
  function set(key, value) { try { localStorage.setItem(key, value); } catch (e) {} }

  // ---------------------------------------------------------------- fonts, capitals and size
  // menu: 'mono' or 'play'. text: 'mono', 'play' or 'sans'. case: 'lower', 'title' or 'upper'.
  // size: '0' = as it is, '2' = all text 2pt bigger, '3' = 3pt bigger, '4' = 4pt bigger.
  // the looks themselves are in style.css (.menu-play, .text-play, .text-sans, .case-title, .case-upper, .size-2 ...)

  var built = html.className;                                       // what build.py wrote into <html>
  function from(re, none) { return (re.exec(built) || [0, none])[1]; }
  // what a visitor sees without a pick: MENU_FONT, TEXT_FONT, CASE and SIZE in build.py
  var normal = { menu: from(/menu-(\w+)/, 'mono'), text: from(/text-(\w+)/, 'mono'),
                 'case': from(/case-(\w+)/, 'lower'), size: from(/size-(\d)/, '0') };
  // WIDE_PHONE in build.py: on a wide phone the normal size is a bigger one. the same widths as in style.css
  var wide = (/wide-(\d)/.exec(built) || [])[1];
  if (wide && window.matchMedia && matchMedia('(min-width: 402px) and (max-width: 600px)').matches) normal.size = wide;

  var allowed = { menu: ['mono', 'play'], text: ['mono', 'play', 'sans'],
                  'case': ['lower', 'title', 'upper'], size: ['0', '2', '3', '4'] };
  var pick = {};
  for (var k in allowed) {
    var v = (new RegExp('[#&]' + k + '=(\\w+)').exec(location.hash) || [])[1] || get('ollies_pick_' + k) || normal[k];
    pick[k] = allowed[k].indexOf(v) >= 0 ? v : normal[k];
  }

  function showLook() {
    var c = [];
    if (pick.menu != 'mono') c.push('menu-' + pick.menu);
    if (pick.text != 'mono') c.push('text-' + pick.text);
    if (pick['case'] != 'lower') c.push('case-' + pick['case']);
    if (pick.size != '0') c.push('size-' + pick.size);
    html.className = c.join(' ');
  }
  showLook();                       // right away, so the page does not flicker

  // write the picks behind every link to another page of this site (not behind links to other sites),
  // like karte/#menu=play&size=2. only what differs from build.py
  function picksIntoLinks() {
    var picks = [];
    for (var k in allowed) if (pick[k] != normal[k]) picks.push(k + '=' + pick[k]);
    var tail = picks.length ? '#' + picks.join('&') : '';
    var links = document.querySelectorAll('a[href]');
    for (var n = 0; n < links.length; n++) {
      var a = links[n], href = a.getAttribute('href');
      if (/^(https?:|mailto:|tel:|#)/.test(href)) continue;
      a.setAttribute('href', href.replace(/#.*$/, '') + tail);
    }
    try { history.replaceState(null, '', location.pathname + location.search + tail); } catch (e) {}
  }

  // only a real pick is kept, so a new normal setting in build.py shows up
  function choose(k, v) { pick[k] = v; set('ollies_pick_' + k, v); showLook(); picksIntoLinks(); }

  // ---------------------------------------------------------------- picture
  // the first page and wir have a <div class="pic choice">, and a dish with more than one picture has a
  // <div class="pic" data-pics="...">. '0' = none, '1' = img1, '2' = img2 ...

  var box, pics = [], phonePics = [], picKey = 'ollies_pic_' + location.pathname, pic = '0';

  // a photo, or a film (.mp4) that plays without sound, again and again. the same lines as picture() in build.py
  function tag(file, alt) {
    if (/\.mp4$/.test(file))
      return '<video src="' + file + '" poster="' + file.replace(/\.mp4$/, '.jpg') + '" autoplay muted loop playsinline' +
             ' aria-label="' + alt + '"></video>';
    return '<img src="' + file + '" alt="' + alt + '">';
  }

  function showPic() {
    var n = parseInt(pic, 10) - 1, file = pics[n], phone = phonePics[n];
    var img = file ? tag(file, box.getAttribute('data-alt') || '') : '';
    if (file && phone && phone != '-')      // a second file that phones show instead (PHONE in build.py)
      img = '<picture><source media="(max-width: 600px)" srcset="' + phone + '">' + img + '</picture>';
    box.hidden = !file;
    box.innerHTML = img;
    var film = box.querySelector('video');
    if (film) { film.muted = true; var p = film.play(); if (p && p['catch']) p['catch'](function () {}); }
    // a dish page has scroll.js, which brings the picture into view on a phone. tell it about the new one
    if (window.showPicture) {
      window.picture = box.querySelector('img, video');
      if (window.picture) window.picture.addEventListener(film ? 'loadeddata' : 'load', window.showPicture);
    }
  }

  // ---------------------------------------------------------------- the menu

  function link(text, on, click) {
    var a = document.createElement('a');
    a.href = '#';
    a.textContent = text;
    a.style.textDecoration = on ? 'underline' : 'underline line-through';   // crossed out = not chosen
    a.onclick = function () { click(); draw(); return false; };
    return a;
  }

  function line(menu, label, links) {
    var div = document.createElement('div');
    div.appendChild(document.createTextNode(label + ': '));
    for (var n = 0; n < links.length; n++) {
      if (n) div.appendChild(document.createTextNode(', '));
      div.appendChild(links[n]);
    }
    menu.appendChild(div);
  }

  // the menu is see-through (0.3) from the start. with the mouse over it it is fully there,
  // and after a tap on a phone it stays fully there for 5 seconds, then is see-through again
  function fade(menu) {
    var timer;
    function full() { clearTimeout(timer); menu.style.opacity = '1'; }
    function later() { clearTimeout(timer); timer = setTimeout(function () { menu.style.opacity = '0.3'; }, 5000); }
    menu.style.opacity = '0.3';                    // before the transition is set, so it does not fade in on load
    menu.style.transition = 'opacity 0.6s';
    // a phone also says "mouse over" when tapped, and never "mouse away". so only a real mouse counts here
    menu.addEventListener('pointerenter', function (e) { if (e.pointerType == 'mouse') full(); });
    menu.addEventListener('pointerleave', function (e) { if (e.pointerType == 'mouse') { clearTimeout(timer); menu.style.opacity = '0.3'; } });
    menu.addEventListener('touchstart', function () { full(); later(); }, { passive: true });
  }

  function draw() {
    var menu = document.getElementById('try');
    if (!menu) {
      menu = document.createElement('div');
      menu.id = 'try';
      menu.style.cssText = 'position:fixed; right:0; bottom:0; z-index:9; padding:0 4px; text-align:right;' +
                           'background:#fdfcfa; font:12px/21px "Courier New",Courier,monospace; letter-spacing:0';
      document.body.appendChild(menu);
      fade(menu);
    }
    menu.innerHTML = '';

    // one line each. the words are the choices, the one in use is not crossed out
    // [what is picked, the word shown before the choices, the choices]
    var lines = [['menu', 'menu', [['mono', 'mono'], ['playfair', 'play']]],
                 ['case', 'menu case', [['lower', 'lower'], ['Camel', 'title'], ['UPPER', 'upper']]],
                 ['text', 'text', [['mono', 'mono'], ['playfair', 'play'], ['sans', 'sans']]],
                 ['size', 'size', [['+0', '0'], ['+2', '2'], ['+3', '3'], ['+4', '4']]]];
    for (var l = 0; l < lines.length; l++) (function (k, label, choices) {
      var links = [];
      for (var n = 0; n < choices.length; n++) (function (word, v) {
        links.push(link(word, pick[k] == v, function () { choose(k, v); }));
      })(choices[n][0], choices[n][1]);
      line(menu, label, links);
    })(lines[l][0], lines[l][1], lines[l][2]);

    if (box) {
      var links = [link('none', pic == '0', function () { pic = '0'; set(picKey, pic); showPic(); })];
      for (var n = 1; n <= pics.length; n++) (function (n) {
        links.push(link('img' + n, pic == String(n), function () { pic = String(n); set(picKey, pic); showPic(); }));
      })(n);
      line(menu, 'image', links);
    }
  }

  document.addEventListener('DOMContentLoaded', function () {
    box = document.querySelector('.pic[data-pics]');
    if (box) {
      pics = box.getAttribute('data-pics').split(' ');
      phonePics = (box.getAttribute('data-phone') || '').split(' ');
      var shown = box.getAttribute('data-shown');
      pic = get(picKey) || shown;                              // nothing picked yet: what the page shows anyway
      if (parseInt(pic, 10) > pics.length) pic = shown;        // a pick for a picture that is not there any more
      if (pic != shown) showPic();                             // only if another one was picked: the page's own stays untouched
    }
    picksIntoLinks();
    draw();
  });
})();
