# /apynimation/color.py
# handles most color stuff, mostly better interpolation between colors
# v0.0.0-indev  /  use current commit as the version

from . import Color


def powerlerp(v1, v2, f, power=2):
    return (v1 ** power * (1-f) + v2 ** power * f) ** (1/power)


def colorlerp_pow(col_1, col_2, f, power=2):
    output = Color(0, 0, 0, 255)
    output.r = int(powerlerp(col_1.r, col_2.r, f, power))
    output.g = int(powerlerp(col_1.g, col_2.g, f, power))
    output.b = int(powerlerp(col_1.b, col_2.b, f, power))
    return output


def colorlerp_by_prop(col_1, col_2, f, prop):
    output = Color(0, 0, 0, 255)
    blob_1 = getattr(col_1, prop)
    blob_2 = getattr(col_2, prop)
    new_blob = []
    for i, j in zip(blob_1, blob_2):
        new_blob.append(round(i*(1-f) + j*f, 5))
    setattr(output, prop, new_blob)
    return output
