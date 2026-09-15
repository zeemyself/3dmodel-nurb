from nurb import *


@part
def cup_lid(
    cup_diameter=80.0,
    storage_clearance=4.0,
    lid_diameter=102.0,
    lid_thickness=3.0,
    lip_depth=4.0,
    lip_thickness=2.0,
    fit_clearance=0.5,
    draft=False,
):
    """Plain simple oversized circular lid to close off dust.

    cup_diameter: diameter of the cup rim in mm (nominal 80mm)
    storage_clearance: diametral clearance of the storage sleeve
    lid_diameter: outer diameter of the flat circular lid (oversized)
    lid_thickness: thickness of the main circular lid disk
    lip_depth: depth of the underside locating lip (0 for completely flat disc)
    lip_thickness: wall thickness of the underside locating lip
    fit_clearance: radial clearance over the storage cylinder outer wall
    draft: skip edge polishing for fast draft preview
    """
    storage_inner_rad = (cup_diameter + storage_clearance) / 2.0  # 42.0mm
    storage_wall = 2.8
    storage_outer_rad = storage_inner_rad + storage_wall          # 44.8mm

    disc_rad = lid_diameter / 2.0                                 # 51.0mm

    # 1. Main oversized flat circular disc
    # Modeled in print orientation: flat top on the bed (Z=0 to lid_thickness)
    disc = Cylinder(
        radius=disc_rad,
        height=lid_thickness,
        align=(Align.CENTER, Align.CENTER, Align.MIN),
    )
    body = disc

    # 2. Underside locating lip (points up in print orientation)
    if lip_depth > 0:
        lip_inner_rad = storage_outer_rad + fit_clearance         # 45.3mm
        lip_outer_rad = lip_inner_rad + lip_thickness             # 47.3mm

        lip_ring = Cylinder(
            radius=lip_outer_rad,
            height=lip_depth,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
        )
        lip_cut = Cylinder(
            radius=lip_inner_rad,
            height=lip_depth + 1.0,
            align=(Align.CENTER, Align.CENTER, Align.MIN),
        )
        lip = lip_ring - lip_cut
        lip = lip.moved(Location((0, 0, lid_thickness)))
        body = body + lip

    if draft:
        return body

    # 3. Polish pass: chamfer exposed edges (avoiding the bed-contact face)
    bed_z = body.bounding_box().min.Z
    concaves = set(concave_edges(body))
    keep = [
        e for e in body.edges()
        if e not in concaves
        and e.bounding_box().min.Z > bed_z + 0.5
    ]
    return polish(body, keep, 0.6)
