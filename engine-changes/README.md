# Engine changes for Map Mysteries

Map Mysteries is a new page with no page file yet on `claude/reel-studio-engine`. These are full copies of the files this build added or changed there, for the coordinator to merge upstream:

- `studio/mascots.py` — adds the `atlas` mascot (a spinning globe, ocean blue and parchment) to the shared `DRAW` dict. Everything else in the file is unchanged.
- `studio/core/look.py` — adds an `atlas` background style (lat/long grid on ocean blue, parchment drifting shapes) to `Look.background()`. Everything else in the file is unchanged.
- `studio/pages/map-mysteries.json` — the new page config (Atlas mascot, Kokoro `bf_isabella`, ocean blue / parchment palette, `atlas` background).

Each Map Mysteries reel's own `reel.json` + `scene.py` source lives in `map-mysteries/NN-<slug>/source/`, alongside its built `.mp4` and `package.md`.
