from nurb import *
from math import cos, sin, radians, degrees, acos


@part
def s_hook(
    bar_thickness=6.0,
    hook_inner_diameter=24.0,
    mouth_gap=10.0,
    draft=False,
):
    """An S hook that hangs two things from one point.

    bar_thickness: how thick the hook bar is, both wide and tall
    hook_inner_diameter: the inside size of each hook loop
    mouth_gap: how wide each hook's opening is
    """
    t = bar_thickness
    r = (hook_inner_diameter + t) / 2.0
    g = min(mouth_gap, hook_inner_diameter - 0.5)
    lean = radians(55.0)
    xo = r * cos(lean)
    yo = r * sin(lean)

    k = (r + g + t) / r
    delta = degrees(acos((k * k - 5.0) / 4.0))
    t1 = degrees(lean) + delta
    t2 = t1 + 180.0

    # One continuous centerline: the lower loop wraps the bottom circle from
    # its free end to the tangent point at the middle, then the upper loop
    # wraps the top circle from the middle to its free end. The two arcs are
    # tangent-continuous at the middle, so the bar reads as a single smooth S.
    bottom_arc = Edge.make_circle(
        r, Plane((-xo, -yo)), t2, 55, AngularDirection.CLOCKWISE
    )
    top_arc = Edge.make_circle(r, Plane((xo, yo)), 235, t1)
    centerline = Wire([bottom_arc, top_arc])

    start = bottom_arc @ 0
    tangent = bottom_arc.tangent_at(0)
    profile = Rectangle(t, t).locate(
        Location(Plane(origin=start, z_dir=tuple(tangent)))
    )
    solid = sweep(profile, centerline)

    if draft:
        return solid

    bed = solid.bounding_box().min.Z
    keep = solid.edges().filter_by(lambda e: e.bounding_box().min.Z > bed + 0.001)
    return polish(solid, keep, 1.0)
