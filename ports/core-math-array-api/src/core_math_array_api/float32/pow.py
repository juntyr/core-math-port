# Correctly-rounded power function for binary32 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/97f312067eacd1df352f2db7ca1d6944c2ebf44a/src/binary32/pow/powf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

clut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[179]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1.0, dtype=xp.float64, device=device),
            xp.full((), 2.0, dtype=xp.float64, device=device),
            xp.full((), 2.8853900817779268, dtype=xp.float64, device=device),
            xp.full((), 4.071054748191002e-17, dtype=xp.float64, device=device),
            xp.full((), 0.9617966939259756, dtype=xp.float64, device=device),
            xp.full((), 5.057761609823965e-17, dtype=xp.float64, device=device),
            xp.full((), 0.5770780163555853, dtype=xp.float64, device=device),
            xp.full((), 5.2552074957089844e-17, dtype=xp.float64, device=device),
            xp.full((), 0.4121985831111324, dtype=xp.float64, device=device),
            xp.full((), 1.2966716928545934e-17, dtype=xp.float64, device=device),
            xp.full((), 0.3205988979753255, dtype=xp.float64, device=device),
            xp.full((), 2.2721007160373763e-17, dtype=xp.float64, device=device),
            xp.full((), 0.26230818925246924, dtype=xp.float64, device=device),
            xp.full((), -1.3180082845309455e-17, dtype=xp.float64, device=device),
            xp.full((), 0.22195308322397042, dtype=xp.float64, device=device),
            xp.full((), -7.03730411210251e-18, dtype=xp.float64, device=device),
            xp.full((), 0.19235933776779732, dtype=xp.float64, device=device),
            xp.full((), 1.3451966316321192e-17, dtype=xp.float64, device=device),
            xp.full((), 0.16972889712828465, dtype=xp.float64, device=device),
            xp.full((), -4.892356301506132e-18, dtype=xp.float64, device=device),
            xp.full((), 0.15185945002402543, dtype=xp.float64, device=device),
            xp.full((), 1.1034764462533595e-18, dtype=xp.float64, device=device),
            xp.full((), 0.13749878152691522, dtype=xp.float64, device=device),
            xp.full((), -1.0236531880234422e-17, dtype=xp.float64, device=device),
            xp.full((), 0.12347055433477307, dtype=xp.float64, device=device),
            xp.full((), -2.2899638320795317e-18, dtype=xp.float64, device=device),
            xp.full((), 0.13806280141791244, dtype=xp.float64, device=device),
            xp.full((), 8.12205453916993e-18, dtype=xp.float64, device=device),
            xp.full((), 1.0, dtype=xp.float64, device=device),
            xp.full((), 6.210306603644812e-30, dtype=xp.float64, device=device),
            xp.full((), 0.6931471805599453, dtype=xp.float64, device=device),
            xp.full((), 2.3190468138467075e-17, dtype=xp.float64, device=device),
            xp.full((), 0.24022650695910072, dtype=xp.float64, device=device),
            xp.full((), -9.493931257207092e-18, dtype=xp.float64, device=device),
            xp.full((), 0.05550410866482158, dtype=xp.float64, device=device),
            xp.full((), -3.1658222912778202e-18, dtype=xp.float64, device=device),
            xp.full((), 0.009618129107628477, dtype=xp.float64, device=device),
            xp.full((), 2.8324649708472296e-19, dtype=xp.float64, device=device),
            xp.full((), 0.0013333558146428443, dtype=xp.float64, device=device),
            xp.full((), 1.392811665254468e-20, dtype=xp.float64, device=device),
            xp.full((), 0.0001540353039338161, dtype=xp.float64, device=device),
            xp.full((), 1.1765991431639673e-20, dtype=xp.float64, device=device),
            xp.full((), 1.5252733804059841e-5, dtype=xp.float64, device=device),
            xp.full((), -8.0442948550066915e-22, dtype=xp.float64, device=device),
            xp.full((), 1.3215486790144314e-6, dtype=xp.float64, device=device),
            xp.full((), -6.293372509344185e-23, dtype=xp.float64, device=device),
            xp.full((), 1.0178086009239703e-7, dtype=xp.float64, device=device),
            xp.full((), -1.3006186993534895e-24, dtype=xp.float64, device=device),
            xp.full((), 7.054911620796934e-9, dtype=xp.float64, device=device),
            xp.full((), -1.659037271615654e-25, dtype=xp.float64, device=device),
            xp.full((), 4.4455382718682324e-10, dtype=xp.float64, device=device),
            xp.full((), -5.296718261089315e-28, dtype=xp.float64, device=device),
            xp.full((), 2.5678436021925767e-11, dtype=xp.float64, device=device),
            xp.full((), 6.132224146744111e-28, dtype=xp.float64, device=device),
            xp.full((), 1.3691488868804127e-12, dtype=xp.float64, device=device),
            xp.full((), -2.8921457069199386e-29, dtype=xp.float64, device=device),
            xp.full((), 6.778715106350512e-14, dtype=xp.float64, device=device),
            xp.full((), -6.174675424236808e-30, dtype=xp.float64, device=device),
            xp.full((), 3.132431569193972e-15, dtype=xp.float64, device=device),
            xp.full((), 1.9136583918642863e-31, dtype=xp.float64, device=device),
            xp.full((), 1.3594238037092167e-16, dtype=xp.float64, device=device),
            xp.full((), -8.23812497323582e-33, dtype=xp.float64, device=device),
            xp.full((), 5.542771640076379e-18, dtype=xp.float64, device=device),
            xp.full((), -4.787321441390354e-35, dtype=xp.float64, device=device),
            xp.full((), 1.0, dtype=xp.float64, device=device),
            xp.full((), 0.9696969696960878, dtype=xp.float64, device=device),
            xp.full((), 0.9411764705873793, dtype=xp.float64, device=device),
            xp.full((), 0.9142857142869616, dtype=xp.float64, device=device),
            xp.full((), 0.8888888888905058, dtype=xp.float64, device=device),
            xp.full((), 0.8648648648668313, dtype=xp.float64, device=device),
            xp.full((), 0.8421052631601924, dtype=xp.float64, device=device),
            xp.full((), 0.8205128205154324, dtype=xp.float64, device=device),
            xp.full((), 0.8000000000029104, dtype=xp.float64, device=device),
            xp.full((), 0.7804878048773389, dtype=xp.float64, device=device),
            xp.full((), 0.7619047619082266, dtype=xp.float64, device=device),
            xp.full((), 0.7441860465114587, dtype=xp.float64, device=device),
            xp.full((), 0.7272727272720658, dtype=xp.float64, device=device),
            xp.full((), 0.711111111108039, dtype=xp.float64, device=device),
            xp.full((), 0.6956521739120944, dtype=xp.float64, device=device),
            xp.full((), 0.6808510638293228, dtype=xp.float64, device=device),
            xp.full((), 0.6666666666642413, dtype=xp.float64, device=device),
            xp.full((), 0.6530612244896474, dtype=xp.float64, device=device),
            xp.full((), 0.6399999999994179, dtype=xp.float64, device=device),
            xp.full((), 0.6274509803915862, dtype=xp.float64, device=device),
            xp.full((), 0.6153846153829363, dtype=xp.float64, device=device),
            xp.full((), 0.6037735849022283, dtype=xp.float64, device=device),
            xp.full((), 0.5925925925912452, dtype=xp.float64, device=device),
            xp.full((), 0.5818181818176527, dtype=xp.float64, device=device),
            xp.full((), 0.571428571427532, dtype=xp.float64, device=device),
            xp.full((), 0.5614035087710363, dtype=xp.float64, device=device),
            xp.full((), 0.551724137927522, dtype=xp.float64, device=device),
            xp.full((), 0.5423728813548223, dtype=xp.float64, device=device),
            xp.full((), 0.5333333333328483, dtype=xp.float64, device=device),
            xp.full((), 0.5245901639354997, dtype=xp.float64, device=device),
            xp.full((), 0.5161290322575951, dtype=xp.float64, device=device),
            xp.full((), 0.5079365079363924, dtype=xp.float64, device=device),
            xp.full((), 0.5, dtype=xp.float64, device=device),
            xp.full((), 0.0, dtype=xp.float64, device=device),
            xp.full((), 0.0, dtype=xp.float64, device=device),
            xp.full((), -0.04443359375, dtype=xp.float64, device=device),
            xp.full((), 3.9474390234438854e-5, dtype=xp.float64, device=device),
            xp.full((), -0.08740234375, dtype=xp.float64, device=device),
            xp.full((), -6.049750165153175e-5, dtype=xp.float64, device=device),
            xp.full((), -0.12890625, dtype=xp.float64, device=device),
            xp.full((), -0.0003767669429982701, dtype=xp.float64, device=device),
            xp.full((), -0.169921875, dtype=xp.float64, device=device),
            xp.full((), -3.1264396881159154e-6, dtype=xp.float64, device=device),
            xp.full((), -0.208984375, dtype=xp.float64, device=device),
            xp.full((), -0.0004689906256694731, dtype=xp.float64, device=device),
            xp.full((), -0.248046875, dtype=xp.float64, device=device),
            xp.full((), 0.0001193615603508767, dtype=xp.float64, device=device),
            xp.full((), -0.28515625, dtype=xp.float64, device=device),
            xp.full((), -0.0002459688576559096, dtype=xp.float64, device=device),
            xp.full((), -0.322265625, dtype=xp.float64, device=device),
            xp.full((), 0.0003375301178861461, dtype=xp.float64, device=device),
            xp.full((), -0.357421875, dtype=xp.float64, device=device),
            xp.full((), -0.00013012961939581666, dtype=xp.float64, device=device),
            xp.full((), -0.392578125, dtype=xp.float64, device=device),
            xp.full((), 0.0002607022278003286, dtype=xp.float64, device=device),
            xp.full((), -0.42578125, dtype=xp.float64, device=device),
            xp.full((), -0.00048350470242596976, dtype=xp.float64, device=device),
            xp.full((), -0.458984375, dtype=xp.float64, device=device),
            xp.full((), -0.0004472436386093797, dtype=xp.float64, device=device),
            xp.full((), -0.4921875, dtype=xp.float64, device=device),
            xp.full((), 0.00033440366409270264, dtype=xp.float64, device=device),
            xp.full((), 0.4765625, dtype=xp.float64, device=device),
            xp.full((), -0.00012445605898105753, dtype=xp.float64, device=device),
            xp.full((), 0.4453125, dtype=xp.float64, device=device),
            xp.full((), 9.86483213785352e-5, dtype=xp.float64, device=device),
            xp.full((), 0.4140625, dtype=xp.float64, device=device),
            xp.full((), 0.0009749992735953246, dtype=xp.float64, device=device),
            xp.full((), 0.384765625, dtype=xp.float64, device=device),
            xp.full((), 0.0005245308844637542, dtype=xp.float64, device=device),
            xp.full((), 0.35546875, dtype=xp.float64, device=device),
            xp.full((), 0.0006750602239631808, dtype=xp.float64, device=device),
            xp.full((), 0.328125, dtype=xp.float64, device=device),
            xp.full((), -0.0005503419728077132, dtype=xp.float64, device=device),
            xp.full((), 0.298828125, dtype=xp.float64, device=device),
            xp.full((), 0.0007321568549714691, dtype=xp.float64, device=device),
            xp.full((), 0.271484375, dtype=xp.float64, device=device),
            xp.full((), 0.0005951704286000489, dtype=xp.float64, device=device),
            xp.full((), 0.2451171875, dtype=xp.float64, device=device),
            xp.full((), -4.689666748853101e-6, dtype=xp.float64, device=device),
            xp.full((), 0.21875, dtype=xp.float64, device=device),
            xp.full((), -0.00010971352597172757, dtype=xp.float64, device=device),
            xp.full((), 0.1923828125, dtype=xp.float64, device=device),
            xp.full((), 0.00026226543977164556, dtype=xp.float64, device=device),
            xp.full((), 0.1669921875, dtype=xp.float64, device=device),
            xp.full((), 0.00011779833296210864, dtype=xp.float64, device=device),
            xp.full((), 0.1416015625, dtype=xp.float64, device=device),
            xp.full((), 0.0004174423632430148, dtype=xp.float64, device=device),
            xp.full((), 0.1171875, dtype=xp.float64, device=device),
            xp.full((), 0.00016945063520646333, dtype=xp.float64, device=device),
            xp.full((), 0.09326171875, dtype=xp.float64, device=device),
            xp.full((), -0.00015231435983065282, dtype=xp.float64, device=device),
            xp.full((), 0.0693359375, dtype=xp.float64, device=device),
            xp.full((), -7.32750599339986e-5, dtype=xp.float64, device=device),
            xp.full((), 0.0458984375, dtype=xp.float64, device=device),
            xp.full((), -9.47478881873323e-5, dtype=xp.float64, device=device),
            xp.full((), 0.022705078125, dtype=xp.float64, device=device),
            xp.full((), 1.4998374755498776e-5, dtype=xp.float64, device=device),
            xp.full((), 0.0, dtype=xp.float64, device=device),
            xp.full((), 0.0, dtype=xp.float64, device=device),
            xp.full((), 1.0, dtype=xp.float64, device=device),
            xp.full((), 1.0442737824274138, dtype=xp.float64, device=device),
            xp.full((), 1.0905077326652577, dtype=xp.float64, device=device),
            xp.full((), 1.1387886347566916, dtype=xp.float64, device=device),
            xp.full((), 1.189207115002721, dtype=xp.float64, device=device),
            xp.full((), 1.241857812073484, dtype=xp.float64, device=device),
            xp.full((), 1.2968395546510096, dtype=xp.float64, device=device),
            xp.full((), 1.3542555469368927, dtype=xp.float64, device=device),
            xp.full((), 1.4142135623730951, dtype=xp.float64, device=device),
            xp.full((), 1.4768261459394993, dtype=xp.float64, device=device),
            xp.full((), 1.5422108254079407, dtype=xp.float64, device=device),
            xp.full((), 1.6104903319492543, dtype=xp.float64, device=device),
            xp.full((), 1.681792830507429, dtype=xp.float64, device=device),
            xp.full((), 1.7562521603732995, dtype=xp.float64, device=device),
            xp.full((), 1.8340080864093424, dtype=xp.float64, device=device),
            xp.full((), 1.9152065613971474, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
clut_0: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[16]], utils.Device, utils.uint32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0, dtype=xp.uint32, device=device),
            xp.full((), 16777215, dtype=xp.uint32, device=device),
            xp.full((), 4095, dtype=xp.uint32, device=device),
            xp.full((), 255, dtype=xp.uint32, device=device),
            xp.full((), 63, dtype=xp.uint32, device=device),
            xp.full((), 27, dtype=xp.uint32, device=device),
            xp.full((), 15, dtype=xp.uint32, device=device),
            xp.full((), 9, dtype=xp.uint32, device=device),
            xp.full((), 7, dtype=xp.uint32, device=device),
            xp.full((), 5, dtype=xp.uint32, device=device),
            xp.full((), 5, dtype=xp.uint32, device=device),
            xp.full((), 3, dtype=xp.uint32, device=device),
            xp.full((), 3, dtype=xp.uint32, device=device),
            xp.full((), 3, dtype=xp.uint32, device=device),
            xp.full((), 3, dtype=xp.uint32, device=device),
            xp.full((), 3, dtype=xp.uint32, device=device),
        ],
        axis=0,
    )
)


