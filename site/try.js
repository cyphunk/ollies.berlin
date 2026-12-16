// try.js
//
// A small menu at the bottom right of every page, only for trying things out:
//
//   font:  full, menu, plain   playfair display on the whole page, or in the first line only, or plain typewriter everywhere
//   size:  +0, +2, +3, +4      all text as it is, or 2pt, 3pt or 4pt bigger
//   image: none, img1, img2    a picture for the first page and for wir
//
// What you pick is kept in the browser (localStorage), so it stays while you click from page to page.
// Some browsers keep nothing between pages that are opened from a folder (not from a web server).
// So the font is also written behind every link of the page, like karte/#font=full,
// and the next page reads it from its own address.
//
// TO SWITCH IT OFF: set TRY = False in build.py and run it again. Every page then loses its one
// <script src="try.js"> line and shows what is set in build.py. Then this file can be deleted.
// Nothing else on the site needs it.

(function () {
  var html = document.documentElement;

  function get(key) { try { return localStorage.getItem(key) || ''; } catch (e) { return ''; } }
  function set(key, value) { try { localStorage.setItem(key, value); } catch (e) {} }

  // ---------------------------------------------------------------- font and size
  // font: 'full' = playfair everywhere, 'menu' = playfair in the first line only, 'plain' = typewriter everywhere.
  // size: '0' = as it is, '2' = all text 2pt bigger, '3' = 3pt bigger, '4' = 4pt bigger.
  // the looks themselves are in style.css (.font-full, .font-menu, .size-2, .size-4)

  var built = html.className;                                       // what build.py wrote into <html>
  var normalFont = (/font-(\w+)/.exec(built) || [0, 'plain'])[1];   // FONT in build.py
  var normalSize = (/size-(\d)/.exec(built) || [0, '0'])[1];        // SIZE in build.py
  // WIDE_PHONE in build.py: on a wide phone the normal size is a bigger one. the same widths as in style.css
  var wide = (/wide-(\d)/.exec(built) || [])[1];
  if (wide && window.matchMedia && matchMedia('(min-width: 402px) and (max-width: 600px)').matches) normalSize = wide;
  var font = (/font=(\w+)/.exec(location.hash) || [])[1] || get('ollies_font_pick') || normalFont;
  var size = (/size=(\d)/.exec(location.hash) || [])[1] || get('ollies_size_pick_2') || normalSize;
  if (font != 'full' && font != 'menu' && font != 'plain') font = normalFont;
  if (size != '0' && size != '2' && size != '3' && size != '4') size = normalSize;

  function showFont() {
    html.className = (font == 'plain' ? '' : 'font-' + font) + (size == '0' ? '' : ' size-' + size);
  }
  showFont();                       // right away, so the page does not flicker

  // write the picks behind every link to another page of this site (not behind links to other sites),
  // like karte/#font=menu&size=2
  function fontIntoLinks() {
    var picks = [];
    if (font != normalFont) picks.push('font=' + font);
    if (size != normalSize) picks.push('size=' + size);
    var tail = picks.length ? '#' + picks.join('&') : '';
    var links = document.querySelectorAll('a[href]');
    for (var n = 0; n < links.length; n++) {
      var a = links[n], href = a.getAttribute('href');
      if (/^(https?:|mailto:|tel:|#)/.test(href)) continue;
      a.setAttribute('href', href.replace(/#.*$/, '') + tail);
    }
    try { history.replaceState(null, '', location.pathname + location.search + tail); } catch (e) {}
  }

  // only a real pick is kept, so a new normal font or size in build.py shows up
  function pickFont(name) { font = name; set('ollies_font_pick', font); showFont(); fontIntoLinks(); }
  function pickSize(name) { size = name; set('ollies_size_pick_2', size); showFont(); fontIntoLinks(); }

  // ---------------------------------------------------------------- picture
  // only the first page and wir have a <div class="pic choice">. '0' = none, '1' = img1, '2' = img2 ...

  var box, pics = [], phonePics = [], picKey = 'ollies_pic_' + location.pathname, pic = '0';

  function showPic() {
    var n = parseInt(pic, 10) - 1, file = pics[n], phone = phonePics[n];
    var img = file ? '<img src="' + file + '" alt="">' : '';
    if (file && phone && phone != '-')      // a second file that phones show instead (PHONE in build.py)
      img = '<picture><source media="(max-width: 600px)" srcset="' + phone + '">' + img + '</picture>';
    box.hidden = !file;
    box.innerHTML = img;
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

  // the menu shows fully for 5 seconds, then becomes half see-through.
  // with the mouse over it (or after a tap on a phone) it is fully there again
  function fade(menu) {
    var timer;
    function full() { clearTimeout(timer); menu.style.opacity = '1'; }
    function later() { clearTimeout(timer); timer = setTimeout(function () { menu.style.opacity = '0.5'; }, 5000); }
    menu.style.transition = 'opacity 0.6s';
    menu.addEventListener('mouseenter', full);
    menu.addEventListener('mouseleave', function () { clearTimeout(timer); menu.style.opacity = '0.5'; });
    menu.addEventListener('touchstart', function () { full(); later(); }, { passive: true });
    full(); later();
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

    line(menu, 'font', [
      link('full', font == 'full', function () { pickFont('full'); }),
      link('menu', font == 'menu', function () { pickFont('menu'); }),
      link('plain', font == 'plain', function () { pickFont('plain'); })
    ]);

    line(menu, 'size', [
      link('+0', size == '0', function () { pickSize('0'); }),
      link('+2', size == '2', function () { pickSize('2'); }),
      link('+3', size == '3', function () { pickSize('3'); }),
      link('+4', size == '4', function () { pickSize('4'); })
    ]);

    if (box) {
      var links = [link('none', pic == '0', function () { pic = '0'; set(picKey, pic); showPic(); })];
      for (var n = 1; n <= pics.length; n++) (function (n) {
        links.push(link('img' + n, pic == String(n), function () { pic = String(n); set(picKey, pic); showPic(); }));
      })(n);
      line(menu, 'image', links);
    }
  }

  document.addEventListener('DOMContentLoaded', function () {
    box = document.querySelector('.pic.choice');
    if (box) {
      pics = box.getAttribute('data-pics').split(' ');
      phonePics = (box.getAttribute('data-phone') || '').split(' ');
      pic = get(picKey) || box.getAttribute('data-shown');     // nothing picked yet: what the page shows anyway
      showPic();
    }
    fontIntoLinks();
    draw();
  });
})();
