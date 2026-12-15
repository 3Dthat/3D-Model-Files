# Twist-Top Strawberry Basket

Original pretend-play strawberries with leafy tops that twist off, in a slotted basket.

![Set](images/preview_set.png)

| File | Qty | Size (mm) | Notes |
|---|---|---|---|
| `stl/strawberry_x4.stl` | 4 | 36 dia x 42 | Prints leaf end down. Red. |
| `stl/strawberry_top_x4.stl` | 4 | 33 x 12 | Screws into the berry. Green. |
| `stl/berry_basket.stl` | 1 | 94 x 94 x 40 | Holds four. |

## Printing

0.2 mm layers, 3 walls, 15% infill, no supports. PETG or PLA. Thread clearance is 0.4 mm.

## Safety

Not for children under 3.

## Source

`berry_basket.py` builds every STL (`pip install manifold3d numpy matplotlib`, then `python3 berry_basket.py stl`). `toykit.py` holds the shared helpers. Sizes and clearances are parameters at the top of the file.
