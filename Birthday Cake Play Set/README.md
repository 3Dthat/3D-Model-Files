# Birthday Cake Play Set

An original pretend-play birthday cake that comes apart for serving.

![Set](images/preview_set.png)

- Six slices make the cake, each with a frosting band and drips.
- Candles push into a socket on top of every slice.
- The server slides into a slot under a slice to lift it off the plate.

| File | Qty | Size (mm) | Notes |
|---|---|---|---|
| `stl/cake_slice_x6.stl` | 6 | 45 x 46 x 34 | Two colours alternate nicely. Swap colour at 24 mm for a frosting layer. |
| `stl/candle_x6.stl` | 6 | 8 x 57 x 6 | Prints flat. |
| `stl/cake_plate.stl` | 1 | 120 dia x 10 | |
| `stl/cake_server.stl` | 1 | 18 x 135 x 5 | Prints flat. |

## Printing

0.2 mm layers, 3 walls, 15% infill, no supports. PETG or PLA. The slot under each slice is a 20 mm bridge. Candle sockets have 0.25 mm clearance per side.

## Safety

Not for children under 3.

## Source

`cake_set.py` builds every STL (`pip install manifold3d numpy matplotlib`, then `python3 cake_set.py stl`). `toykit.py` holds the shared helpers. Sizes and clearances are parameters at the top of the file.
