# Tools

Scripts used during development. They are not needed to play or test the game.

| Script | Purpose |
|---|---|
| `mktex.py` | Procedural rock, knobby-rock and sand textures (NumPy, Pillow) |
| `mktex2.py` | Second texture pass (rock variant, fish) |
| `mkscale.py` | Fish-scale texture |

Run from this folder: `python3 mktex.py`. Requires `numpy` and `pillow`. Outputs are written to the current directory; the game embeds them as base64 JPEGs (the generated images are in `../assets/textures/`). Each script writes `.b64` files (the base64 the game embeds) to the current directory.