def is_signalingf[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.int32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    u: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    u = x
    u = utils._view_uint32_as_float32(
        xp,
        (utils._view_float32_as_uint32(xp, u))
        ^ (xp.full((), 4194304, dtype=xp.uint32, device=device)),
    )
    out = xp.astype(
        utils._cast_bool(
            xp,
            (
                (utils._view_float32_as_uint32(xp, u))
                & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
            )
            > (xp.full((), 2143289344, dtype=xp.uint32, device=device)),
        ),
        xp.uint32,
    )
    return out
    return out


def muldd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    ch: utils.ShapedArray[Shape, Device, utils.float64],
    cl: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
    xl = xp.asarray(xl, copy=True)
    ch = xp.asarray(ch, copy=True)
    cl = xp.asarray(cl, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahlh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahlh = (ch) * (xl)
    alhh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    alhh = (cl) * (xh)
    ahhh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    ahhl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhl = utils.mul_add_float64(xp, ch, xh, -(ahhh))
    ahhl = (ahhl) + ((alhh) + (ahlh))
    ch = (ahhh) + (ahhl)
    l[0] = ((ahhh) - (ch)) + (ahhl)
    out = ch
    return out
    return out


def mulddd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    ch: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
    xl = xp.asarray(xl, copy=True)
    ch = xp.asarray(ch, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahlh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahlh = (ch) * (xl)
    ahhh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    ahhl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ahhl = utils.mul_add_float64(xp, ch, xh, -(ahhh))
    ahhl = (ahhl) + (ahlh)
    ch = (ahhh) + (ahhl)
    l[0] = ((ahhh) - (ch)) + (ahhl)
    out = ch
    return out
    return out


def polydd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    n: utils.ShapedArray[Shape, Device, utils.int32],
    c: utils.ShapedArray[Shape, Device, utils.usize],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = xp.asarray(xh, copy=True)
    xl = xp.asarray(xl, copy=True)
    n = xp.asarray(n, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i = (n) - (xp.full((), 1, dtype=xp.int32, device=device))
    ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ch = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (c)
        + (
            (xp.astype(i, xp.uint64)) * (xp.full((), 2, dtype=xp.uint64, device=device))
        ),
    )
    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cl = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (
            (c)
            + (
                (xp.astype(i, xp.uint64))
                * (xp.full((), 2, dtype=xp.uint64, device=device))
            )
        )
        + (xp.full((), 1, dtype=xp.uint64, device=device)),
    )
    r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
        (), dtype=xp.bool, device=device
    )
    r_break = xp.full((), False, dtype=xp.bool, device=device)
    while True:
        tmp: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        tmp = (i := i - 1)
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (tmp) < (xp.full((), 0, dtype=xp.int32, device=device))
        )
        if xp.any(cond):
            r_break = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_break,
                ...,
            )
            if xp.all(r_break):
                break

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond,
                ...,
            )

        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        l_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
        l_cl = [cl]
        tmp_0 = muldd(xp, device, xh, xl, ch, cl, l_cl)
        cl = l_cl[0]
        ch = tmp_0
        th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        th = (ch) + (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (c)
                + (
                    (xp.astype(i, xp.uint64))
                    * (xp.full((), 2, dtype=xp.uint64, device=device))
                ),
            )
        )
        tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        tl = (
            (
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (c)
                    + (
                        (xp.astype(i, xp.uint64))
                        * (xp.full((), 2, dtype=xp.uint64, device=device))
                    ),
                )
            )
            - (th)
        ) + (ch)
        ch = th
        cl = (cl) + (
            (tl)
            + (
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (
                        (c)
                        + (
                            (xp.astype(i, xp.uint64))
                            * (xp.full((), 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full((), 1, dtype=xp.uint64, device=device)),
                )
            )
        )
        if xp.all(r_break):
            break

    l[0] = cl
    out = ch
    return out
    return out


def as_powf_accurate2[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x0: utils.ShapedArray[Shape, Device, utils.float32],
    y0: utils.ShapedArray[Shape, Device, utils.float32],
    is_exact_0: utils.ShapedArray[Shape, Device, utils.int32],
    flag: utils.floating_exception,
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x0 = xp.asarray(x0, copy=True)
    y0 = xp.asarray(y0, copy=True)
    is_exact_0 = xp.asarray(is_exact_0, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    x: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x = xp.astype(x0, xp.float64)
    y: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    y = xp.astype(y0, xp.float64)
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = x
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    e = xp.astype(
        (
            (
                (utils._view_float64_as_uint64(xp, t))
                >> (xp.full((), 52, dtype=xp.uint64, device=device))
            )
            & (xp.full((), 2047, dtype=xp.uint64, device=device))
        )
        - (xp.full((), 1023, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    xsgn: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    xsgn = xp.astype(
        (utils._view_float64_as_uint64(xp, t))
        >> (xp.full((), 63, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    t = utils._view_uint64_as_float64(
        xp,
        (utils._view_float64_as_uint64(xp, t))
        & (xp.full((), 4503599627370495, dtype=xp.uint64, device=device)),
    )
    k: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    k = xp.astype(
        utils._cast_bool(
            xp,
            (utils._view_float64_as_uint64(xp, t))
            > (xp.full((), 1865452045155277, dtype=xp.uint64, device=device)),
        ),
        xp.uint32,
    )
    e = (e) + (k)
    t = utils._view_uint64_as_float64(
        xp,
        (utils._view_float64_as_uint64(xp, t))
        | (xp.full((), 4607182418800017408, dtype=xp.uint64, device=device)),
    )
    x = t
    xm: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    xm = (x) - (
        utils._index_array(
            xp, utils.Constant.eval(xp, device, clut), xp.astype(k, xp.uint64)
        )
    )
    r_xp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r_xp = (x) + (
        utils._index_array(
            xp, utils.Constant.eval(xp, device, clut), xp.astype(k, xp.uint64)
        )
    )
    zh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    zh = (xm) / (r_xp)
    zl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    zl = (utils.mul_add_float64(xp, zh, -(r_xp), xm)) / (r_xp)
    z2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l_z2l: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_z2l = [z2l]
    tmp = muldd(xp, device, zh, zl, zh, zl, l_z2l)
    z2l = l_z2l[0]
    z2h = tmp
    tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l_z2l_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_z2l_0 = [z2l]
    tmp_0 = polydd(
        xp,
        device,
        z2h,
        z2l,
        xp.full((), 13, dtype=xp.int32, device=device),
        xp.full((), 2, dtype=xp.uint64, device=device),
        l_z2l_0,
    )
    z2l = l_z2l_0[0]
    z2h = tmp_0
    tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l_zl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_zl = [zl]
    tmp_0_1 = muldd(xp, device, zh, zl, z2h, z2l, l_zl)
    zl = l_zl[0]
    zh = tmp_0_1
    tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l_zl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_zl_0 = [zl]
    tmp_0_1_2 = mulddd(xp, device, zh, zl, y, l_zl_0)
    zl = l_zl_0[0]
    zh = tmp_0_1_2
    ey: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ey = (xp.astype(e, xp.float64)) * (y)
    eh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    eh = (ey) + (zh)
    el: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    el = (((ey) - (eh)) + (zh)) + (zl)
    ee: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ee = xp.round(eh)
    eh = (eh) - (ee)
    tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    l_el: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_el = [el]
    tmp_0_1_2_3 = polydd(
        xp,
        device,
        eh,
        el,
        xp.full((), 18, dtype=xp.int32, device=device),
        xp.full((), 28, dtype=xp.uint64, device=device),
        l_el,
    )
    el = l_el[0]
    eh = tmp_0_1_2_3
    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r = utils._view_uint64_as_float64(
        xp,
        (
            (xp.full((), 1023, dtype=xp.uint64, device=device))
            + (xp.astype(xp.astype(ee, xp.int64), xp.uint64))
        )
        << (xp.full((), 52, dtype=xp.uint64, device=device)),
    )
    ll: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ll = el
    lh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    lh = eh
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond = (
        (
            utils._cast_bool(
                xp, (is_exact_0) == (xp.full((), 0, dtype=xp.int32, device=device))
            )
        )
        & (
            utils._cast_bool(
                xp,
                (
                    (utils._view_float64_as_uint64(xp, lh))
                    & (xp.full((), 268435455, dtype=xp.uint64, device=device))
                )
                == (xp.full((), 0, dtype=xp.uint64, device=device)),
            )
        )
    ) | (
        (
            utils._cast_bool(
                xp, (is_exact_0) != (xp.full((), 0, dtype=xp.int32, device=device))
            )
        )
        & (
            utils._cast_bool(
                xp,
                (
                    (
                        (utils._view_float64_as_uint64(xp, lh))
                        + (xp.full((), 1, dtype=xp.uint64, device=device))
                    )
                    & (xp.full((), 268435455, dtype=xp.uint64, device=device))
                )
                <= (xp.full((), 2, dtype=xp.uint64, device=device)),
            )
        )
    )
    if xp.any(cond):
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda ll: utils._cast_bool(
                xp,
                (xp.abs(ll))
                > (
                    xp.full((), 4.0389678347315804e-28, dtype=xp.float64, device=device)
                ),
            ),
            cond_0,
            ...,
            ll=ll,
        )
        if xp.any(cond_0):
            cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda el: utils._cast_bool(
                    xp, (el) < (xp.full((), 0.0, dtype=xp.float64, device=device))
                ),
                cond_0_1,
                ...,
                el=el,
            )
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda cond_0_1: cond_0_1,
                cond_0_1_2,
                ...,
                cond_0_1=cond_0_1,
            )
            if xp.any(cond_0_1_2):
                lh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda lh: utils._view_uint64_as_float64(
                        xp,
                        (utils._view_float64_as_uint64(xp, lh))
                        - (xp.full((), 1, dtype=xp.uint64, device=device)),
                    ),
                    lh,
                    ...,
                    lh=lh,
                )
                eh = utils._apply_where_with_out(
                    xp, cond_0_1_2, lambda lh: lh, eh, ..., lh=lh
                )

            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda cond_0_1: ~(cond_0_1),
                cond_0_1_2_3,
                ...,
                cond_0_1=cond_0_1,
            )
            if xp.any(cond_0_1_2_3):
                lh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda lh: utils._view_uint64_as_float64(
                        xp,
                        (utils._view_float64_as_uint64(xp, lh))
                        + (xp.full((), 1, dtype=xp.uint64, device=device)),
                    ),
                    lh,
                    ...,
                    lh=lh,
                )
                eh = utils._apply_where_with_out(
                    xp, cond_0_1_2_3, lambda lh: lh, eh, ..., lh=lh
                )

    eh = (eh) * (r)
    tmp_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    tmp_0_1_2_3_4 = utils._cast_bool(
        xp, (xsgn) != (xp.full((), 0, dtype=xp.int32, device=device))
    )
    tmp_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    tmp_0_1_2_3_4_5 = isodd(xp, device, y0)
    cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond_0_0 = (tmp_0_1_2_3_4) & (
        utils._cast_bool(
            xp, (tmp_0_1_2_3_4_5) != (xp.full((), 0, dtype=xp.int32, device=device))
        )
    )
    if xp.any(cond_0_0):
        eh = utils._apply_where_with_out(xp, cond_0_0, lambda eh: -(eh), eh, ..., eh=eh)

    res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    res = xp.astype(eh, xp.float32)
    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond_0_1_0 = utils._cast_bool(
        xp, (is_exact_0) != (xp.full((), 0, dtype=xp.int32, device=device))
    )
    if xp.any(cond_0_1_0):
        utils._apply_where_else_fill_with_out(
            xp, cond_0_1_0, lambda flag: set_flag(xp, device, flag), 0, ..., flag=flag
        )

    out = res
    return out
    return out


def isint[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    y0: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.int32]:
    y0 = xp.asarray(y0, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    wy: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    wy = y0
    ey: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    ey = xp.astype(
        (
            (
                (utils._view_float32_as_uint32(xp, wy))
                >> (xp.full((), 23, dtype=xp.uint32, device=device))
            )
            & (xp.full((), 255, dtype=xp.uint32, device=device))
        )
        - (xp.full((), 127, dtype=xp.uint32, device=device)),
        xp.int32,
    )
    s: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    s = (ey) + (xp.full((), 9, dtype=xp.int32, device=device))
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond_0 = xp.full((), True, dtype=xp.bool, device=device)
    if xp.any(cond_0):
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ey: utils._cast_bool(
                xp, (ey) >= (xp.full((), 0, dtype=xp.int32, device=device))
            ),
            cond_0_1,
            ...,
            ey=ey,
        )
        if xp.any(cond_0_1):
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda s: utils._cast_bool(
                    xp, (s) >= (xp.full((), 32, dtype=xp.int32, device=device))
                ),
                cond_0_1_2,
                ...,
                s=s,
            )
            if xp.any(cond_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda: xp.full((), 1, dtype=xp.int32, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2,
                    ...,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda wy, s: xp.astype(
                    utils._cast_bool(
                        xp,
                        (
                            (utils._view_float32_as_uint32(xp, wy))
                            << (xp.astype(s, xp.uint32))
                        )
                        == (xp.full((), 0, dtype=xp.uint32, device=device)),
                    ),
                    xp.uint32,
                ),
                out,
                ...,
                wy=wy,
                s=s,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda wy: utils._cast_bool(
                xp,
                (
                    (utils._view_float32_as_uint32(xp, wy))
                    << (xp.full((), 1, dtype=xp.uint32, device=device))
                )
                == (xp.full((), 0, dtype=xp.uint32, device=device)),
            ),
            cond_0_1_2_0,
            ...,
            wy=wy,
        )
        if xp.any(cond_0_1_2_0):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda: xp.full((), 1, dtype=xp.int32, device=device),
                out,
                ...,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_0,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        out = utils._apply_where_with_out(
            xp, cond_0, lambda: xp.full((), 0, dtype=xp.int32, device=device), out, ...
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda: xp.full((), True, dtype=xp.bool, device=device),
            r_return,
            ...,
        )
        if xp.all(r_return):
            return out

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda: xp.full((), False, dtype=xp.bool, device=device),
            cond_0,
            ...,
        )

    sanity: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    sanity = ~(r_return)
    if xp.any(sanity):
        print("not all paths returned", end="")
        raise RuntimeError()

    return out


def isodd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    y0: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.int32]:
    y0 = xp.asarray(y0, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    wy: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    wy = y0
    ey: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    ey = xp.astype(
        (
            (
                (utils._view_float32_as_uint32(xp, wy))
                >> (xp.full((), 23, dtype=xp.uint32, device=device))
            )
            & (xp.full((), 255, dtype=xp.uint32, device=device))
        )
        - (xp.full((), 127, dtype=xp.uint32, device=device)),
        xp.int32,
    )
    s: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    s = (ey) + (xp.full((), 9, dtype=xp.int32, device=device))
    odd: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    odd = xp.full((), 0, dtype=xp.int32, device=device)
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond = utils._cast_bool(xp, (ey) >= (xp.full((), 0, dtype=xp.int32, device=device)))
    if xp.any(cond):
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda s, wy: (
                (
                    utils._cast_bool(
                        xp, (s) < (xp.full((), 32, dtype=xp.int32, device=device))
                    )
                )
                & (
                    utils._cast_bool(
                        xp,
                        (
                            (utils._view_float32_as_uint32(xp, wy))
                            << (xp.astype(s, xp.uint32))
                        )
                        == (xp.full((), 0, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond_0,
            ...,
            s=s,
            wy=wy,
        )
        if xp.any(cond_0):
            odd = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda wy, s: xp.astype(
                    (
                        (utils._view_float32_as_uint32(xp, wy))
                        >> (
                            xp.astype(
                                (xp.full((), 32, dtype=xp.int32, device=device)) - (s),
                                xp.uint32,
                            )
                        )
                    )
                    & (xp.full((), 1, dtype=xp.uint32, device=device)),
                    xp.int32,
                ),
                odd,
                ...,
                wy=wy,
                s=s,
            )

        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond,
            lambda s: utils._cast_bool(
                xp, (s) == (xp.full((), 32, dtype=xp.int32, device=device))
            ),
            cond_0_1,
            ...,
            s=s,
        )
        if xp.any(cond_0_1):
            odd = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda wy: xp.astype(
                    (utils._view_float32_as_uint32(xp, wy))
                    & (xp.full((), 1, dtype=xp.uint32, device=device)),
                    xp.int32,
                ),
                odd,
                ...,
                wy=wy,
            )

    out = odd
    return out
    return out


def get_flag[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device], device: Device
) -> utils.floating_exception:
    out: utils.ShapedArray[Shape, Device, utils.floating_exception] = xp.zeros(
        (), dtype=xp.uint8, device=device
    )
    flag: utils.ShapedArray[Shape, Device, utils.floating_exception] = xp.zeros(
        (), dtype=xp.uint8, device=device
    )
    out = flag
    return out
    return out


def set_flag[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    flag: utils.floating_exception,
) -> None:
    pass


def is_exact[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
    y: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.int32]:
    x = xp.asarray(x, copy=True)
    y = xp.asarray(y, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    v: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    v = x
    w: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    w = y
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond_0 = xp.full((), True, dtype=xp.bool, device=device)
    if xp.any(cond_0):
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda v, w: (
                (
                    utils._cast_bool(
                        xp,
                        (
                            (utils._view_float32_as_uint32(xp, v))
                            << (xp.full((), 1, dtype=xp.uint32, device=device))
                        )
                        != (xp.full((), 2130706432, dtype=xp.uint32, device=device)),
                    )
                )
                & (
                    utils._cast_bool(
                        xp,
                        (
                            (utils._view_float32_as_uint32(xp, w))
                            << (xp.full((), 16, dtype=xp.uint32, device=device))
                        )
                        != (xp.full((), 0, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond_0_1,
            ...,
            v=v,
            w=w,
        )
        if xp.any(cond_0_1):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), 0, dtype=xp.int32, device=device),
                out,
                ...,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda v: utils._cast_bool(
                xp,
                (
                    (utils._view_float32_as_uint32(xp, v))
                    << (xp.full((), 1, dtype=xp.uint32, device=device))
                )
                == (xp.full((), 2130706432, dtype=xp.uint32, device=device)),
            ),
            cond_0_1_2,
            ...,
            v=v,
        )
        if xp.any(cond_0_1_2):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda: xp.full((), 1, dtype=xp.int32, device=device),
                out,
                ...,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        tmp: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        tmp = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda y: utils._cast_bool(
                xp, (y) >= (xp.full((), 0.0, dtype=xp.float32, device=device))
            ),
            tmp,
            ...,
            y=y,
        )
        tmp_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        tmp_0 = utils._apply_where_with_out(
            xp, cond_0, lambda y: isint(xp, device, y), tmp_0, ..., y=y
        )
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda tmp, tmp_0: (
                (tmp)
                & (
                    utils._cast_bool(
                        xp, (tmp_0) != (xp.full((), 0, dtype=xp.int32, device=device))
                    )
                )
            ),
            cond_0_1_2_3,
            ...,
            tmp=tmp,
            tmp_0=tmp_0,
        )
        if xp.any(cond_0_1_2_3):
            m: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                (), dtype=xp.uint32, device=device
            )
            m = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda v: (
                    (utils._view_float32_as_uint32(xp, v))
                    & (xp.full((), 8388607, dtype=xp.uint32, device=device))
                ),
                m,
                ...,
                v=v,
            )
            e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            e = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda v: xp.astype(
                    (
                        (
                            (utils._view_float32_as_uint32(xp, v))
                            << (xp.full((), 1, dtype=xp.uint32, device=device))
                        )
                        >> (xp.full((), 24, dtype=xp.uint32, device=device))
                    )
                    - (xp.full((), 150, dtype=xp.uint32, device=device)),
                    xp.int32,
                ),
                e,
                ...,
                v=v,
            )
            cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda e: utils._cast_bool(
                    xp, (e) >= (xp.full((), -149, dtype=xp.int32, device=device))
                ),
                cond_0_1_2_3_4,
                ...,
                e=e,
            )
            cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda cond_0_1_2_3_4: cond_0_1_2_3_4,
                cond_0_1_2_3_4_5,
                ...,
                cond_0_1_2_3_4=cond_0_1_2_3_4,
            )
            if xp.any(cond_0_1_2_3_4_5):
                m = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda m: (
                        (m) | (xp.full((), 8388608, dtype=xp.uint32, device=device))
                    ),
                    m,
                    ...,
                    m=m,
                )

            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda cond_0_1_2_3_4: ~(cond_0_1_2_3_4),
                cond_0_1_2_3_4_5_6,
                ...,
                cond_0_1_2_3_4=cond_0_1_2_3_4,
            )
            if xp.any(cond_0_1_2_3_4_5_6):
                e = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda e: (e) + (xp.full((), 1, dtype=xp.int32, device=device)),
                    e,
                    ...,
                    e=e,
                )

            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                r_return=r_return,
            )
            t: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            t = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda m: xp.astype(utils.count_trailing_zeros_uint32(xp, m), xp.int32),
                t,
                ...,
                m=m,
            )
            m = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda m, t: (m) >> (xp.astype(t, xp.uint32)),
                m,
                ...,
                m=m,
                t=t,
            )
            e = utils._apply_where_with_out(
                xp, cond_0_1_2_3, lambda e, t: (e) + (t), e, ..., e=e, t=t
            )
            cond_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda y: (
                    (
                        utils._cast_bool(
                            xp,
                            (y) == (xp.full((), 0.0, dtype=xp.float32, device=device)),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (y) == (xp.full((), 1.0, dtype=xp.float32, device=device)),
                        )
                    )
                ),
                cond_0_1_2_3_4_5_6_7,
                ...,
                y=y,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7,
                    lambda: xp.full((), 1, dtype=xp.int32, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7,
                    ...,
                )

            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda m: utils._cast_bool(
                    xp, (m) == (xp.full((), 1, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8,
                ...,
                m=m,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8,
                    lambda y, e: xp.astype(
                        (
                            utils._cast_bool(
                                xp,
                                (xp.full((), -149.0, dtype=xp.float32, device=device))
                                <= ((y) * (xp.astype(e, xp.float32))),
                            )
                        )
                        & (
                            utils._cast_bool(
                                xp,
                                ((y) * (xp.astype(e, xp.float32)))
                                < (xp.full((), 128.0, dtype=xp.float32, device=device)),
                            )
                        ),
                        xp.uint32,
                    ),
                    out,
                    ...,
                    y=y,
                    e=e,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8,
                    ...,
                )

            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda y: (
                    (
                        utils._cast_bool(
                            xp,
                            (y) < (xp.full((), 0.0, dtype=xp.float32, device=device)),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (xp.full((), 15.0, dtype=xp.float32, device=device)) < (y),
                        )
                    )
                ),
                cond_0_1_2_3_4_5_6_7_8_9,
                ...,
                y=y,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9,
                    lambda: xp.full((), 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_9,
                    ...,
                )

            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                r_return=r_return,
            )
            y_int: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            y_int = utils._apply_where_with_out(
                xp, cond_0_1_2_3, lambda y: xp.astype(y, xp.int32), y_int, ..., y=y
            )
            cond_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda m, y_int: utils._cast_bool(
                    xp,
                    (m)
                    > (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut_0),
                            xp.astype(y_int, xp.uint64),
                        )
                    ),
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                m=m,
                y_int=y_int,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10,
                    lambda: xp.full((), 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_9_10,
                    ...,
                )

            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                r_return=r_return,
            )
            my: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                (), dtype=xp.uint64, device=device
            )
            my = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda m: xp.astype((m) * (m), xp.uint64),
                my,
                ...,
                m=m,
            )
            i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            i = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda: xp.full((), 2, dtype=xp.int32, device=device),
                i,
                ...,
            )
            r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                (), dtype=xp.bool, device=device
            )
            r_break = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                r_break,
                ...,
            )
            while True:
                cond_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda i, y_int: utils._cast_bool(xp, (i) >= (y_int)),
                    cond_0_1_2_3_4_5_6_7_8_9_10_11,
                    ...,
                    i=i,
                    y_int=y_int,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11):
                    r_break = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_break,
                        ...,
                    )
                    if xp.all(r_break):
                        break

                    cond_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        ...,
                    )

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda r_break: ~(r_break),
                    cond_0_1_2_3,
                    ...,
                    r_break=r_break,
                )
                my = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda my, m: (my) * (xp.astype(m, xp.uint64)),
                    my,
                    ...,
                    my=my,
                    m=m,
                )
                i = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda i: (i) + (xp.full((), 1, dtype=xp.int32, device=device)),
                    i,
                    ...,
                    i=i,
                )
                if xp.all(r_break):
                    break

            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                r_return=r_return,
            )
            t = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda m: (
                    (xp.full((), 32, dtype=xp.int32, device=device))
                    - (xp.astype(utils.count_leading_zeros_uint32(xp, m), xp.int32))
                ),
                t,
                ...,
                m=m,
            )
            ez: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            ez = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda e, y_int, t: ((e) * (y_int)) + (t),
                ez,
                ...,
                e=e,
                y_int=y_int,
                t=t,
            )
            cond_0_1_2_3_4_5_6_7_8_9_10_11_0: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_10_11_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda ez: (
                    (
                        utils._cast_bool(
                            xp,
                            (ez) <= (xp.full((), -149, dtype=xp.int32, device=device)),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp, (xp.full((), 128, dtype=xp.int32, device=device)) < (ez)
                        )
                    )
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                ...,
                ez=ez,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                    lambda: xp.full((), 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7_8_9_10_11_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                    ...,
                )

            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda e, y_int: xp.astype(
                    utils._cast_bool(
                        xp,
                        ((e) * (y_int))
                        >= (xp.full((), -149, dtype=xp.int32, device=device)),
                    ),
                    xp.uint32,
                ),
                out,
                ...,
                e=e,
                y_int=y_int,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_3,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        n: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        n = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda w: (
                (utils._view_float32_as_uint32(xp, w))
                & (xp.full((), 8388607, dtype=xp.uint32, device=device))
            ),
            n,
            ...,
            w=w,
        )
        f: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        f = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda w: xp.astype(
                (
                    (
                        (utils._view_float32_as_uint32(xp, w))
                        << (xp.full((), 1, dtype=xp.uint32, device=device))
                    )
                    >> (xp.full((), 24, dtype=xp.uint32, device=device))
                )
                - (xp.full((), 150, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            f,
            ...,
            w=w,
        )
        cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda f: utils._cast_bool(
                xp, (f) >= (xp.full((), -149, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_0,
            ...,
            f=f,
        )
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda cond_0_1_2_3_4_0: cond_0_1_2_3_4_0,
            cond,
            ...,
            cond_0_1_2_3_4_0=cond_0_1_2_3_4_0,
        )
        if xp.any(cond):
            n = utils._apply_where_with_out(
                xp,
                cond,
                lambda n: (n) | (xp.full((), 8388608, dtype=xp.uint32, device=device)),
                n,
                ...,
                n=n,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_0_0 = utils._apply_where_with_out(
            xp, cond_0, lambda cond: ~(cond), cond_0_1_2_3_4_0_0, ..., cond=cond
        )
        if xp.any(cond_0_1_2_3_4_0_0):
            f = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_0,
                lambda f: (f) + (xp.full((), 1, dtype=xp.int32, device=device)),
                f,
                ...,
                f=f,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        t_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        t_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda n: xp.astype(utils.count_trailing_zeros_uint32(xp, n), xp.int32),
            t_0,
            ...,
            n=n,
        )
        n = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda n, t_0: (n) >> (xp.astype(t_0, xp.uint32)),
            n,
            ...,
            n=n,
            t_0=t_0,
        )
        f = utils._apply_where_with_out(
            xp, cond_0, lambda f, t_0: (f) + (t_0), f, ..., f=f, t_0=t_0
        )
        m_0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        m_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda v: (
                (utils._view_float32_as_uint32(xp, v))
                & (xp.full((), 8388607, dtype=xp.uint32, device=device))
            ),
            m_0,
            ...,
            v=v,
        )
        e_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        e_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda v: xp.astype(
                (
                    (
                        (utils._view_float32_as_uint32(xp, v))
                        << (xp.full((), 1, dtype=xp.uint32, device=device))
                    )
                    >> (xp.full((), 24, dtype=xp.uint32, device=device))
                )
                - (xp.full((), 150, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            e_0,
            ...,
            v=v,
        )
        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda e_0: utils._cast_bool(
                xp, (e_0) >= (xp.full((), -149, dtype=xp.int32, device=device))
            ),
            cond_0_0,
            ...,
            e_0=e_0,
        )
        cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_0_1 = utils._apply_where_with_out(
            xp, cond_0, lambda cond_0_0: cond_0_0, cond_0_0_1, ..., cond_0_0=cond_0_0
        )
        if xp.any(cond_0_0_1):
            m_0 = utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda m_0: (
                    (m_0) | (xp.full((), 8388608, dtype=xp.uint32, device=device))
                ),
                m_0,
                ...,
                m_0=m_0,
            )

        cond_0_0_1 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0_0_1, ..., r_return=r_return
        )
        cond_0_1_2_3_4_5_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda cond_0_0_1: ~(cond_0_0_1),
            cond_0_1_2_3_4_5_0,
            ...,
            cond_0_0_1=cond_0_0_1,
        )
        if xp.any(cond_0_1_2_3_4_5_0):
            e_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0,
                lambda e_0: (e_0) + (xp.full((), 1, dtype=xp.int32, device=device)),
                e_0,
                ...,
                e_0=e_0,
            )

        cond_0_0_1 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0_0_1, ..., r_return=r_return
        )
        t_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda m_0: xp.astype(utils.count_trailing_zeros_uint32(xp, m_0), xp.int32),
            t_0,
            ...,
            m_0=m_0,
        )
        m_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda m_0, t_0: (m_0) >> (xp.astype(t_0, xp.uint32)),
            m_0,
            ...,
            m_0=m_0,
            t_0=t_0,
        )
        e_0 = utils._apply_where_with_out(
            xp, cond_0, lambda e_0, t_0: (e_0) + (t_0), e_0, ..., e_0=e_0, t_0=t_0
        )
        cond_0_1_2_3_4_5_6_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda y: utils._cast_bool(
                xp, (y) < (xp.full((), 0.0, dtype=xp.float32, device=device))
            ),
            cond_0_1_2_3_4_5_6_0,
            ...,
            y=y,
        )
        if xp.any(cond_0_1_2_3_4_5_6_0):
            ez_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            cond_0_1_2_3_4_5_6_7_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda m_0: utils._cast_bool(
                    xp, (m_0) != (xp.full((), 1, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_0,
                ...,
                m_0=m_0,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_0,
                    lambda: xp.full((), 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_0,
                    ...,
                )

            cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_0,
                ...,
                r_return=r_return,
            )
            cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda f: utils._cast_bool(
                    xp, (f) >= (xp.full((), 0, dtype=xp.int32, device=device))
                ),
                cond_0_1_0,
                ...,
                f=f,
            )
            cond_0_1_2_3_4_5_6_7_8_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_8_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda cond_0_1_0: cond_0_1_0,
                cond_0_1_2_3_4_5_6_7_8_0,
                ...,
                cond_0_1_0=cond_0_1_0,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_0):
                ez_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda e_0, f, n: xp.astype(
                        (
                            xp.astype(
                                xp.where(
                                    utils._cast_bool(
                                        xp,
                                        (e_0)
                                        >= (
                                            xp.full(
                                                (), 0, dtype=xp.int32, device=device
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
                    e_0=e_0,
                    f=f,
                    n=n,
                )

            cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_0,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8_9_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_8_9_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda cond_0_1_0: ~(cond_0_1_0),
                cond_0_1_2_3_4_5_6_7_8_9_0,
                ...,
                cond_0_1_0=cond_0_1_0,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0):
                t_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0,
                    lambda e_0: xp.astype(
                        utils.count_trailing_zeros_uint32(
                            xp, xp.astype(e_0, xp.uint32)
                        ),
                        xp.int32,
                    ),
                    t_0,
                    ...,
                    e_0=e_0,
                )
                cond_0_1_2_3_4_5_6_7_8_9_10_0: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_9_10_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0,
                    lambda f, t_0: utils._cast_bool(xp, (-(f)) > (t_0)),
                    cond_0_1_2_3_4_5_6_7_8_9_10_0,
                    ...,
                    f=f,
                    t_0=t_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_0):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                        lambda: xp.full((), 0, dtype=xp.int32, device=device),
                        out,
                        ...,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7_8_9_10_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                        ...,
                    )

                cond_0_1_2_3_4_5_6_7_8_9_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_6_7_8_9_0,
                    ...,
                    r_return=r_return,
                )
                ez_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0,
                    lambda e_0, f, n: xp.astype(
                        (xp.astype((-(e_0)) >> (-(f)), xp.uint32)) * (n), xp.int32
                    ),
                    ez_0,
                    ...,
                    e_0=e_0,
                    f=f,
                    n=n,
                )

            cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_0,
                ...,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda ez_0: xp.astype(
                    (
                        utils._cast_bool(
                            xp,
                            (xp.full((), -149, dtype=xp.int32, device=device))
                            <= (ez_0),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (ez_0) < (xp.full((), 128, dtype=xp.int32, device=device)),
                        )
                    ),
                    xp.uint32,
                ),
                out,
                ...,
                ez_0=ez_0,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6_0,
                ...,
            )

        cond_0_0_1 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0_0_1, ..., r_return=r_return
        )
        break_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
            (), dtype=xp.bool, device=device
        )
        break_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda: xp.full((), False, dtype=xp.bool, device=device),
            break_0,
            ...,
        )
        while True:
            tmp_0_1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            tmp_0_1 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda f: utils._apply_where_else(
                    xp,
                    cond_0,
                    lambda f: f - 1,
                    lambda f: f,
                    ...,
                    f=(f := utils._assign_pre_increment(xp, f, cond_0)),
                ),
                tmp_0_1,
                ...,
                f=f,
            )
            cond_0_1_2_3_4_5_6_7_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_0_1 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda tmp_0_1: utils._cast_bool(
                    xp, (tmp_0_1) == (xp.full((), 0, dtype=xp.int32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_0_1,
                ...,
                tmp_0_1=tmp_0_1,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_0_1):
                break_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_0_1,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    break_0,
                    ...,
                )
                if xp.all(break_0):
                    break

                cond_0_1_2_3_4_5_6_7_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_0_1,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_0_1,
                    ...,
                )

            cond_0_0_1 = utils._apply_where_with_out(
                xp, cond_0, lambda break_0: ~(break_0), cond_0_0_1, ..., break_0=break_0
            )
            cond_0_1_2_3_4_5_6_7_8_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_8_0_1 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda e_0: utils._cast_bool(
                    xp,
                    ((e_0) & (xp.full((), 1, dtype=xp.int32, device=device)))
                    != (xp.full((), 0, dtype=xp.int32, device=device)),
                ),
                cond_0_1_2_3_4_5_6_7_8_0_1,
                ...,
                e_0=e_0,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1,
                    lambda: xp.full((), 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7_8_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_0_1,
                    ...,
                )
                break_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    break_0,
                    ...,
                )

            cond_0_0_1 = utils._apply_where_with_out(
                xp, cond_0, lambda break_0: ~(break_0), cond_0_0_1, ..., break_0=break_0
            )
            e_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda e_0: (e_0) // (xp.full((), 2, dtype=xp.int32, device=device)),
                e_0,
                ...,
                e_0=e_0,
            )
            dm: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            dm = utils._apply_where_with_out(
                xp, cond_0, lambda m_0: xp.astype(m_0, xp.float32), dm, ..., m_0=m_0
            )
            s: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            s = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda dm: utils.round_ties_away_from_zero_float32(xp, xp.sqrt(dm)),
                s,
                ...,
                dm=dm,
            )
            cond_0_1_2_3_4_5_6_7_8_9_0_1: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_0_1 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda s, dm: utils._cast_bool(xp, ((s) * (s)) != (dm)),
                cond_0_1_2_3_4_5_6_7_8_9_0_1,
                ...,
                s=s,
                dm=dm,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1,
                    lambda: xp.full((), 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7_8_9_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_9_0_1,
                    ...,
                )
                break_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    break_0,
                    ...,
                )

            cond_0_0_1 = utils._apply_where_with_out(
                xp, cond_0, lambda break_0: ~(break_0), cond_0_0_1, ..., break_0=break_0
            )
            m_0 = utils._apply_where_with_out(
                xp, cond_0, lambda s: xp.astype(s, xp.uint32), m_0, ..., s=s
            )
            if xp.all(break_0):
                break

        cond_0_0_1 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0_0_1, ..., r_return=r_return
        )
        cond_0_1_2_3_4_5_6_7_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
            xp.zeros((), dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda m_0: utils._cast_bool(
                xp, (m_0) > (xp.full((), 1, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_0_1_2,
            ...,
            m_0=m_0,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_0_1_2):
            cond_0_1_2_3_4_5_6_7_8_0_1_2: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_0_1_2,
                lambda n: utils._cast_bool(
                    xp, (xp.full((), 15, dtype=xp.uint32, device=device)) < (n)
                ),
                cond_0_1_2_3_4_5_6_7_8_0_1_2,
                ...,
                n=n,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1_2,
                    lambda: xp.full((), 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1_2,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7_8_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1_2,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_0_1_2,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_0_1_2,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_0_1_2,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8_9_0_1_2: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_0_1_2,
                lambda m_0, n: utils._cast_bool(
                    xp,
                    (m_0)
                    > (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut_0),
                            xp.astype(n, xp.uint64),
                        )
                    ),
                ),
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                ...,
                m_0=m_0,
                n=n,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                    lambda: xp.full((), 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7_8_9_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_0_1_2,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_0_1_2,
                ...,
                r_return=r_return,
            )

        cond_0_0_1 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0_0_1, ..., r_return=r_return
        )
        my_0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        my_0 = utils._apply_where_with_out(
            xp, cond_0, lambda m_0: m_0, my_0, ..., m_0=m_0
        )
        n0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        n0 = utils._apply_where_with_out(xp, cond_0, lambda n: n, n0, ..., n=n)
        break_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
            (), dtype=xp.bool, device=device
        )
        break_0_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda: xp.full((), False, dtype=xp.bool, device=device),
            break_0_0,
            ...,
        )
        while True:
            tmp_0_1_0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                (), dtype=xp.uint32, device=device
            )
            tmp_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda n0: utils._apply_where_else(
                    xp,
                    cond_0,
                    lambda n0: n0 + 1,
                    lambda n0: n0,
                    ...,
                    n0=(n0 := utils._assign_pre_decrement(xp, n0, cond_0)),
                ),
                tmp_0_1_0,
                ...,
                n0=n0,
            )
            cond_0_1_2_3_4_5_6_7_8_0_1_2_3: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda tmp_0_1_0: utils._cast_bool(
                    xp, (tmp_0_1_0) <= (xp.full((), 1, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
                ...,
                tmp_0_1_0=tmp_0_1_0,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_0_1_2_3):
                break_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    break_0_0,
                    ...,
                )
                if xp.all(break_0_0):
                    break

                cond_0_1_2_3_4_5_6_7_8_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
                    ...,
                )

            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda break_0_0: ~(break_0_0),
                cond_0_0_1,
                ...,
                break_0_0=break_0_0,
            )
            my_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda my_0, m_0: (my_0) * (m_0),
                my_0,
                ...,
                my_0=my_0,
                m_0=m_0,
            )
            if xp.all(break_0_0):
                break

        cond_0_0_1 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0_0_1, ..., r_return=r_return
        )
        t_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda my_0: (
                (xp.full((), 32, dtype=xp.int32, device=device))
                - (xp.astype(utils.count_leading_zeros_uint32(xp, my_0), xp.int32))
            ),
            t_0,
            ...,
            my_0=my_0,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda e_0, n, t_0: xp.astype(
                (
                    utils._cast_bool(
                        xp,
                        (xp.full((), -149, dtype=xp.int32, device=device))
                        <= ((e_0) * (xp.astype(n, xp.int32))),
                    )
                )
                & (
                    utils._cast_bool(
                        xp,
                        (((e_0) * (xp.astype(n, xp.int32))) + (t_0))
                        <= (xp.full((), 128, dtype=xp.int32, device=device)),
                    )
                ),
                xp.uint32,
            ),
            out,
            ...,
            e_0=e_0,
            n=n,
            t_0=t_0,
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda: xp.full((), True, dtype=xp.bool, device=device),
            r_return,
            ...,
        )
        if xp.all(r_return):
            return out

        cond_0_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda: xp.full((), False, dtype=xp.bool, device=device),
            cond_0_0_1,
            ...,
        )

    sanity: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    sanity = ~(r_return)
    if xp.any(sanity):
        print("not all paths returned", end="")
        raise RuntimeError()

    return out


