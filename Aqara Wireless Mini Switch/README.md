# Aqara Wireless Mini Switch wall plate

Single-gang US toggle-size plate (4.5" x 2.75", screws 3-9/32" apart) that holds an
Aqara Wireless Mini Switch (WXKG11LM, 45 x 45 x 12 mm, CR2032) in place of a toggle switch.

Flush plate (v2, 2026-12-01): the button is held by 8 crush ribs (2 per side) that squeeze it
0.25 mm per side - nothing flexes, so nothing can snap off. The button face sits flush with the plate.
Tighter/looser: change `rib_in` (default 0.55). To change the battery, pry it out at the notch on the bottom edge.
(v1 used flexing snap fingers, which broke when the button was pushed in; still available with `retention="snap"`.)
Flat/toggle plates still use snap fingers in a raised frame.

## Files
- `aqara_plate_flush.stl` - switch removed, wires capped. Recommended. Oversize 3-1/8" x 4-7/8" plate that
  screws straight into the drywall with #6 screws 104 mm apart (52 mm above/below center, outside the hole).
- `aqara_plate_flush_boxscrews.stl` - same flush plate, standard size, screws into the box ears (3-9/32").
- Flush details: The button sinks into the box in a
  49 x 49 mm cup (reaches ~10 mm behind the wall); its face sits 1 mm behind the plate front.
  Needs a box at least ~50 mm wide inside with the wires pushed to the sides.
- `aqara_plate_flat.stl` - switch removed; button sits in a raised frame ~10 mm off the plate.
- `aqara_plate_toggle.stl` - switch left in and taped ON; a taller boss (~33 mm) hides the toggle lever.
- `aqara_switch_plate.scad` - parametric source (`variant`, `btn_t`, `tape_t`, `clear`, `lip`, `toggle_tip`...).

## Wiring note
The wireless button doesn't switch power. The light circuit must stay on all the time
(smart bulb or smart relay), controlled by the button through the Aqara hub.
Either remove the switch and wire-nut the line and load together (flush or flat plate), or leave the switch ON (toggle plate).

## Printing
- Flush plate: print FACE DOWN (cup pointing up), no supports.
- Flat/toggle plates: print back-side down, no supports (the 54 x 106 mm back recess bridges).
- 4 walls.
If the fit is loose or tight, adjust `clear` (default 0.3 mm) or `lip`.
