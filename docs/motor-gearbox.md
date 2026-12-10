# Motor and gearbox dimensions

These figures come from the KSTONE KS-90WZYJ08 datasheet for the 400–500 W versions. The rig's motors are the 350 W KS-90WZYJ-50K. They appear to use the same 90 mm frame and gearbox, but **check every figure against the real motor before cutting parts.**

## Gearbox

- Size: 102 (L) × 56 (W) × 122 (H) mm, aluminium alloy housing.
- Bronze worm wheel with a steel worm.
- Overall length, motor end to the far side of the gearbox: 312 mm.
- Motor body Ø90, with a Ø73 spigot where it meets the gearbox.
- Motor axis (worm) sits 46.3 mm above the output shaft centre.

## Output shaft

- Ø20, toleranced −0.02/−0.03.
- Sticks out 35 mm from the housing.
- Keyway 25 mm long. The datasheet shows a 6 mm key with a 4 mm dimension, but the key on the real motor measured 5 mm wide. **To confirm.**
- Tapped M5 hole in the end, 10 mm deep, for a retaining bolt.

## Mounting holes

Three Ø6.5 through holes (M6), in raised bosses, positioned from the output shaft centre:

| Hole | Horizontal | Vertical |
|---|---|---|
| Lower left | −43 | −42 |
| Lower right | +43 | −42 |
| Top | 0 | +64.3 (on the motor side) |

The two lower holes are 86 mm apart. The smaller holes on the faces are the housing's own screws, not mounting points.

## Ratings (datasheet, 50:1)

| | 400 W | 500 W |
|---|---|---|
| No-load speed | 72 rpm | 72 rpm |
| Rated output speed | 60 rpm | 60 rpm |
| Rated torque | 48 N·m | 56 N·m |
| Gearbox max rated torque | 56 N·m | 56 N·m |
| Gearbox breaking torque | 80 N·m | 80 N·m |

On the 350 W motor, expect a rated torque of roughly 40 N·m. With an 80 mm crank, that's about 500 N of continuous push at the rod end. Keep peak loads well below the gearbox's 80 N·m breaking torque by using the Sabertooth current limit and the software end stops.