def pow[Shape: tuple[int, ...], Device: utils.Device](
    x0: utils.ShapedArray[Shape, Device, utils.float32],
    y0: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded power function for binary32 values."""
    xp = utils.array_namespace(x0, y0)  # type: ignore
    (
        x0,
        y0,
    ) = xp.broadcast_arrays(x0, y0)
    shape = x0.shape
    device = x0.device
    out = pow_impl(xp, device, x0, y0)
    return xp.broadcast_to(out, shape)


def pow_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x0: utils.ShapedArray[Shape, Device, utils.float32],
    y0: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x0 = xp.asarray(x0, copy=True)
    y0 = xp.asarray(y0, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    flag: utils.ShapedArray[Shape, Device, utils.floating_exception] = xp.zeros(
        (), dtype=xp.uint8, device=device
    )
    tmp: utils.ShapedArray[Shape, Device, utils.floating_exception] = xp.zeros(
        (), dtype=xp.uint8, device=device
    )
    tmp = get_flag(xp, device)
    flag = tmp
    x: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x = xp.astype(x0, xp.float64)
    y: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    y = xp.astype(y0, xp.float64)
    tx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    tx = x
    ty: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ty = y
    xsgn: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    xsgn = xp.full((), 0, dtype=xp.int32, device=device)
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond_0 = xp.full((), True, dtype=xp.bool, device=device)
    if xp.any(cond_0):
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda tx: utils._cast_bool(
                xp,
                (
                    (utils._view_float64_as_uint64(xp, tx))
                    << (xp.full((), 1, dtype=xp.uint64, device=device))
                )
                == (xp.full((), 9214364837600034816, dtype=xp.uint64, device=device)),
            ),
            cond_0_1,
            ...,
            tx=tx,
        )
        if xp.any(cond_0_1):
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda tx: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, tx))
                        >> (xp.full((), 63, dtype=xp.uint64, device=device))
                    )
                    != (xp.full((), 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_1_2,
                ...,
                tx=tx,
            )
            if xp.any(cond_0_1_2):
                cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda ty: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float64_as_uint64(xp, ty))
                            << (xp.full((), 1, dtype=xp.uint64, device=device))
                        )
                        > (
                            xp.full(
                                (), 18437736874454810624, dtype=xp.uint64, device=device
                            )
                        ),
                    ),
                    cond_0_1_2_3,
                    ...,
                    ty=ty,
                )
                if xp.any(cond_0_1_2_3):
                    out = utils._apply_where_with_out(
                        xp, cond_0_1_2_3, lambda y0: (y0) + (y0), out, ..., y0=y0
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3,
                        ...,
                    )

                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda r_return: ~(r_return),
                    cond_0_1_2,
                    ...,
                    r_return=r_return,
                )
                tmp_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                tmp_0 = utils._apply_where_with_out(
                    xp, cond_0_1_2, lambda y0: isint(xp, device, y0), tmp_0, ..., y0=y0
                )
                cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda tmp_0: utils._cast_bool(
                        xp, (tmp_0) != (xp.full((), 0, dtype=xp.int32, device=device))
                    ),
                    cond_0_1_2_3_4,
                    ...,
                    tmp_0=tmp_0,
                )
                if xp.any(cond_0_1_2_3_4):
                    tmp_0_1: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                        (), dtype=xp.float32, device=device
                    )
                    tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    tmp_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda y0: isodd(xp, device, y0),
                        tmp_0_1_2,
                        ...,
                        y0=y0,
                    )
                    cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda tmp_0_1_2: utils._cast_bool(
                            xp,
                            (tmp_0_1_2)
                            != (xp.full((), 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_2_3_4_5,
                        ...,
                        tmp_0_1_2=tmp_0_1_2,
                    )
                    cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda cond_0_1_2_3_4_5: cond_0_1_2_3_4_5,
                        cond_0_1_2_3_4_5_6,
                        ...,
                        cond_0_1_2_3_4_5=cond_0_1_2_3_4_5,
                    )
                    if xp.any(cond_0_1_2_3_4_5_6):
                        tmp_0_1 = utils._apply_where_with_out(
                            xp, cond_0_1_2_3_4_5_6, lambda x0: x0, tmp_0_1, ..., x0=x0
                        )

                    cond_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda r_return: ~(r_return),
                        cond_0_1_2_3_4,
                        ...,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_4_5_6_7: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda cond_0_1_2_3_4_5: ~(cond_0_1_2_3_4_5),
                        cond_0_1_2_3_4_5_6_7,
                        ...,
                        cond_0_1_2_3_4_5=cond_0_1_2_3_4_5,
                    )
                    if xp.any(cond_0_1_2_3_4_5_6_7):
                        tmp_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7,
                            lambda x0: -(x0),
                            tmp_0_1,
                            ...,
                            x0=x0,
                        )

                    cond_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda r_return: ~(r_return),
                        cond_0_1_2_3_4,
                        ...,
                        r_return=r_return,
                    )
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda tmp_0_1: tmp_0_1,
                        out,
                        ...,
                        tmp_0_1=tmp_0_1,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4,
                        ...,
                    )

                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda r_return: ~(r_return),
                    cond_0_1_2,
                    ...,
                    r_return=r_return,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda x: xp.astype(((x) - (x)) / ((x) - (x)), xp.float32),
                    out,
                    ...,
                    x=x,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2,
                    ...,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            tmp_0_0: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            tmp_0_1_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            tmp_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda y0: is_signalingf(xp, device, y0),
                tmp_0_1_0,
                ...,
                y0=y0,
            )
            cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_0 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda tmp_0_1_0: utils._cast_bool(
                    xp, (tmp_0_1_0) != (xp.full((), 0, dtype=xp.int32, device=device))
                ),
                cond_0_1_2_3_0,
                ...,
                tmp_0_1_0=tmp_0_1_0,
            )
            cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda cond_0_1_2_3_0: cond_0_1_2_3_0,
                cond_0_1_2_3_4_0,
                ...,
                cond_0_1_2_3_0=cond_0_1_2_3_0,
            )
            if xp.any(cond_0_1_2_3_4_0):
                tmp_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda x0, y0: (x0) + (y0),
                    tmp_0_0,
                    ...,
                    x0=x0,
                    y0=y0,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda cond_0_1_2_3_0: ~(cond_0_1_2_3_0),
                cond_0_1_2_3_4_5_0,
                ...,
                cond_0_1_2_3_0=cond_0_1_2_3_0,
            )
            if xp.any(cond_0_1_2_3_4_5_0):
                tmp_0_0 = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_5_0, lambda x0: x0, tmp_0_0, ..., x0=x0
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp, cond_0_1, lambda tmp_0_0: tmp_0_0, out, ..., tmp_0_0=tmp_0_0
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ty: utils._cast_bool(
                xp,
                (
                    (utils._view_float64_as_uint64(xp, ty))
                    << (xp.full((), 1, dtype=xp.uint64, device=device))
                )
                == (xp.full((), 0, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_0,
            ...,
            ty=ty,
        )
        if xp.any(cond_0_1_2_0):
            tmp_0_0_1: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            tmp_0_1_0_1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            tmp_0_1_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda x0: is_signalingf(xp, device, x0),
                tmp_0_1_0_1,
                ...,
                x0=x0,
            )
            cond_0_1_2_3_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda tmp_0_1_0_1: utils._cast_bool(
                    xp, (tmp_0_1_0_1) != (xp.full((), 0, dtype=xp.int32, device=device))
                ),
                cond_0_1_2_3_0_1,
                ...,
                tmp_0_1_0_1=tmp_0_1_0_1,
            )
            cond_0_1_2_3_4_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda cond_0_1_2_3_0_1: cond_0_1_2_3_0_1,
                cond_0_1_2_3_4_0_1,
                ...,
                cond_0_1_2_3_0_1=cond_0_1_2_3_0_1,
            )
            if xp.any(cond_0_1_2_3_4_0_1):
                tmp_0_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0_1,
                    lambda x0, y0: (x0) + (y0),
                    tmp_0_0_1,
                    ...,
                    x0=x0,
                    y0=y0,
                )

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda cond_0_1_2_3_0_1: ~(cond_0_1_2_3_0_1),
                cond_0_1_2_3_4_5_0_1,
                ...,
                cond_0_1_2_3_0_1=cond_0_1_2_3_0_1,
            )
            if xp.any(cond_0_1_2_3_4_5_0_1):
                tmp_0_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1,
                    lambda: xp.full((), 1.0, dtype=xp.float32, device=device),
                    tmp_0_0_1,
                    ...,
                )

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda tmp_0_0_1: tmp_0_0_1,
                out,
                ...,
                tmp_0_0_1=tmp_0_0_1,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_0,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ty: utils._cast_bool(
                xp,
                (utils._view_float64_as_uint64(xp, ty))
                == (xp.full((), 4607182418800017408, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_0_1_2,
            ...,
            ty=ty,
        )
        if xp.any(cond_0_1_2_3_0_1_2):
            tmp_0_0_1_2: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            tmp_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            tmp_0_1_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1_2,
                lambda x0: is_signalingf(xp, device, x0),
                tmp_0_1_0_1_2,
                ...,
                x0=x0,
            )
            cond_0_1_2_3_4_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1_2,
                lambda tmp_0_1_0_1_2: utils._cast_bool(
                    xp,
                    (tmp_0_1_0_1_2) != (xp.full((), 0, dtype=xp.int32, device=device)),
                ),
                cond_0_1_2_3_4_0_1_2,
                ...,
                tmp_0_1_0_1_2=tmp_0_1_0_1_2,
            )
            cond_0_1_2_3_4_5_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1_2,
                lambda cond_0_1_2_3_4_0_1_2: cond_0_1_2_3_4_0_1_2,
                cond_0_1_2_3_4_5_0_1_2,
                ...,
                cond_0_1_2_3_4_0_1_2=cond_0_1_2_3_4_0_1_2,
            )
            if xp.any(cond_0_1_2_3_4_5_0_1_2):
                tmp_0_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1_2,
                    lambda x0, y0: (x0) + (y0),
                    tmp_0_0_1_2,
                    ...,
                    x0=x0,
                    y0=y0,
                )

            cond_0_1_2_3_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1_2,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_0_1_2,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1_2,
                lambda cond_0_1_2_3_4_0_1_2: ~(cond_0_1_2_3_4_0_1_2),
                cond_0_1_2_3_4_5_6_0,
                ...,
                cond_0_1_2_3_4_0_1_2=cond_0_1_2_3_4_0_1_2,
            )
            if xp.any(cond_0_1_2_3_4_5_6_0):
                tmp_0_0_1_2 = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_5_6_0, lambda x0: x0, tmp_0_0_1_2, ..., x0=x0
                )

            cond_0_1_2_3_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1_2,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_0_1_2,
                ...,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1_2,
                lambda tmp_0_0_1_2: tmp_0_0_1_2,
                out,
                ...,
                tmp_0_0_1_2=tmp_0_0_1_2,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1_2,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1_2,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_3_0_1_2,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ty: utils._cast_bool(
                xp,
                (
                    (utils._view_float64_as_uint64(xp, ty))
                    << (xp.full((), 1, dtype=xp.uint64, device=device))
                )
                >= (xp.full((), 18437736874454810624, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4_0_1_2_3,
            ...,
            ty=ty,
        )
        if xp.any(cond_0_1_2_3_4_0_1_2_3):
            cond_0_1_2_3_4_5_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2_3,
                lambda tx: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, tx))
                        << (xp.full((), 1, dtype=xp.uint64, device=device))
                    )
                    > (
                        xp.full(
                            (), 18437736874454810624, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1_2_3_4_5_0_1_2_3,
                ...,
                tx=tx,
            )
            if xp.any(cond_0_1_2_3_4_5_0_1_2_3):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1_2_3,
                    lambda x0, y0: (x0) + (y0),
                    out,
                    ...,
                    x0=x0,
                    y0=y0,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1_2_3,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0_1_2_3,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_0_1_2_3,
                    ...,
                )

            cond_0_1_2_3_4_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2_3,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_0_1_2_3,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2_3,
                lambda ty: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, ty))
                        << (xp.full((), 1, dtype=xp.uint64, device=device))
                    )
                    == (
                        xp.full(
                            (), 18437736874454810624, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1_2_3_4_5_6_0_1,
                ...,
                ty=ty,
            )
            if xp.any(cond_0_1_2_3_4_5_6_0_1):
                cond_0_1_2_3_4_5_6_7_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6_7_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda tx, ty: utils._cast_bool(
                        xp,
                        (
                            (
                                xp.astype(
                                    utils._cast_bool(
                                        xp,
                                        (
                                            (utils._view_float64_as_uint64(xp, tx))
                                            << (
                                                xp.full(
                                                    (),
                                                    1,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                        < (
                                            xp.full(
                                                (),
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
                                (utils._view_float64_as_uint64(xp, ty))
                                >> (xp.full((), 63, dtype=xp.uint64, device=device))
                            )
                        )
                        != (xp.full((), 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1_2_3_4_5_6_7_0,
                    ...,
                    tx=tx,
                    ty=ty,
                )
                cond_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda cond_0_1_2_3_4_5_6_7_0: cond_0_1_2_3_4_5_6_7_0,
                    cond_0_1_2_3_4_5_6_7_8,
                    ...,
                    cond_0_1_2_3_4_5_6_7_0=cond_0_1_2_3_4_5_6_7_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8,
                        lambda: xp.full((), 0.0, dtype=xp.float32, device=device),
                        out,
                        ...,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6_7_8,
                        ...,
                    )

                cond_0_1_2_3_4_5_6_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_6_0_1,
                    ...,
                    r_return=r_return,
                )
                cond_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda cond_0_1_2_3_4_5_6_7_0: ~(cond_0_1_2_3_4_5_6_7_0),
                    cond_0_1_2_3_4_5_6_7_8_9,
                    ...,
                    cond_0_1_2_3_4_5_6_7_0=cond_0_1_2_3_4_5_6_7_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8_9):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9,
                        lambda: xp.full(
                            (), float("inf"), dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6_7_8_9,
                        ...,
                    )

                cond_0_1_2_3_4_5_6_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_6_0_1,
                    ...,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2_3,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_0_1_2_3,
                ...,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2_3,
                lambda x0, y0: (x0) + (y0),
                out,
                ...,
                x0=x0,
                y0=y0,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2_3,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1_2_3,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_0_1_2_3,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_5_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
            xp.zeros((), dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_0_1_2_3_4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda tx: utils._cast_bool(
                xp,
                (utils._view_float64_as_uint64(xp, tx))
                >= (xp.full((), 9218868437227405312, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4_5_0_1_2_3_4,
            ...,
            tx=tx,
        )
        if xp.any(cond_0_1_2_3_4_5_0_1_2_3_4):
            cond_0_1_2_3_4_5_6_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0_1_2_3_4,
                lambda tx: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, tx))
                        << (xp.full((), 1, dtype=xp.uint64, device=device))
                    )
                    == (
                        xp.full(
                            (), 18437736874454810624, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1_2_3_4_5_6_0_1_2,
                ...,
                tx=tx,
            )
            if xp.any(cond_0_1_2_3_4_5_6_0_1_2):
                tmp_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                tmp_0_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2,
                    lambda y0: isodd(xp, device, y0),
                    tmp_0_0_1_2_3,
                    ...,
                    y0=y0,
                )
                cond_0_1_2_3_4_5_6_7_0_1: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2,
                    lambda tmp_0_0_1_2_3: utils._cast_bool(
                        xp,
                        (tmp_0_0_1_2_3)
                        == (xp.full((), 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1_2_3_4_5_6_7_0_1,
                    ...,
                    tmp_0_0_1_2_3=tmp_0_0_1_2_3,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_0_1):
                    x0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda x0: xp.abs(x0),
                        x0,
                        ...,
                        x0=x0,
                    )

                cond_0_1_2_3_4_5_6_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_6_0_1_2,
                    ...,
                    r_return=r_return,
                )
                cond_0_1_2_3_4_5_6_7_8_0: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2,
                    lambda ty: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float64_as_uint64(xp, ty))
                            >> (xp.full((), 63, dtype=xp.uint64, device=device))
                        )
                        != (xp.full((), 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1_2_3_4_5_6_7_8_0,
                    ...,
                    ty=ty,
                )
                cond_0_1_2_3_4_5_6_7_8_9_0: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_9_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2,
                    lambda cond_0_1_2_3_4_5_6_7_8_0: cond_0_1_2_3_4_5_6_7_8_0,
                    cond_0_1_2_3_4_5_6_7_8_9_0,
                    ...,
                    cond_0_1_2_3_4_5_6_7_8_0=cond_0_1_2_3_4_5_6_7_8_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_0,
                        lambda x0: (
                            (xp.full((), 1.0, dtype=xp.float32, device=device)) / (x0)
                        ),
                        out,
                        ...,
                        x0=x0,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_0,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7_8_9_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_0,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6_7_8_9_0,
                        ...,
                    )

                cond_0_1_2_3_4_5_6_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_6_0_1_2,
                    ...,
                    r_return=r_return,
                )
                cond_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2,
                    lambda cond_0_1_2_3_4_5_6_7_8_0: ~(cond_0_1_2_3_4_5_6_7_8_0),
                    cond_0_1_2_3_4_5_6_7_8_9_10,
                    ...,
                    cond_0_1_2_3_4_5_6_7_8_0=cond_0_1_2_3_4_5_6_7_8_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10):
                    out = utils._apply_where_with_out(
                        xp, cond_0_1_2_3_4_5_6_7_8_9_10, lambda x0: x0, out, ..., x0=x0
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6_7_8_9_10,
                        ...,
                    )

                cond_0_1_2_3_4_5_6_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1_2,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_6_0_1_2,
                    ...,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0_1_2_3_4,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_0_1_2_3_4,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0_1_2_3_4,
                lambda tx: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, tx))
                        << (xp.full((), 1, dtype=xp.uint64, device=device))
                    )
                    > (
                        xp.full(
                            (), 18437736874454810624, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1_2_3_4_5_6_7_0_1_2,
                ...,
                tx=tx,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_0_1_2,
                    lambda x0: (x0) + (x0),
                    out,
                    ...,
                    x0=x0,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_0_1_2,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_0_1_2,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_0_1_2,
                    ...,
                )

            cond_0_1_2_3_4_5_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0_1_2_3_4,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_0_1_2_3_4,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_8_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0_1_2_3_4,
                lambda tx: utils._cast_bool(
                    xp,
                    (utils._view_float64_as_uint64(xp, tx))
                    > (
                        xp.full((), 9218868437227405312, dtype=xp.uint64, device=device)
                    ),
                ),
                cond_0_1_2_3_4_5_6_7_8_0_1,
                ...,
                tx=tx,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_0_1):
                xsgn = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1,
                    lambda: xp.full((), 1, dtype=xp.int32, device=device),
                    xsgn,
                    ...,
                )
                tmp_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.int32] = (
                    xp.zeros((), dtype=xp.int32, device=device)
                )
                tmp_0_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1,
                    lambda y0: isint(xp, device, y0),
                    tmp_0_0_1_2_3_4,
                    ...,
                    y0=y0,
                )
                tmp_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                tmp_0_1_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1,
                    lambda x: utils._cast_bool(
                        xp, (x) != (xp.full((), 0.0, dtype=xp.float64, device=device))
                    ),
                    tmp_0_1_0_1_2_3,
                    ...,
                    x=x,
                )
                cond_0_1_2_3_4_5_6_7_8_9_0_1: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_9_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1,
                    lambda tmp_0_0_1_2_3_4, tmp_0_1_0_1_2_3: (
                        (
                            utils._cast_bool(
                                xp,
                                (tmp_0_0_1_2_3_4)
                                == (xp.full((), 0, dtype=xp.int32, device=device)),
                            )
                        )
                        & (tmp_0_1_0_1_2_3)
                    ),
                    cond_0_1_2_3_4_5_6_7_8_9_0_1,
                    ...,
                    tmp_0_0_1_2_3_4=tmp_0_0_1_2_3_4,
                    tmp_0_1_0_1_2_3=tmp_0_1_0_1_2_3,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0_1):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_0_1,
                        lambda x: xp.astype(((x) - (x)) / ((x) - (x)), xp.float32),
                        out,
                        ...,
                        x=x,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_0_1,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7_8_9_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_0_1,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6_7_8_9_0_1,
                        ...,
                    )

                cond_0_1_2_3_4_5_6_7_8_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_6_7_8_0_1,
                    ...,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0_1_2_3_4,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_0_1_2_3_4,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_5_6_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
            xp.zeros((), dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda tx: utils._cast_bool(
                xp,
                (
                    (utils._view_float64_as_uint64(xp, tx))
                    << (xp.full((), 1, dtype=xp.uint64, device=device))
                )
                == (xp.full((), 0, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4_5_6_0_1_2_3,
            ...,
            tx=tx,
        )
        if xp.any(cond_0_1_2_3_4_5_6_0_1_2_3):
            cond_0_1_2_3_4_5_6_7_0_1_2_3: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0_1_2_3,
                lambda ty: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, ty))
                        >> (xp.full((), 63, dtype=xp.uint64, device=device))
                    )
                    != (xp.full((), 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_1_2_3_4_5_6_7_0_1_2_3,
                ...,
                ty=ty,
            )
            cond_0_1_2_3_4_5_6_7_8_0_1_2: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0_1_2_3,
                lambda cond_0_1_2_3_4_5_6_7_0_1_2_3: cond_0_1_2_3_4_5_6_7_0_1_2_3,
                cond_0_1_2_3_4_5_6_7_8_0_1_2,
                ...,
                cond_0_1_2_3_4_5_6_7_0_1_2_3=cond_0_1_2_3_4_5_6_7_0_1_2_3,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_0_1_2):
                tmp_0_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.int32] = (
                    xp.zeros((), dtype=xp.int32, device=device)
                )
                tmp_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1_2,
                    lambda y0: isodd(xp, device, y0),
                    tmp_0_0_1_2_3_4_5,
                    ...,
                    y0=y0,
                )
                cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1_2,
                    lambda tmp_0_0_1_2_3_4_5: utils._cast_bool(
                        xp,
                        (tmp_0_0_1_2_3_4_5)
                        != (xp.full((), 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_0,
                    ...,
                    tmp_0_0_1_2_3_4_5=tmp_0_0_1_2_3_4_5,
                )
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1_2,
                    lambda cond_0_0: cond_0_0,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                    ...,
                    cond_0_0=cond_0_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0_1_2):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                        lambda x0: (
                            (xp.full((), 1.0, dtype=xp.float32, device=device))
                            / (
                                xp.copysign(
                                    xp.full((), 0.0, dtype=xp.float32, device=device),
                                    x0,
                                )
                            )
                        ),
                        out,
                        ...,
                        x0=x0,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6_7_8_9_0_1_2,
                        ...,
                    )

                cond_0_1_2_3_4_5_6_7_8_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1_2,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_6_7_8_0_1_2,
                    ...,
                    r_return=r_return,
                )
                cond_0_1_2_3_4_5_6_7_8_9_10_0: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_9_10_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1_2,
                    lambda cond_0_0: ~(cond_0_0),
                    cond_0_1_2_3_4_5_6_7_8_9_10_0,
                    ...,
                    cond_0_0=cond_0_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_0):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                        lambda: xp.full(
                            (), float("inf"), dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7_8_9_10_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                        ...,
                    )

                cond_0_1_2_3_4_5_6_7_8_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0_1_2,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_6_7_8_0_1_2,
                    ...,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5_6_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0_1_2_3,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_0_1_2_3,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0_1_2_3,
                lambda cond_0_1_2_3_4_5_6_7_0_1_2_3: ~(cond_0_1_2_3_4_5_6_7_0_1_2_3),
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3,
                ...,
                cond_0_1_2_3_4_5_6_7_0_1_2_3=cond_0_1_2_3_4_5_6_7_0_1_2_3,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3):
                tmp_0_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.int32] = (
                    xp.zeros((), dtype=xp.int32, device=device)
                )
                tmp_0_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3,
                    lambda y0: isodd(xp, device, y0),
                    tmp_0_0_1_2_3_4_5_6,
                    ...,
                    y0=y0,
                )
                cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3,
                    lambda tmp_0_0_1_2_3_4_5_6: utils._cast_bool(
                        xp,
                        (tmp_0_0_1_2_3_4_5_6)
                        != (xp.full((), 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_0_0,
                    ...,
                    tmp_0_0_1_2_3_4_5_6=tmp_0_0_1_2_3_4_5_6,
                )
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3,
                    lambda cond_0_0_0: cond_0_0_0,
                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                    ...,
                    cond_0_0_0=cond_0_0_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_0_1):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                        lambda x0: (
                            (
                                xp.copysign(
                                    xp.full((), 1.0, dtype=xp.float32, device=device),
                                    x0,
                                )
                            )
                            * (xp.full((), 0.0, dtype=xp.float32, device=device))
                        ),
                        out,
                        ...,
                        x0=x0,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                        ...,
                    )

                cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3,
                    ...,
                    r_return=r_return,
                )
                cond_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3,
                    lambda cond_0_0_0: ~(cond_0_0_0),
                    cond_0_1_2_3_4_5_6_7_8_9_10_11,
                    ...,
                    cond_0_0_0=cond_0_0_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        lambda: xp.full((), 0.0, dtype=xp.float32, device=device),
                        out,
                        ...,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        ...,
                    )

                cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3,
                    ...,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5_6_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_0_1_2_3,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_0_1_2_3,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        m: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        m = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda tx: (
                (utils._view_float64_as_uint64(xp, tx))
                & (xp.full((), 4503599627370495, dtype=xp.uint64, device=device))
            ),
            m,
            ...,
            tx=tx,
        )
        e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        e = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda tx: xp.astype(
                (
                    (
                        (utils._view_float64_as_uint64(xp, tx))
                        >> (xp.full((), 52, dtype=xp.uint64, device=device))
                    )
                    & (xp.full((), 2047, dtype=xp.uint64, device=device))
                )
                - (xp.full((), 1023, dtype=xp.uint64, device=device)),
                xp.int32,
            ),
            e,
            ...,
            tx=tx,
        )
        j: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        j = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda m: xp.astype(
                ((m) + (xp.full((), 70368744177664, dtype=xp.uint64, device=device)))
                >> (xp.full((), 47, dtype=xp.uint64, device=device)),
                xp.int32,
            ),
            j,
            ...,
            m=m,
        )
        k: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        k = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda j: xp.astype(
                utils._cast_bool(
                    xp, (j) > (xp.full((), 13, dtype=xp.int32, device=device))
                ),
                xp.uint32,
            ),
            k,
            ...,
            j=j,
        )
        e = utils._apply_where_with_out(
            xp, cond_0, lambda e, k: (e) + (k), e, ..., e=e, k=k
        )
        xd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        xd = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda m: utils._view_uint64_as_float64(
                xp,
                (m)
                | (xp.full((), 4607182418800017408, dtype=xp.uint64, device=device)),
            ),
            xd,
            ...,
            m=m,
        )
        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda xd, j: utils.mul_add_float64(
                xp,
                xd,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (xp.full((), 64, dtype=xp.uint64, device=device))
                    + (xp.astype(j, xp.uint64)),
                ),
                xp.full((), -1.0, dtype=xp.float64, device=device),
            ),
            z,
            ...,
            xd=xd,
            j=j,
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(xp, cond_0, lambda z: (z) * (z), z2, ..., z=z)
        z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z4 = utils._apply_where_with_out(
            xp, cond_0, lambda z2: (z2) * (z2), z4, ..., z2=z2
        )
        c6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c6 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z: (
                (xp.full((), 0.20617758474822143, dtype=xp.float64, device=device))
                + (
                    (z)
                    * (
                        xp.full(
                            (), -0.1804151705675918, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            c6,
            ...,
            z=z,
        )
        c4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z: (
                (xp.full((), 0.28853899623008594, dtype=xp.float64, device=device))
                + (
                    (z)
                    * (
                        xp.full(
                            (), -0.24044915938489397, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            c4,
            ...,
            z=z,
        )
        c2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z: (
                (xp.full((), 0.4808983469635712, dtype=xp.float64, device=device))
                + (
                    (z)
                    * (
                        xp.full(
                            (), -0.36067376022317404, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            c2,
            ...,
            z=z,
        )
        c0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        c0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z: (
                (xp.full((), 1.4426950408889634, dtype=xp.float64, device=device))
                + (
                    (z)
                    * (
                        xp.full(
                            (), -0.7213475204444817, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            c0,
            ...,
            z=z,
        )
        c0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda c0, z2, c2: (c0) + ((z2) * (c2)),
            c0,
            ...,
            c0=c0,
            z2=z2,
            c2=c2,
        )
        c4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda c4, z2, c6: (c4) + ((z2) * (c6)),
            c4,
            ...,
            c4=c4,
            z2=z2,
            c6=c6,
        )
        c0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda c0, z4, c4: (c0) + ((z4) * (c4)),
            c0,
            ...,
            c0=c0,
            z4=z4,
            c4=c4,
        )
        l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        l = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z, c0, j: (
                ((z) * (c0))
                - (
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (
                            (xp.full((), 97, dtype=xp.uint64, device=device))
                            + (
                                (xp.astype(j, xp.uint64))
                                * (xp.full((), 2, dtype=xp.uint64, device=device))
                            )
                        )
                        + (xp.full((), 1, dtype=xp.uint64, device=device)),
                    )
                )
            ),
            l,
            ...,
            z=z,
            c0=c0,
            j=j,
        )
        y = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda y: (y) * (xp.full((), 16.0, dtype=xp.float64, device=device)),
            y,
            ...,
            y=y,
        )
        zt: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        zt = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda e, j, y: (
                (
                    (xp.astype(e, xp.float64))
                    - (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (xp.full((), 97, dtype=xp.uint64, device=device))
                            + (
                                (xp.astype(j, xp.uint64))
                                * (xp.full((), 2, dtype=xp.uint64, device=device))
                            ),
                        )
                    )
                )
                * (y)
            ),
            zt,
            ...,
            e=e,
            j=j,
            y=y,
        )
        z = utils._apply_where_with_out(
            xp, cond_0, lambda l, y, zt: ((l) * (y)) + (zt), z, ..., l=l, y=y, zt=zt
        )
        cond_0_1_2_3_4_5_6_7_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
            xp.zeros((), dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_0_1_2_3_4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z: utils._cast_bool(
                xp, (z) > (xp.full((), 2048.0, dtype=xp.float64, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
            ...,
            z=z,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_0_1_2_3_4):
            tmp_0_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.int32] = (
                xp.zeros((), dtype=xp.int32, device=device)
            )
            tmp_0_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                lambda y0: isodd(xp, device, y0),
                tmp_0_0_1_2_3_4_5_6_7,
                ...,
                y0=y0,
            )
            cond_0_1_2_3_4_5_6_7_8_0_1_2_3: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                lambda tmp_0_0_1_2_3_4_5_6_7: utils._cast_bool(
                    xp,
                    (tmp_0_0_1_2_3_4_5_6_7)
                    != (xp.full((), 0, dtype=xp.int32, device=device)),
                ),
                cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
                ...,
                tmp_0_0_1_2_3_4_5_6_7=tmp_0_0_1_2_3_4_5_6_7,
            )
            cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                lambda cond_0_1_2_3_4_5_6_7_8_0_1_2_3: cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                ...,
                cond_0_1_2_3_4_5_6_7_8_0_1_2_3=cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda x0: (
                        (
                            xp.copysign(
                                xp.full(
                                    (), 1.7014118e38, dtype=xp.float32, device=device
                                ),
                                x0,
                            )
                        )
                        * (xp.full((), 1.7014118e38, dtype=xp.float32, device=device))
                    ),
                    out,
                    ...,
                    x0=x0,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                lambda cond_0_1_2_3_4_5_6_7_8_0_1_2_3: (
                    ~(cond_0_1_2_3_4_5_6_7_8_0_1_2_3)
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                ...,
                cond_0_1_2_3_4_5_6_7_8_0_1_2_3=cond_0_1_2_3_4_5_6_7_8_0_1_2_3,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                    lambda: xp.full((), float("inf"), dtype=xp.float32, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_0_1_2_3_4,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4: utils.ShapedArray[
            Shape, Device, utils.bool
        ] = xp.zeros((), dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z: utils._cast_bool(
                xp, (z) < (xp.full((), -2400.0, dtype=xp.float64, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4,
            ...,
            z=z,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4):
            tmp_0_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.int32] = (
                xp.zeros((), dtype=xp.int32, device=device)
            )
            tmp_0_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4,
                lambda y0: isodd(xp, device, y0),
                tmp_0_0_1_2_3_4_5_6_7_8,
                ...,
                y0=y0,
            )
            cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4,
                lambda tmp_0_0_1_2_3_4_5_6_7_8: utils._cast_bool(
                    xp,
                    (tmp_0_0_1_2_3_4_5_6_7_8)
                    != (xp.full((), 0, dtype=xp.int32, device=device)),
                ),
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5,
                ...,
                tmp_0_0_1_2_3_4_5_6_7_8=tmp_0_0_1_2_3_4_5_6_7_8,
            )
            cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4,
                lambda cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5: (
                    cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3,
                ...,
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5=cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3,
                    lambda x0: (
                        (
                            xp.copysign(
                                xp.full(
                                    (), 1.1754944e-38, dtype=xp.float32, device=device
                                ),
                                x0,
                            )
                        )
                        * (xp.full((), 1.1754944e-38, dtype=xp.float32, device=device))
                    ),
                    out,
                    ...,
                    x0=x0,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8_9_10_11_0: utils.ShapedArray[
                Shape, Device, utils.bool
            ] = xp.zeros((), dtype=xp.bool, device=device)
            cond_0_1_2_3_4_5_6_7_8_9_10_11_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4,
                lambda cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5: (
                    ~(cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5)
                ),
                cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                ...,
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5=cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                    lambda: xp.full((), 0.0, dtype=xp.float32, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_7_8_9_10_11_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                    ...,
                )

            cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_0_1_2_3_4,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5_6: utils.ShapedArray[
            Shape, Device, utils.bool
        ] = xp.zeros((), dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5_6 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z: utils._cast_bool(
                xp,
                (xp.abs(z))
                < (xp.full((), 1.4901161193847656e-8, dtype=xp.float64, device=device)),
            ),
            cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5_6,
            ...,
            z=z,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5_6):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5_6,
                lambda z: xp.astype(
                    (xp.full((), 1.0, dtype=xp.float64, device=device)) + (z),
                    xp.float32,
                ),
                out,
                ...,
                z=z,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5_6,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5_6,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6_7_8_9_0_1_2_3_4_5_6,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        ia: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        ia = utils._apply_where_with_out(
            xp, cond_0, lambda z: xp.floor(z), ia, ..., z=z
        )
        h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda l, y, zt, ia: utils.mul_add_float64(xp, l, y, (zt) - (ia)),
            h,
            ...,
            l=l,
            y=y,
            zt=zt,
            ia=ia,
        )
        il: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        il = utils._apply_where_with_out(
            xp, cond_0, lambda ia: xp.astype(ia, xp.int64), il, ..., ia=ia
        )
        jl: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        jl = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda il: (il) & (xp.full((), 15, dtype=xp.int64, device=device)),
            jl,
            ...,
            il=il,
        )
        el: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        el = utils._apply_where_with_out(
            xp, cond_0, lambda il, jl: (il) - (jl), el, ..., il=il, jl=jl
        )
        el = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda el: (el) >> (xp.full((), 4, dtype=xp.int64, device=device)),
            el,
            ...,
            el=el,
        )
        s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        s = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda jl: utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (xp.full((), 163, dtype=xp.uint64, device=device))
                + (xp.astype(jl, xp.uint64)),
            ),
            s,
            ...,
            jl=jl,
        )
        su: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        su = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda el: utils._view_uint64_as_float64(
                xp,
                xp.astype(
                    ((el) + (xp.full((), 1023, dtype=xp.int64, device=device)))
                    << (xp.full((), 52, dtype=xp.int64, device=device)),
                    xp.uint64,
                ),
            ),
            su,
            ...,
            el=el,
        )
        s = utils._apply_where_with_out(
            xp, cond_0, lambda s, su: (s) * (su), s, ..., s=s, su=su
        )
        h2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h2 = utils._apply_where_with_out(xp, cond_0, lambda h: (h) * (h), h2, ..., h=h)
        c0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda h: (
                (xp.full((), 0.043321698784995886, dtype=xp.float64, device=device))
                + (
                    (h)
                    * (
                        xp.full(
                            (), 0.0009383847928200837, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            c0,
            ...,
            h=h,
        )
        c2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda h: (
                (xp.full((), 1.3550807712983854e-5, dtype=xp.float64, device=device))
                + (
                    (h)
                    * (
                        xp.full(
                            (), 1.4676119301623784e-7, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            c2,
            ...,
            h=h,
        )
        c4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda h: (
                (xp.full((), 1.271309415715539e-9, dtype=xp.float64, device=device))
                + (
                    (h)
                    * (
                        xp.full(
                            (), 9.382438953978075e-12, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            c4,
            ...,
            h=h,
        )
        c0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda c0, h2, c2, c4: (c0) + ((h2) * ((c2) + ((h2) * (c4)))),
            c0,
            ...,
            c0=c0,
            h2=h2,
            c2=c2,
            c4=c4,
        )
        w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        w = utils._apply_where_with_out(
            xp, cond_0, lambda s, h: (s) * (h), w, ..., s=s, h=h
        )
        rr: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        rr = utils._apply_where_with_out(
            xp, cond_0, lambda s, w, c0: (s) + ((w) * (c0)), rr, ..., s=s, w=w, c0=c0
        )
        cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3_4: utils.ShapedArray[
            Shape, Device, utils.bool
        ] = xp.zeros((), dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3_4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda rr: utils._cast_bool(
                xp,
                (
                    (
                        (utils._view_float64_as_uint64(xp, rr))
                        + (xp.full((), 468, dtype=xp.uint64, device=device))
                    )
                    & (xp.full((), 268435455, dtype=xp.uint64, device=device))
                )
                <= (xp.full((), 936, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3_4,
            ...,
            rr=rr,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3_4):
            tmp_0_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                Shape, Device, utils.float32
            ] = xp.zeros((), dtype=xp.float32, device=device)
            tmp_0_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3_4,
                lambda x0: x0,
                tmp_0_0_1_2_3_4_5_6_7_8_9,
                ...,
                x0=x0,
            )
            tmp_0_1_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float32] = (
                xp.zeros((), dtype=xp.float32, device=device)
            )
            tmp_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3_4,
                lambda y0: y0,
                tmp_0_1_0_1_2_3_4,
                ...,
                y0=y0,
            )
            tmp_0_1_2_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            tmp_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3_4,
                lambda x0, y0: is_exact(xp, device, x0, y0),
                tmp_0_1_2_0,
                ...,
                x0=x0,
                y0=y0,
            )
            tmp_0_1_2_3: utils.ShapedArray[Shape, Device, utils.floating_exception] = (
                xp.zeros((), dtype=xp.uint8, device=device)
            )
            tmp_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3_4,
                lambda flag: flag,
                tmp_0_1_2_3,
                ...,
                flag=flag,
            )
            tmp_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            tmp_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3_4,
                lambda tmp_0_0_1_2_3_4_5_6_7_8_9, tmp_0_1_0_1_2_3_4, tmp_0_1_2_0, tmp_0_1_2_3: (
                    as_powf_accurate2(
                        xp,
                        device,
                        tmp_0_0_1_2_3_4_5_6_7_8_9,
                        tmp_0_1_0_1_2_3_4,
                        tmp_0_1_2_0,
                        tmp_0_1_2_3,
                    )
                ),
                tmp_0_1_2_3_4,
                ...,
                tmp_0_0_1_2_3_4_5_6_7_8_9=tmp_0_0_1_2_3_4_5_6_7_8_9,
                tmp_0_1_0_1_2_3_4=tmp_0_1_0_1_2_3_4,
                tmp_0_1_2_0=tmp_0_1_2_0,
                tmp_0_1_2_3=tmp_0_1_2_3,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3_4,
                lambda tmp_0_1_2_3_4: tmp_0_1_2_3_4,
                out,
                ...,
                tmp_0_1_2_3_4=tmp_0_1_2_3_4,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3_4,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3_4,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6_7_8_9_10_0_1_2_3_4,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        tmp_0_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[Shape, Device, utils.bool] = (
            xp.zeros((), dtype=xp.bool, device=device)
        )
        tmp_0_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda xsgn: utils._cast_bool(
                xp, (xsgn) != (xp.full((), 0, dtype=xp.int32, device=device))
            ),
            tmp_0_0_1_2_3_4_5_6_7_8_9_10,
            ...,
            xsgn=xsgn,
        )
        tmp_0_1_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        tmp_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda y0: isodd(xp, device, y0),
            tmp_0_1_0_1_2_3_4_5,
            ...,
            y0=y0,
        )
        cond_0_1_2_3_4_5_6_7_8_9_10_11_0_1: utils.ShapedArray[
            Shape, Device, utils.bool
        ] = xp.zeros((), dtype=xp.bool, device=device)
        cond_0_1_2_3_4_5_6_7_8_9_10_11_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda tmp_0_0_1_2_3_4_5_6_7_8_9_10, tmp_0_1_0_1_2_3_4_5: (
                (tmp_0_0_1_2_3_4_5_6_7_8_9_10)
                & (
                    utils._cast_bool(
                        xp,
                        (tmp_0_1_0_1_2_3_4_5)
                        != (xp.full((), 0, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4_5_6_7_8_9_10_11_0_1,
            ...,
            tmp_0_0_1_2_3_4_5_6_7_8_9_10=tmp_0_0_1_2_3_4_5_6_7_8_9_10,
            tmp_0_1_0_1_2_3_4_5=tmp_0_1_0_1_2_3_4_5,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_0_1):
            rr = utils._apply_where_with_out(
                xp, cond_0_1_2_3_4_5_6_7_8_9_10_11_0_1, lambda rr: -(rr), rr, ..., rr=rr
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        res = utils._apply_where_with_out(
            xp, cond_0, lambda rr: xp.astype(rr, xp.float32), res, ..., rr=rr
        )
        out = utils._apply_where_with_out(
            xp, cond_0, lambda res: res, out, ..., res=res
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda: xp.full((), True, dtype=xp.bool, device=device),
            r_return,
            ...,
        )
        if xp.all(r_return):
            return out

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda: xp.full((), False, dtype=xp.bool, device=device),
            cond_0,
            ...,
        )

    sanity: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    sanity = ~(r_return)
    if xp.any(sanity):
        print("not all paths returned", end="")
        raise RuntimeError()

    return out
