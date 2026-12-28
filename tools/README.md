# Tools

They are not needed to play or test the game.

## Anglerfish
```
blender -b --factory-startup --python tools/build_angler.py -- angler.bin preview.png
python tools/pack_model.py angler.bin index.html
```
`build_angler.py` sculpts the model; `pack_model.py` (needs `numpy`) puts it into the game.

## Textures of earlier versions

| Script | Purpose |
|---|---|
| `mktex.py` | Procedural rock, knobby-rock and sand textures (NumPy, Pillow) |
| `mktex2.py` | Rock variant and fish textures |
| `mkscale.py` | Fish-scale texture |

Run from this folder: `python3 mktex.py`. Requires `numpy` and `pillow`. Outputs are written to the current directory. The current game does not use them; the images are in `../assets/textures/`.
