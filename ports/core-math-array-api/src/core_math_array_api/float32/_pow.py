# Correctly-rounded power function for binary32 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/97f312067eacd1df352f2db7ca1d6944c2ebf44a/src/binary32/pow/powf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["pow"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[179]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 2.0, dtype=xp.float64, device=device),
                xp.full(shape, 2.8853900817779268, dtype=xp.float64, device=device),
                xp.full(shape, 4.071054748191002e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9617966939259756, dtype=xp.float64, device=device),
                xp.full(shape, 5.057761609823965e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5770780163555853, dtype=xp.float64, device=device),
                xp.full(shape, 5.2552074957089844e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.4121985831111324, dtype=xp.float64, device=device),
                xp.full(shape, 1.2966716928545934e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.3205988979753255, dtype=xp.float64, device=device),
                xp.full(shape, 2.2721007160373763e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.26230818925246924, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3180082845309455e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.22195308322397042, dtype=xp.float64, device=device),
                xp.full(shape, -7.03730411210251e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.19235933776779732, dtype=xp.float64, device=device),
                xp.full(shape, 1.3451966316321192e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.16972889712828465, dtype=xp.float64, device=device),
                xp.full(shape, -4.892356301506132e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.15185945002402543, dtype=xp.float64, device=device),
                xp.full(shape, 1.1034764462533595e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.13749878152691522, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0236531880234422e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.12347055433477307, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.2899638320795317e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.13806280141791244, dtype=xp.float64, device=device),
                xp.full(shape, 8.12205453916993e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 6.210306603644812e-30, dtype=xp.float64, device=device),
                xp.full(shape, 0.6931471805599453, dtype=xp.float64, device=device),
                xp.full(shape, 2.3190468138467075e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.24022650695910072, dtype=xp.float64, device=device),
                xp.full(shape, -9.493931257207092e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.05550410866482158, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.1658222912778202e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.009618129107628477, dtype=xp.float64, device=device),
                xp.full(shape, 2.8324649708472296e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.0013333558146428443, dtype=xp.float64, device=device),
                xp.full(shape, 1.392811665254468e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.0001540353039338161, dtype=xp.float64, device=device),
                xp.full(shape, 1.1765991431639673e-20, dtype=xp.float64, device=device),
                xp.full(shape, 1.5252733804059841e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -8.0442948550066915e-22, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.3215486790144314e-6, dtype=xp.float64, device=device),
                xp.full(shape, -6.293372509344185e-23, dtype=xp.float64, device=device),
                xp.full(shape, 1.0178086009239703e-7, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3006186993534895e-24, dtype=xp.float64, device=device
                ),
                xp.full(shape, 7.054911620796934e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.659037271615654e-25, dtype=xp.float64, device=device),
                xp.full(shape, 4.4455382718682324e-10, dtype=xp.float64, device=device),
                xp.full(shape, -5.296718261089315e-28, dtype=xp.float64, device=device),
                xp.full(shape, 2.5678436021925767e-11, dtype=xp.float64, device=device),
                xp.full(shape, 6.132224146744111e-28, dtype=xp.float64, device=device),
                xp.full(shape, 1.3691488868804127e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8921457069199386e-29, dtype=xp.float64, device=device
                ),
                xp.full(shape, 6.778715106350512e-14, dtype=xp.float64, device=device),
                xp.full(shape, -6.174675424236808e-30, dtype=xp.float64, device=device),
                xp.full(shape, 3.132431569193972e-15, dtype=xp.float64, device=device),
                xp.full(shape, 1.9136583918642863e-31, dtype=xp.float64, device=device),
                xp.full(shape, 1.3594238037092167e-16, dtype=xp.float64, device=device),
                xp.full(shape, -8.23812497323582e-33, dtype=xp.float64, device=device),
                xp.full(shape, 5.542771640076379e-18, dtype=xp.float64, device=device),
                xp.full(shape, -4.787321441390354e-35, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.9696969696960878, dtype=xp.float64, device=device),
                xp.full(shape, 0.9411764705873793, dtype=xp.float64, device=device),
                xp.full(shape, 0.9142857142869616, dtype=xp.float64, device=device),
                xp.full(shape, 0.8888888888905058, dtype=xp.float64, device=device),
                xp.full(shape, 0.8648648648668313, dtype=xp.float64, device=device),
                xp.full(shape, 0.8421052631601924, dtype=xp.float64, device=device),
                xp.full(shape, 0.8205128205154324, dtype=xp.float64, device=device),
                xp.full(shape, 0.8000000000029104, dtype=xp.float64, device=device),
                xp.full(shape, 0.7804878048773389, dtype=xp.float64, device=device),
                xp.full(shape, 0.7619047619082266, dtype=xp.float64, device=device),
                xp.full(shape, 0.7441860465114587, dtype=xp.float64, device=device),
                xp.full(shape, 0.7272727272720658, dtype=xp.float64, device=device),
                xp.full(shape, 0.711111111108039, dtype=xp.float64, device=device),
                xp.full(shape, 0.6956521739120944, dtype=xp.float64, device=device),
                xp.full(shape, 0.6808510638293228, dtype=xp.float64, device=device),
                xp.full(shape, 0.6666666666642413, dtype=xp.float64, device=device),
                xp.full(shape, 0.6530612244896474, dtype=xp.float64, device=device),
                xp.full(shape, 0.6399999999994179, dtype=xp.float64, device=device),
                xp.full(shape, 0.6274509803915862, dtype=xp.float64, device=device),
                xp.full(shape, 0.6153846153829363, dtype=xp.float64, device=device),
                xp.full(shape, 0.6037735849022283, dtype=xp.float64, device=device),
                xp.full(shape, 0.5925925925912452, dtype=xp.float64, device=device),
                xp.full(shape, 0.5818181818176527, dtype=xp.float64, device=device),
                xp.full(shape, 0.571428571427532, dtype=xp.float64, device=device),
                xp.full(shape, 0.5614035087710363, dtype=xp.float64, device=device),
                xp.full(shape, 0.551724137927522, dtype=xp.float64, device=device),
                xp.full(shape, 0.5423728813548223, dtype=xp.float64, device=device),
                xp.full(shape, 0.5333333333328483, dtype=xp.float64, device=device),
                xp.full(shape, 0.5245901639354997, dtype=xp.float64, device=device),
                xp.full(shape, 0.5161290322575951, dtype=xp.float64, device=device),
                xp.full(shape, 0.5079365079363924, dtype=xp.float64, device=device),
                xp.full(shape, 0.5, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, -0.04443359375, dtype=xp.float64, device=device),
                xp.full(shape, 3.9474390234438854e-5, dtype=xp.float64, device=device),
                xp.full(shape, -0.08740234375, dtype=xp.float64, device=device),
                xp.full(shape, -6.049750165153175e-5, dtype=xp.float64, device=device),
                xp.full(shape, -0.12890625, dtype=xp.float64, device=device),
                xp.full(shape, -0.0003767669429982701, dtype=xp.float64, device=device),
                xp.full(shape, -0.169921875, dtype=xp.float64, device=device),
                xp.full(shape, -3.1264396881159154e-6, dtype=xp.float64, device=device),
                xp.full(shape, -0.208984375, dtype=xp.float64, device=device),
                xp.full(shape, -0.0004689906256694731, dtype=xp.float64, device=device),
                xp.full(shape, -0.248046875, dtype=xp.float64, device=device),
                xp.full(shape, 0.0001193615603508767, dtype=xp.float64, device=device),
                xp.full(shape, -0.28515625, dtype=xp.float64, device=device),
                xp.full(shape, -0.0002459688576559096, dtype=xp.float64, device=device),
                xp.full(shape, -0.322265625, dtype=xp.float64, device=device),
                xp.full(shape, 0.0003375301178861461, dtype=xp.float64, device=device),
                xp.full(shape, -0.357421875, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00013012961939581666, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.392578125, dtype=xp.float64, device=device),
                xp.full(shape, 0.0002607022278003286, dtype=xp.float64, device=device),
                xp.full(shape, -0.42578125, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00048350470242596976, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.458984375, dtype=xp.float64, device=device),
                xp.full(shape, -0.0004472436386093797, dtype=xp.float64, device=device),
                xp.full(shape, -0.4921875, dtype=xp.float64, device=device),
                xp.full(shape, 0.00033440366409270264, dtype=xp.float64, device=device),
                xp.full(shape, 0.4765625, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00012445605898105753, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.4453125, dtype=xp.float64, device=device),
                xp.full(shape, 9.86483213785352e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.4140625, dtype=xp.float64, device=device),
                xp.full(shape, 0.0009749992735953246, dtype=xp.float64, device=device),
                xp.full(shape, 0.384765625, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005245308844637542, dtype=xp.float64, device=device),
                xp.full(shape, 0.35546875, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006750602239631808, dtype=xp.float64, device=device),
                xp.full(shape, 0.328125, dtype=xp.float64, device=device),
                xp.full(shape, -0.0005503419728077132, dtype=xp.float64, device=device),
                xp.full(shape, 0.298828125, dtype=xp.float64, device=device),
                xp.full(shape, 0.0007321568549714691, dtype=xp.float64, device=device),
                xp.full(shape, 0.271484375, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005951704286000489, dtype=xp.float64, device=device),
                xp.full(shape, 0.2451171875, dtype=xp.float64, device=device),
                xp.full(shape, -4.689666748853101e-6, dtype=xp.float64, device=device),
                xp.full(shape, 0.21875, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00010971352597172757, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.1923828125, dtype=xp.float64, device=device),
                xp.full(shape, 0.00026226543977164556, dtype=xp.float64, device=device),
                xp.full(shape, 0.1669921875, dtype=xp.float64, device=device),
                xp.full(shape, 0.00011779833296210864, dtype=xp.float64, device=device),
                xp.full(shape, 0.1416015625, dtype=xp.float64, device=device),
                xp.full(shape, 0.0004174423632430148, dtype=xp.float64, device=device),
                xp.full(shape, 0.1171875, dtype=xp.float64, device=device),
                xp.full(shape, 0.00016945063520646333, dtype=xp.float64, device=device),
                xp.full(shape, 0.09326171875, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00015231435983065282, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0693359375, dtype=xp.float64, device=device),
                xp.full(shape, -7.32750599339986e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.0458984375, dtype=xp.float64, device=device),
                xp.full(shape, -9.47478881873323e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.022705078125, dtype=xp.float64, device=device),
                xp.full(shape, 1.4998374755498776e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0442737824274138, dtype=xp.float64, device=device),
                xp.full(shape, 1.0905077326652577, dtype=xp.float64, device=device),
                xp.full(shape, 1.1387886347566916, dtype=xp.float64, device=device),
                xp.full(shape, 1.189207115002721, dtype=xp.float64, device=device),
                xp.full(shape, 1.241857812073484, dtype=xp.float64, device=device),
                xp.full(shape, 1.2968395546510096, dtype=xp.float64, device=device),
                xp.full(shape, 1.3542555469368927, dtype=xp.float64, device=device),
                xp.full(shape, 1.4142135623730951, dtype=xp.float64, device=device),
                xp.full(shape, 1.4768261459394993, dtype=xp.float64, device=device),
                xp.full(shape, 1.5422108254079407, dtype=xp.float64, device=device),
                xp.full(shape, 1.6104903319492543, dtype=xp.float64, device=device),
                xp.full(shape, 1.681792830507429, dtype=xp.float64, device=device),
                xp.full(shape, 1.7562521603732995, dtype=xp.float64, device=device),
                xp.full(shape, 1.8340080864093424, dtype=xp.float64, device=device),
                xp.full(shape, 1.9152065613971474, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)
