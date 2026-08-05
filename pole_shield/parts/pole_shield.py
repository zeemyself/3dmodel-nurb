from nurb import *


@part
def pole_shield(
    side_length=60.0,
    height=80.0,
    wall_thickness=4.0,
    lip_width=0.0,
    slot_width=30.0,
    draft=False,
):
    """A 3D protective pole shield with equal side length, adjustable height, optional lips, and slot.

    side_length: outer width and depth of the square shield (all 4 sides equal length)
    height: total vertical height of the shield
    wall_thickness: thickness of the vertical side walls
    lip_width: inward overhang distance of retention lips (0 for a straight open channel)
    slot_width: width of the front opening for sliding onto a pole
    """
    s = max(20.0, side_length)
    h = max(20.0, height)
    w = max(1.5, min(wall_thickness, s / 4.0))
    lip = max(0.0, min(lip_width, (s / 2.0) - w - 2.0))
    slot = max(5.0, min(slot_width, s - 2.0 * w))

    # Outer body box
    outer_box = Box(s, s, h, align=(Align.CENTER, Align.CENTER, Align.MIN))

    cavity_w = s - 2.0 * w

    if lip > 0.5:
        # Main interior cavity (between bottom and top lips)
        cavity_h = h - 2.0 * w
        cavity = Box(cavity_w, cavity_w, cavity_h, align=(Align.CENTER, Align.CENTER, Align.MIN))
        cavity = cavity.locate(Location((0, 0, w)))

        # Chamfer top inner edges of cavity by lip to create 45-deg self-supporting bevel
        top_z = w + cavity_h
        top_edges = cavity.edges().filter_by(
            lambda e: abs(e.bounding_box().min.Z - top_z) < 0.01 and abs(e.bounding_box().max.Z - top_z) < 0.01
        )
        if top_edges:
            cavity = chamfer(top_edges, lip)

        # Central opening through bottom lip
        bottom_open_w = cavity_w - 2.0 * lip
        bottom_hole = Box(bottom_open_w, bottom_open_w, w + 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
        bottom_hole = bottom_hole.locate(Location((0, 0, -1.0)))

        # Central opening through top lip
        top_hole = Box(bottom_open_w, bottom_open_w, w + 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
        top_hole = top_hole.locate(Location((0, 0, h - w - 1.0)))

        solid = outer_box - cavity - bottom_hole - top_hole
    else:
        # Straight hollow tube open from top to bottom
        cavity = Box(cavity_w, cavity_w, h + 2.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
        cavity = cavity.locate(Location((0, 0, -1.0)))
        solid = outer_box - cavity

    # Front slot cutout (cuts through front wall from Z=0 to Z=h)
    slot_cutter = Box(slot, s + 2.0, h + 2.0, align=(Align.CENTER, Align.MIN, Align.MIN))
    slot_cutter = slot_cutter.locate(Location((0, 0, -1.0)))
    solid = solid - slot_cutter

    if draft:
        return solid

    # Polish pass: filter out concave edges to maintain structural strength
    bed = solid.bounding_box().min.Z
    concaves = set(concave_edges(solid))
    keep = [e for e in solid.edges() if e not in concaves and e.bounding_box().min.Z > bed + 0.001]
    return polish(solid, keep, 1.0)
