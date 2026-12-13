# Orbiter V2 Post-Gear Filament Sensor Adapter (fix version), 6 mm ball

This is the "fix" version of the adapter, converted from a 5.5 mm ball to a 6 mm ball.

- Ball bore goes from 6.0 to 6.5 mm. That keeps the 0.5 mm clearance this version already had. Floor, ceiling and axis are unchanged.
- Microswitch pin holes move 0.5 mm away from the filament. The filament sets the top of the ball, so a 6 mm ball's far side sits 0.5 mm lower. Moving the switch the same distance keeps the trigger point the same.

Nothing else changed. To regenerate: `make_6mm_ball.py <in.step> <out.step> <out.stl> 3.25 0.5` (needs `cadquery-ocp`).