clut_0: typing.Final[_utils.Constant[tuple[typing.Literal[16]], _utils.uint32]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0, dtype=xp.uint32, device=device),
                xp.full(shape, 16777215, dtype=xp.uint32, device=device),
                xp.full(shape, 4095, dtype=xp.uint32, device=device),
                xp.full(shape, 255, dtype=xp.uint32, device=device),
                xp.full(shape, 63, dtype=xp.uint32, device=device),
                xp.full(shape, 27, dtype=xp.uint32, device=device),
                xp.full(shape, 15, dtype=xp.uint32, device=device),
                xp.full(shape, 9, dtype=xp.uint32, device=device),
                xp.full(shape, 7, dtype=xp.uint32, device=device),
                xp.full(shape, 5, dtype=xp.uint32, device=device),
                xp.full(shape, 5, dtype=xp.uint32, device=device),
                xp.full(shape, 3, dtype=xp.uint32, device=device),
                xp.full(shape, 3, dtype=xp.uint32, device=device),
                xp.full(shape, 3, dtype=xp.uint32, device=device),
                xp.full(shape, 3, dtype=xp.uint32, device=device),
                xp.full(shape, 3, dtype=xp.uint32, device=device),
            ],
            axis=0,
        )
    )
)


def is_signalingf[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.int32]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    u: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    u = x
    u = _utils._view_uint32_as_float32(
        xp,
        (_utils._view_float32_as_uint32(xp, u))
        ^ (xp.full(shape, 4194304, dtype=xp.uint32, device=device)),
    )
    out = xp.astype(
        _utils._cast_bool(
            xp,
            (
                (_utils._view_float32_as_uint32(xp, u))
                & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
            )
            > (xp.full(shape, 2143289344, dtype=xp.uint32, device=device)),
        ),
        xp.int32,
    )
    return out
    return out


def muldd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    ch: _utils.ShapedArray[Shape, Device, _utils.float64],
    cl: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    ch = _utils._copy_array(xp, ch)
    cl = _utils._copy_array(xp, cl)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahlh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahlh = (ch) * (xl)
    alhh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    alhh = (cl) * (xh)
    ahhh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    ahhl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhl = _utils.mul_add_float64(xp, ch, xh, -(ahhh))
    ahhl = (ahhl) + ((alhh) + (ahlh))
    ch = (ahhh) + (ahhl)
    l[0] = ((ahhh) - (ch)) + (ahhl)
    out = ch
    return out
    return out


def mulddd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    ch: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    ch = _utils._copy_array(xp, ch)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahlh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahlh = (ch) * (xl)
    ahhh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    ahhl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhl = _utils.mul_add_float64(xp, ch, xh, -(ahhh))
    ahhl = (ahhl) + (ahlh)
    ch = (ahhh) + (ahhl)
    l[0] = ((ahhh) - (ch)) + (ahhl)
    out = ch
    return out
    return out


