# Dresser Anti-Tip Anchor (zip-tie), v2

Two identical brackets (`stl/dresser_anchor_bracket_x2.stl`): one screws into a wall stud, one into the dresser's top back rail. A heavy zip tie (175-250 lb, about 9 x 2.2 mm) goes through both tunnels.

- Plate 96 x 34 x 8 mm. Low full-width block 14 mm tall, with a 13 x 4.6 mm tie tunnel 2 mm above the plate and rounded tunnel mouths.
- Screws: #10 (5 mm) wood screws **with washers**, 2.5-3 in into a wall stud and 5/8-3/4 in into the dresser.
- **Print on its side, exactly as the STL is posed** (one long edge on the bed, tunnel vertical). No supports. ASA or PETG, 6 walls, 50% or more gyroid infill.

## FEA (linear elastic, 890 N = 200 lbf on the tunnel, plate clamped at the washers)
| Pull direction | Peak in-layer stress (99.99th pct) | Across-layer stress (99.99th pct) | Deflection |
|---|---|---|---|
| Straight out from wall | 10 MPa | 2.6 MPa | 0.16 mm |
| 45 deg down | 18 MPa | 4.2 MPa | 0.25 mm |
| Parallel to wall (worst) | 24.5 MPa (single-point max 32) | 6.5 MPa | 0.35 mm |
| 45 deg sideways | 12 MPa | 4.1 MPa | 0.11 mm |

PolyLite ASA TDS: 43.8 MPa X-Y, 32 MPa Z. v1 (tall thin ear, in `v1/`) reached about 60-80 MPa across the layers for sideways pulls, which is why it was replaced.
Source: `dresser_anchor.py`. FEA script: `fea/fea_check.py` (scikit-fem P2 tets, tetgen, pypardiso).
