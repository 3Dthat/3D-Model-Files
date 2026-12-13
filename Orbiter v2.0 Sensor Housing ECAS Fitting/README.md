# Orbiter v2.0 Sensor Housing (ECAS fitting) - switch moved back

The ball was holding the microswitch on with no filament loaded. The two switch pin holes are moved straight back (+Y, away from the ball). Nothing else changed.

- `switch-back-0.5mm`: recommended first try
- `switch-back-0.3mm` / `switch-back-0.8mm`: if 0.5 is still always on (use 0.8) or never triggers (use 0.3)

By the geometry, the 6 mm ball's far side moves from about Y 5.9 (no filament) to 6.6-6.9 (filament loaded), so there is only about 0.7-1 mm of travel to work with.
`move_switch_back.py <in.step> <out.step> <out.stl> <mm>` regenerates any offset (needs `cadquery-ocp`).