def polydd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    n: _utils.ShapedArray[Shape, Device, _utils.int32],
    c: _utils.ShapedArray[Shape, Device, _utils.usize],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    n = _utils._copy_array(xp, n)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = (n) - (xp.full(shape, 1, dtype=xp.int32, device=device))
    ch: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ch = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (c)
        + (
            (xp.astype(i, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        ),
    )
    cl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cl = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (
            (c)
            + (
                (xp.astype(i, xp.uint64))
                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
            )
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    r_break: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    r_break = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak):
            impure: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            impure = (i := _utils._assign_pre_decrement(xp, i, cond_nobreak))
            cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure: _utils._cast_bool(
                    xp, (impure) < (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond,
                ...,
                shape=shape,
                impure=impure,
            )
            if xp.any(cond):
                r_break = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                    shape=shape,
                )
                if xp.all(r_break):
                    break

                cond = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond,
                    ...,
                    shape=shape,
                )

            cond_nobreak = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_cl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_cl = [cl]
            impure_0 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, xh, xl, ch, cl, l_cl: muldd(
                    xp, shape, device, xh, xl, ch, cl, l_cl
                ),
                impure_0,
                ...,
                shape=shape,
                xh=xh,
                xl=xl,
                ch=ch,
                cl=cl,
                l_cl=l_cl,
            )
            cl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, l_cl: l_cl[0],
                cl,
                ...,
                shape=shape,
                l_cl=l_cl,
            )
            ch = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0: impure_0,
                ch,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, ch, c, i: (
                    (ch)
                    + (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (c)
                            + (
                                (xp.astype(i, xp.uint64))
                                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            ),
                        )
                    )
                ),
                th,
                ...,
                shape=shape,
                ch=ch,
                c=c,
                i=i,
            )
            tl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, c, i, th, ch: (
                    (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (c)
                                + (
                                    (xp.astype(i, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 2, dtype=xp.uint64, device=device
                                        )
                                    )
                                ),
                            )
                        )
                        - (th)
                    )
                    + (ch)
                ),
                tl,
                ...,
                shape=shape,
                c=c,
                i=i,
                th=th,
                ch=ch,
            )
            ch = _utils._apply_where_with_out(
                xp, cond_nobreak, lambda shape, th: th, ch, ..., shape=shape, th=th
            )
            cl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, cl, tl, c, i: (
                    (cl)
                    + (
                        (tl)
                        + (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (
                                    (c)
                                    + (
                                        (xp.astype(i, xp.uint64))
                                        * (
                                            xp.full(
                                                shape, 2, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                )
                                + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                ),
                cl,
                ...,
                shape=shape,
                cl=cl,
                tl=tl,
                c=c,
                i=i,
            )

        if xp.all(r_break):
            break

    l[0] = cl
    out = ch
    return out
    return out


def as_powf_accurate2[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x0: _utils.ShapedArray[Shape, Device, _utils.float32],
    y0: _utils.ShapedArray[Shape, Device, _utils.float32],
    is_exact_0: _utils.ShapedArray[Shape, Device, _utils.int32],
    flag: _utils.floating_exception,
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    x0 = _utils._copy_array(xp, x0)
    y0 = _utils._copy_array(xp, y0)
    is_exact_0 = _utils._copy_array(xp, is_exact_0)
    out: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    x: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x = xp.astype(x0, xp.float64)
    y: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    y = xp.astype(y0, xp.float64)
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = x
    e: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    e = xp.astype(
        (
            (
                (_utils._view_float64_as_uint64(xp, t))
                >> (xp.full(shape, 52, dtype=xp.uint64, device=device))
            )
            & (xp.full(shape, 2047, dtype=xp.uint64, device=device))
        )
        - (xp.full(shape, 1023, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    xsgn: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    xsgn = xp.astype(
        (_utils._view_float64_as_uint64(xp, t))
        >> (xp.full(shape, 63, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    t = _utils._view_uint64_as_float64(
        xp,
        (_utils._view_float64_as_uint64(xp, t))
        & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device)),
    )
    k: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    k = xp.astype(
        _utils._cast_bool(
            xp,
            (_utils._view_float64_as_uint64(xp, t))
            > (xp.full(shape, 1865452045155277, dtype=xp.uint64, device=device)),
        ),
        xp.int32,
    )
    e = (e) + (k)
    t = _utils._view_uint64_as_float64(
        xp,
        (_utils._view_float64_as_uint64(xp, t))
        | (xp.full(shape, 4607182418800017408, dtype=xp.uint64, device=device)),
    )
    x = t
    xm: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    xm = (x) - (
        _utils._index_array(
            xp, _utils.Constant.eval(xp, device, clut), xp.astype(k, xp.uint64)
        )
    )
    r_xp: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r_xp = (x) + (
        _utils._index_array(
            xp, _utils.Constant.eval(xp, device, clut), xp.astype(k, xp.uint64)
        )
    )
    zh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    zh = (xm) / (r_xp)
    zl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    zl = (_utils.mul_add_float64(xp, zh, -(r_xp), xm)) / (r_xp)
    z2l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z2h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_z2l: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_z2l = [z2l]
    impure = muldd(xp, shape, device, zh, zl, zh, zl, l_z2l)
    z2l = l_z2l[0]
    z2h = impure
    impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_z2l_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_z2l_0 = [z2l]
    impure_0 = polydd(
        xp,
        shape,
        device,
        z2h,
        z2l,
        xp.full(shape, 13, dtype=xp.int32, device=device),
        xp.full(shape, 2, dtype=xp.uint64, device=device),
        l_z2l_0,
    )
    z2l = l_z2l_0[0]
    z2h = impure_0
    impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_zl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_zl = [zl]
    impure_0_1 = muldd(xp, shape, device, zh, zl, z2h, z2l, l_zl)
    zl = l_zl[0]
    zh = impure_0_1
    impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_zl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_zl_0 = [zl]
    impure_0_1_2 = mulddd(xp, shape, device, zh, zl, y, l_zl_0)
    zl = l_zl_0[0]
    zh = impure_0_1_2
    ey: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ey = (xp.astype(e, xp.float64)) * (y)
    eh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    eh = (ey) + (zh)
    el: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    el = (((ey) - (eh)) + (zh)) + (zl)
    ee: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ee = xp.round(eh)
    eh = (eh) - (ee)
    impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_el: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_el = [el]
    impure_0_1_2_3 = polydd(
        xp,
        shape,
        device,
        eh,
        el,
        xp.full(shape, 18, dtype=xp.int32, device=device),
        xp.full(shape, 28, dtype=xp.uint64, device=device),
        l_el,
    )
    el = l_el[0]
    eh = impure_0_1_2_3
    r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r = _utils._view_uint64_as_float64(
        xp,
        (
            (xp.full(shape, 1023, dtype=xp.uint64, device=device))
            + (xp.astype(xp.astype(ee, xp.int64), xp.uint64))
        )
        << (xp.full(shape, 52, dtype=xp.uint64, device=device)),
    )
    ll: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ll = el
    lh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    lh = eh
    cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = (
        (
            _utils._cast_bool(
                xp, (is_exact_0) == (xp.full(shape, 0, dtype=xp.int32, device=device))
            )
        )
        & (
            _utils._cast_bool(
                xp,
                (
                    (_utils._view_float64_as_uint64(xp, lh))
                    & (xp.full(shape, 268435455, dtype=xp.uint64, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
            )
        )
    ) | (
        (
            _utils._cast_bool(
                xp, (is_exact_0) != (xp.full(shape, 0, dtype=xp.int32, device=device))
            )
        )
        & (
            _utils._cast_bool(
                xp,
                (
                    (
                        (_utils._view_float64_as_uint64(xp, lh))
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device))
                    )
                    & (xp.full(shape, 268435455, dtype=xp.uint64, device=device))
                )
                <= (xp.full(shape, 2, dtype=xp.uint64, device=device)),
            )
        )
    )
    if xp.any(cond):
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, ll: _utils._cast_bool(
                xp,
                (xp.abs(ll))
                > (
                    xp.full(
                        shape, 4.0389678347315804e-28, dtype=xp.float64, device=device
                    )
                ),
            ),
            cond_0,
            ...,
            shape=shape,
            ll=ll,
        )
        if xp.any(cond_0):
            cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, el: _utils._cast_bool(
                    xp, (el) < (xp.full(shape, 0.0, dtype=xp.float64, device=device))
                ),
                cond_0_1,
                ...,
                shape=shape,
                el=el,
            )
            cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, cond_0_1: cond_0_1,
                cond_0_1_2,
                ...,
                shape=shape,
                cond_0_1=cond_0_1,
            )
            if xp.any(cond_0_1_2):
                lh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape, lh: _utils._view_uint64_as_float64(
                        xp,
                        (_utils._view_float64_as_uint64(xp, lh))
                        - (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    lh,
                    ...,
                    shape=shape,
                    lh=lh,
                )
                eh = _utils._apply_where_with_out(
                    xp, cond_0_1_2, lambda shape, lh: lh, eh, ..., shape=shape, lh=lh
                )

            cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, cond_0_1: ~(cond_0_1),
                cond_0_1_2_0,
                ...,
                shape=shape,
                cond_0_1=cond_0_1,
            )
            if xp.any(cond_0_1_2_0):
                lh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_0,
                    lambda shape, lh: _utils._view_uint64_as_float64(
                        xp,
                        (_utils._view_float64_as_uint64(xp, lh))
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    lh,
                    ...,
                    shape=shape,
                    lh=lh,
                )
                eh = _utils._apply_where_with_out(
                    xp, cond_0_1_2_0, lambda shape, lh: lh, eh, ..., shape=shape, lh=lh
                )

    eh = (eh) * (r)
    impure_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    impure_0_1_2_3_4 = _utils._cast_bool(
        xp, (xsgn) != (xp.full(shape, 0, dtype=xp.int32, device=device))
    )
    impure_0_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    impure_0_0 = isodd(xp, shape, device, y0)
    cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_1_2_3 = (impure_0_1_2_3_4) & (
        _utils._cast_bool(
            xp, (impure_0_0) != (xp.full(shape, 0, dtype=xp.int32, device=device))
        )
    )
    if xp.any(cond_0_1_2_3):
        eh = _utils._apply_where_with_out(
            xp, cond_0_1_2_3, lambda shape, eh: -(eh), eh, ..., shape=shape, eh=eh
        )

    res: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    res = xp.astype(eh, xp.float32)
    cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_1_2_3_4 = _utils._cast_bool(
        xp, (is_exact_0) != (xp.full(shape, 0, dtype=xp.int32, device=device))
    )
    if xp.any(cond_0_1_2_3_4):
        _utils._apply_where_unit_with_out(
            xp,
            cond_0_1_2_3_4,
            lambda shape, flag: set_flag(xp, shape, device, flag),
            ...,
            shape=shape,
            flag=flag,
        )

    out = res
    return out
    return out


def isint[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    y0: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.int32]:
    y0 = _utils._copy_array(xp, y0)
    out: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    wy: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    wy = y0
    ey: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    ey = xp.astype(
        (
            (
                (_utils._view_float32_as_uint32(xp, wy))
                >> (xp.full(shape, 23, dtype=xp.uint32, device=device))
            )
            & (xp.full(shape, 255, dtype=xp.uint32, device=device))
        )
        - (xp.full(shape, 127, dtype=xp.uint32, device=device)),
        xp.int32,
    )
    s: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    s = (ey) + (xp.full(shape, 9, dtype=xp.int32, device=device))
    r_return: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ey: _utils._cast_bool(
                xp, (ey) >= (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            ey=ey,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, s: _utils._cast_bool(
                    xp, (s) >= (xp.full(shape, 32, dtype=xp.int32, device=device))
                ),
                cond_0,
                ...,
                shape=shape,
                s=s,
            )
            if xp.any(cond_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, 1, dtype=xp.int32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0,
                    ...,
                    shape=shape,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, wy, s: xp.astype(
                    _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float32_as_uint32(xp, wy))
                            << (xp.astype(s, xp.uint32))
                        )
                        == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    xp.int32,
                ),
                out,
                ...,
                shape=shape,
                wy=wy,
                s=s,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, wy: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float32_as_uint32(xp, wy))
                    << (xp.full(shape, 1, dtype=xp.uint32, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
            ),
            cond_0_1,
            ...,
            shape=shape,
            wy=wy,
        )
        if xp.any(cond_0_1):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, 1, dtype=xp.int32, device=device),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
            out,
            ...,
            shape=shape,
        )
        r_return = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    return out


def isodd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    y0: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.int32]:
    y0 = _utils._copy_array(xp, y0)
    out: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    wy: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    wy = y0
    ey: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    ey = xp.astype(
        (
            (
                (_utils._view_float32_as_uint32(xp, wy))
                >> (xp.full(shape, 23, dtype=xp.uint32, device=device))
            )
            & (xp.full(shape, 255, dtype=xp.uint32, device=device))
        )
        - (xp.full(shape, 127, dtype=xp.uint32, device=device)),
        xp.int32,
    )
    s: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    s = (ey) + (xp.full(shape, 9, dtype=xp.int32, device=device))
    odd: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    odd = xp.full(shape, 0, dtype=xp.int32, device=device)
    cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = _utils._cast_bool(
        xp, (ey) >= (xp.full(shape, 0, dtype=xp.int32, device=device))
    )
    if xp.any(cond):
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, s, wy: (
                (
                    _utils._cast_bool(
                        xp, (s) < (xp.full(shape, 32, dtype=xp.int32, device=device))
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float32_as_uint32(xp, wy))
                            << (xp.astype(s, xp.uint32))
                        )
                        == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond_0,
            ...,
            shape=shape,
            s=s,
            wy=wy,
        )
        if xp.any(cond_0):
            odd = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, wy, s: xp.astype(
                    (
                        (_utils._view_float32_as_uint32(xp, wy))
                        >> (
                            xp.astype(
                                (xp.full(shape, 32, dtype=xp.int32, device=device))
                                - (s),
                                xp.uint32,
                            )
                        )
                    )
                    & (xp.full(shape, 1, dtype=xp.uint32, device=device)),
                    xp.int32,
                ),
                odd,
                ...,
                shape=shape,
                wy=wy,
                s=s,
            )

        cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, s: _utils._cast_bool(
                xp, (s) == (xp.full(shape, 32, dtype=xp.int32, device=device))
            ),
            cond_0_0,
            ...,
            shape=shape,
            s=s,
        )
        if xp.any(cond_0_0):
            odd = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, wy: xp.astype(
                    (_utils._view_float32_as_uint32(xp, wy))
                    & (xp.full(shape, 1, dtype=xp.uint32, device=device)),
                    xp.int32,
                ),
                odd,
                ...,
                shape=shape,
                wy=wy,
            )

    out = odd
    return out
    return out


def get_flag[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
) -> _utils.ShapedArray[Shape, Device, _utils.floating_exception]:
    out: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = xp.zeros(
        shape, dtype=xp.uint8, device=device
    )
    flag: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = xp.zeros(
        shape, dtype=xp.uint8, device=device
    )
    out = flag
    return out
    return out


def set_flag[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    flag: _utils.floating_exception,
) -> None:
    return None


