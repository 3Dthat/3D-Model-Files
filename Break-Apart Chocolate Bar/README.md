# Break-Apart Chocolate Bar

An original pretend-play chocolate bar. The squares press together with hidden puzzle knobs, snap apart to share, and the bar slides into its wrapper.

![Set](images/preview_set.png)

| File | Qty | Size (mm) | Notes |
|---|---|---|---|
| `stl/chocolate_piece_x8.stl` | 8 | 28 square x 9 | All eight are the same. |
| `stl/wrapper.stl` | 1 | 67 x 13 x 78 | Prints standing on its closed end. Add a brim if it wobbles. |

## Printing

0.2 mm layers, 3 walls, 15% infill, no supports. PETG or PLA. Knob clearance is 0.22 mm for a light press fit. Raise KNOB_GAP if it is too tight.

## Safety

Not for children under 3.

## Source

`chocolate_bar.py` builds every STL (`pip install manifold3d numpy matplotlib`, then `python3 chocolate_bar.py stl`). `toykit.py` holds the shared helpers. Sizes and clearances are parameters at the top of the file.
