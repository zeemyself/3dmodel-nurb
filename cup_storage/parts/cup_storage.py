from nurb import *


@part
def cup_storage(
    cup_diameter=80.0,
    storage_height=120.0,
    clearance=4.0,
    slot_width=38.0,
    wall_thickness=2.8,
    base_flare=14.0,
    base_thickness=4.0,
    bottom_hole_diameter=36.0,
    draft=False,
):
    """Countertop storage caddy for paper cups (such as 80mm Pepsi cups).

    cup_diameter: diameter of the cup rim in mm (nominal 80mm)
    storage_height: total height of the storage sleeve in mm
    clearance: extra diametral clearance so cup slides freely
    slot_width: width of front finger access slot to easily grab and view cups
    wall_thickness: thickness of the cylindrical sleeve walls
    base_flare: extra radial flare at the bottom for tip-resistant stability
    base_thickness: solid floor thickness at the bottom of the holder
    bottom_hole_diameter: diameter of center finger-push and ventilation hole
    draft: skip edge polishing for fast draft preview
    """
    inner_rad = (cup_diameter + clearance) / 2.0  # 42.0mm
    outer_rad = inner_rad + wall_thickness         # 44.8mm
    base_rad = outer_rad + base_flare              # 58.8mm
    flare_h = 8.0                                  # height of base taper

    # 1. Main outer body: flared base cone + main cylinder
    base_cone = Cone(
        bottom_radius=base_rad,
        top_radius=outer_rad,
        height=flare_h,
        align=(Align.CENTER, Align.CENTER, Align.MIN),
    )
    main_cyl = Cylinder(
        radius=outer_rad,
        height=storage_height,
        align=(Align.CENTER, Align.CENTER, Align.MIN),
    )
    body = base_cone + main_cyl

    # 2. Inner cup cavity (starts at base_thickness)
    cavity_h = storage_height - base_thickness + 2.0
    inner_cyl = Cylinder(
        radius=inner_rad,
        height=cavity_h,
        align=(Align.CENTER, Align.CENTER, Align.MIN),
    )
    inner_cyl = inner_cyl.moved(Location((0, 0, base_thickness)))
    body = body - inner_cyl

    # 3. Bottom push-through / ventilation hole in floor
    if bottom_hole_diameter > 0:
        bot_hole = Cylinder(
            radius=bottom_hole_diameter / 2.0,
            height=base_thickness + 2.0,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
        )
        bot_hole = bot_hole.moved(Location((0, 0, -1.0)))
        body = body - bot_hole

    # 4. Front finger-access slot
    slot_start_z = base_thickness + 12.0
    if slot_width > 0:
        slot_cutter = Box(
            slot_width,
            base_rad + 10.0,
            storage_height - slot_start_z + 2.0,
            align=(Align.CENTER, Align.MIN, Align.MIN),
        )
        slot_cutter = slot_cutter.moved(Location((0, 0, slot_start_z)))

        # Rounded bottom for the slot
        slot_round = Cylinder(
            radius=slot_width / 2.0,
            height=base_rad + 10.0,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
        )
        slot_round = slot_round.rotate(Axis.X, -90)
        slot_round = slot_round.moved(Location((0, 0, slot_start_z)))

        body = body - slot_cutter - slot_round

    if draft:
        return body

    # 5. Polish pass: chamfer top rim and bottom hole edges, avoiding slot intersections
    bed_z = body.bounding_box().min.Z
    concaves = set(concave_edges(body))
    keep = [
        e for e in body.edges()
        if e not in concaves
        and (
            (e.bounding_box().min.Z > storage_height - 0.1 and abs(e.bounding_box().min.X) < slot_width / 2.0 - 0.5) or
            (e.bounding_box().min.Z > storage_height - 0.1 and abs(e.bounding_box().min.Y) < 0) or
            (e.bounding_box().max.Z < base_thickness + 0.1 and e.bounding_box().min.Z > bed_z + 0.1)
        )
    ]
    return polish(body, keep, 0.8)
