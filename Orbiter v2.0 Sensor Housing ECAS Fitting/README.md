# Orbiter v2.0 Sensor Housing (ECAS fitting) - switch moved back, fits Orbiter v2.5

The ball was holding the microswitch on with no filament loaded. The two switch pin holes are moved straight back (+Y, away from the ball). The motor ears are also opened up so they fit the Orbiter v2.5 without breaking: motor bore radius 18.3 -> 18.6 mm (behind the front plate only). That leaves about 0.5 mm clearance as the motor passes the ear tips, where the original had about 0.2 mm, and 0.3 mm all round once seated.

- `v2.5-fit-switch-back-0.5mm`: recommended first try
- `v2.5-fit-switch-back-0.3mm` / `v2.5-fit-switch-back-0.8mm`: if 0.5 is still always on (use 0.8) or never triggers (use 0.3)

By the geometry, the 6 mm ball's far side moves from about Y 5.9 (no filament) to 6.6-6.9 (filament loaded), so there is only about 0.7-1 mm of travel to work with.
`move_switch_back.py <in.step> <out.step> <out.stl> <mm>` regenerates any offset (needs `cadquery-ocp`).
`open_motor_ears.py <in.step> <R> <out.step> <out.stl> 3.28` re-applies the motor bore radius.

## Ears moved back (`-ears-back-1mm/2mm/3mm/5mm/8mm`)
On the v2.5 the ears couldn't reach back far enough around the motor, so they were breaking. In these versions the housing is stretched at Y=19.25 by 1, 2, 3, 5 or 8 mm. The ear lugs are then trimmed back to their original 3.1 mm thickness, so they sit that much further back, and the arms bridge the gap. Ear screw holes go from 3.3 to 3.6 mm. All of them keep the 0.5 mm switch offset and the v2.5 motor-bore fit.
Regenerate: `extend_back.py <in> <tmp.step> <tmp.stl> <mm> 1.8`, then `trim_ears.py <tmp.step> <out.step> <out.stl> <mm>`.
