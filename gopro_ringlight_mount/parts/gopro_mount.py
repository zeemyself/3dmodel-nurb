from nurb import *


@part
def gopro_mount(
    base_width=31.0,
    base_length=20.0,
    base_height=5.0,
    mount_height=28.0,
    side_slot_depth=0.0,
    side_slot_height=3.0,
    flange_thickness=2.0,
    knuckle_diameter=14.5,
    nut_pocket=True,
    draft=False,
):
    """GoPro mount adapter for ring light socket.

    base_width: overall width of the foot base (default 31mm)
    base_length: length of the foot base from front to back (default 20mm)
    base_height: thickness/height of the foot base (default 5mm)
    mount_height: height from bottom of base to center of GoPro pivot pin
    side_slot_depth: depth of side rail slots for bracket lips (0mm for flat solid base)
    side_slot_height: height of side rail slot cutout
    flange_thickness: thickness of bottom flange under side rail slot
    knuckle_diameter: outer diameter of rounded GoPro hinge knuckles
    nut_pocket: whether to recess an M5 hex nut pocket into the outer prong
    draft: fast preview without edge polish
    """
    # Specifications from measurements.toml
    prong_thick = measured("gopro_prong_thickness")
    prong_gap = measured("gopro_gap_width")
    pin_hole_dia = measured("gopro_pin_hole_diameter")
    nut_hex_w = measured("gopro_nut_hex_width")
    nut_depth = measured("gopro_nut_depth")

    total_prong_w = 3 * prong_thick + 2 * prong_gap  # 15.3mm
    pivot_z = max(mount_height, base_height + knuckle_diameter / 2.0 + 2.0)

    # 1. Foot Base
    base = Box(base_width, base_length, base_height, align=(Align.CENTER, Align.CENTER, Align.MIN))

    # Optional side rail slots (if bracket has inward lips)
    if side_slot_depth > 0:
        slot_cutter_l = Box(
            side_slot_depth * 2.0,
            base_length + 2.0,
            side_slot_height,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
        )
        slot_cutter_l = slot_cutter_l.moved(Location((-base_width / 2.0, 0, flange_thickness)))
        slot_cutter_r = Box(
            side_slot_depth * 2.0,
            base_length + 2.0,
            side_slot_height,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
        )
        slot_cutter_r = slot_cutter_r.moved(Location((base_width / 2.0, 0, flange_thickness)))
        base = base - slot_cutter_l - slot_cutter_r

    # 2. Upright Riser and Knuckle
    riser = Box(
        total_prong_w,
        knuckle_diameter,
        pivot_z - base_height,
        align=(Align.CENTER, Align.CENTER, Align.MIN),
    )
    riser = riser.moved(Location((0, 0, base_height)))

    knuckle = Cylinder(
        radius=knuckle_diameter / 2.0,
        height=total_prong_w,
        align=(Align.CENTER, Align.CENTER, Align.CENTER),
    )
    knuckle = knuckle.rotate(Axis.Y, 90)
    knuckle = knuckle.moved(Location((0, 0, pivot_z)))

    body = base + riser + knuckle

    # 3. GoPro Prong Slots (2 slots to create 3 prongs)
    slot_w = prong_gap
    slot_depth = knuckle_diameter + 6.0
    slot_h = (knuckle_diameter / 2.0) + (pivot_z - base_height) + 2.0

    x1 = -prong_thick / 2.0 - slot_w / 2.0
    s1 = Box(slot_w, slot_depth, slot_h, align=(Align.CENTER, Align.CENTER, Align.MIN))
    s1 = s1.moved(Location((x1, 0, base_height)))

    x2 = prong_thick / 2.0 + slot_w / 2.0
    s2 = Box(slot_w, slot_depth, slot_h, align=(Align.CENTER, Align.CENTER, Align.MIN))
    s2 = s2.moved(Location((x2, 0, base_height)))

    body = body - s1 - s2

    # 4. GoPro Pivot Pin Hole (5.2mm M5 clearance)
    pin_hole = Cylinder(
        radius=pin_hole_dia / 2.0,
        height=total_prong_w + 10.0,
        align=(Align.CENTER, Align.CENTER, Align.CENTER),
    )
    pin_hole = pin_hole.rotate(Axis.Y, 90)
    pin_hole = pin_hole.moved(Location((0, 0, pivot_z)))
    body = body - pin_hole

    # 5. M5 Hex Nut Recess on +X Outer Prong (rotation=30 prevents unsupported overhang)
    if nut_pocket:
        nut_poly = RegularPolygon(
            radius=nut_hex_w / 2.0, side_count=6, major_radius=False, rotation=30
        )
        nut_cut = extrude(nut_poly, nut_depth + 1.0)
        nut_cut = nut_cut.rotate(Axis.Y, 90)
        nut_cut = nut_cut.moved(Location((total_prong_w / 2.0 - nut_depth, 0, pivot_z)))
        body = body - nut_cut

    if draft:
        return body

    # Polish pass: chamfer exposed top knuckle edges, avoiding base/slot intersections and bed edges
    concaves = set(concave_edges(body))
    keep = [
        e
        for e in body.edges()
        if e not in concaves
        and e.bounding_box().min.Z > base_height + 0.5
    ]
    return polish(body, keep, 0.4)
