"""Export the S22 GFx atlas regions used by the web panels."""
from io import BytesIO

from PIL import Image

from build_assets import OUT_CLIENT, find_ci_multi, s22_dirs
from mu_crypto import decrypt_modulus_cryptor


def export(atlas, regions):
    source = find_ci_multi(s22_dirs("Interface/GFx"), atlas + ".ozd")
    image = Image.open(BytesIO(decrypt_modulus_cryptor(source.read_bytes())))
    output = OUT_CLIENT / "ui" / "panels"
    output.mkdir(exist_ok=True, parents=True)
    for name, box in regions.items():
        image.crop(box).save(output / (name + ".png"))


if __name__ == "__main__":
    export("InventoryFrame_I1", {
        "body": (0, 0, 325, 386), "title": (618, 182, 941, 256),
        "close": (1002, 89, 1024, 110), "zen": (705, 356, 735, 384),
        "weapon": (940, 91, 1000, 176), "shield": (940, 1, 1000, 86),
        "helm": (947, 184, 1006, 243), "armor": (330, 269, 390, 354),
        "gloves": (461, 270, 521, 329), "pants": (527, 270, 587, 329),
        "boots": (593, 270, 653, 329), "wing": (725, 269, 821, 328),
        "helper": (396, 270, 455, 329), "pendant": (827, 268, 868, 309),
        "ring": (872, 269, 913, 309),
        "cells": (331, 357, 540, 385),
    })