def is_exact[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
    y: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.int32]:
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    out: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    v: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    v = x
    w: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    w = y
    r_return: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v, w: (
                (
                    _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float32_as_uint32(xp, v))
                            << (xp.full(shape, 1, dtype=xp.uint32, device=device))
                        )
                        != (xp.full(shape, 2130706432, dtype=xp.uint32, device=device)),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float32_as_uint32(xp, w))
                            << (xp.full(shape, 16, dtype=xp.uint32, device=device))
                        )
                        != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond,
            ...,
            shape=shape,
            v=v,
            w=w,
        )
        if xp.any(cond):
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float32_as_uint32(xp, v))
                    << (xp.full(shape, 1, dtype=xp.uint32, device=device))
                )
                == (xp.full(shape, 2130706432, dtype=xp.uint32, device=device)),
            ),
            cond_0,
            ...,
            shape=shape,
            v=v,
        )
        if xp.any(cond_0):
            out = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, 1, dtype=xp.int32, device=device),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        impure: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        impure = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y: _utils._cast_bool(
                xp, (y) >= (xp.full(shape, 0.0, dtype=xp.float32, device=device))
            ),
            impure,
            ...,
            shape=shape,
            y=y,
        )
        impure_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        impure_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y: isint(xp, shape, device, y),
            impure_0,
            ...,
            shape=shape,
            y=y,
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure, impure_0: (
                (impure)
                & (
                    _utils._cast_bool(
                        xp,
                        (impure_0)
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1,
            ...,
            shape=shape,
            impure=impure,
            impure_0=impure_0,
        )
        if xp.any(cond_0_1):
            m: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
                shape, dtype=xp.uint32, device=device
            )
            m = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, v: (
                    (_utils._view_float32_as_uint32(xp, v))
                    & (xp.full(shape, 8388607, dtype=xp.uint32, device=device))
                ),
                m,
                ...,
                shape=shape,
                v=v,
            )
            e: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            e = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, v: xp.astype(
                    (
                        (
                            (_utils._view_float32_as_uint32(xp, v))
                            << (xp.full(shape, 1, dtype=xp.uint32, device=device))
                        )
                        >> (xp.full(shape, 24, dtype=xp.uint32, device=device))
                    )
                    - (xp.full(shape, 150, dtype=xp.uint32, device=device)),
                    xp.int32,
                ),
                e,
                ...,
                shape=shape,
                v=v,
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, e: _utils._cast_bool(
                    xp, (e) >= (xp.full(shape, -149, dtype=xp.int32, device=device))
                ),
                cond_0_0,
                ...,
                shape=shape,
                e=e,
            )
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, cond_0_0: cond_0_0,
                cond_0_1_0,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_0):
                m = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, m: (
                        (m) | (xp.full(shape, 8388608, dtype=xp.uint32, device=device))
                    ),
                    m,
                    ...,
                    shape=shape,
                    m=m,
                )

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, cond_0_0: ~(cond_0_0),
                cond_0_1_0_1,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_0_1):
                e = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, e: (
                        (e) + (xp.full(shape, 1, dtype=xp.int32, device=device))
                    ),
                    e,
                    ...,
                    shape=shape,
                    e=e,
                )

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            t: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            t = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, m: xp.astype(
                    _utils.count_trailing_zeros_uint32(xp, m), xp.int32
                ),
                t,
                ...,
                shape=shape,
                m=m,
            )
            m = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, m, t: (m) >> (xp.astype(t, xp.uint32)),
                m,
                ...,
                shape=shape,
                m=m,
                t=t,
            )
            e = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, e, t: (e) + (t),
                e,
                ...,
                shape=shape,
                e=e,
                t=t,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, y: (
                    (
                        _utils._cast_bool(
                            xp,
                            (y)
                            == (xp.full(shape, 0.0, dtype=xp.float32, device=device)),
                        )
                    )
                    | (
                        _utils._cast_bool(
                            xp,
                            (y)
                            == (xp.full(shape, 1.0, dtype=xp.float32, device=device)),
                        )
                    )
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, 1, dtype=xp.int32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                )

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, m: _utils._cast_bool(
                    xp, (m) == (xp.full(shape, 1, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                m=m,
            )
            if xp.any(cond_0_0_1_2):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, y, e: xp.astype(
                        (
                            _utils._cast_bool(
                                xp,
                                (
                                    xp.full(
                                        shape, -149.0, dtype=xp.float32, device=device
                                    )
                                )
                                <= ((y) * (xp.astype(e, xp.float32))),
                            )
                        )
                        & (
                            _utils._cast_bool(
                                xp,
                                ((y) * (xp.astype(e, xp.float32)))
                                < (
                                    xp.full(
                                        shape, 128.0, dtype=xp.float32, device=device
                                    )
                                ),
                            )
                        ),
                        xp.int32,
                    ),
                    out,
                    ...,
                    shape=shape,
                    y=y,
                    e=e,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2,
                    ...,
                    shape=shape,
                )

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, y: (
                    (
                        _utils._cast_bool(
                            xp,
                            (y)
                            < (xp.full(shape, 0.0, dtype=xp.float32, device=device)),
                        )
                    )
                    | (
                        _utils._cast_bool(
                            xp,
                            (xp.full(shape, 15.0, dtype=xp.float32, device=device))
                            < (y),
                        )
                    )
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3,
                    ...,
                    shape=shape,
                )

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            y_int: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            y_int = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, y: xp.astype(y, xp.int32),
                y_int,
                ...,
                shape=shape,
                y=y,
            )
            cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, m, y_int: _utils._cast_bool(
                    xp,
                    (m)
                    > (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut_0),
                            xp.astype(y_int, xp.uint64),
                        )
                    ),
                ),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                m=m,
                y_int=y_int,
            )
            if xp.any(cond_0_0_1_2_3_4):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4,
                    ...,
                    shape=shape,
                )

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            my: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                shape, dtype=xp.uint64, device=device
            )
            my = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, m: xp.astype((m) * (m), xp.uint64),
                my,
                ...,
                shape=shape,
                m=m,
            )
            i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            i = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, 2, dtype=xp.int32, device=device),
                i,
                ...,
                shape=shape,
            )
            r_break: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
                shape, dtype=xp.bool, device=device
            )
            r_break = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                r_break,
                ...,
                shape=shape,
            )
            cond_nobreak: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_nobreak = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                cond_nobreak,
                ...,
                shape=shape,
            )
            while True:
                if xp.any(cond_nobreak):
                    cond_0_0_1_2_3_4_5: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, i, y_int: _utils._cast_bool(xp, (i) >= (y_int)),
                        cond_0_0_1_2_3_4_5,
                        ...,
                        shape=shape,
                        i=i,
                        y_int=y_int,
                    )
                    if xp.any(cond_0_0_1_2_3_4_5):
                        r_break = _utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_break,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_break):
                            break

                        cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_0_1_2_3_4_5,
                            ...,
                            shape=shape,
                        )

                    cond_nobreak = _utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, r_break: ~(r_break),
                        cond_nobreak,
                        ...,
                        shape=shape,
                        r_break=r_break,
                    )
                    my = _utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, my, m: (my) * (xp.astype(m, xp.uint64)),
                        my,
                        ...,
                        shape=shape,
                        my=my,
                        m=m,
                    )
                    i = _utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, i: (
                            (i) + (xp.full(shape, 1, dtype=xp.int32, device=device))
                        ),
                        i,
                        ...,
                        shape=shape,
                        i=i,
                    )

                if xp.all(r_break):
                    break

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            t = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, m: (
                    (xp.full(shape, 32, dtype=xp.int32, device=device))
                    - (xp.astype(_utils.count_leading_zeros_uint32(xp, m), xp.int32))
                ),
                t,
                ...,
                shape=shape,
                m=m,
            )
            ez: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            ez = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, e, y_int, t: ((e) * (y_int)) + (t),
                ez,
                ...,
                shape=shape,
                e=e,
                y_int=y_int,
                t=t,
            )
            cond_0_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ez: (
                    (
                        _utils._cast_bool(
                            xp,
                            (ez)
                            <= (xp.full(shape, -149, dtype=xp.int32, device=device)),
                        )
                    )
                    | (
                        _utils._cast_bool(
                            xp,
                            (xp.full(shape, 128, dtype=xp.int32, device=device)) < (ez),
                        )
                    )
                ),
                cond_0_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                ez=ez,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                )

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, e, y_int: xp.astype(
                    _utils._cast_bool(
                        xp,
                        ((e) * (y_int))
                        >= (xp.full(shape, -149, dtype=xp.int32, device=device)),
                    ),
                    xp.int32,
                ),
                out,
                ...,
                shape=shape,
                e=e,
                y_int=y_int,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        n: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        n = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, w: (
                (_utils._view_float32_as_uint32(xp, w))
                & (xp.full(shape, 8388607, dtype=xp.uint32, device=device))
            ),
            n,
            ...,
            shape=shape,
            w=w,
        )
        f: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        f = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, w: xp.astype(
                (
                    (
                        (_utils._view_float32_as_uint32(xp, w))
                        << (xp.full(shape, 1, dtype=xp.uint32, device=device))
                    )
                    >> (xp.full(shape, 24, dtype=xp.uint32, device=device))
                )
                - (xp.full(shape, 150, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            f,
            ...,
            shape=shape,
            w=w,
        )
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f: _utils._cast_bool(
                xp, (f) >= (xp.full(shape, -149, dtype=xp.int32, device=device))
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            f=f,
        )
        cond_0_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: cond_0_1_2,
            cond_0_0_1_2_3_4_5_6_7,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1_2_3_4_5_6_7):
            n = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6_7,
                lambda shape, n: (
                    (n) | (xp.full(shape, 8388608, dtype=xp.uint32, device=device))
                ),
                n,
                ...,
                shape=shape,
                n=n,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: ~(cond_0_1_2),
            cond_0_0_1_2_3_4_5_6_7_8,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1_2_3_4_5_6_7_8):
            f = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6_7_8,
                lambda shape, f: (
                    (f) + (xp.full(shape, 1, dtype=xp.int32, device=device))
                ),
                f,
                ...,
                shape=shape,
                f=f,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        t_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        t_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, n: xp.astype(
                _utils.count_trailing_zeros_uint32(xp, n), xp.int32
            ),
            t_0,
            ...,
            shape=shape,
            n=n,
        )
        n = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, n, t_0: (n) >> (xp.astype(t_0, xp.uint32)),
            n,
            ...,
            shape=shape,
            n=n,
            t_0=t_0,
        )
        f = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f, t_0: (f) + (t_0),
            f,
            ...,
            shape=shape,
            f=f,
            t_0=t_0,
        )
        m_0: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        m_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v: (
                (_utils._view_float32_as_uint32(xp, v))
                & (xp.full(shape, 8388607, dtype=xp.uint32, device=device))
            ),
            m_0,
            ...,
            shape=shape,
            v=v,
        )
        e_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        e_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v: xp.astype(
                (
                    (
                        (_utils._view_float32_as_uint32(xp, v))
                        << (xp.full(shape, 1, dtype=xp.uint32, device=device))
                    )
                    >> (xp.full(shape, 24, dtype=xp.uint32, device=device))
                )
                - (xp.full(shape, 150, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            e_0,
            ...,
            shape=shape,
            v=v,
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e_0: _utils._cast_bool(
                xp, (e_0) >= (xp.full(shape, -149, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            e_0=e_0,
        )
        cond_0_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3: cond_0_1_2_3,
            cond_0_0_1_2_3_4_5_6_7_8_9,
            ...,
            shape=shape,
            cond_0_1_2_3=cond_0_1_2_3,
        )
        if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9):
            m_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6_7_8_9,
                lambda shape, m_0: (
                    (m_0) | (xp.full(shape, 8388608, dtype=xp.uint32, device=device))
                ),
                m_0,
                ...,
                shape=shape,
                m_0=m_0,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3: ~(cond_0_1_2_3),
            cond_0_0_1_2_3_4_5_6_7_8_9_10,
            ...,
            shape=shape,
            cond_0_1_2_3=cond_0_1_2_3,
        )
        if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10):
            e_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6_7_8_9_10,
                lambda shape, e_0: (
                    (e_0) + (xp.full(shape, 1, dtype=xp.int32, device=device))
                ),
                e_0,
                ...,
                shape=shape,
                e_0=e_0,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        t_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m_0: xp.astype(
                _utils.count_trailing_zeros_uint32(xp, m_0), xp.int32
            ),
            t_0,
            ...,
            shape=shape,
            m_0=m_0,
        )
        m_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m_0, t_0: (m_0) >> (xp.astype(t_0, xp.uint32)),
            m_0,
            ...,
            shape=shape,
            m_0=m_0,
            t_0=t_0,
        )
        e_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e_0, t_0: (e_0) + (t_0),
            e_0,
            ...,
            shape=shape,
            e_0=e_0,
            t_0=t_0,
        )
        cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y: _utils._cast_bool(
                xp, (y) < (xp.full(shape, 0.0, dtype=xp.float32, device=device))
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            y=y,
        )
        if xp.any(cond_0_1_2_3_4):
            ez_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, m_0: _utils._cast_bool(
                    xp, (m_0) != (xp.full(shape, 1, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                ...,
                shape=shape,
                m_0=m_0,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, f: _utils._cast_bool(
                    xp, (f) >= (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                ...,
                shape=shape,
                f=f,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12: (
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12
                ),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12=cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
            )
            if xp.any(cond_0_1_0_1_2):
                ez_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, e_0, f, n: xp.astype(
                        (
                            xp.astype(
                                xp.where(
                                    _utils._cast_bool(
                                        xp,
                                        (e_0)
                                        >= (
                                            xp.full(
                                                shape, 0, dtype=xp.int32, device=device
                                            )
                                        ),
                                    ),
                                    -((e_0) << (f)),
                                    (-(e_0)) << (f),
                                ),
                                xp.uint32,
                            )
                        )
                        * (n),
                        xp.int32,
                    ),
                    ez_0,
                    ...,
                    shape=shape,
                    e_0=e_0,
                    f=f,
                    n=n,
                )

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12: (
                    ~(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12)
                ),
                cond_0_1_0_1_2_3,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12=cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
            )
            if xp.any(cond_0_1_0_1_2_3):
                t_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, e_0: xp.astype(
                        _utils.count_trailing_zeros_uint32(
                            xp, xp.astype(e_0, xp.uint32)
                        ),
                        xp.int32,
                    ),
                    t_0,
                    ...,
                    shape=shape,
                    e_0=e_0,
                )
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, f, t_0: _utils._cast_bool(xp, (-(f)) > (t_0)),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    f=f,
                    t_0=t_0,
                )
                if xp.any(cond_0_1_2_0):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                ez_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, e_0, f, n: xp.astype(
                        (xp.astype((-(e_0)) >> (-(f)), xp.uint32)) * (n), xp.int32
                    ),
                    ez_0,
                    ...,
                    shape=shape,
                    e_0=e_0,
                    f=f,
                    n=n,
                )

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, ez_0: xp.astype(
                    (
                        _utils._cast_bool(
                            xp,
                            (xp.full(shape, -149, dtype=xp.int32, device=device))
                            <= (ez_0),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (ez_0)
                            < (xp.full(shape, 128, dtype=xp.int32, device=device)),
                        )
                    ),
                    xp.int32,
                ),
                out,
                ...,
                shape=shape,
                ez_0=ez_0,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        break_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
            shape, dtype=xp.bool, device=device
        )
        break_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            break_0,
            ...,
            shape=shape,
        )
        cond_nobreak_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_nobreak_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_nobreak_0,
            ...,
            shape=shape,
        )
        while True:
            if xp.any(cond_nobreak_0):
                impure_0_1: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                impure_0_1 = _utils._apply_where_else(
                    xp,
                    cond_nobreak_0,
                    lambda f: f - 1,
                    lambda f: f,
                    ...,
                    f=(f := _utils._assign_pre_increment(xp, f, cond_nobreak_0)),
                )
                cond_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, impure_0_1: _utils._cast_bool(
                        xp,
                        (impure_0_1)
                        == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    impure_0_1=impure_0_1,
                )
                if xp.any(cond_0_1_2_3_4_5):
                    break_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        break_0,
                        ...,
                        shape=shape,
                    )
                    if xp.all(break_0):
                        break

                    cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4_5,
                        ...,
                        shape=shape,
                    )

                cond_nobreak_0 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, break_0: ~(break_0),
                    cond_nobreak_0,
                    ...,
                    shape=shape,
                    break_0=break_0,
                )
                cond_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, e_0: _utils._cast_bool(
                        xp,
                        ((e_0) & (xp.full(shape, 1, dtype=xp.int32, device=device)))
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                    e_0=e_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                        out,
                        ...,
                        shape=shape,
                    )
                    break_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        break_0,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4_5_6,
                        ...,
                        shape=shape,
                    )
                    if xp.all(break_0):
                        break

                cond_nobreak_0 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, break_0: ~(break_0),
                    cond_nobreak_0,
                    ...,
                    shape=shape,
                    break_0=break_0,
                )
                e_0 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, e_0: (
                        (e_0) // (xp.full(shape, 2, dtype=xp.int32, device=device))
                    ),
                    e_0,
                    ...,
                    shape=shape,
                    e_0=e_0,
                )
                dm: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                dm = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, m_0: xp.astype(m_0, xp.float32),
                    dm,
                    ...,
                    shape=shape,
                    m_0=m_0,
                )
                s: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                s = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, dm: _utils.round_ties_away_from_zero_float32(
                        xp, xp.sqrt(dm)
                    ),
                    s,
                    ...,
                    shape=shape,
                    dm=dm,
                )
                cond_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, s, dm: _utils._cast_bool(xp, ((s) * (s)) != (dm)),
                    cond_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                    s=s,
                    dm=dm,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7,
                        lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                        out,
                        ...,
                        shape=shape,
                    )
                    break_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        break_0,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4_5_6_7,
                        ...,
                        shape=shape,
                    )
                    if xp.all(break_0):
                        break

                cond_nobreak_0 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, break_0: ~(break_0),
                    cond_nobreak_0,
                    ...,
                    shape=shape,
                    break_0=break_0,
                )
                m_0 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, s: xp.astype(s, xp.uint32),
                    m_0,
                    ...,
                    shape=shape,
                    s=s,
                )

            if xp.all(break_0):
                break

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m_0: _utils._cast_bool(
                xp, (m_0) > (xp.full(shape, 1, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8,
            ...,
            shape=shape,
            m_0=m_0,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8):
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8,
                lambda shape, n: _utils._cast_bool(
                    xp, (xp.full(shape, 15, dtype=xp.uint32, device=device)) < (n)
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                ...,
                shape=shape,
                n=n,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8,
                lambda shape, m_0, n: _utils._cast_bool(
                    xp,
                    (m_0)
                    > (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut_0),
                            xp.astype(n, xp.uint64),
                        )
                    ),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                ...,
                shape=shape,
                m_0=m_0,
                n=n,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                    lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = (
                    _utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                        ...,
                        shape=shape,
                    )
                )

            cond_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        my_0: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        my_0 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, m_0: m_0, my_0, ..., shape=shape, m_0=m_0
        )
        n0: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        n0 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, n: n, n0, ..., shape=shape, n=n
        )
        break_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
            shape, dtype=xp.bool, device=device
        )
        break_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            break_0_1,
            ...,
            shape=shape,
        )
        cond_nobreak_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_nobreak_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_nobreak_0_1,
            ...,
            shape=shape,
        )
        while True:
            if xp.any(cond_nobreak_0_1):
                impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.uint32] = (
                    xp.zeros(shape, dtype=xp.uint32, device=device)
                )
                impure_0_1_2 = _utils._apply_where_else(
                    xp,
                    cond_nobreak_0_1,
                    lambda n0: n0 + 1,
                    lambda n0: n0,
                    ...,
                    n0=(n0 := _utils._assign_pre_decrement(xp, n0, cond_nobreak_0_1)),
                )
                cond_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, impure_0_1_2: _utils._cast_bool(
                        xp,
                        (impure_0_1_2)
                        <= (xp.full(shape, 1, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4_5_6_7_8_9,
                    ...,
                    shape=shape,
                    impure_0_1_2=impure_0_1_2,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8_9):
                    break_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        break_0_1,
                        ...,
                        shape=shape,
                    )
                    if xp.all(break_0_1):
                        break

                    cond_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4_5_6_7_8_9,
                        ...,
                        shape=shape,
                    )

                cond_nobreak_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, break_0_1: ~(break_0_1),
                    cond_nobreak_0_1,
                    ...,
                    shape=shape,
                    break_0_1=break_0_1,
                )
                my_0 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, my_0, m_0: (my_0) * (m_0),
                    my_0,
                    ...,
                    shape=shape,
                    my_0=my_0,
                    m_0=m_0,
                )

            if xp.all(break_0_1):
                break

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        t_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, my_0: (
                (xp.full(shape, 32, dtype=xp.int32, device=device))
                - (xp.astype(_utils.count_leading_zeros_uint32(xp, my_0), xp.int32))
            ),
            t_0,
            ...,
            shape=shape,
            my_0=my_0,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e_0, n, t_0: xp.astype(
                (
                    _utils._cast_bool(
                        xp,
                        (xp.full(shape, -149, dtype=xp.int32, device=device))
                        <= ((e_0) * (xp.astype(n, xp.int32))),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (((e_0) * (xp.astype(n, xp.int32))) + (t_0))
                        <= (xp.full(shape, 128, dtype=xp.int32, device=device)),
                    )
                ),
                xp.int32,
            ),
            out,
            ...,
            shape=shape,
            e_0=e_0,
            n=n,
            t_0=t_0,
        )
        r_return = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    return out


