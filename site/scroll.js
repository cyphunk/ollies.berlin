// scroll.js
//
// The karte is one list, and a tap on a dish opens its picture inside the list.
// A dish low on the screen would open below the edge. This moves the page just far enough to show
// the open dish, its name and its whole picture. If it is in view already, nothing moves.
// There is no animation: the page is simply further down.
//
// Only the karte loads this file. build.py does not touch it.

document.addEventListener('toggle', function (event) {
  var dish = event.target;
  if (!dish.open) return;                                   // a dish that closes needs nothing
  function show() { dish.scrollIntoView({ block: 'nearest' }); }
  show();
  var picture = dish.querySelector('img, video');           // the picture may arrive a moment later
  if (picture && !picture.complete) picture.addEventListener('load', show);
}, true);
