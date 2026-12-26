# Correctly-rounded half revolution arctangent function of two binary16 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/atan2pi/atan2pif16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

clut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[80]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0.0, dtype=xp.float64, device=device),
            xp.full((), 0.5, dtype=xp.float64, device=device),
            xp.full((), 1.0, dtype=xp.float64, device=device),
            xp.full((), 0.5, dtype=xp.float64, device=device),
            xp.full((), -0.0, dtype=xp.float64, device=device),
            xp.full((), -0.5, dtype=xp.float64, device=device),
            xp.full((), -1.0, dtype=xp.float64, device=device),
            xp.full((), -0.5, dtype=xp.float64, device=device),
            xp.full((), 0.0, dtype=xp.float64, device=device),
            xp.full((), 1.0, dtype=xp.float64, device=device),
            xp.full((), 1.0, dtype=xp.float64, device=device),
            xp.full((), -1.0, dtype=xp.float64, device=device),
            xp.full((), 0.25, dtype=xp.float64, device=device),
            xp.full((), 0.75, dtype=xp.float64, device=device),
            xp.full((), -0.25, dtype=xp.float64, device=device),
            xp.full((), -0.75, dtype=xp.float64, device=device),
            xp.full((), 0.3183098861837907, dtype=xp.float64, device=device),
            xp.full((), -1.9678676678365386e-17, dtype=xp.float64, device=device),
            xp.full((), -0.1061032953945969, dtype=xp.float64, device=device),
            xp.full((), 6.559565574705387e-18, dtype=xp.float64, device=device),
            xp.full((), 0.06366197723675814, dtype=xp.float64, device=device),
            xp.full((), -1.1625142324443452e-18, dtype=xp.float64, device=device),
            xp.full((), -0.04547284088339867, dtype=xp.float64, device=device),
            xp.full((), 1.6330933027767818e-19, dtype=xp.float64, device=device),
            xp.full((), 0.035367765131532274, dtype=xp.float64, device=device),
            xp.full((), -9.869723873189076e-19, dtype=xp.float64, device=device),
            xp.full((), -0.02893726238034349, dtype=xp.float64, device=device),
            xp.full((), -9.662744851500827e-20, dtype=xp.float64, device=device),
            xp.full((), 0.024485375860256887, dtype=xp.float64, device=device),
            xp.full((), -1.149537084009613e-18, dtype=xp.float64, device=device),
            xp.full((), -0.02122065907814378, dtype=xp.float64, device=device),
            xp.full((), 1.7059737274086658e-18, dtype=xp.float64, device=device),
            xp.full((), 0.018724110938995286, dtype=xp.float64, device=device),
            xp.full((), 8.81510938898954e-19, dtype=xp.float64, device=device),
            xp.full((), -0.016753151736008654, dtype=xp.float64, device=device),
            xp.full((), -1.3202448604516062e-18, dtype=xp.float64, device=device),
            xp.full((), 0.015157611897126696, dtype=xp.float64, device=device),
            xp.full((), 6.75954372683546e-19, dtype=xp.float64, device=device),
            xp.full((), -0.01383954589266639, dtype=xp.float64, device=device),
            xp.full((), 8.078526646412535e-19, dtype=xp.float64, device=device),
            xp.full((), 0.012732297425997631, dtype=xp.float64, device=device),
            xp.full((), 1.7919213416430043e-19, dtype=xp.float64, device=device),
            xp.full((), -0.011788699545460008, dtype=xp.float64, device=device),
            xp.full((), 6.66037210651152e-19, dtype=xp.float64, device=device),
            xp.full((), 0.010973559311688615, dtype=xp.float64, device=device),
            xp.full((), 4.52760332181136e-19, dtype=xp.float64, device=device),
            xp.full((), -0.01025740427988246, dtype=xp.float64, device=device),
            xp.full((), 5.715852605373118e-19, dtype=xp.float64, device=device),
            xp.full((), 0.00960910459824051, dtype=xp.float64, device=device),
            xp.full((), -3.6666946471079842e-19, dtype=xp.float64, device=device),
            xp.full((), -0.008986355259023526, dtype=xp.float64, device=device),
            xp.full((), -3.20433976550847e-19, dtype=xp.float64, device=device),
            xp.full((), 0.008327115997597955, dtype=xp.float64, device=device),
            xp.full((), 8.618694896373386e-19, dtype=xp.float64, device=device),
            xp.full((), -0.007551468176501432, dtype=xp.float64, device=device),
            xp.full((), -8.492307901900414e-20, dtype=xp.float64, device=device),
            xp.full((), 0.006585343763712261, dtype=xp.float64, device=device),
            xp.full((), 2.224514552737167e-19, dtype=xp.float64, device=device),
            xp.full((), -0.005405453291432151, dtype=xp.float64, device=device),
            xp.full((), -3.141319316546961e-19, dtype=xp.float64, device=device),
            xp.full((), 0.00407993240560434, dtype=xp.float64, device=device),
            xp.full((), 1.6362318030205914e-19, dtype=xp.float64, device=device),
            xp.full((), -0.0027652579189205322, dtype=xp.float64, device=device),
            xp.full((), 1.658177124739989e-19, dtype=xp.float64, device=device),
            xp.full((), 0.0016436307978093597, dtype=xp.float64, device=device),
            xp.full((), -5.343077563297589e-21, dtype=xp.float64, device=device),
            xp.full((), -0.0008361742639658701, dtype=xp.float64, device=device),
            xp.full((), -1.949710672957039e-20, dtype=xp.float64, device=device),
            xp.full((), 0.00035446593346812673, dtype=xp.float64, device=device),
            xp.full((), -5.638324403413975e-21, dtype=xp.float64, device=device),
            xp.full((), -0.00012121521420485887, dtype=xp.float64, device=device),
            xp.full((), 5.168177557928168e-21, dtype=xp.float64, device=device),
            xp.full((), 3.201152607657205e-5, dtype=xp.float64, device=device),
            xp.full((), -1.1919997370531597e-21, dtype=xp.float64, device=device),
            xp.full((), -6.110125403746142e-6, dtype=xp.float64, device=device),
            xp.full((), 1.333824885359168e-22, dtype=xp.float64, device=device),
            xp.full((), 7.485604805690301e-7, dtype=xp.float64, device=device),
            xp.full((), -9.591512195984102e-24, dtype=xp.float64, device=device),
            xp.full((), -4.4129183432426896e-8, dtype=xp.float64, device=device),
            xp.full((), 1.786021469414917e-24, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
clut_0: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[6]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1.0, dtype=xp.float32, device=device),
            xp.full((), -1.0, dtype=xp.float32, device=device),
            xp.full((), 0.25, dtype=xp.float32, device=device),
            xp.full((), 0.75, dtype=xp.float32, device=device),
            xp.full((), -0.25, dtype=xp.float32, device=device),
            xp.full((), -0.75, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)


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


