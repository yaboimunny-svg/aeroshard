# Glass card names

The 3D glass card names and tier labels are drawn once, ahead of time, so the game itself never runs WebGL for them.

1. Make `jobs.json`: a list of `{"k":"1|<tier>|<name>","txt":"<name>","t":<tier>,"d":1,"f":"<file name>"}` (use `"d":0` and `"k":"0|<tier>|<tier name>"` for tier labels).
2. `npm install`, then `U=240 OUT=out xvfb-run -a node render.mjs` (needs a display for headless GL).
3. `python3 shrink.py out ../../glass` writes the WebP files and prints the manifest; paste it over `const M=` in index.html.

A card whose name has no picture just keeps its normal Soft Pane Sleek text.
