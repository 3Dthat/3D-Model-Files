# Snap-Together Toy Car Track

Simple modular road tiles for Hot Wheels, monster trucks and bigger toy trucks.

![Example layout](images/preview_layout.png)
![All pieces](images/preview_pieces.png)
Replaces painter's-tape roads and block walls. Parametric OpenSCAD (`car_track.scad`).

## How it works
- Everything sits on a **160 mm square grid**. Lane is 120 mm between low 6 mm curbs.
- Every road end is the same: **one puzzle tab + one socket**. Any end fits any end, any way round.
  Line two pieces up and push down.
- Tiles are 4 mm thick and flat-bottomed, so they lie flat on carpet or hardwood.
- Dashed yellow centre line is a 0.8 mm inlay, lined up across tiles.

## Pieces (print as many as you like)
| File | Size | Notes |
|---|---|---|
| stl/track_straight | 1x1 | |
| stl/track_straight_long | 2x1 (320 mm) | 356 mm with tabs: place diagonally on a 350 bed |
| stl/track_curve | 1x1 | tight 90° |
| stl/track_curve_big | 2x2 | sweeping 90° |
| stl/track_tee | 1x1 | T junction |
| stl/track_cross | 1x1 | 4-way |
| stl/track_ramp | 60 mm | on/off ramp from the floor |

## Printing
- `*_body.stl` = the tile. `*_dashes.stl` = centre-line inlay (0.8 mm).
- Two colours: load body + dashes together as one multi-part object, assign yellow to dashes.
  One colour: print the body alone (recessed dashes still show) or swap filament at 3.2 mm.
- PLA/PETG/ASA fine. 2-3 walls, 15% infill is plenty.
- If tabs are too tight/loose, change `clear` (default 0.3 mm) and re-export.

## Customise
Edit the variables at the top of `car_track.scad`: `U` (tile size), `road_w`, `curb_h` (0 = no curbs),
`base_t`, tab size/clearance, dash pattern. Export one piece:

    openscad -D 'piece="tee"' -D 'part="body"' -o track_tee_body.stl car_track.scad

`piece="layout"` or `"showcase"` renders the preview scenes.
