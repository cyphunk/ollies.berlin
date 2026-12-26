document.addEventListener('toggle', function (event) {
  var dish = event.target;
  if (!dish.open) return;

  var all = dish.parentNode.querySelectorAll('details');
  for (var n = 0; n < all.length; n++) if (all[n] != dish) all[n].open = false;

  var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function show() { dish.scrollIntoView({ block: 'nearest', behavior: calm ? 'auto' : 'smooth' }); }
  show();
  var picture = dish.querySelector('img, video');
  if (picture && !picture.complete) picture.addEventListener('load', show);
}, true);
