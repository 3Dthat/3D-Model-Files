# Twist-Together Pasta Play Set

An original pretend-play pasta set: spiral noodles that screw into each other, a box to keep them in, a bowl and a fork. Every part prints without supports.

![Set](images/preview_set.png)

## How the noodles twist

Each noodle is a chunky hollow spiral. Flip one end-for-end, line it up with another and twist: the two spirals screw into each other and make one two-colour noodle the same length as a single one. Twist the other way to pull them apart.

![Twist](images/preview_noodle_twist.png)

## Parts

| File | Qty | Size (mm) | Notes |
|---|---|---|---|
| `stl/noodle_x6.stl` | 6 | 21 dia x 63 | Print standing up as exported. Mix two or three colours. |
| `stl/pasta_box.stl` | 1 | 74 x 51 x 71 | Holds 6 noodles upright. Round window, PASTA label. |
| `stl/pasta_box_lid.stl` | 1 | 79 x 56 x 18 | Prints top-down, spiral logo ends up on the bed face. |
| `stl/bowl.stl` | 1 | 110 dia x 41 | No overhang past 45 degrees. |
| `stl/fork.stl` | 1 | 135 x 30 x 4.6 | Prints flat. Centre tine fits the noodle hole. |

![Parts](images/preview_parts.png)

## Printing

- 0.2 mm layers, 3 to 4 walls, 15 to 20% infill. No supports on anything.
- Noodles: slow the first layer, and add a 3 mm brim if they come loose. Mating clearance is about 0.8 mm, so they twist easily.
- PETG or PLA are the tough choices for toys.

## Safety

These are toys with small-ish parts and are not for children under 3. A noodle is 63 mm long.

## Source

`pasta_set.py` builds every STL (`pip install manifold3d numpy matplotlib`, then `python3 pasta_set.py stl`). All sizes are parameters at the top of the file.
