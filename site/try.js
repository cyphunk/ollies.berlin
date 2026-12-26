(function () {
  var html = document.documentElement;

  function get(key) { try { return localStorage.getItem(key) || ''; } catch (e) { return ''; } }
  function set(key, value) { try { localStorage.setItem(key, value); } catch (e) {} }

  var built = html.className;
  function from(re, none) { return (re.exec(built) || [0, none])[1]; }
  var normal = { menu: from(/menu-(\w+)/, 'mono'), text: from(/text-(\w+)/, 'mono'),
                 'case': from(/case-(\w+)/, 'lower'), size: from(/size-(\d)/, '0') };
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
  showLook();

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
    var dish = location.hash && location.hash.indexOf('=') < 0;
    if (!dish) try { history.replaceState(null, '', location.pathname + location.search + tail); } catch (e) {}
  }

  function choose(k, v) { pick[k] = v; set('ollies_pick_' + k, v); showLook(); picksIntoLinks(); }

  var box, pics = [], phonePics = [], picKey = 'ollies_pic_' + location.pathname, pic = '0';

  function tag(file, alt) {
    if (/\.mp4$/.test(file))
      return '<video src="' + file + '" poster="' + file.replace(/\.mp4$/, '.jpg') + '" autoplay muted loop playsinline' +
             ' aria-label="' + alt + '"></video>';
    return '<img src="' + file + '" alt="' + alt + '">';
  }

  function showPic() {
    var n = parseInt(pic, 10) - 1, file = pics[n], phone = phonePics[n];
    var img = file ? tag(file, box.getAttribute('data-alt') || '') : '';
    if (file && phone && phone != '-')
      img = '<picture><source media="(max-width: 600px)" srcset="' + phone + '">' + img + '</picture>';
    box.hidden = !file;
    box.innerHTML = img;
    var film = box.querySelector('video');
    if (film) { film.muted = true; var p = film.play(); if (p && p['catch']) p['catch'](function () {}); }
  }

  function link(text, on, click) {
    var a = document.createElement('a');
    a.href = '#';
    a.textContent = text;
    a.style.textDecoration = on ? 'underline' : 'underline line-through';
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

  function fade(menu) {
    var timer;
    function full() { clearTimeout(timer); menu.style.opacity = '1'; }
    function later() { clearTimeout(timer); timer = setTimeout(function () { menu.style.opacity = '0.3'; }, 5000); }
    menu.style.opacity = '0.3';
    menu.style.transition = 'opacity 0.6s';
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
      pic = get(picKey) || shown;
      if (parseInt(pic, 10) > pics.length) pic = shown;
      if (pic != shown) showPic();
    }
    picksIntoLinks();
    draw();
  });
})();
