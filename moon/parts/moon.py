from nurb import *


@part
def moon(
    diameter=23.0,
    height=10.0,
    arc_angle=240.0,
    wall_thickness=2.5,
    draft=False,
):
    """A 3D crescent moon / curved ring segment with adjustable diameter, height, and sweep angle up to 360 degrees.

    diameter: outer diameter of the moon curve in mm
    height: vertical height of the moon in mm
    arc_angle: sweep angle in degrees (adjust from crescent up to 360 for a full ring)
    wall_thickness: thickness of the curved wall in mm
    """
    arc = max(5.0, min(360.0, float(arc_angle)))
    r_outer = max(2.0, float(diameter) / 2.0)
    h = max(1.0, float(height))
    w = max(0.5, min(float(wall_thickness), r_outer))
    r_inner = r_outer - w

    with BuildSketch(Plane.XZ) as s:
        if r_inner > 0.05:
            with Locations((r_inner + w / 2.0, h / 2.0)):
                Rectangle(w, h)
        else:
            with Locations((r_outer / 2.0, h / 2.0)):
                Rectangle(r_outer, h)

    with BuildPart() as p:
        revolve(s.sketch, axis=Axis.Z, revolution_arc=arc)

    solid = p.part
    solid = solid.rotate(Axis.Z, -90.0 - arc / 2.0)

    if draft:
        return solid

    bed = solid.bounding_box().min.Z
    concaves = set(concave_edges(solid))
    keep = [e for e in solid.edges() if e not in concaves and e.bounding_box().min.Z > bed + 0.001]
    chamfer_size = min(0.6, w * 0.25, h * 0.2)
    return polish(solid, keep, chamfer_size)
