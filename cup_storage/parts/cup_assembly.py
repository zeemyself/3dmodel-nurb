from nurb import *


@assembly
def cup_assembly(lid_lift=0.0):
    """Assembled cup storage caddy and plain oversized circular lid.

    lid_lift: vertical lift distance of the lid above seated position (mm)
    """
    storage = use("cup_storage")
    lid = use("cup_lid")

    # The storage top rim is at Z = 120.0 (or default storage_height).
    # In cup_lid, the flat top is at Z=0 and underside locating lip is at Z=3..7.
    # We invert it (rotate 180 deg around X) so the flat top faces up and
    # the locating lip drops down around the storage cylinder.
    storage_h = 120.0
    lid_placed = lid.rotate(Axis.X, 180)
    lid_placed = lid_placed.moved(Location((0, 0, storage_h + 3.0 + lid_lift)))

    return storage, lid_placed
