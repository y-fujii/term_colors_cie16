import math
import numpy
import colour


def bisect(x0, x1, f):
    #assert not f(x0) and f(x1)
    xm = (x0 + x1) / 2.0
    if xm == x0 or xm == x1:
        return x0, x1
    if f(xm):
        return bisect(x0, xm, f)
    else:
        return bisect(xm, x1, f)

def map_gamut(rgb):
    rgb = numpy.asarray(rgb)
    r_min = rgb.min()
    r_max = rgb.max()
    if r_max - r_min < numpy.finfo(rgb.dtype).smallest_normal:
        return numpy.clip(rgb, 0.0, 1.0)
    c_min = max(r_min, 0.0)
    c_max = min(r_max, 1.0)
    return ((c_max - c_min) / (r_max - r_min)) * (rgb - r_min) + c_min

def cam16_jmh_to_srgb(j, m, h, **kws):
    xyz_w = 100.0 * colour.xy_to_XYZ(colour.CCS_ILLUMINANTS["CIE 1931 2 Degree Standard Observer"]["D65"])
    xyz_c = colour.CIECAM16_to_XYZ(colour.CAM_Specification_CIECAM16(J = j, M = m, h = h), xyz_w, **kws) / 100.0
    xyz_n = colour.CIECAM16_to_XYZ(colour.CAM_Specification_CIECAM16(J = 100.0, M = 0.0, h = 0.0), xyz_w, **kws) / 100.0
    return colour.XYZ_to_sRGB(xyz_c, illuminant = colour.XYZ_to_xy(xyz_n), apply_cctf_encoding = False)

def print_srgb(rgb):
    assert all(0.0 <= e and e <= 1.0 for e in rgb)
    #rgb = map_gamut(rgb)
    rgb = colour.models.eotf_inverse_sRGB(rgb)
    r, g, b = numpy.round(255.0 * rgb).astype(numpy.uint8)
    print(f"\x1b[38;2;{r};{g};{b}m{r:02x}{g:02x}{b:02x}\x1b[0m")

def generate_colors(j, m, **kws):
    for i in [0, 2, 1, 4, 5, 3]:
        hue = 30.0 + (360.0 / 6.0) * i
        yield cam16_jmh_to_srgb(j, m, hue, **kws)

def test_colors(j, m, **kws):
    return all((0.0 <= e).all() and (e <= 1.0).all() for e in generate_colors(j, m, **kws))

def print_term_colors(j, m, gray, **kws):
    print(f"J = {j}, M = {m}, {kws}.")
    print_srgb([0.0, 0.0, 0.0])
    for rgb in generate_colors(j, m, **kws):
        print_srgb(rgb)
    print_srgb(cam16_jmh_to_srgb(gray / 1.0, 0.0, 0.0, **kws))
    print_srgb(cam16_jmh_to_srgb(gray / 2.0, 0.0, 0.0, **kws))
    for rgb in generate_colors(j, m, **kws):
        print_srgb(rgb)
    print_srgb([1.0, 1.0, 1.0])

def main():
    #L_A = 0.2 * 64.0 / math.pi
    delta = 100.0 / 3.0

    params = {"L_A": 50.0, "Y_b": 100.0}
    _, j = bisect(0.0, 50.0, lambda j: test_colors(j, delta, **params))
    print_term_colors(j, delta, delta, **params)

    print()

    params = {"L_A": 50.0, "Y_b": 5.0}
    _, j = bisect(100.0, 50.0, lambda j: test_colors(j, delta, **params))
    print_term_colors(j, delta, 100.0 - delta, **params)


if __name__ == "__main__":
    main()
