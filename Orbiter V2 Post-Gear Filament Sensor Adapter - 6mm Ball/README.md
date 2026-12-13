# Orbiter V2 Post-Gear Filament Sensor Adapter (6 mm ball)

Modified from the original 5.5 mm-ball adapter STEP to take a 6 mm steel ball.

Changes vs. original:
- Ball bore 5.8 mm -> 6.3 mm (same 0.3 mm clearance), same floor and ceiling heights.
- Bore center shifted 0.25 mm toward the PTFE side so the 0.3 mm front skin that keeps the ball in stays the same thickness.
- Microswitch pin holes lowered 0.5 mm. The filament sets the ball's top, so a 6 mm ball's bottom sits 0.5 mm lower; moving the switch down by the same amount keeps the original trigger/release points.

Everything else (mount holes, filament path, PTFE counterbore, outline) is unchanged.
`make_6mm_ball.py` regenerates the files from the original STEP (needs `cadquery-ocp`).
