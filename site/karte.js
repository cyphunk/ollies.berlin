document.addEventListener('toggle', function (event) {
  var name = event.target, dish = name.parentNode;
  if (!name.open) return;

  var all = document.querySelectorAll('details');
  for (var n = 0; n < all.length; n++) if (all[n] != name) all[n].open = false;

  var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  dish.scrollIntoView({ block: 'nearest', behavior: calm ? 'auto' : 'smooth' });
}, true);

var named = location.hash.length > 1 && document.getElementById(location.hash.slice(1));
var computer = window.matchMedia && matchMedia('(min-width: 601px)').matches;
if (named && computer && named.querySelector('details')) named.querySelector('details').open = true;
