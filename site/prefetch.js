var MENU = [
  "./",
  "karte/",
  "wir/",
  "%3C3/",
  "innen.jpg",
  "wir/ollie_phone.png"
];

var KARTE = [
  "karte/rinderbacken_2.jpg",
  "karte/schweinenacken.jpg",
  "karte/backfisch_3.jpg",
  "karte/veganes_cheesesteak_2.jpg",
  "karte/haehnchenkroketten.jpg",
  "karte/rosenkohl.jpg",
  "karte/kartoffelgratin.jpg",
  "karte/hausgemachte_pickles.jpg",
  "karte/layali_beirut.jpg"
];

var HERZ = [
  "%3C3/rabia_salfiti.html",
  "%3C3/rabia_salfiti.jpg",
  "%3C3/dahlia_barakat.html",
  "%3C3/dahlia_barakat.jpg",
  "%3C3/daniella_rosenblat.html",
  "%3C3/tabea_bruns.html"
];

var ROOT = document.currentScript.src.replace(/prefetch\.js.*$/, '');

var WAIT = 1500;

function fetchedSoFar() {
  try { return Number(sessionStorage.getItem('ollies_fetched')) || 0; } catch (e) { return 0; }
}
function remember(count) {
  try { sessionStorage.setItem('ollies_fetched', count); } catch (e) {}
}

function fetchOne(file) {
  return fetch(ROOT + file, { cache: 'force-cache' })
    .then(function (answer) { return answer.blob(); })
    .catch(function () {});
}

function fetchInOrder(files) {
  var n = fetchedSoFar();
  function next() {
    if (n >= files.length) return;
    fetchOne(files[n]).then(function () { n++; remember(n); next(); });
  }
  next();
}

function withoutPhotos(files) {
  return files.filter(function (file) { return !/\.(jpg|png|webp|mp4)$/.test(file); });
}

window.addEventListener('load', function () {
  var files = MENU.concat(KARTE, HERZ);
  if (navigator.connection && navigator.connection.saveData) files = withoutPhotos(files);
  setTimeout(function () { fetchInOrder(files); }, WAIT);
});