def atan2pi[Shape: tuple[int, ...], Device: utils.Device](
    yf16: utils.ShapedArray[Shape, Device, utils.float16],
    xf16: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded half revolution arctangent function of two binary16 values."""
    xp = utils.array_namespace(yf16, xf16)  # type: ignore
    (
        yf16,
        xf16,
    ) = xp.broadcast_arrays(yf16, xf16)
    shape = yf16.shape
    device = yf16.device
    out = atan2pi_impl(xp, device, yf16, xf16)
    return xp.broadcast_to(out, shape)


def atan2pi_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    yf16: utils.ShapedArray[Shape, Device, utils.float16],
    xf16: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    yf16 = xp.asarray(yf16, copy=True)
    xf16 = xp.asarray(xf16, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    y: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    y = xp.astype(yf16, xp.float32)
    x: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    x = xp.astype(xf16, xp.float32)
    tx: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    tx = x
    ty: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ty = y
    ux: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ux = utils._view_float32_as_uint32(xp, tx)
    uy: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    uy = utils._view_float32_as_uint32(xp, ty)
    ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ax = (ux) & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
    ay: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ay = (uy) & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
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
            lambda ay, ax: (
                (
                    utils._cast_bool(
                        xp,
                        (ay)
                        >= (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                    )
                )
                | (
                    utils._cast_bool(
                        xp,
                        (ax)
                        >= (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond_0_1,
            ...,
            ay=ay,
            ax=ax,
        )
        if xp.any(cond_0_1):
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda ay: utils._cast_bool(
                    xp, (ay) > (xp.full((), 2139095040, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2,
                ...,
                ay=ay,
            )
            if xp.any(cond_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda x, y: xp.astype((x) + (y), utils._float16(xp)),
                    out,
                    ...,
                    x=x,
                    y=y,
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
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda ax: utils._cast_bool(
                    xp, (ax) > (xp.full((), 2139095040, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3,
                ...,
                ax=ax,
            )
            if xp.any(cond_0_1_2_3):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda x, y: xp.astype((x) + (y), utils._float16(xp)),
                    out,
                    ...,
                    x=x,
                    y=y,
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

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            yinf: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                (), dtype=xp.uint32, device=device
            )
            yinf = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda ay: xp.astype(
                    utils._cast_bool(
                        xp,
                        (ay)
                        == (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                    ),
                    xp.uint32,
                ),
                yinf,
                ...,
                ay=ay,
            )
            xinf: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                (), dtype=xp.uint32, device=device
            )
            xinf = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda ax: xp.astype(
                    utils._cast_bool(
                        xp,
                        (ax)
                        == (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                    ),
                    xp.uint32,
                ),
                xinf,
                ...,
                ax=ax,
            )
            cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda yinf, xinf: utils._cast_bool(
                    xp,
                    ((yinf) & (xinf))
                    != (xp.full((), 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4,
                ...,
                yinf=yinf,
                xinf=xinf,
            )
            if xp.any(cond_0_1_2_3_4):
                cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda ux: utils._cast_bool(
                        xp,
                        ((ux) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                        != (xp.full((), 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4_5,
                    ...,
                    ux=ux,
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
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda uy: xp.astype(
                            (xp.full((), 0.75, dtype=xp.float32, device=device))
                            * (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut_0),
                                    xp.astype(
                                        (uy)
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    ),
                                )
                            ),
                            utils._float16(xp),
                        ),
                        out,
                        ...,
                        uy=uy,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond_0_1_2_3_4_5_6,
                        ...,
                    )

                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4,
                    ...,
                    r_return=r_return,
                )
                cond_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda cond_0_1_2_3_4_5: ~(cond_0_1_2_3_4_5),
                    cond_0_1_2_3_4_5_6_7,
                    ...,
                    cond_0_1_2_3_4_5=cond_0_1_2_3_4_5,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7,
                        lambda uy: xp.astype(
                            (xp.full((), 0.25, dtype=xp.float32, device=device))
                            * (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut_0),
                                    xp.astype(
                                        (uy)
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    ),
                                )
                            ),
                            utils._float16(xp),
                        ),
                        out,
                        ...,
                        uy=uy,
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

                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4,
                    ...,
                    r_return=r_return,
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
                lambda xinf: utils._cast_bool(
                    xp, (xinf) != (xp.full((), 0, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_0,
                ...,
                xinf=xinf,
            )
            if xp.any(cond_0_1_2_3_4_5_0):
                cond_0_1_2_3_4_5_6_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda ux: utils._cast_bool(
                        xp,
                        ((ux) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                        != (xp.full((), 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4_5_6_0,
                    ...,
                    ux=ux,
                )
                cond_0_1_2_3_4_5_6_7_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6_7_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda cond_0_1_2_3_4_5_6_0: cond_0_1_2_3_4_5_6_0,
                    cond_0_1_2_3_4_5_6_7_0,
                    ...,
                    cond_0_1_2_3_4_5_6_0=cond_0_1_2_3_4_5_6_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_0):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0,
                        lambda uy: xp.astype(
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut_0),
                                xp.astype(
                                    (uy)
                                    >> (
                                        xp.full((), 31, dtype=xp.uint32, device=device)
                                    ),
                                    xp.uint64,
                                ),
                            ),
                            utils._float16(xp),
                        ),
                        out,
                        ...,
                        uy=uy,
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

                cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_0,
                    ...,
                    r_return=r_return,
                )
                cond_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda cond_0_1_2_3_4_5_6_0: ~(cond_0_1_2_3_4_5_6_0),
                    cond_0_1_2_3_4_5_6_7_8,
                    ...,
                    cond_0_1_2_3_4_5_6_0=cond_0_1_2_3_4_5_6_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8,
                        lambda uy: xp.astype(
                            (xp.full((), 0.0, dtype=xp.float32, device=device))
                            * (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut_0),
                                    xp.astype(
                                        (uy)
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    ),
                                )
                            ),
                            utils._float16(xp),
                        ),
                        out,
                        ...,
                        uy=uy,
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

                cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_0,
                    ...,
                    r_return=r_return,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda r_return: ~(r_return),
                cond_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda yinf: utils._cast_bool(
                    xp, (yinf) != (xp.full((), 0, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2_3_4_5_6_0_1,
                ...,
                yinf=yinf,
            )
            if xp.any(cond_0_1_2_3_4_5_6_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda uy: xp.astype(
                        (xp.full((), 0.5, dtype=xp.float32, device=device))
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut_0),
                                xp.astype(
                                    (uy)
                                    >> (
                                        xp.full((), 31, dtype=xp.uint32, device=device)
                                    ),
                                    xp.uint64,
                                ),
                            )
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    uy=uy,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_0_1,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6_0_1,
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

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ay: utils._cast_bool(
                xp, (ay) == (xp.full((), 0, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_0,
            ...,
            ay=ay,
        )
        if xp.any(cond_0_1_2_0):
            cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda ay, ax: utils._cast_bool(
                    xp,
                    ((ay) | (ax)) == (xp.full((), 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_0,
                ...,
                ay=ay,
                ax=ax,
            )
            if xp.any(cond_0_1_2_3_0):
                i: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                    (), dtype=xp.uint32, device=device
                )
                i = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda uy, ux: (
                        (
                            ((uy) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                            * (xp.full((), 4, dtype=xp.uint32, device=device))
                        )
                        + (
                            ((ux) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                            * (xp.full((), 2, dtype=xp.uint32, device=device))
                        )
                    ),
                    i,
                    ...,
                    uy=uy,
                    ux=ux,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda i: xp.astype(
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            xp.astype(i, xp.uint64),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    i=i,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_0,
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
            cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda ux: utils._cast_bool(
                    xp,
                    ((ux) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                    == (xp.full((), 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4_0,
                ...,
                ux=ux,
            )
            if xp.any(cond_0_1_2_3_4_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda uy: xp.astype(
                        (xp.full((), 0.0, dtype=xp.float32, device=device))
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut_0),
                                xp.astype(
                                    (uy)
                                    >> (
                                        xp.full((), 31, dtype=xp.uint32, device=device)
                                    ),
                                    xp.uint64,
                                ),
                            )
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    uy=uy,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_0,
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

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ax, ay: utils._cast_bool(xp, (ax) == (ay)),
            cond_0_1_2_3_0_1,
            ...,
            ax=ax,
            ay=ay,
        )
        if xp.any(cond_0_1_2_3_0_1):
            i_0: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
                (), dtype=xp.uint32, device=device
            )
            i_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda uy, ux: (
                    (
                        ((uy) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                        * (xp.full((), 2, dtype=xp.uint32, device=device))
                    )
                    + ((ux) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                ),
                i_0,
                ...,
                uy=uy,
                ux=ux,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda i_0: xp.astype(
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut_0),
                        (xp.full((), 2, dtype=xp.uint64, device=device))
                        + (xp.astype(i_0, xp.uint64)),
                    ),
                    utils._float16(xp),
                ),
                out,
                ...,
                i_0=i_0,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_3_0_1,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        gt: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        gt = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ay, ax: xp.astype(utils._cast_bool(xp, (ay) > (ax)), xp.uint32),
            gt,
            ...,
            ay=ay,
            ax=ax,
        )
        i_0_1: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        i_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda uy, ux, gt: (
                (
                    (
                        ((uy) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                        * (xp.full((), 4, dtype=xp.uint32, device=device))
                    )
                    + (
                        ((ux) >> (xp.full((), 31, dtype=xp.uint32, device=device)))
                        * (xp.full((), 2, dtype=xp.uint32, device=device))
                    )
                )
                + (gt)
            ),
            i_0_1,
            ...,
            uy=uy,
            ux=ux,
            gt=gt,
        )
        zx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        zx = utils._apply_where_with_out(
            xp, cond_0, lambda x: xp.astype(x, xp.float64), zx, ..., x=x
        )
        zy: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        zy = utils._apply_where_with_out(
            xp, cond_0, lambda y: xp.astype(y, xp.float64), zy, ..., y=y
        )
        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda gt, zx, zy: (
                (
                    (
                        (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full((), 8, dtype=xp.uint64, device=device))
                                + (xp.astype(gt, xp.uint64)),
                            )
                        )
                        * (zx)
                    )
                    + (
                        (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full((), 8, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (xp.full((), 1, dtype=xp.uint32, device=device))
                                        - (gt),
                                        xp.uint64,
                                    )
                                ),
                            )
                        )
                        * (zy)
                    )
                )
                / (
                    (
                        (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full((), 8, dtype=xp.uint64, device=device))
                                + (xp.astype(gt, xp.uint64)),
                            )
                        )
                        * (zy)
                    )
                    + (
                        (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full((), 8, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (xp.full((), 1, dtype=xp.uint32, device=device))
                                        - (gt),
                                        xp.uint64,
                                    )
                                ),
                            )
                        )
                        * (zx)
                    )
                )
            ),
            z,
            ...,
            gt=gt,
            zx=zx,
            zy=zy,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda: xp.full((), 0.3183098861837907, dtype=xp.float64, device=device),
            r,
            ...,
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(xp, cond_0, lambda z: (z) * (z), z2, ..., z=z)
        z = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z, gt: (
                (z)
                * (
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (xp.full((), 10, dtype=xp.uint64, device=device))
                        + (xp.astype(gt, xp.uint64)),
                    )
                )
            ),
            z,
            ...,
            z=z,
            gt=gt,
        )
        cond_0_1_2_3_4_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z2: utils._cast_bool(
                xp,
                (z2)
                > (xp.full((), 5.551115123125783e-17, dtype=xp.float64, device=device)),
            ),
            cond_0_1_2_3_4_0_1,
            ...,
            z2=z2,
        )
        if xp.any(cond_0_1_2_3_4_0_1):
            z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            z4 = utils._apply_where_with_out(
                xp, cond_0_1_2_3_4_0_1, lambda z2: (z2) * (z2), z4, ..., z2=z2
            )
            z8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            z8 = utils._apply_where_with_out(
                xp, cond_0_1_2_3_4_0_1, lambda z4: (z4) * (z4), z8, ..., z4=z4
            )
            cn0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            cn0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1,
                lambda z2: (
                    (xp.full((), 0.3183098861837907, dtype=xp.float64, device=device))
                    + (
                        (z2)
                        * (
                            xp.full(
                                (), 0.7979546675063276, dtype=xp.float64, device=device
                            )
                        )
                    )
                ),
                cn0,
                ...,
                z2=z2,
            )
            cn2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            cn2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1,
                lambda z2: (
                    (xp.full((), 0.7275079475448462, dtype=xp.float64, device=device))
                    + (
                        (z2)
                        * (
                            xp.full(
                                (), 0.29372174016793834, dtype=xp.float64, device=device
                            )
                        )
                    )
                ),
                cn2,
                ...,
                z2=z2,
            )
            cn4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            cn4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1,
                lambda z2: (
                    (xp.full((), 0.05082040362397926, dtype=xp.float64, device=device))
                    + (
                        (z2)
                        * (
                            xp.full(
                                (),
                                0.0029915422604631704,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cn4,
                ...,
                z2=z2,
            )
            cn0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1,
                lambda cn0, z4, cn2: (cn0) + ((z4) * (cn2)),
                cn0,
                ...,
                cn0=cn0,
                z4=z4,
                cn2=cn2,
            )
            cn4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1,
                lambda cn4, z4: (
                    (cn4)
                    + (
                        (z4)
                        * (
                            xp.full(
                                (),
                                2.583487828867586e-5,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cn4,
                ...,
                cn4=cn4,
                z4=z4,
            )
            cn0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1,
                lambda cn0, z8, cn4: (cn0) + ((z8) * (cn4)),
                cn0,
                ...,
                cn0=cn0,
                z8=z8,
                cn4=cn4,
            )
            cd0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            cd0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1,
                lambda z2: (
                    (xp.full((), 1.0, dtype=xp.float64, device=device))
                    + (
                        (z2)
                        * (
                            xp.full(
                                (), 2.840181854668896, dtype=xp.float64, device=device
                            )
                        )
                    )
                ),
                cd0,
                ...,
                z2=z2,
            )
            cd2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            cd2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1,
                lambda z2: (
                    (xp.full((), 3.03226090832491, dtype=xp.float64, device=device))
                    + (
                        (z2)
                        * (
                            xp.full(
                                (), 1.5083284691366383, dtype=xp.float64, device=device
                            )
                        )
                    )
                ),
                cd2,
                ...,
                z2=z2,
            )
            cd4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            cd4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1,
                lambda z2: (
                    (xp.full((), 0.35061013533424623, dtype=xp.float64, device=device))
                    + (
                        (z2)
                        * (
                            xp.full(
                                (), 0.03311601651598859, dtype=xp.float64, device=device
                            )
                        )
                    )
                ),
                cd4,
                ...,
                z2=z2,
            )
            cd0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1,
                lambda cd0, z4, cd2: (cd0) + ((z4) * (cd2)),
                cd0,
                ...,
                cd0=cd0,
                z4=z4,
                cd2=cd2,
            )
            cd4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1,
                lambda cd4, z4: (
                    (cd4)
                    + (
                        (z4)
                        * (
                            xp.full(
                                (),
                                0.0008307046818566012,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cd4,
                ...,
                cd4=cd4,
                z4=z4,
            )
            cd0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1,
                lambda cd0, z8, cd4: (cd0) + ((z8) * (cd4)),
                cd0,
                ...,
                cd0=cd0,
                z8=z8,
                cd4=cd4,
            )
            r = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0_1,
                lambda cn0, cd0: (cn0) / (cd0),
                r,
                ...,
                cn0=cn0,
                cd0=cd0,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        r = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z, r, i_0_1: (
                ((z) * (r))
                + (
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        xp.astype(i_0_1, xp.uint64),
                    )
                )
            ),
            r,
            ...,
            z=z,
            r=r,
            i_0_1=i_0_1,
        )
        res: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        res = utils._apply_where_with_out(xp, cond_0, lambda r: r, res, ..., r=r)
        cond_0_1_2_3_4_5_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda res: (
                (
                    utils._cast_bool(
                        xp,
                        (
                            (utils._view_float64_as_uint64(xp, res))
                            << (xp.full((), 1, dtype=xp.uint64, device=device))
                        )
                        > (
                            xp.full(
                                (), 7872292148643627008, dtype=xp.uint64, device=device
                            )
                        ),
                    )
                )
                & (
                    utils._cast_bool(
                        xp,
                        (
                            (
                                (utils._view_float64_as_uint64(xp, res))
                                + (xp.full((), 8, dtype=xp.uint64, device=device))
                            )
                            & (xp.full((), 268435455, dtype=xp.uint64, device=device))
                        )
                        <= (xp.full((), 16, dtype=xp.uint64, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4_5_0_1,
            ...,
            res=res,
        )
        if xp.any(cond_0_1_2_3_4_5_0_1):
            cond_0_1_2_3_4_5_6_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0_1,
                lambda ax, ay: utils._cast_bool(xp, (ax) == (ay)),
                cond_0_1_2_3_4_5_6_0_1_2,
                ...,
                ax=ax,
                ay=ay,
            )
            cond_0_1_2_3_4_5_6_7_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0_1,
                lambda cond_0_1_2_3_4_5_6_0_1_2: cond_0_1_2_3_4_5_6_0_1_2,
                cond_0_1_2_3_4_5_6_7_0_1,
                ...,
                cond_0_1_2_3_4_5_6_0_1_2=cond_0_1_2_3_4_5_6_0_1_2,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_0_1):
                r = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_0_1,
                    lambda uy, ux: utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (xp.full((), 12, dtype=xp.uint64, device=device))
                        + (
                            xp.astype(
                                (
                                    (
                                        (uy)
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    * (xp.full((), 2, dtype=xp.uint32, device=device))
                                )
                                + (
                                    (ux)
                                    >> (xp.full((), 31, dtype=xp.uint32, device=device))
                                ),
                                xp.uint64,
                            )
                        ),
                    ),
                    r,
                    ...,
                    uy=uy,
                    ux=ux,
                )

            cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_0_1,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_6_7_8_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros((), dtype=xp.bool, device=device)
            )
            cond_0_1_2_3_4_5_6_7_8_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0_1,
                lambda cond_0_1_2_3_4_5_6_0_1_2: ~(cond_0_1_2_3_4_5_6_0_1_2),
                cond_0_1_2_3_4_5_6_7_8_0,
                ...,
                cond_0_1_2_3_4_5_6_0_1_2=cond_0_1_2_3_4_5_6_0_1_2,
            )
            if xp.any(cond_0_1_2_3_4_5_6_7_8_0):
                zh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                zl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda gt: utils._cast_bool(
                        xp, (gt) == (xp.full((), 0, dtype=xp.uint32, device=device))
                    ),
                    cond_0_0,
                    ...,
                    gt=gt,
                )
                cond_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda cond_0_0: cond_0_0,
                    cond_0_1_2_3_4_5_6_7_8_9,
                    ...,
                    cond_0_0=cond_0_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8_9):
                    zh = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9,
                        lambda zy, zx: (zy) / (zx),
                        zh,
                        ...,
                        zy=zy,
                        zx=zx,
                    )
                    zl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9,
                        lambda zh, zx, zy: (
                            (utils.mul_add_float64(xp, zh, -(zx), zy)) / (zx)
                        ),
                        zl,
                        ...,
                        zh=zh,
                        zx=zx,
                        zy=zy,
                    )

                cond_0_1_2_3_4_5_6_7_8_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_6_7_8_0,
                    ...,
                    r_return=r_return,
                )
                cond_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda cond_0_0: ~(cond_0_0),
                    cond_0_1_2_3_4_5_6_7_8_9_10,
                    ...,
                    cond_0_0=cond_0_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10):
                    zh = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10,
                        lambda zx, zy: (zx) / (zy),
                        zh,
                        ...,
                        zx=zx,
                        zy=zy,
                    )
                    zl = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10,
                        lambda zh, zy, zx: (
                            (utils.mul_add_float64(xp, zh, -(zy), zx)) / (zy)
                        ),
                        zl,
                        ...,
                        zh=zh,
                        zy=zy,
                        zx=zx,
                    )

                cond_0_1_2_3_4_5_6_7_8_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_6_7_8_0,
                    ...,
                    r_return=r_return,
                )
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
                tmp = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda zh, zl, l_z2l: muldd(xp, device, zh, zl, zh, zl, l_z2l),
                    tmp,
                    ...,
                    zh=zh,
                    zl=zl,
                    l_z2l=l_z2l,
                )
                z2l = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda l_z2l: l_z2l[0],
                    z2l,
                    ...,
                    l_z2l=l_z2l,
                )
                z2h = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4_5_6_7_8_0, lambda tmp: tmp, z2h, ..., tmp=tmp
                )
                pl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                ph: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                l_pl: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_pl = [pl]
                tmp_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda z2h, z2l, l_pl: polydd(
                        xp,
                        device,
                        z2h,
                        z2l,
                        xp.full((), 32, dtype=xp.int32, device=device),
                        xp.full((), 16, dtype=xp.uint64, device=device),
                        l_pl,
                    ),
                    tmp_0,
                    ...,
                    z2h=z2h,
                    z2l=z2l,
                    l_pl=l_pl,
                )
                pl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda l_pl: l_pl[0],
                    pl,
                    ...,
                    l_pl=l_pl,
                )
                ph = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda tmp_0: tmp_0,
                    ph,
                    ...,
                    tmp_0=tmp_0,
                )
                zh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda zh, gt: (
                        (zh)
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full((), 10, dtype=xp.uint64, device=device))
                                + (xp.astype(gt, xp.uint64)),
                            )
                        )
                    ),
                    zh,
                    ...,
                    zh=zh,
                    gt=gt,
                )
                zl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda zl, gt: (
                        (zl)
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (xp.full((), 10, dtype=xp.uint64, device=device))
                                + (xp.astype(gt, xp.uint64)),
                            )
                        )
                    ),
                    zl,
                    ...,
                    zl=zl,
                    gt=gt,
                )
                tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                l_pl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                l_pl_0 = [pl]
                tmp_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda zh, zl, ph, pl, l_pl_0: muldd(
                        xp, device, zh, zl, ph, pl, l_pl_0
                    ),
                    tmp_0_1,
                    ...,
                    zh=zh,
                    zl=zl,
                    ph=ph,
                    pl=pl,
                    l_pl_0=l_pl_0,
                )
                pl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda l_pl_0: l_pl_0[0],
                    pl,
                    ...,
                    l_pl_0=l_pl_0,
                )
                ph = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda tmp_0_1: tmp_0_1,
                    ph,
                    ...,
                    tmp_0_1=tmp_0_1,
                )
                sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                sh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda ph, i_0_1: (
                        (ph)
                        + (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                xp.astype(i_0_1, xp.uint64),
                            )
                        )
                    ),
                    sh,
                    ...,
                    ph=ph,
                    i_0_1=i_0_1,
                )
                sl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                sl = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda i_0_1, sh, ph, pl: (
                        (
                            (
                                (
                                    utils._index_array(
                                        xp,
                                        utils.Constant.eval(xp, device, clut),
                                        xp.astype(i_0_1, xp.uint64),
                                    )
                                )
                                - (sh)
                            )
                            + (ph)
                        )
                        + (pl)
                    ),
                    sl,
                    ...,
                    i_0_1=i_0_1,
                    sh=sh,
                    ph=ph,
                    pl=pl,
                )
                rf: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    (), dtype=xp.float32, device=device
                )
                rf = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda sh: xp.astype(sh, xp.float32),
                    rf,
                    ...,
                    sh=sh,
                )
                th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                th = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda rf: xp.astype(rf, xp.float64),
                    th,
                    ...,
                    rf=rf,
                )
                dh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                dh = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda sh, th: (sh) - (th),
                    dh,
                    ...,
                    sh=sh,
                    th=th,
                )
                tm: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                tm = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda dh, sl: (dh) + (sl),
                    tm,
                    ...,
                    dh=dh,
                    sl=sl,
                )
                r = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda th, tm: (th) + (tm),
                    r,
                    ...,
                    th=th,
                    tm=tm,
                )
                d: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                d = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda r, th: (r) - (th),
                    d,
                    ...,
                    r=r,
                    th=th,
                )
                cond_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros((), dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda d: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float64_as_uint64(xp, d))
                            << (xp.full((), 12, dtype=xp.uint64, device=device))
                        )
                        == (xp.full((), 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1_2_3_4_5_6_7_8_9_10_11,
                    ...,
                    d=d,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11):
                    ad: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    ad = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        lambda d: xp.abs(d),
                        ad,
                        ...,
                        d=d,
                    )
                    am: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    am = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        lambda tm: xp.abs(tm),
                        am,
                        ...,
                        tm=tm,
                    )
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        lambda ad, am: utils._cast_bool(xp, (ad) > (am)),
                        cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                        ...,
                        ad=ad,
                        am=am,
                    )
                    if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12):
                        r = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                            lambda r, d: (
                                (r)
                                - (
                                    (d)
                                    * (
                                        xp.full(
                                            (),
                                            0.0009765625,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            ),
                            r,
                            ...,
                            r=r,
                            d=d,
                        )

                    cond_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        lambda r_return: ~(r_return),
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        ...,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        lambda ad, am: utils._cast_bool(xp, (ad) < (am)),
                        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                        ...,
                        ad=ad,
                        am=am,
                    )
                    if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13):
                        r = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                            lambda r, d: (
                                (r)
                                + (
                                    (d)
                                    * (
                                        xp.full(
                                            (),
                                            0.0009765625,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            ),
                            r,
                            ...,
                            r=r,
                            d=d,
                        )

                    cond_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        lambda r_return: ~(r_return),
                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                        ...,
                        r_return=r_return,
                    )

                cond_0_1_2_3_4_5_6_7_8_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6_7_8_0,
                    lambda r_return: ~(r_return),
                    cond_0_1_2_3_4_5_6_7_8_0,
                    ...,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_0_1,
                lambda r_return: ~(r_return),
                cond_0_1_2_3_4_5_0_1,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        rf_0: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
            (), dtype=utils._float16(xp), device=device
        )
        rf_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r: xp.astype(r, utils._float16(xp)), rf_0, ..., r=r
        )
        out = utils._apply_where_with_out(
            xp, cond_0, lambda rf_0: rf_0, out, ..., rf_0=rf_0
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
