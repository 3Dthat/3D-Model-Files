# Twist Tomato and Sauce Jar

An original pretend-play tomato that spins apart, and a sauce jar to keep it in.

![Set](images/preview_set.png)

- **Tomato:** the two halves ride a fast 4-start thread, so a flick of the wrist spins them apart and back together.
- **Jar:** the lid comes off in a third of a turn. The tomato fits inside, and so do the noodles from the pasta set.

| File | Qty | Size (mm) | Notes |
|---|---|---|---|
| `stl/tomato_top.stl` | 1 | 52 dia x 27 | Swap to green for the last 2 mm to colour the leaf. |
| `stl/tomato_bottom.stl` | 1 | 52 dia x 29 | Flat base, threaded post. |
| `stl/sauce_jar.stl` | 1 | 65 dia x 80 | SAUCE label. Clear or white looks good. |
| `stl/sauce_jar_lid.stl` | 1 | 70 dia x 12 | Prints top-down. |

## Printing

0.2 mm layers, 3 walls, 15% infill, no supports. PETG or PLA. Thread clearance is 0.4 mm on the tomato and 0.45 mm on the jar.

## Safety

Not for children under 3.

## Source

`tomato_jar.py` builds every STL (`pip install manifold3d numpy matplotlib`, then `python3 tomato_jar.py stl`). `toykit.py` holds the shared helpers. Sizes and clearances are parameters at the top of the file.
