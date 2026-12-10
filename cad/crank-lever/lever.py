"""Parametric motion-sim crank lever. Edit the values below and re-run."""
import math, cadquery as cq

C      = 80.0   # crank length: shaft centre to rod-end hole centre (mm) - PLACEHOLDER until geometry is done
T      = 10.0   # plate thickness (mm)
R_HUB  = 25.0   # hub radius (50 mm hub for a 20 mm shaft)
R_EYE  = 18.0   # rod-end eye radius (36 mm, as original)
BORE   = 20.0   # motor shaft diameter
KEY_W  = 5.0    # key width (measured 5 mm)
KEY_T2 = 2.3    # keyway depth into hub (DIN 6885, 5x5 key) - check against the real key
ROD_H  = 10.2   # rod-end bolt hole (M10 clearance)
SLOT_W = 3.2    # clamp slot width (cut with a 1/8" / 3.175 mm cutter)
SLOT_L = 32.0   # clamp slot reaches this far from shaft centre
PINCH_X= 20.0   # pinch bolt position along the arm
PINCH_CLR, PINCH_TAP = 5.5, 4.2   # M5 clearance / tapping drill

# outer profile: two circles joined by external tangents
s = (R_HUB - R_EYE) / C
a = math.asin(s); n = (math.sin(a), math.cos(a))
p1 = (R_HUB*n[0], R_HUB*n[1]); p2 = (C+R_EYE*n[0], R_EYE*n[1])
web = (cq.Workplane("XY").polyline([p1, p2, (p2[0], -p2[1]), (p1[0], -p1[1])]).close().extrude(T))
body = (cq.Workplane("XY").circle(R_HUB).extrude(T)
        .union(cq.Workplane("XY").center(C, 0).circle(R_EYE).extrude(T))
        .union(web))

# shaft bore + keyway (keyway on the side away from the arm)
body = body.cut(cq.Workplane("XY").circle(BORE/2).extrude(T))
key_depth = BORE/2 + KEY_T2
body = body.cut(cq.Workplane("XY").center(-key_depth/2, 0).rect(key_depth, KEY_W).extrude(T))
# clamp slot from bore towards the eye
body = body.cut(cq.Workplane("XY").center(SLOT_L/2, 0).rect(SLOT_L, SLOT_W).extrude(T))
# rod-end hole
body = body.cut(cq.Workplane("XY").center(C, 0).circle(ROD_H/2).extrude(T))

flat = body  # 2D-cuttable part (for DXF)

# pinch bolt: drilled in from the edge, across the slot (clearance one side, tapped the other)
clr = cq.Workplane("XZ", origin=(PINCH_X, 0, T/2)).circle(PINCH_CLR/2).extrude(-40)   # +Y side
tap = cq.Workplane("XZ", origin=(PINCH_X, 0, T/2)).circle(PINCH_TAP/2).extrude(40)    # -Y side
body = body.cut(clr).cut(tap)

cq.exporters.export(body, "crank_lever.step")
cq.exporters.export(body, "crank_lever.stl")
cq.exporters.export(flat.section(T/2), "crank_lever_profile.dxf")

w_at_pinch = 2*(R_HUB - (R_HUB-R_EYE)*PINCH_X/C)
print(f"overall length {C+R_HUB+R_EYE:.1f}, width {2*R_HUB:.1f}, pinch bolt length approx {w_at_pinch:.1f}")
