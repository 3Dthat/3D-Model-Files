# Pasta Twist Tower Play Set

An original pretend-play pasta set built around one idea: the noodles are twisted, so everything they fit into makes them spin.

![Set](images/preview_set.png)

## How it plays

- **Twist down:** drop a noodle into the top of a chute and it spins its way to the bottom. Slots on the corners let you watch it turn.
- **Twist out:** each chute holds two noodles and the top one stands proud. Twist the fork onto it and unscrew it from the tower.
- **Carry and pour:** the noodle stays on the fork while you carry it level. Tip the fork over the bowl and the noodle spins off.
- **Serve:** lift the tower off its base and the rest of the pasta is left standing on the tray.

![Cutaway](images/preview_chute_cutaway.png)

## Parts

| File | Qty | Size (mm) | Notes |
|---|---|---|---|
| `stl/noodle_x8.stl` | 8 | 22 dia x 54 | Print standing up. Two or three colours look best. |
| `stl/pasta_tower.stl` | 1 | 64 x 64 x 92 | Four twisted chutes, PASTA label on the collar. |
| `stl/tower_base.stl` | 1 | 69 x 69 x 11 | Tray the tower stands in. |
| `stl/twirl_fork.stl` | 1 | 27 dia x 135 | Print socket down, as exported. |
| `stl/bowl.stl` | 1 | 110 dia x 41 | |

![Parts](images/preview_parts.png)

## Printing

- 0.2 mm layers, 3 walls, 15% infill, no supports on anything. Steepest overhang is about 45 degrees.
- Noodle to chute clearance is 0.7 mm per side and noodle to fork is 0.5 mm. If your printer runs tight, scale the noodles to 98% in X and Y only.
- PETG or PLA are good choices for toys.

## Safety

Not for children under 3. A noodle is 22 x 54 mm.

## Source

`pasta_set.py` builds every STL (`pip install manifold3d numpy matplotlib`, then `python3 pasta_set.py stl`). `toykit.py` holds the shared helpers. Sizes and clearances are parameters at the top of the file.
