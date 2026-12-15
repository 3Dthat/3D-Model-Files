# Fill and Spill Coffee Mug

An original pretend-play mug where the coffee level really moves.

![Set](images/preview_set.png)

The inside of the mug is threaded and the coffee is a disc that rides the thread. Turn the heart one way to fill the mug to the top, the other way to drink it down. Keep turning at the top and the coffee comes right out for a spill.

| File | Qty | Size (mm) | Notes |
|---|---|---|---|
| `stl/mug.stl` | 1 | 76 x 59 x 64 | Handle prints with no supports. |
| `stl/coffee.stl` | 1 | 53 dia x 15 | Brown. Swap colour for the heart if you like. |

## Printing

0.2 mm layers, 3 walls, 15% infill, no supports. PETG or PLA. Thread clearance is 0.4 mm. If it feels tight, scale the coffee disc to 99% in X and Y.

## Safety

Not for children under 3.

## Source

`coffee_mug.py` builds every STL (`pip install manifold3d numpy matplotlib`, then `python3 coffee_mug.py stl`). `toykit.py` holds the shared helpers. Sizes and clearances are parameters at the top of the file.
