"""Write a new Isaac Sim root layer with a seeded drop above the reference bin.

Copyright 2026 Marco Pastorio
SPDX-License-Identifier: BSD-3-Clause
"""

import argparse
import math
from pathlib import Path
import random

ROOT = Path(__file__).resolve().parent
SCENE = "lite6_pincopen_bin_picking.usda"


def variation(seed: int) -> str:
    """Override only initial poses. All physics, colours and graph paths are inherited."""
    rng = random.Random(seed)
    ids = list(range(119))
    rng.shuffle(ids)
    lines = [
        "#usda 1.0", "(", '    defaultPrim = "World"', "    metersPerUnit = 1",
        '    upAxis = "Z"', "    timeCodesPerSecond = 60", "    endTimeCode = 1000000",
        f"    subLayers = [@./{SCENE}@]", ")", "", 'over "World"', "{",
    ]
    for slot, marker in enumerate(ids):
        # Split each layer into two rows. A marker fits inside a cylinder
        # of radius 7.5 mm and axial extent [-75.5, 81.5] mm. At 8 degrees
        # the lateral half-span is under 19 mm, leaving space in a 50 mm slot.
        layer, index = divmod(slot, 12)
        row, column = divmod(index, 6)
        x = 0.175 + column * 0.05 + rng.uniform(-0.005, 0.005)
        y = (-0.095 if row == 0 else 0.095) + rng.uniform(-0.009, 0.009)
        z = 0.095 + layer * 0.021
        yaw = rng.choice((-90, 90)) + rng.uniform(-8, 8)
        half = math.radians(yaw) / 2
        lines.extend([
            f'    over "loose{marker:03d}"',
            "    {",
            f"        quatf xformOp:orient = ({math.cos(half):.10f}, 0, 0, {math.sin(half):.10f})",
            f"        double3 xformOp:translate = ({x:.9f}, {y:.9f}, {z:.9f})",
            "    }",
        ])
    return "\n".join([*lines, "}", ""])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, required=True)
    seed = parser.parse_args().seed
    path = ROOT / f"drop_{seed}.usda"
    with path.open("x", encoding="utf-8") as output:
        output.write(variation(seed))
    print(path)