def pow[Shape: tuple[int, ...], Device: _utils.Device](
    x0: _utils.ShapedArray[Shape, Device, _utils.float32],
    y0: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    """Correctly-rounded power function for binary32 values."""
    xp = _utils.array_namespace(x0, y0)
    (
        x0,
        y0,
    ) = xp.broadcast_arrays(x0, y0)
    shape = x0.shape
    device = x0.device
    out = pow_impl(xp, shape, device, x0, y0)
    return out


def pow_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x0: _utils.ShapedArray[Shape, Device, _utils.float32],
    y0: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    x0 = _utils._copy_array(xp, x0)
    y0 = _utils._copy_array(xp, y0)
    out: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    flag: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = xp.zeros(
        shape, dtype=xp.uint8, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = xp.zeros(
        shape, dtype=xp.uint8, device=device
    )
    impure = get_flag(xp, shape, device)
    flag = impure
    x: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x = xp.astype(x0, xp.float64)
    y: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    y = xp.astype(y0, xp.float64)
    tx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    tx = x
    ty: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ty = y
    xsgn: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    xsgn = xp.full(shape, 0, dtype=xp.int32, device=device)
    r_return: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, tx: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float64_as_uint64(xp, tx))
                    << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                )
                == (
                    xp.full(shape, 9214364837600034816, dtype=xp.uint64, device=device)
                ),
            ),
            cond,
            ...,
            shape=shape,
            tx=tx,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, tx: _utils._cast_bool(
                    xp,
                    (
                        (_utils._view_float64_as_uint64(xp, tx))
                        >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
                    )
                    != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                tx=tx,
            )
            if xp.any(cond_0):
                cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, ty: _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float64_as_uint64(xp, ty))
                            << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                        )
                        > (
                            xp.full(
                                shape,
                                18437736874454810624,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    ty=ty,
                )
                if xp.any(cond_0_1):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape, y0: (y0) + (y0),
                        out,
                        ...,
                        shape=shape,
                        y0=y0,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                impure_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                impure_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, y0: isint(xp, shape, device, y0),
                    impure_0,
                    ...,
                    shape=shape,
                    y0=y0,
                )
                cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, impure_0: _utils._cast_bool(
                        xp,
                        (impure_0)
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    impure_0=impure_0,
                )
                if xp.any(cond_0_1_0):
                    impure_0_0: _utils.ShapedArray[Shape, Device, _utils.float32] = (
                        xp.zeros(shape, dtype=xp.float32, device=device)
                    )
                    impure_0_0_0: _utils.ShapedArray[Shape, Device, _utils.int32] = (
                        xp.zeros(shape, dtype=xp.int32, device=device)
                    )
                    impure_0_0_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, y0: isodd(xp, shape, device, y0),
                        impure_0_0_0,
                        ...,
                        shape=shape,
                        y0=y0,
                    )
                    cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, impure_0_0_0: _utils._cast_bool(
                            xp,
                            (impure_0_0_0)
                            != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                        impure_0_0_0=impure_0_0_0,
                    )
                    cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, cond_0_1_2: cond_0_1_2,
                        cond_0_1_2_3,
                        ...,
                        shape=shape,
                        cond_0_1_2=cond_0_1_2,
                    )
                    if xp.any(cond_0_1_2_3):
                        impure_0_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, x0: x0,
                            impure_0_0,
                            ...,
                            shape=shape,
                            x0=x0,
                        )

                    cond_0_1_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_0,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, cond_0_1_2: ~(cond_0_1_2),
                        cond_0_1_2_3_0,
                        ...,
                        shape=shape,
                        cond_0_1_2=cond_0_1_2,
                    )
                    if xp.any(cond_0_1_2_3_0):
                        impure_0_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, x0: -(x0),
                            impure_0_0,
                            ...,
                            shape=shape,
                            x0=x0,
                        )

                    cond_0_1_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_0,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, impure_0_0: impure_0_0,
                        out,
                        ...,
                        shape=shape,
                        impure_0_0=impure_0_0,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_0,
                        ...,
                        shape=shape,
                    )

                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, x: xp.astype(((x) - (x)) / ((x) - (x)), xp.float32),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0,
                    ...,
                    shape=shape,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            impure_0_0_1: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            impure_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, y0: is_signalingf(xp, shape, device, y0),
                impure_0_0_1,
                ...,
                shape=shape,
                y0=y0,
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, impure_0_0_1: _utils._cast_bool(
                    xp,
                    (impure_0_0_1)
                    != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                impure_0_0_1=impure_0_0_1,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, cond_0_0: cond_0_0,
                cond_0_1_0_1,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_0_1):
                impure_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, x0, y0: (x0) + (y0),
                    impure_0_1,
                    ...,
                    shape=shape,
                    x0=x0,
                    y0=y0,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, cond_0_0: ~(cond_0_0),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_0_1_2):
                impure_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, x0: x0,
                    impure_0_1,
                    ...,
                    shape=shape,
                    x0=x0,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, impure_0_1: impure_0_1,
                out,
                ...,
                shape=shape,
                impure_0_1=impure_0_1,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ty: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float64_as_uint64(xp, ty))
                    << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            ty=ty,
        )
        if xp.any(cond_0_1_2_3_4):
            impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            impure_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            impure_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, x0: is_signalingf(xp, shape, device, x0),
                impure_0_0_1_2,
                ...,
                shape=shape,
                x0=x0,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, impure_0_0_1_2: _utils._cast_bool(
                    xp,
                    (impure_0_0_1_2)
                    != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                impure_0_0_1_2=impure_0_0_1_2,
            )
            cond_0_1_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, cond_0_0_1: cond_0_0_1,
                cond_0_1_0_1_2_3,
                ...,
                shape=shape,
                cond_0_0_1=cond_0_0_1,
            )
            if xp.any(cond_0_1_0_1_2_3):
                impure_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, x0, y0: (x0) + (y0),
                    impure_0_1_2,
                    ...,
                    shape=shape,
                    x0=x0,
                    y0=y0,
                )

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, cond_0_0_1: ~(cond_0_0_1),
                cond_0_1_0_1_2_3_4,
                ...,
                shape=shape,
                cond_0_0_1=cond_0_0_1,
            )
            if xp.any(cond_0_1_0_1_2_3_4):
                impure_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape: xp.full(shape, 1.0, dtype=xp.float32, device=device),
                    impure_0_1_2,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, impure_0_1_2: impure_0_1_2,
                out,
                ...,
                shape=shape,
                impure_0_1_2=impure_0_1_2,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ty: _utils._cast_bool(
                xp,
                (_utils._view_float64_as_uint64(xp, ty))
                == (
                    xp.full(shape, 4607182418800017408, dtype=xp.uint64, device=device)
                ),
            ),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            ty=ty,
        )
        if xp.any(cond_0_1_2_3_4_5):
            impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.float32] = (
                xp.zeros(shape, dtype=xp.float32, device=device)
            )
            impure_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.int32] = (
                xp.zeros(shape, dtype=xp.int32, device=device)
            )
            impure_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, x0: is_signalingf(xp, shape, device, x0),
                impure_0_0_1_2_3,
                ...,
                shape=shape,
                x0=x0,
            )
            cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, impure_0_0_1_2_3: _utils._cast_bool(
                    xp,
                    (impure_0_0_1_2_3)
                    != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                impure_0_0_1_2_3=impure_0_0_1_2_3,
            )
            cond_0_1_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, cond_0_0_1_2: cond_0_0_1_2,
                cond_0_1_0_1_2_3_4_5,
                ...,
                shape=shape,
                cond_0_0_1_2=cond_0_0_1_2,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5):
                impure_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape, x0, y0: (x0) + (y0),
                    impure_0_1_2_3,
                    ...,
                    shape=shape,
                    x0=x0,
                    y0=y0,
                )

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, cond_0_0_1_2: ~(cond_0_0_1_2),
                cond_0_1_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                cond_0_0_1_2=cond_0_0_1_2,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6):
                impure_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, x0: x0,
                    impure_0_1_2_3,
                    ...,
                    shape=shape,
                    x0=x0,
                )

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, impure_0_1_2_3: impure_0_1_2_3,
                out,
                ...,
                shape=shape,
                impure_0_1_2_3=impure_0_1_2_3,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ty: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float64_as_uint64(xp, ty))
                    << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                )
                >= (
                    xp.full(shape, 18437736874454810624, dtype=xp.uint64, device=device)
                ),
            ),
            cond_0_1_2_3_4_5_6,
            ...,
            shape=shape,
            ty=ty,
        )
        if xp.any(cond_0_1_2_3_4_5_6):
            cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, tx: _utils._cast_bool(
                    xp,
                    (
                        (_utils._view_float64_as_uint64(xp, tx))
                        << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                    )
                    > (
                        xp.full(
                            shape, 18437736874454810624, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                tx=tx,
            )
            if xp.any(cond_0_0_1_2_3):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape, x0, y0: (x0) + (y0),
                    out,
                    ...,
                    shape=shape,
                    x0=x0,
                    y0=y0,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, ty: _utils._cast_bool(
                    xp,
                    (
                        (_utils._view_float64_as_uint64(xp, ty))
                        << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                    )
                    == (
                        xp.full(
                            shape, 18437736874454810624, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                ty=ty,
            )
            if xp.any(cond_0_0_1_2_3_4):
                cond_0_1_0_1_2_3_4_5_6_7: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, tx, ty: _utils._cast_bool(
                        xp,
                        (
                            (
                                xp.astype(
                                    _utils._cast_bool(
                                        xp,
                                        (
                                            (_utils._view_float64_as_uint64(xp, tx))
                                            << (
                                                xp.full(
                                                    shape,
                                                    1,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                        < (
                                            xp.full(
                                                shape,
                                                9214364837600034816,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    xp.uint64,
                                )
                            )
                            ^ (
                                (_utils._view_float64_as_uint64(xp, ty))
                                >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
                            )
                        )
                        != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                    tx=tx,
                    ty=ty,
                )
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, cond_0_1_0_1_2_3_4_5_6_7: cond_0_1_0_1_2_3_4_5_6_7,
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    cond_0_1_0_1_2_3_4_5_6_7=cond_0_1_0_1_2_3_4_5_6_7,
                )
                if xp.any(cond_0_1_2_0):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, 0.0, dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2_3_4,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, cond_0_1_0_1_2_3_4_5_6_7: ~(cond_0_1_0_1_2_3_4_5_6_7),
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    cond_0_1_0_1_2_3_4_5_6_7=cond_0_1_0_1_2_3_4_5_6_7,
                )
                if xp.any(cond_0_1_2_0_1):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, float("inf"), dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2_3_4,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, x0, y0: (x0) + (y0),
                out,
                ...,
                shape=shape,
                x0=x0,
                y0=y0,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, tx: _utils._cast_bool(
                xp,
                (_utils._view_float64_as_uint64(xp, tx))
                >= (
                    xp.full(shape, 9218868437227405312, dtype=xp.uint64, device=device)
                ),
            ),
            cond_0_1_2_3_4_5_6_7,
            ...,
            shape=shape,
            tx=tx,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7):
            cond_0_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, tx: _utils._cast_bool(
                    xp,
                    (
                        (_utils._view_float64_as_uint64(xp, tx))
                        << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                    )
                    == (
                        xp.full(
                            shape, 18437736874454810624, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_1_2_3_4_5,
                ...,
                shape=shape,
                tx=tx,
            )
            if xp.any(cond_0_0_1_2_3_4_5):
                impure_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.int32] = (
                    xp.zeros(shape, dtype=xp.int32, device=device)
                )
                impure_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, y0: isodd(xp, shape, device, y0),
                    impure_0_1_2_3_4,
                    ...,
                    shape=shape,
                    y0=y0,
                )
                cond_0_1_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, impure_0_1_2_3_4: _utils._cast_bool(
                        xp,
                        (impure_0_1_2_3_4)
                        == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4=impure_0_1_2_3_4,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8):
                    x0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7_8,
                        lambda shape, x0: xp.abs(x0),
                        x0,
                        ...,
                        shape=shape,
                        x0=x0,
                    )

                cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, ty: _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float64_as_uint64(xp, ty))
                            >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
                        )
                        != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1_0_1_2_3_4_5_6_7_8_9,
                    ...,
                    shape=shape,
                    ty=ty,
                )
                cond_0_1_2_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, cond_0_1_0_1_2_3_4_5_6_7_8_9: (
                        cond_0_1_0_1_2_3_4_5_6_7_8_9
                    ),
                    cond_0_1_2_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9=cond_0_1_0_1_2_3_4_5_6_7_8_9,
                )
                if xp.any(cond_0_1_2_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, x0: (
                            (xp.full(shape, 1.0, dtype=xp.float32, device=device))
                            / (x0)
                        ),
                        out,
                        ...,
                        shape=shape,
                        x0=x0,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, cond_0_1_0_1_2_3_4_5_6_7_8_9: (
                        ~(cond_0_1_0_1_2_3_4_5_6_7_8_9)
                    ),
                    cond_0_1_2_0_1_2_3,
                    ...,
                    shape=shape,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9=cond_0_1_0_1_2_3_4_5_6_7_8_9,
                )
                if xp.any(cond_0_1_2_0_1_2_3):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, x0: x0,
                        out,
                        ...,
                        shape=shape,
                        x0=x0,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2_3,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, tx: _utils._cast_bool(
                    xp,
                    (
                        (_utils._view_float64_as_uint64(xp, tx))
                        << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                    )
                    > (
                        xp.full(
                            shape, 18437736874454810624, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                tx=tx,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape, x0: (x0) + (x0),
                    out,
                    ...,
                    shape=shape,
                    x0=x0,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, tx: _utils._cast_bool(
                    xp,
                    (_utils._view_float64_as_uint64(xp, tx))
                    > (
                        xp.full(
                            shape, 9218868437227405312, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                tx=tx,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7):
                xsgn = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7,
                    lambda shape: xp.full(shape, 1, dtype=xp.int32, device=device),
                    xsgn,
                    ...,
                    shape=shape,
                )
                impure_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.int32] = (
                    xp.zeros(shape, dtype=xp.int32, device=device)
                )
                impure_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7,
                    lambda shape, y0: isint(xp, shape, device, y0),
                    impure_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    y0=y0,
                )
                impure_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                impure_0_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7,
                    lambda shape, x: _utils._cast_bool(
                        xp,
                        (x) != (xp.full(shape, 0.0, dtype=xp.float64, device=device)),
                    ),
                    impure_0_0_1_2_3_4,
                    ...,
                    shape=shape,
                    x=x,
                )
                cond_0_1_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7,
                    lambda shape, impure_0_1_2_3_4_5, impure_0_0_1_2_3_4: (
                        (
                            _utils._cast_bool(
                                xp,
                                (impure_0_1_2_3_4_5)
                                == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                            )
                        )
                        & (impure_0_0_1_2_3_4)
                    ),
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5=impure_0_1_2_3_4_5,
                    impure_0_0_1_2_3_4=impure_0_0_1_2_3_4,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                        lambda shape, x: xp.astype(
                            ((x) - (x)) / ((x) - (x)), xp.float32
                        ),
                        out,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, tx: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float64_as_uint64(xp, tx))
                    << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4_5_6_7_8,
            ...,
            shape=shape,
            tx=tx,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8):
            cond_0_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8,
                lambda shape, ty: _utils._cast_bool(
                    xp,
                    (
                        (_utils._view_float64_as_uint64(xp, ty))
                        >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
                    )
                    != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                ty=ty,
            )
            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8,
                lambda shape, cond_0_0_1_2_3_4_5_6_7_8: cond_0_0_1_2_3_4_5_6_7_8,
                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5_6_7_8=cond_0_0_1_2_3_4_5_6_7_8,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11):
                impure_0_1_2_3_4_5_6: _utils.ShapedArray[
                    Shape, Device, _utils.int32
                ] = xp.zeros(shape, dtype=xp.int32, device=device)
                impure_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape, y0: isodd(xp, shape, device, y0),
                    impure_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                    y0=y0,
                )
                cond_0_1_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape, impure_0_1_2_3_4_5_6: _utils._cast_bool(
                        xp,
                        (impure_0_1_2_3_4_5_6)
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1_0_0,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6=impure_0_1_2_3_4_5_6,
                )
                cond_0_1_2_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape, cond_0_1_0_0: cond_0_1_0_0,
                    cond_0_1_2_0_1_2_3_4,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, x0: (
                            (xp.full(shape, 1.0, dtype=xp.float32, device=device))
                            / (
                                xp.copysign(
                                    xp.full(
                                        shape, 0.0, dtype=xp.float32, device=device
                                    ),
                                    x0,
                                )
                            )
                        ),
                        out,
                        ...,
                        shape=shape,
                        x0=x0,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2_3_4 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2_3_4,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1_2_3_4_5: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_2_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape, cond_0_1_0_0: ~(cond_0_1_0_0),
                    cond_0_1_2_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4_5):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape: xp.full(
                            shape, float("inf"), dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2_3_4_5 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2_3_4_5,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8,
                lambda shape, cond_0_0_1_2_3_4_5_6_7_8: ~(cond_0_0_1_2_3_4_5_6_7_8),
                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5_6_7_8=cond_0_0_1_2_3_4_5_6_7_8,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12):
                impure_0_1_2_3_4_5_6_7: _utils.ShapedArray[
                    Shape, Device, _utils.int32
                ] = xp.zeros(shape, dtype=xp.int32, device=device)
                impure_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda shape, y0: isodd(xp, shape, device, y0),
                    impure_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                    y0=y0,
                )
                cond_0_1_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda shape, impure_0_1_2_3_4_5_6_7: _utils._cast_bool(
                        xp,
                        (impure_0_1_2_3_4_5_6_7)
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1_0_0_1,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7=impure_0_1_2_3_4_5_6_7,
                )
                cond_0_1_2_0_1_2_3_4_5_6: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_2_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda shape, cond_0_1_0_0_1: cond_0_1_0_0_1,
                    cond_0_1_2_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                    cond_0_1_0_0_1=cond_0_1_0_0_1,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4_5_6):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5_6,
                        lambda shape, x0: (
                            (
                                xp.copysign(
                                    xp.full(
                                        shape, 1.0, dtype=xp.float32, device=device
                                    ),
                                    x0,
                                )
                            )
                            * (xp.full(shape, 0.0, dtype=xp.float32, device=device))
                        ),
                        out,
                        ...,
                        shape=shape,
                        x0=x0,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5_6,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5_6,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2_3_4_5_6,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1_2_3_4_5_6_7: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_2_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda shape, cond_0_1_0_0_1: ~(cond_0_1_0_0_1),
                    cond_0_1_2_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                    cond_0_1_0_0_1=cond_0_1_0_0_1,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4_5_6_7):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5_6_7,
                        lambda shape: xp.full(
                            shape, 0.0, dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5_6_7,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5_6_7,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2_3_4_5_6_7,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        m: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        m = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, tx: (
                (_utils._view_float64_as_uint64(xp, tx))
                & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device))
            ),
            m,
            ...,
            shape=shape,
            tx=tx,
        )
        e: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        e = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, tx: xp.astype(
                (
                    (
                        (_utils._view_float64_as_uint64(xp, tx))
                        >> (xp.full(shape, 52, dtype=xp.uint64, device=device))
                    )
                    & (xp.full(shape, 2047, dtype=xp.uint64, device=device))
                )
                - (xp.full(shape, 1023, dtype=xp.uint64, device=device)),
                xp.int32,
            ),
            e,
            ...,
            shape=shape,
            tx=tx,
        )
        j: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        j = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m: xp.astype(
                ((m) + (xp.full(shape, 70368744177664, dtype=xp.uint64, device=device)))
                >> (xp.full(shape, 47, dtype=xp.uint64, device=device)),
                xp.int32,
            ),
            j,
            ...,
            shape=shape,
            m=m,
        )
        k: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        k = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, j: xp.astype(
                _utils._cast_bool(
                    xp, (j) > (xp.full(shape, 13, dtype=xp.int32, device=device))
                ),
                xp.int32,
            ),
            k,
            ...,
            shape=shape,
            j=j,
        )
        e = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e, k: (e) + (k),
            e,
            ...,
            shape=shape,
            e=e,
            k=k,
        )
        xd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        xd = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m: _utils._view_uint64_as_float64(
                xp,
                (m)
                | (xp.full(shape, 4607182418800017408, dtype=xp.uint64, device=device)),
            ),
            xd,
            ...,
            shape=shape,
            m=m,
        )
        z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xd, j: _utils.mul_add_float64(
                xp,
                xd,
                _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 64, dtype=xp.uint64, device=device))
                    + (xp.astype(j, xp.uint64)),
                ),
                xp.full(shape, -1.0, dtype=xp.float64, device=device),
            ),
            z,
            ...,
            shape=shape,
            xd=xd,
            j=j,
        )
        z2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z2 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
        )
        z4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: (z2) * (z2),
            z4,
            ...,
            shape=shape,
            z2=z2,
        )
        c6: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        c6 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: (
                (xp.full(shape, 0.20617758474822143, dtype=xp.float64, device=device))
                + (
                    (z)
                    * (
                        xp.full(
                            shape, -0.1804151705675918, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            c6,
            ...,
            shape=shape,
            z=z,
        )
        c4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        c4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: (
                (xp.full(shape, 0.28853899623008594, dtype=xp.float64, device=device))
                + (
                    (z)
                    * (
                        xp.full(
                            shape, -0.24044915938489397, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            c4,
            ...,
            shape=shape,
            z=z,
        )
        c2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        c2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: (
                (xp.full(shape, 0.4808983469635712, dtype=xp.float64, device=device))
                + (
                    (z)
                    * (
                        xp.full(
                            shape, -0.36067376022317404, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            c2,
            ...,
            shape=shape,
            z=z,
        )
        c0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        c0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: (
                (xp.full(shape, 1.4426950408889634, dtype=xp.float64, device=device))
                + (
                    (z)
                    * (
                        xp.full(
                            shape, -0.7213475204444817, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            c0,
            ...,
            shape=shape,
            z=z,
        )
        c0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c0, z2, c2: (c0) + ((z2) * (c2)),
            c0,
            ...,
            shape=shape,
            c0=c0,
            z2=z2,
            c2=c2,
        )
        c4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c4, z2, c6: (c4) + ((z2) * (c6)),
            c4,
            ...,
            shape=shape,
            c4=c4,
            z2=z2,
            c6=c6,
        )
        c0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c0, z4, c4: (c0) + ((z4) * (c4)),
            c0,
            ...,
            shape=shape,
            c0=c0,
            z4=z4,
            c4=c4,
        )
        l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z, c0, j: (
                ((z) * (c0))
                - (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (
                            (xp.full(shape, 97, dtype=xp.uint64, device=device))
                            + (
                                (xp.astype(j, xp.uint64))
                                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            )
                        )
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            z=z,
            c0=c0,
            j=j,
        )
        y = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y: (
                (y) * (xp.full(shape, 16.0, dtype=xp.float64, device=device))
            ),
            y,
            ...,
            shape=shape,
            y=y,
        )
        zt: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        zt = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e, j, y: (
                (
                    (xp.astype(e, xp.float64))
                    - (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 97, dtype=xp.uint64, device=device))
                            + (
                                (xp.astype(j, xp.uint64))
                                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            ),
                        )
                    )
                )
                * (y)
            ),
            zt,
            ...,
            shape=shape,
            e=e,
            j=j,
            y=y,
        )
        z = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, y, zt: ((l) * (y)) + (zt),
            z,
            ...,
            shape=shape,
            l=l,
            y=y,
            zt=zt,
        )
        cond_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: _utils._cast_bool(
                xp, (z) > (xp.full(shape, 2048.0, dtype=xp.float64, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8_9,
            ...,
            shape=shape,
            z=z,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9):
            impure_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[
                Shape, Device, _utils.int32
            ] = xp.zeros(shape, dtype=xp.int32, device=device)
            impure_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape, y0: isodd(xp, shape, device, y0),
                impure_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                y0=y0,
            )
            cond_0_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape, impure_0_1_2_3_4_5_6_7_8: _utils._cast_bool(
                    xp,
                    (impure_0_1_2_3_4_5_6_7_8)
                    != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8=impure_0_1_2_3_4_5_6_7_8,
            )
            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape, cond_0_0_1_2_3_4_5_6_7_8_9: cond_0_0_1_2_3_4_5_6_7_8_9,
                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5_6_7_8_9=cond_0_0_1_2_3_4_5_6_7_8_9,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    lambda shape, x0: (
                        (
                            xp.copysign(
                                xp.full(
                                    shape, 1.7014118e38, dtype=xp.float32, device=device
                                ),
                                x0,
                            )
                        )
                        * (
                            xp.full(
                                shape, 1.7014118e38, dtype=xp.float32, device=device
                            )
                        )
                    ),
                    out,
                    ...,
                    shape=shape,
                    x0=x0,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape, cond_0_0_1_2_3_4_5_6_7_8_9: ~(cond_0_0_1_2_3_4_5_6_7_8_9),
                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5_6_7_8_9=cond_0_0_1_2_3_4_5_6_7_8_9,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                    lambda shape: xp.full(
                        shape, float("inf"), dtype=xp.float32, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = (
                    _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                        ...,
                        shape=shape,
                    )
                )

            cond_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: _utils._cast_bool(
                xp, (z) < (xp.full(shape, -2400.0, dtype=xp.float64, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10,
            ...,
            shape=shape,
            z=z,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10):
            impure_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[
                Shape, Device, _utils.int32
            ] = xp.zeros(shape, dtype=xp.int32, device=device)
            impure_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10,
                lambda shape, y0: isodd(xp, shape, device, y0),
                impure_0_1_2_3_4_5_6_7_8_9,
                ...,
                shape=shape,
                y0=y0,
            )
            cond_0_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9: _utils._cast_bool(
                    xp,
                    (impure_0_1_2_3_4_5_6_7_8_9)
                    != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9=impure_0_1_2_3_4_5_6_7_8_9,
            )
            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = (
                _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10,
                    lambda shape, cond_0_0_1_2_3_4_5_6_7_8_9_10: (
                        cond_0_0_1_2_3_4_5_6_7_8_9_10
                    ),
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                    ...,
                    shape=shape,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10=cond_0_0_1_2_3_4_5_6_7_8_9_10,
                )
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                    lambda shape, x0: (
                        (
                            xp.copysign(
                                xp.full(
                                    shape,
                                    1.1754944e-38,
                                    dtype=xp.float32,
                                    device=device,
                                ),
                                x0,
                            )
                        )
                        * (
                            xp.full(
                                shape, 1.1754944e-38, dtype=xp.float32, device=device
                            )
                        )
                    ),
                    out,
                    ...,
                    shape=shape,
                    x0=x0,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = (
                    _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                        ...,
                        shape=shape,
                    )
                )

            cond_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16 = (
                _utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10,
                    lambda shape, cond_0_0_1_2_3_4_5_6_7_8_9_10: (
                        ~(cond_0_0_1_2_3_4_5_6_7_8_9_10)
                    ),
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                    ...,
                    shape=shape,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10=cond_0_0_1_2_3_4_5_6_7_8_9_10,
                )
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                    lambda shape: xp.full(shape, 0.0, dtype=xp.float32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16 = (
                    _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                        ...,
                        shape=shape,
                    )
                )

            cond_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_3_4_5_6_7_8_9_10_11: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: _utils._cast_bool(
                xp,
                (xp.abs(z))
                < (
                    xp.full(
                        shape, 1.4901161193847656e-8, dtype=xp.float64, device=device
                    )
                ),
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11,
            ...,
            shape=shape,
            z=z,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                lambda shape, z: xp.astype(
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device)) + (z),
                    xp.float32,
                ),
                out,
                ...,
                shape=shape,
                z=z,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        ia: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ia = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, z: xp.floor(z), ia, ..., shape=shape, z=z
        )
        h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, y, zt, ia: _utils.mul_add_float64(xp, l, y, (zt) - (ia)),
            h,
            ...,
            shape=shape,
            l=l,
            y=y,
            zt=zt,
            ia=ia,
        )
        il: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        il = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ia: xp.astype(ia, xp.int64),
            il,
            ...,
            shape=shape,
            ia=ia,
        )
        jl: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        jl = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, il: (
                (il) & (xp.full(shape, 15, dtype=xp.int64, device=device))
            ),
            jl,
            ...,
            shape=shape,
            il=il,
        )
        el: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        el = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, il, jl: (il) - (jl),
            el,
            ...,
            shape=shape,
            il=il,
            jl=jl,
        )
        el = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, el: (
                (el) >> (xp.full(shape, 4, dtype=xp.int64, device=device))
            ),
            el,
            ...,
            shape=shape,
            el=el,
        )
        s: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        s = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jl: _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut),
                (xp.full(shape, 163, dtype=xp.uint64, device=device))
                + (xp.astype(jl, xp.uint64)),
            ),
            s,
            ...,
            shape=shape,
            jl=jl,
        )
        su: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        su = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, el: _utils._view_uint64_as_float64(
                xp,
                xp.astype(
                    ((el) + (xp.full(shape, 1023, dtype=xp.int64, device=device)))
                    << (xp.full(shape, 52, dtype=xp.int64, device=device)),
                    xp.uint64,
                ),
            ),
            su,
            ...,
            shape=shape,
            el=el,
        )
        s = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, s, su: (s) * (su),
            s,
            ...,
            shape=shape,
            s=s,
            su=su,
        )
        h2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h2 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, h: (h) * (h), h2, ..., shape=shape, h=h
        )
        c0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h: (
                (xp.full(shape, 0.043321698784995886, dtype=xp.float64, device=device))
                + (
                    (h)
                    * (
                        xp.full(
                            shape,
                            0.0009383847928200837,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            c0,
            ...,
            shape=shape,
            h=h,
        )
        c2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h: (
                (xp.full(shape, 1.3550807712983854e-5, dtype=xp.float64, device=device))
                + (
                    (h)
                    * (
                        xp.full(
                            shape,
                            1.4676119301623784e-7,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            c2,
            ...,
            shape=shape,
            h=h,
        )
        c4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h: (
                (xp.full(shape, 1.271309415715539e-9, dtype=xp.float64, device=device))
                + (
                    (h)
                    * (
                        xp.full(
                            shape,
                            9.382438953978075e-12,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            c4,
            ...,
            shape=shape,
            h=h,
        )
        c0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c0, h2, c2, c4: (c0) + ((h2) * ((c2) + ((h2) * (c4)))),
            c0,
            ...,
            shape=shape,
            c0=c0,
            h2=h2,
            c2=c2,
            c4=c4,
        )
        w: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        w = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, s, h: (s) * (h),
            w,
            ...,
            shape=shape,
            s=s,
            h=h,
        )
        rr: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rr = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, s, w, c0: (s) + ((w) * (c0)),
            rr,
            ...,
            shape=shape,
            s=s,
            w=w,
            c0=c0,
        )
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, rr: _utils._cast_bool(
                xp,
                (
                    (
                        (_utils._view_float64_as_uint64(xp, rr))
                        + (xp.full(shape, 468, dtype=xp.uint64, device=device))
                    )
                    & (xp.full(shape, 268435455, dtype=xp.uint64, device=device))
                )
                <= (xp.full(shape, 936, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
            ...,
            shape=shape,
            rr=rr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12):
            impure_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[
                Shape, Device, _utils.float32
            ] = xp.zeros(shape, dtype=xp.float32, device=device)
            impure_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                lambda shape, x0: x0,
                impure_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                shape=shape,
                x0=x0,
            )
            impure_0_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.float32] = (
                xp.zeros(shape, dtype=xp.float32, device=device)
            )
            impure_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                lambda shape, y0: y0,
                impure_0_0_1_2_3_4_5,
                ...,
                shape=shape,
                y0=y0,
            )
            impure_0_1_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            impure_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                lambda shape, x0, y0: is_exact(xp, shape, device, x0, y0),
                impure_0_1_0,
                ...,
                shape=shape,
                x0=x0,
                y0=y0,
            )
            impure_0_1_2_0: _utils.ShapedArray[
                Shape, Device, _utils.floating_exception
            ] = xp.zeros(shape, dtype=xp.uint8, device=device)
            impure_0_1_2_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                lambda shape, flag: flag,
                impure_0_1_2_0,
                ...,
                shape=shape,
                flag=flag,
            )
            impure_0_1_2_3_0: _utils.ShapedArray[Shape, Device, _utils.float32] = (
                xp.zeros(shape, dtype=xp.float32, device=device)
            )
            impure_0_1_2_3_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10, impure_0_0_1_2_3_4_5, impure_0_1_0, impure_0_1_2_0: (
                    as_powf_accurate2(
                        xp,
                        shape,
                        device,
                        impure_0_1_2_3_4_5_6_7_8_9_10,
                        impure_0_0_1_2_3_4_5,
                        impure_0_1_0,
                        impure_0_1_2_0,
                    )
                ),
                impure_0_1_2_3_0,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9_10=impure_0_1_2_3_4_5_6_7_8_9_10,
                impure_0_0_1_2_3_4_5=impure_0_0_1_2_3_4_5,
                impure_0_1_0=impure_0_1_0,
                impure_0_1_2_0=impure_0_1_2_0,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                lambda shape, impure_0_1_2_3_0: impure_0_1_2_3_0,
                out,
                ...,
                shape=shape,
                impure_0_1_2_3_0=impure_0_1_2_3_0,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        impure_0_1_2_3_4_5_6_7_8_9_10_11: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        impure_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xsgn: _utils._cast_bool(
                xp, (xsgn) != (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            impure_0_1_2_3_4_5_6_7_8_9_10_11,
            ...,
            shape=shape,
            xsgn=xsgn,
        )
        impure_0_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.int32] = (
            xp.zeros(shape, dtype=xp.int32, device=device)
        )
        impure_0_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y0: isodd(xp, shape, device, y0),
            impure_0_0_1_2_3_4_5_6,
            ...,
            shape=shape,
            y0=y0,
        )
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11, impure_0_0_1_2_3_4_5_6: (
                (impure_0_1_2_3_4_5_6_7_8_9_10_11)
                & (
                    _utils._cast_bool(
                        xp,
                        (impure_0_0_1_2_3_4_5_6)
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5_6_7_8_9_10_11=impure_0_1_2_3_4_5_6_7_8_9_10_11,
            impure_0_0_1_2_3_4_5_6=impure_0_0_1_2_3_4_5_6,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13):
            rr = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                lambda shape, rr: -(rr),
                rr,
                ...,
                shape=shape,
                rr=rr,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        res: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        res = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, rr: xp.astype(rr, xp.float32),
            res,
            ...,
            shape=shape,
            rr=rr,
        )
        out = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, res: res, out, ..., shape=shape, res=res
        )
        r_return = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    return out
