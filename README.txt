ollie's website

look at it:    upload it, or start a small web server in the site folder:
               python3 -m http.server   and then open http://localhost:8000
               (opening site/index.html straight from the folder shows the first page,
               but its links go to folders like karte/ and only work on a web server.)
put it online: upload everything inside site/ to the web server.

how it is      plain html, one file per page. the looks are in one file, site/style.css,
written:       which every page loads. a page that needs a few lines of style of its own
               has them in its head (WIR_STYLE, KARTE_STYLE, START_STYLE in build.py).
               the layout needs no script: the style does what script.js did on the old
               fiamaraddi pages (small open word with its list under it, picture in the middle).
style:         change site/style.css directly. build.py never touches it.
the karte:     all dishes are on one page, karte/, as one list. a tap on a dish opens its
               description and picture right under its name, a second tap closes it, and
               opening another dish closes the open one. the browser does this by itself
               (every dish is a <details>). only older browsers need help with closing
               the other dish: a few lines in site/karte.js.
               karte/#backfisch opens the backfisch. the old dish pages (karte/backfisch.html)
               only send the visitor on to that address.
               karteflat.html is a try-out that no page links to: every dish with its
               picture, one under the other, nothing to tap.
scrolling:     a dish low on the screen would open below the edge. site/karte.js
               (a few lines, loaded by the karte only) lets the page glide just far enough
               to show it. this is the only movement on the site. a phone that is set to
               "reduce motion" jumps there instead. the room for the square picture is kept
               free before the picture has arrived (aspect-ratio in KARTE_STYLE), so the
               page knows at once how far to go. build.py never touches karte.js.
               on a phone every page also ends with three empty lines (in style.css),
               so the last link does not sit on the bottom edge.
texts, menu,   are at the top of build.py. change them there, run "python3 build.py",
names:         and the html pages are written again. pictures are not touched.
pictures:      a real photo replaces a placeholder under the same file name
               (for example site/karte/rinderbacken.jpg). a dish without a photo:
               set "True" in its line in KARTE to "False".
               a picture sits in the middle of the window, at most 640px wide or high.
               on wir the picture sits low, because of the text
               (60vh in WIR_STYLE = at most 60% of the window height).
               wir/ollie.png has a lot of empty space above the dog. that keeps the dog
               small and low on a computer. phones show wir/ollie_phone.png instead,
               the same drawing without the empty space (PHONE in build.py).
               on a phone: a dish picture opens right under the dish name,
               and the description lies on top of the picture.
               the <3 pictures and the first-page picture do not open inside the text:
               on a phone too they sit in the middle of the screen ("mid" in style.css).
               the wir picture comes under the text and starts 3 lines before it ends
               (the 3 is in WIR_STYLE too).
               more than one picture for a dish: DISH_SHOWN in build.py says which one
               a visitor sees. the others stay in the folder (DISH_PICS lists them, as a
               reminder). to switch, change the file name in DISH_SHOWN.
               a film is a small .mp4 without sound that plays again and again, with a
               .jpg of the same name as its still picture (veganes_cheesesteak_film).
               a .webp can be a row of stills (veganes_cheesesteak_stopmotion).
               veganes_cheesesteak_mix is both: the label and the bun move, the layers are stills.
               the first page has two to choose from: innen.jpg and aussen.jpg (START_PICS).

old copies:    a browser keeps style.css and the scripts for a while and may go on using an
               old copy after a change. so build.py writes a short mark behind their address
               in every page (style.css?v=67b022). the mark changes when the file changes.
               a page that is open already still needs one reload to get the new page.

the try-menu:  the lines at the bottom right ("menu", "menu case", "text", "size" and "image")
               are only for trying things out. all of it is in one file, site/try.js,
               and every page has one line that loads it.
               the font choice is kept in the browser and also written behind the links
               (like karte/#menu=play&text=sans), because some browsers keep nothing
               between pages that are opened from a folder.
               to switch it off: set TRY = False at the top of build.py and run it again.
               every page then shows what build.py says:
                 - pictures: START_SHOWN and WIR_SHOWN ("" = no picture), DISH_SHOWN
                 - fonts: MENU_FONT (first line) and TEXT_FONT (all other text) at the top
                   of build.py. "" = typewriter ("mono" in the try-menu), "play" = playfair
                   display, "sans" (text only) = the plain font the phone or computer
                   already has. a visitor sees now: playfair in the first line, sans text.
                 - capitals in the first line: CASE. "" = small letters ("lower" in the
                   try-menu), "title" = every word starts with a capital, "upper" = all
                   capitals, 1pt smaller (what a visitor sees now).
                 - size: SIZE at the top of build.py. 2 = what a visitor sees now ("+2" in the
                   try-menu). 0 = the first, smaller size. 4 = another 2pt bigger.
                   line heights and margins grow with it.
               after that try.js can be deleted.

prefetch:      site/prefetch.js quietly fetches the other pages, so the next click is instant.
               it waits 1.5 seconds after a page has loaded (WAIT in the file), and it works
               once per visit: the next page carries on where the last one stopped.
               a file the browser already has is not asked for again.
               order: the pages of the top line, then the dish pictures, then the <3 pages.
               with "save data" on, a phone gets the pages only, not the photos.
               build.py writes this file, so it always matches the menu.
               it only helps if the web server lets browsers keep files for a while.
               on a server that says "always ask me first" clicks stay as slow as without it.
               to leave it out: PREFETCH = False at the top of build.py.

links:         links go to the folder (karte/, wir/, ../), not to its index.html.
               every web server shows the index.html of a folder by itself.
the <3 folder: is really called "<3", like on the old site. windows cannot unpack that name.
