# 2DOF Motion Sim

A rebuild of my 2DOF motion simulator. This version moves the whole cockpit (seat, wheel, pedals and shifter), not just the seat, on an aluminium extrusion frame.

Used for circuit racing, truck sims and flight sims.

## Status

Design stage. The parts are on hand and the measurements are being gathered. Frame geometry comes next.

## Layout

- **Motion:** 2DOF, pitch and roll. Traction loss was considered and dropped, because it adds little for circuit, truck or flight sims.
- **Pivot:** a U-joint directly under the driver's hip point, so the motors rock the mass rather than lift it.
- **Motors:** at the front, one each side. Each crank drives a connecting rod with rod ends up to the platform.
- **Frame:** 40-series slot 8 extrusion. 80×40 for the main platform rails and base, 40×40 for the wheel deck and pedal tray, with M8 fixings.
- **Frame layers:** two, a fixed base and a moving platform.
- **Adjustment:** the pedal tray slides on slotted extrusion with about ±100 mm of travel. The wheel deck adjusts for height and reach.
- **Travel:** about ±10° pitch and roll, with a little extra for flight sims.

## Hardware

| Part | Details | Status |
|---|---|---|
| Motors (×2) | KSTONE KS-90WZYJ-50K, 24 VDC, 350 W, 60 rpm, right-angle worm gearbox, 50:1. Ø20 output shaft, 35 mm stick-out, M5 tapped end. Full dimensions in [docs/motor-gearbox.md](docs/motor-gearbox.md). Probably fitted with an electromagnetic brake | Have |
| Motor driver | Sabertooth 2x32 (to confirm), with ceramic braking resistors for the regen clamp | Have |
| Power supplies | S-600-24, 24 V 25 A (600 W). **Set the input switch to 230 V** | Have |
| Controller | Arduino, running SMC3 firmware or similar | Have |
| Position sensors (×2) | TT Electronics/BI 6127V1A180L.5 Hall effect, 180° electrical, 5 V supply | Have |
| Sensor drive | GT2 6 mm belt. Changing to 1:1 with two 80T pulleys: 20 mm bore on the motor, 6.35 mm on the sensor | 80T sensor pulleys ordered |
| Seat | Next Level Racing ERS5 (reclining) on slider rails. Mounting holes Ø9 (M8 clearance), 354 mm side to side × 303 mm front to back (centres, furthest holes) | Have |
| Wheel / pedals / shifter | Logitech G29 + shifter | Have |
| U-joint | From the original rig. Round flanges top and bottom, 5 mm thick, each with 4 × Ø8 mm holes (M8 bolts) on a 36 mm square (50.9 mm PCD). 65 mm overall height | Have |
| Rod ends | From the original rig. Size to confirm, M10 preferred | Have |
| Wind | Two fans with a custom controller | Have |

## Design notes

- **Sensor ratio 1:1.** The sensor reads over 180°. At 80:60 a crank swing of ±60° uses about 160° of it, which leaves very little margin before the reading jumps from one end to the other. At 1:1 the same swing uses 120°, leaving about 30° of margin at each end. The crank also gets software limits and physical end stops.
- **Belt length (two 80T pulleys):** belt length = 2 × centre distance + 160 mm.
- **Regenerative braking.** Power supplies can't absorb the power the motors generate when they slow down, so the Sabertooth braking resistor clamp on P1/P2 must be configured in DEScribe.
- **Emergency stop.** A latching mushroom button that switches a DC-rated contactor in the 24 V feed to the Sabertooth.
- **Sensor wiring.** Shielded cable, with the screen grounded at the Arduino end.
- **Sensor holder.** 3D printed in PETG, ASA or ABS. Not PLA, because of motor heat.

## Space

1829 × 1016 mm (6 ft × 40 in), in a corner with walls on two sides. The rig can be pulled out a little when in use.

## Driver

176 cm, 92 kg, 77 cm inside leg. The frame is designed for a 120 kg rider.

## CAD

### `cad/crank-lever/`

The motor crank, made from 10 mm 6082-T6 plate and cut on a 3018 CNC.

- `lever.py`: a parametric CadQuery script. Edit the values at the top and re-run it to regenerate the other files.
- `crank_lever.step`: the 3D model, for Fusion.
- `crank_lever_profile.dxf`: the 2D outline, for CAM (Vectric Aspire 9.5).
- `crank_lever.stl` and `crank_lever_drawing.png`: a mesh copy and a labelled drawing.

| Parameter | Value |
|---|---|
| Crank length (centres) | 80 mm, a placeholder until the geometry is done |
| Thickness | 10 mm |
| Hub / eye | Ø50 / R18 |
| Bore | Ø20, 5 mm keyway, 2.3 mm deep into the hub (key height to confirm) |
| Clamp | 3.2 mm slot, M5 pinch bolt drilled in from the edge |
| Rod-end hole | Ø10.2 (M10) |

The CNC leaves rounded inside corners in the keyway, so file them square until the key fits.

### `cad/original-v1/`

The parts from the first rig, kept for reference.

- `Lever.stl`: the original 3D-printed crank. 80 mm centres, 15 mm thick, Ø20 keyed bore, Ø16 rod hole.
- `Pot_Holder_V5.stl`: the sensor holder. A two-piece ring clamp around the Ø89 motor body that butts against the gearbox and holds the sensor in a Ø9.6 hole. It needs reworking for the 80T sensor pulley and belt tensioning.

## Still to measure

- U-joint: clean, grease and check for play
- Motor: keyway width (5 or 6 mm?), and check the datasheet hole pattern and body length against the real motor
- Rod-end thread and eye size
- Belt lengths on hand
- Sabertooth model and current settings, and the braking resistor values

## Materials

- 10 mm 6082-T6 plate, 300 × 150 mm, from 1st Choice Metals, for the cranks and brackets.
- Single-flute carbide end mills for aluminium, 3.175 mm shank, at least 12 mm cutting length.
