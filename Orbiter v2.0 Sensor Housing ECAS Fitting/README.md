# Orbiter v2.0 Sensor Housing (ECAS fitting) - switch moved back, fits Orbiter v2.5

The ball was holding the microswitch on with no filament loaded. The two switch pin holes are moved straight back (+Y, away from the ball). The motor ears are also opened up so they fit the Orbiter v2.5 without breaking: motor bore radius 18.3 -> 18.6 mm (behind the front plate only). That leaves about 0.5 mm clearance as the motor passes the ear tips, where the original had about 0.2 mm, and 0.3 mm all round once seated.

- `v2.5-fit-switch-back-0.5mm`: recommended first try
- `v2.5-fit-switch-back-0.3mm` / `v2.5-fit-switch-back-0.8mm`: if 0.5 is still always on (use 0.8) or never triggers (use 0.3)

By the geometry, the 6 mm ball's far side moves from about Y 5.9 (no filament) to 6.6-6.9 (filament loaded), so there is only about 0.7-1 mm of travel to work with.
`move_switch_back.py <in.step> <out.step> <out.stl> <mm>` regenerates any offset (needs `cadquery-ocp`).
`open_motor_ears.py <in.step> <R> <out.step> <out.stl> 3.28` re-applies the motor bore radius.

## Deeper back end (`-deeper-3mm/5mm/8mm`)
The ears could not reach far enough back on the v2.5 to get around the motor, so they were breaking. These versions are stretched at Y=19.25: the back of the housing and the ear lugs move back by 3, 5 or 8 mm, and the lugs get longer by the same amount. The ear screw holes are also opened from 3.3 to 3.6 mm. All three keep the 0.5 mm switch offset and the v2.5 motor-bore fit.
`extend_back.py <in.step> <out.step> <out.stl> <mm> 1.8` regenerates them.
