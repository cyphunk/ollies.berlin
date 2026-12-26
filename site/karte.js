// karte.js
//
// Two small helpers for the karte, where a tap on a dish opens its picture inside the list.
// The opening and closing itself is done by the browser (every dish is a <details>), not here.
//
// 1. Only one dish is open at a time. Newer browsers do this by themselves, because all dishes carry
//    name="karte". Older ones (before about 2024) leave the others open, so here they are closed.
// 2. A dish low on the screen would open below the edge. The page moves just far enough to show
//    the open dish, its name and its whole picture. If it is in view already, nothing moves.
//    There is no animation: the page is simply further down.
//
// Only the karte loads this file. build.py does not touch it.

document.addEventListener('toggle', function (event) {
  var dish = event.target;
  if (!dish.open) return;                                   // a dish that closes needs nothing

  var all = dish.parentNode.querySelectorAll('details');    // 1. close every other dish of the list
  for (var n = 0; n < all.length; n++) if (all[n] != dish) all[n].open = false;

  function show() { dish.scrollIntoView({ block: 'nearest' }); }      // 2. bring the open dish into view
  show();
  var picture = dish.querySelector('img, video');           // the picture may arrive a moment later
  if (picture && !picture.complete) picture.addEventListener('load', show);
}, true);
