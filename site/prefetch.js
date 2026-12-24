// prefetch.js
// (build.py writes this file. change the lists there, not here.)
//
// A little while after a page has finished loading, this quietly fetches the other pages, one after the other.
// The browser keeps them, so the next click needs no waiting.
// Order: first the pages of the top line, then every dish, then the <3 pages.
// It does this once per visit: the next page carries on where this one stopped, or does nothing if all is fetched.

var MENU = [
  "./",
  "karte/",
  "wir/",
  "%3C3/",
  "innen.jpg",
  "wir/ollie_phone.png"
];

var KARTE = [
  "karte/rinderbacken.html",
  "karte/rinderbacken_2.jpg",
  "karte/schweinenacken.html",
  "karte/schweinenacken.jpg",
  "karte/backfisch.html",
  "karte/backfisch_3.jpg",
  "karte/veganes_cheesesteak.html",
  "karte/veganes_cheesesteak_2.jpg",
  "karte/haehnchenkroketten.html",
  "karte/haehnchenkroketten.jpg",
  "karte/rosenkohl.html",
  "karte/rosenkohl.jpg",
  "karte/kartoffelgratin.html",
  "karte/kartoffelgratin.jpg",
  "karte/hausgemachte_pickles.html",
  "karte/hausgemachte_pickles.jpg",
  "karte/layali_beirut.html",
  "karte/layali_beirut.jpg"
];

var HERZ = [
  "%3C3/rabia_salfiti.html",
  "%3C3/rabia_salfiti.jpg",
  "%3C3/dahlia_barakat.html",
  "%3C3/dahlia_barakat.jpg"
];

// the folder this file is in. the lists above start from there
var ROOT = document.currentScript.src.replace(/prefetch\.js.*$/, '');

// how long to wait after the page is completely there, in thousandths of a second
var WAIT = 1500;

// how many files of the list are fetched already in this visit. the browser tab remembers the number,
// so nothing is fetched twice while someone clicks from page to page
function fetchedSoFar() {
  try { return Number(sessionStorage.getItem('ollies_fetched')) || 0; } catch (e) { return 0; }
}
function remember(count) {
  try { sessionStorage.setItem('ollies_fetched', count); } catch (e) {}
}

// fetch one file, all of it. 'force-cache' means: if the browser has a copy already, it takes that
// and does not ask the server at all. if it fails, never mind
function fetchOne(file) {
  return fetch(ROOT + file, { cache: 'force-cache' })
    .then(function (answer) { return answer.blob(); })
    .catch(function () {});
}

// fetch a list of files, one after the other, in the order of the list.
// it starts after the files that were fetched on the pages before
function fetchInOrder(files) {
  var n = fetchedSoFar();
  function next() {
    if (n >= files.length) return;
    fetchOne(files[n]).then(function () { n++; remember(n); next(); });
  }
  next();
}

// a phone can ask to save data. then the photos are left out and only the pages are fetched
function withoutPhotos(files) {
  return files.filter(function (file) { return !/\.(jpg|png|webp|mp4)$/.test(file); });
}

// start only when this page is completely there and has had a moment to settle, so it is never slowed down
window.addEventListener('load', function () {
  var files = MENU.concat(KARTE, HERZ);
  if (navigator.connection && navigator.connection.saveData) files = withoutPhotos(files);
  setTimeout(function () { fetchInOrder(files); }, WAIT);
});
