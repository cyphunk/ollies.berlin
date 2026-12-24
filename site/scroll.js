// scroll.js
//
// On a phone the picture of the open dish can start below the edge of the screen.
// This scrolls the page just far enough to show the whole picture, with the next line of the list under it.
// If the picture is in view already, nothing moves.
// (On a computer the picture always sits in the middle of the window, so nothing happens there.)
//
// Only the pages with a picture that opens inside a list load this file: the dish pages.
// build.py does not touch it.

var picture = document.querySelector('.pic img, .pic video');     // a photo, or a film

function showPicture() {
  picture.scrollIntoView({ block: 'nearest' });
}

if (picture.complete || picture.readyState > 0) showPicture();           // the picture is there already
else picture.onload = picture.onloadedmetadata = showPicture;            // or as soon as it has arrived
