# Correctly-rounded logarithm of the absolute value of the gamma function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/lgamma/lgammaf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

lut_0_1_2: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[16]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1.0, dtype=xp.float64, device=device),
            xp.full((), 0.9411764705882353, dtype=xp.float64, device=device),
            xp.full((), 0.8888888888888888, dtype=xp.float64, device=device),
            xp.full((), 0.8421052631578947, dtype=xp.float64, device=device),
            xp.full((), 0.8, dtype=xp.float64, device=device),
            xp.full((), 0.7619047619047619, dtype=xp.float64, device=device),
            xp.full((), 0.7272727272727273, dtype=xp.float64, device=device),
            xp.full((), 0.6956521739130435, dtype=xp.float64, device=device),
            xp.full((), 0.6666666666666666, dtype=xp.float64, device=device),
            xp.full((), 0.64, dtype=xp.float64, device=device),
            xp.full((), 0.6153846153846154, dtype=xp.float64, device=device),
            xp.full((), 0.5925925925925926, dtype=xp.float64, device=device),
            xp.full((), 0.5714285714285714, dtype=xp.float64, device=device),
            xp.full((), 0.5517241379310345, dtype=xp.float64, device=device),
            xp.full((), 0.5333333333333333, dtype=xp.float64, device=device),
            xp.full((), 0.5161290322580645, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
lut_0_1: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[16]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 9.372730068330667e-18, dtype=xp.float64, device=device),
            xp.full((), 0.06062462181643487, dtype=xp.float64, device=device),
            xp.full((), 0.11778303565638353, dtype=xp.float64, device=device),
            xp.full((), 0.17185025692665928, dtype=xp.float64, device=device),
            xp.full((), 0.2231435513142097, dtype=xp.float64, device=device),
            xp.full((), 0.2719337154836418, dtype=xp.float64, device=device),
            xp.full((), 0.3184537311185346, dtype=xp.float64, device=device),
            xp.full((), 0.3629054936893685, dtype=xp.float64, device=device),
            xp.full((), 0.40546510810816444, dtype=xp.float64, device=device),
            xp.full((), 0.4462871026284195, dtype=xp.float64, device=device),
            xp.full((), 0.48550781578170077, dtype=xp.float64, device=device),
            xp.full((), 0.5232481437645479, dtype=xp.float64, device=device),
            xp.full((), 0.5596157879354228, dtype=xp.float64, device=device),
            xp.full((), 0.5947071077466928, dtype=xp.float64, device=device),
            xp.full((), 0.6286086594223742, dtype=xp.float64, device=device),
            xp.full((), 0.661398482245365, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
lut_0_1_2_3: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[8]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), -21.02242974712385, dtype=xp.float64, device=device),
            xp.full((), -5.2778355372066486, dtype=xp.float64, device=device),
            xp.full((), 1.0000000000070894, dtype=xp.float64, device=device),
            xp.full((), -2.5841418677193797, dtype=xp.float64, device=device),
            xp.full((), -1.6593264187887429, dtype=xp.float64, device=device),
            xp.full((), -1.291958597504499, dtype=xp.float64, device=device),
            xp.full((), -1.1075438471412518, dtype=xp.float64, device=device),
            xp.full((), -1.0223486918257203, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
lut_0_1_2_3_4: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[8]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), -41.71231062445876, dtype=xp.float64, device=device),
            xp.full((), -8.19318858118602, dtype=xp.float64, device=device),
            xp.full((), -3.5633472115484848, dtype=xp.float64, device=device),
            xp.full((), -2.1293437187570254, dtype=xp.float64, device=device),
            xp.full((), -1.491491016168074, dtype=xp.float64, device=device),
            xp.full((), -1.2138533890414456, dtype=xp.float64, device=device),
            xp.full((), -1.0760801136819742, dtype=xp.float64, device=device),
            xp.full((), -1.0134457501866234, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
lut_0_1_2_3_4_5_6_7_8: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[7]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), -44.80915068895768, dtype=xp.float64, device=device),
            xp.full((), -9.412835290371454, dtype=xp.float64, device=device),
            xp.full((), -3.443662014713007, dtype=xp.float64, device=device),
            xp.full((), -1.4777007076373339, dtype=xp.float64, device=device),
            xp.full((), -0.6141091163391442, dtype=xp.float64, device=device),
            xp.full((), -0.23157674609865453, dtype=xp.float64, device=device),
            xp.full((), -0.048874810545154704, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
lut_0_1_2_3_4_5_6_7_8_9: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[8]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), -82.27591560063709, dtype=xp.float64, device=device),
            xp.full((), -14.56281571764002, dtype=xp.float64, device=device),
            xp.full((), -5.201990312146981, dtype=xp.float64, device=device),
            xp.full((), -2.293271883973741, dtype=xp.float64, device=device),
            xp.full((), -1.0742628098109357, dtype=xp.float64, device=device),
            xp.full((), -0.44083977020065385, dtype=xp.float64, device=device),
            xp.full((), -0.15523770855500355, dtype=xp.float64, device=device),
            xp.full((), -0.027342864372157546, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)


def as_r7[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    c: utils.ShapedArray[tuple[int], Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        out = (
            (((x) - ((c)[0])) * ((x) - ((c)[1])))
            * (((x) - ((c)[2])) * ((x) - ((c)[3])))
        ) * ((((x) - ((c)[4])) * ((x) - ((c)[5]))) * ((x) - ((c)[6])))
        return out

    return out


def as_r8[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    c: utils.ShapedArray[tuple[int], Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    if True:  # scope
        out = (
            (((x) - ((c)[0])) * ((x) - ((c)[1])))
            * (((x) - ((c)[2])) * ((x) - ((c)[3])))
        ) * (
            (((x) - ((c)[4])) * ((x) - ((c)[5])))
            * (((x) - ((c)[6])) * ((x) - ((c)[7])))
        )
        return out

    return out


def as_sinpi[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x = (x) - (xp.full((), 0.5, dtype=xp.float64, device=device))
    x2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x2 = (x) * (x)
    x4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x4 = (x2) * (x2)
    x8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    x8 = (x4) * (x4)
    if True:  # scope
        out = ((xp.full((), 0.25, dtype=xp.float64, device=device)) - (x2)) * (
            (
                (
                    (xp.full((), 4.0, dtype=xp.float64, device=device))
                    + (
                        (x2)
                        * (
                            xp.full(
                                (), -3.7392088021786822, dtype=xp.float64, device=device
                            )
                        )
                    )
                )
                + (
                    (x4)
                    * (
                        (
                            xp.full(
                                (), 1.2780132969493234, dtype=xp.float64, device=device
                            )
                        )
                        + (
                            (x2)
                            * (
                                xp.full(
                                    (),
                                    -0.22899788751887007,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    )
                )
            )
            + (
                (x8)
                * (
                    (
                        (
                            xp.full(
                                (),
                                0.025330969591019943,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (x2)
                            * (
                                xp.full(
                                    (),
                                    -0.0019036696909283705,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    )
                    + (
                        (x4)
                        * (
                            (
                                xp.full(
                                    (),
                                    0.00010351520901665411,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (x2)
                                * (
                                    xp.full(
                                        (),
                                        -4.131827870010798e-6,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                    )
                )
            )
        )
        return out

    return out


def as_ln[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    t = x
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    e = xp.astype(
        (
            (utils._view_float64_as_uint64(xp, t))
            >> (xp.full((), 52, dtype=xp.uint64, device=device))
        )
        - (xp.full((), 1023, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    i = xp.astype(
        (
            (utils._view_float64_as_uint64(xp, t))
            >> (xp.full((), 48, dtype=xp.uint64, device=device))
        )
        & (xp.full((), 15, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    t = utils._view_uint64_as_float64(
        xp,
        (
            (utils._view_float64_as_uint64(xp, t))
            & (xp.full((), 4503599627370495, dtype=xp.uint64, device=device))
        )
        | (xp.full((), 4607182418800017408, dtype=xp.uint64, device=device)),
    )
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = (
        ((utils.Constant.eval(xp, device, lut_0_1_2))[xp.astype(i, xp.uint64)]) * (t)
    ) - (xp.full((), 1.0, dtype=xp.float64, device=device))
    z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z2 = (z) * (z)
    z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z4 = (z2) * (z2)
    if True:  # scope
        out = (
            (
                (xp.astype(e, xp.float64))
                * (xp.full((), 0.6931471805599453, dtype=xp.float64, device=device))
            )
            + ((utils.Constant.eval(xp, device, lut_0_1))[xp.astype(i, xp.uint64)])
        ) + (
            (z)
            * (
                (
                    (
                        (
                            xp.full(
                                (), 0.9999999999999756, dtype=xp.float64, device=device
                            )
                        )
                        + (
                            (z)
                            * (
                                xp.full(
                                    (),
                                    -0.4999999999895039,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    )
                    + (
                        (z2)
                        * (
                            (
                                xp.full(
                                    (),
                                    0.33333333159684553,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (z)
                                * (
                                    xp.full(
                                        (),
                                        -0.2499998558809608,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                    )
                )
                + (
                    (z4)
                    * (
                        (
                            (
                                xp.full(
                                    (),
                                    0.19999326364239384,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (z)
                                * (
                                    xp.full(
                                        (),
                                        -0.16648082067582767,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (
                            (z2)
                            * (
                                (
                                    xp.full(
                                        (),
                                        0.13983949497072432,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z)
                                    * (
                                        xp.full(
                                            (),
                                            -0.09792103500684109,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                )
            )
        )
        return out

    return out


def lgamma[Shape: tuple[int, ...], Device: utils.Device](
    xf16: utils.ShapedArray[Shape, Device, utils.float16],
) -> tuple[
    utils.ShapedArray[Shape, Device, utils.float16],
    utils.ShapedArray[Shape, Device, utils.int32],
]:
    """Correctly-rounded logarithm of the absolute value of the gamma function for binary16 value."""
    xp = utils.array_namespace(xf16)
    (xf16,) = xp.broadcast_arrays(xf16)
    shape = xf16.shape
    device = xf16.device
    signgam = [xp.zeros_like(xf16, dtype=xp.int32)]
    out = lgamma_impl(xp, device, xf16, signgam)
    return xp.broadcast_to(out, shape), xp.broadcast_to(signgam[0], shape)


def lgamma_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xf16: utils.ShapedArray[Shape, Device, utils.float16],
    signgam: list[utils.ShapedArray[Shape, Device, utils.int32]],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    xf16 = xp.asarray(xf16, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    x: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    x = xp.astype(xf16, xp.float32)
    fx: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    fx = xp.astype(xp.floor(xp.astype(x, xp.float64)), xp.float32)
    ax: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ax = xp.abs(x)
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    t = ax
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond = xp.full((), True, dtype=xp.bool, device=device)
    if xp.any(cond):
        if True:  # scope
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda t: utils._cast_bool(
                    xp,
                    (utils._view_float32_as_uint32(xp, t))
                    >= (xp.full((), 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                t=t,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda t: utils._cast_bool(
                            xp,
                            (utils._view_float32_as_uint32(xp, t))
                            == (
                                xp.full((), 2139095040, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1,
                        ...,
                        t=t,
                    )
                    if xp.any(cond_0_1):
                        signgam[0] = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda: xp.full((), 1, dtype=xp.int32, device=device),
                            signgam[0],
                            ...,
                        )
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda: xp.full(
                                    (),
                                    float("inf"),
                                    dtype=utils._float16(xp),
                                    device=device,
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (),
                                        float("inf"),
                                        dtype=utils._float16(xp),
                                        device=device,
                                    )

                                cond_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1,
                                    ...,
                                )

                    cond_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda cond_0, r_return: (cond_0) & (~(r_return)),
                        cond_0,
                        ...,
                        cond_0=cond_0,
                        r_return=r_return,
                    )

                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda x: xp.astype((x) + (x), utils._float16(xp)),
                        out,
                        ...,
                        x=x,
                    )
                    if True:  # scope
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

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda fx, x: utils._cast_bool(xp, (fx) == (x)),
                cond_0_0,
                ...,
                fx=fx,
                x=x,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda x: utils._cast_bool(
                            xp,
                            (x) <= (xp.full((), 0.0, dtype=xp.float32, device=device)),
                        ),
                        cond_0_1_0,
                        ...,
                        x=x,
                    )
                    if xp.any(cond_0_1_0):
                        t = utils._apply_where_with_out(
                            xp, cond_0_1_0, lambda x: x, t, ..., x=x
                        )
                        if True:  # scope
                            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda t: utils._cast_bool(
                                    xp,
                                    (
                                        (utils._view_float32_as_uint32(xp, t))
                                        << (
                                            xp.full(
                                                (), 1, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    == (xp.full((), 0, dtype=xp.uint32, device=device)),
                                ),
                                cond_0_1_2,
                                ...,
                                t=t,
                            )
                            if xp.any(cond_0_1_2):
                                signgam[0] = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda t: xp.astype(
                                        (xp.full((), 1, dtype=xp.uint32, device=device))
                                        - (
                                            (
                                                xp.full(
                                                    (),
                                                    2,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            )
                                            * (
                                                (utils._view_float32_as_uint32(xp, t))
                                                >> (
                                                    xp.full(
                                                        (),
                                                        31,
                                                        dtype=xp.uint32,
                                                        device=device,
                                                    )
                                                )
                                            )
                                        ),
                                        xp.int32,
                                    ),
                                    signgam[0],
                                    ...,
                                    t=t,
                                )

                            cond_0_1_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda cond_0_1_0, r_return: (
                                    (cond_0_1_0) & (~(r_return))
                                ),
                                cond_0_1_0,
                                ...,
                                cond_0_1_0=cond_0_1_0,
                                r_return=r_return,
                            )

                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda: xp.full(
                                    (),
                                    float("inf"),
                                    dtype=utils._float16(xp),
                                    device=device,
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (),
                                        float("inf"),
                                        dtype=utils._float16(xp),
                                        device=device,
                                    )

                                cond_0_1_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0,
                                    ...,
                                )

                    cond_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda cond_0_0, r_return: (cond_0_0) & (~(r_return)),
                        cond_0_0,
                        ...,
                        cond_0_0=cond_0_0,
                        r_return=r_return,
                    )

                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda x: (
                            (
                                utils._cast_bool(
                                    xp,
                                    (x)
                                    == (
                                        xp.full(
                                            (), 1.0, dtype=xp.float32, device=device
                                        )
                                    ),
                                )
                            )
                            | (
                                utils._cast_bool(
                                    xp,
                                    (x)
                                    == (
                                        xp.full(
                                            (), 2.0, dtype=xp.float32, device=device
                                        )
                                    ),
                                )
                            )
                        ),
                        cond_0_1_0_1,
                        ...,
                        x=x,
                    )
                    if xp.any(cond_0_1_0_1):
                        signgam[0] = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda: xp.full((), 1, dtype=xp.int32, device=device),
                            signgam[0],
                            ...,
                        )
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda: xp.full(
                                    (), 0.0, dtype=utils._float16(xp), device=device
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return xp.full(
                                        (), 0.0, dtype=utils._float16(xp), device=device
                                    )

                                cond_0_1_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1,
                                    ...,
                                )

                    cond_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda cond_0_0, r_return: (cond_0_0) & (~(r_return)),
                        cond_0_0,
                        ...,
                        cond_0_0=cond_0_0,
                        r_return=r_return,
                    )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        s = utils._apply_where_with_out(
            xp, cond, lambda x: xp.astype(x, xp.float64), s, ..., x=x
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda fx: utils._cast_bool(
                    xp, (fx) >= (xp.full((), 0.0, dtype=xp.float32, device=device))
                ),
                cond_0_0_1,
                ...,
                fx=fx,
            )
            if True:  # scope
                cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: cond_0_0_1,
                    cond_0_1_0_1_2,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1_0_1_2):
                    signgam[0] = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda: xp.full((), 1, dtype=xp.int32, device=device),
                        signgam[0],
                        ...,
                    )

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond, r_return: (cond) & (~(r_return)),
                    cond,
                    ...,
                    cond=cond,
                    r_return=r_return,
                )

            if True:  # scope
                cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: ~(cond_0_0_1),
                    cond_0_1_0_1_2_3,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1_0_1_2_3):
                    signgam[0] = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda fx: (
                            (xp.full((), 1, dtype=xp.int32, device=device))
                            - (
                                (
                                    (xp.astype(fx, xp.int32))
                                    & (xp.full((), 1, dtype=xp.int32, device=device))
                                )
                                << (xp.full((), 1, dtype=xp.int32, device=device))
                            )
                        ),
                        signgam[0],
                        ...,
                        fx=fx,
                    )

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond, r_return: (cond) & (~(r_return)),
                    cond,
                    ...,
                    cond=cond,
                    r_return=r_return,
                )

        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(
            xp, cond, lambda ax: xp.astype(ax, xp.float64), z, ..., ax=ax
        )
        f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ax: utils._cast_bool(
                    xp,
                    (ax) < (xp.full((), 0.66015625, dtype=xp.float32, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                ax=ax,
            )
            if True:  # scope
                cond_0_1_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1_2: cond_0_0_1_2,
                    cond_0_1_0_1_2_3_4,
                    ...,
                    cond_0_0_1_2=cond_0_0_1_2,
                )
                if xp.any(cond_0_1_0_1_2_3_4):
                    if True:  # scope
                        tmp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            (), dtype=xp.float64, device=device
                        )
                        tmp = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4,
                            lambda s: (
                                (
                                    xp.full(
                                        (),
                                        4.246153550603663,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                * (s)
                            ),
                            tmp,
                            ...,
                            s=s,
                        )
                        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        tmp_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4,
                            lambda s: as_r8(
                                xp,
                                device,
                                s,
                                utils.Constant.eval(xp, device, lut_0_1_2_3),
                            ),
                            tmp_0,
                            ...,
                            s=s,
                        )
                        tmp_0_1: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        tmp_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4,
                            lambda s: as_r8(
                                xp,
                                device,
                                s,
                                utils.Constant.eval(xp, device, lut_0_1_2_3_4),
                            ),
                            tmp_0_1,
                            ...,
                            s=s,
                        )
                        tmp_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        tmp_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4,
                            lambda z: as_ln(xp, device, z),
                            tmp_0_1_2,
                            ...,
                            z=z,
                        )
                        f = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4,
                            lambda tmp, tmp_0, tmp_0_1, tmp_0_1_2: (
                                (((tmp) * (tmp_0)) / (tmp_0_1)) - (tmp_0_1_2)
                            ),
                            f,
                            ...,
                            tmp=tmp,
                            tmp_0=tmp_0,
                            tmp_0_1=tmp_0_1,
                            tmp_0_1_2=tmp_0_1_2,
                        )

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond, r_return: (cond) & (~(r_return)),
                    cond,
                    ...,
                    cond=cond,
                    r_return=r_return,
                )

            if True:  # scope
                cond_0_1_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros((), dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1_2: ~(cond_0_0_1_2),
                    cond_0_1_0_1_2_3_4_5,
                    ...,
                    cond_0_0_1_2=cond_0_0_1_2,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5):
                    if True:  # scope
                        cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2_3_4_5,
                            lambda ax: utils._cast_bool(
                                xp,
                                (ax)
                                > (
                                    xp.full(
                                        (), 3.3730965, dtype=xp.float32, device=device
                                    )
                                ),
                            ),
                            cond_0_0_0,
                            ...,
                            ax=ax,
                        )
                        if True:  # scope
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5,
                                lambda cond_0_0_0: cond_0_0_0,
                                cond_0_1_2_0,
                                ...,
                                cond_0_0_0=cond_0_0_0,
                            )
                            if xp.any(cond_0_1_2_0):
                                if True:  # scope
                                    cond_0_1_2_3: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda x: utils._cast_bool(
                                            xp,
                                            (x)
                                            >= (
                                                xp.full(
                                                    (),
                                                    8180.0,
                                                    dtype=xp.float32,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_2_3,
                                        ...,
                                        x=x,
                                    )
                                    if xp.any(cond_0_1_2_3):
                                        r: utils.ShapedArray[
                                            Shape, Device, utils.float16
                                        ] = xp.zeros(
                                            (), dtype=utils._float16(xp), device=device
                                        )
                                        if True:  # scope
                                            cond_0_1_0_0: utils.ShapedArray[
                                                Shape, Device, utils.bool
                                            ] = xp.zeros(
                                                (), dtype=xp.bool, device=device
                                            )
                                            cond_0_1_0_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda x: utils._cast_bool(
                                                    xp,
                                                    (x)
                                                    > (
                                                        xp.full(
                                                            (),
                                                            8180.0,
                                                            dtype=xp.float32,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                cond_0_1_0_0,
                                                ...,
                                                x=x,
                                            )
                                            if True:  # scope
                                                cond_0_1_2_3_4: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3,
                                                        lambda cond_0_1_0_0: (
                                                            cond_0_1_0_0
                                                        ),
                                                        cond_0_1_2_3_4,
                                                        ...,
                                                        cond_0_1_0_0=cond_0_1_0_0,
                                                    )
                                                )
                                                if xp.any(cond_0_1_2_3_4):
                                                    r = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4,
                                                        lambda: xp.full(
                                                            (),
                                                            float("inf"),
                                                            dtype=utils._float16(xp),
                                                            device=device,
                                                        ),
                                                        r,
                                                        ...,
                                                    )

                                                cond_0_1_2_3 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3,
                                                        lambda cond_0_1_2_3, r_return: (
                                                            (cond_0_1_2_3)
                                                            & (~(r_return))
                                                        ),
                                                        cond_0_1_2_3,
                                                        ...,
                                                        cond_0_1_2_3=cond_0_1_2_3,
                                                        r_return=r_return,
                                                    )
                                                )

                                            if True:  # scope
                                                cond_0_1_2_3_4_0: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4_0 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3,
                                                        lambda cond_0_1_0_0: (
                                                            ~(cond_0_1_0_0)
                                                        ),
                                                        cond_0_1_2_3_4_0,
                                                        ...,
                                                        cond_0_1_0_0=cond_0_1_0_0,
                                                    )
                                                )
                                                if xp.any(cond_0_1_2_3_4_0):
                                                    r = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0,
                                                        lambda: xp.full(
                                                            (),
                                                            65500.0,
                                                            dtype=utils._float16(xp),
                                                            device=device,
                                                        ),
                                                        r,
                                                        ...,
                                                    )

                                                cond_0_1_2_3 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3,
                                                        lambda cond_0_1_2_3, r_return: (
                                                            (cond_0_1_2_3)
                                                            & (~(r_return))
                                                        ),
                                                        cond_0_1_2_3,
                                                        ...,
                                                        cond_0_1_2_3=cond_0_1_2_3,
                                                        r_return=r_return,
                                                    )
                                                )

                                        if True:  # scope
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3,
                                                lambda r: r,
                                                out,
                                                ...,
                                                r=r,
                                            )
                                            if True:  # scope
                                                r_return = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3,
                                                    lambda: xp.full(
                                                        (),
                                                        True,
                                                        dtype=xp.bool,
                                                        device=device,
                                                    ),
                                                    r_return,
                                                    ...,
                                                )
                                                if xp.all(r_return):
                                                    return out

                                                cond_0_1_2_3 = (
                                                    utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3,
                                                        lambda: xp.full(
                                                            (),
                                                            False,
                                                            dtype=xp.bool,
                                                            device=device,
                                                        ),
                                                        cond_0_1_2_3,
                                                        ...,
                                                    )
                                                )

                                    cond_0_1_2_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda cond_0_1_2_0, r_return: (
                                            (cond_0_1_2_0) & (~(r_return))
                                        ),
                                        cond_0_1_2_0,
                                        ...,
                                        cond_0_1_2_0=cond_0_1_2_0,
                                        r_return=r_return,
                                    )

                                lz: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                if True:  # scope
                                    tmp_0_1_2_3: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    tmp_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda z: as_ln(xp, device, z),
                                        tmp_0_1_2_3,
                                        ...,
                                        z=z,
                                    )
                                    lz = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda tmp_0_1_2_3: tmp_0_1_2_3,
                                        lz,
                                        ...,
                                        tmp_0_1_2_3=tmp_0_1_2_3,
                                    )

                                f = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda z, lz: (
                                        (
                                            (
                                                (z)
                                                - (
                                                    xp.full(
                                                        (),
                                                        0.5,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                            * (
                                                (lz)
                                                - (
                                                    xp.full(
                                                        (),
                                                        1.0,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                        )
                                        + (
                                            xp.full(
                                                (),
                                                0.4189385332046727,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    ),
                                    f,
                                    ...,
                                    z=z,
                                    lz=lz,
                                )
                                iz: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                iz = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda z: (
                                        (
                                            xp.full(
                                                (), 1.0, dtype=xp.float64, device=device
                                            )
                                        )
                                        / (z)
                                    ),
                                    iz,
                                    ...,
                                    z=z,
                                )
                                iz2: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros((), dtype=xp.float64, device=device)
                                )
                                iz2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda iz: (iz) * (iz),
                                    iz2,
                                    ...,
                                    iz=iz,
                                )
                                if True:  # scope
                                    cond_0_1_0_0_1: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_0_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda ax: utils._cast_bool(
                                            xp,
                                            (ax)
                                            > (
                                                xp.full(
                                                    (),
                                                    1198.0,
                                                    dtype=xp.float32,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_0_0_1,
                                        ...,
                                        ax=ax,
                                    )
                                    if True:  # scope
                                        cond_0_1_2_3_0: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda cond_0_1_0_0_1: cond_0_1_0_0_1,
                                            cond_0_1_2_3_0,
                                            ...,
                                            cond_0_1_0_0_1=cond_0_1_0_0_1,
                                        )
                                        if xp.any(cond_0_1_2_3_0):
                                            f = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0,
                                                lambda f, iz: (
                                                    (f)
                                                    + (
                                                        (iz)
                                                        * (
                                                            xp.full(
                                                                (),
                                                                0.08333333333333333,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                ),
                                                f,
                                                ...,
                                                f=f,
                                                iz=iz,
                                            )

                                        cond_0_1_2_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda cond_0_1_2_0, r_return: (
                                                (cond_0_1_2_0) & (~(r_return))
                                            ),
                                            cond_0_1_2_0,
                                            ...,
                                            cond_0_1_2_0=cond_0_1_2_0,
                                            r_return=r_return,
                                        )

                                    if True:  # scope
                                        cond_0_1_2_3_0_1: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda cond_0_1_0_0_1: ~(cond_0_1_0_0_1),
                                            cond_0_1_2_3_0_1,
                                            ...,
                                            cond_0_1_0_0_1=cond_0_1_0_0_1,
                                        )
                                        if xp.any(cond_0_1_2_3_0_1):
                                            if True:  # scope
                                                cond_0_1_2_0_0: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_0_0 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1,
                                                    lambda ax: utils._cast_bool(
                                                        xp,
                                                        (ax)
                                                        > (
                                                            xp.full(
                                                                (),
                                                                73.90082,
                                                                dtype=xp.float32,
                                                                device=device,
                                                            )
                                                        ),
                                                    ),
                                                    cond_0_1_2_0_0,
                                                    ...,
                                                    ax=ax,
                                                )
                                                if True:  # scope
                                                    cond_0_1_2_3_4_0_1: utils.ShapedArray[
                                                        Shape, Device, utils.bool
                                                    ] = xp.zeros(
                                                        (), dtype=xp.bool, device=device
                                                    )
                                                    cond_0_1_2_3_4_0_1 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1,
                                                        lambda cond_0_1_2_0_0: (
                                                            cond_0_1_2_0_0
                                                        ),
                                                        cond_0_1_2_3_4_0_1,
                                                        ...,
                                                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                                                    )
                                                    if xp.any(cond_0_1_2_3_4_0_1):
                                                        f = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1,
                                                            lambda f, iz, iz2: (
                                                                (f)
                                                                + (
                                                                    (iz)
                                                                    * (
                                                                        (
                                                                            xp.full(
                                                                                (),
                                                                                0.08333333332119137,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            )
                                                                        )
                                                                        + (
                                                                            (iz2)
                                                                            * (
                                                                                xp.full(
                                                                                    (),
                                                                                    -0.002777571142708969,
                                                                                    dtype=xp.float64,
                                                                                    device=device,
                                                                                )
                                                                            )
                                                                        )
                                                                    )
                                                                )
                                                            ),
                                                            f,
                                                            ...,
                                                            f=f,
                                                            iz=iz,
                                                            iz2=iz2,
                                                        )

                                                    cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1,
                                                        lambda cond_0_1_2_3_0_1, r_return: (
                                                            (cond_0_1_2_3_0_1)
                                                            & (~(r_return))
                                                        ),
                                                        cond_0_1_2_3_0_1,
                                                        ...,
                                                        cond_0_1_2_3_0_1=cond_0_1_2_3_0_1,
                                                        r_return=r_return,
                                                    )

                                                if True:  # scope
                                                    cond_0_1_2_3_4_0_1_2: utils.ShapedArray[
                                                        Shape, Device, utils.bool
                                                    ] = xp.zeros(
                                                        (), dtype=xp.bool, device=device
                                                    )
                                                    cond_0_1_2_3_4_0_1_2 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1,
                                                        lambda cond_0_1_2_0_0: (
                                                            ~(cond_0_1_2_0_0)
                                                        ),
                                                        cond_0_1_2_3_4_0_1_2,
                                                        ...,
                                                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                                                    )
                                                    if xp.any(cond_0_1_2_3_4_0_1_2):
                                                        if True:  # scope
                                                            cond_0_1_2_3_0_0: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.bool,
                                                            ] = xp.zeros(
                                                                (),
                                                                dtype=xp.bool,
                                                                device=device,
                                                            )
                                                            cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0_1_2,
                                                                lambda ax: (
                                                                    utils._cast_bool(
                                                                        xp,
                                                                        (ax)
                                                                        > (
                                                                            xp.full(
                                                                                (),
                                                                                10.666667,
                                                                                dtype=xp.float32,
                                                                                device=device,
                                                                            )
                                                                        ),
                                                                    )
                                                                ),
                                                                cond_0_1_2_3_0_0,
                                                                ...,
                                                                ax=ax,
                                                            )
                                                            if True:  # scope
                                                                cond_0_1_2_3_4_5: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.bool,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                )
                                                                cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_0_1_2,
                                                                    lambda cond_0_1_2_3_0_0: (
                                                                        cond_0_1_2_3_0_0
                                                                    ),
                                                                    cond_0_1_2_3_4_5,
                                                                    ...,
                                                                    cond_0_1_2_3_0_0=cond_0_1_2_3_0_0,
                                                                )
                                                                if xp.any(
                                                                    cond_0_1_2_3_4_5
                                                                ):
                                                                    iz4: utils.ShapedArray[
                                                                        Shape,
                                                                        Device,
                                                                        utils.float64,
                                                                    ] = xp.zeros(
                                                                        (),
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    )
                                                                    iz4 = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5,
                                                                        lambda iz2: (
                                                                            (iz2)
                                                                            * (iz2)
                                                                        ),
                                                                        iz4,
                                                                        ...,
                                                                        iz2=iz2,
                                                                    )
                                                                    f = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5,
                                                                        lambda f, iz, iz2, iz4: (
                                                                            (f)
                                                                            + (
                                                                                (iz)
                                                                                * (
                                                                                    (
                                                                                        (
                                                                                            xp.full(
                                                                                                (),
                                                                                                0.08333333333290953,
                                                                                                dtype=xp.float64,
                                                                                                device=device,
                                                                                            )
                                                                                        )
                                                                                        + (
                                                                                            (
                                                                                                iz2
                                                                                            )
                                                                                            * (
                                                                                                xp.full(
                                                                                                    (),
                                                                                                    -0.0027777773522524095,
                                                                                                    dtype=xp.float64,
                                                                                                    device=device,
                                                                                                )
                                                                                            )
                                                                                        )
                                                                                    )
                                                                                    + (
                                                                                        (
                                                                                            iz4
                                                                                        )
                                                                                        * (
                                                                                            (
                                                                                                xp.full(
                                                                                                    (),
                                                                                                    0.0007935128869641844,
                                                                                                    dtype=xp.float64,
                                                                                                    device=device,
                                                                                                )
                                                                                            )
                                                                                            + (
                                                                                                (
                                                                                                    iz2
                                                                                                )
                                                                                                * (
                                                                                                    xp.full(
                                                                                                        (),
                                                                                                        -0.0005771890268644819,
                                                                                                        dtype=xp.float64,
                                                                                                        device=device,
                                                                                                    )
                                                                                                )
                                                                                            )
                                                                                        )
                                                                                    )
                                                                                )
                                                                            )
                                                                        ),
                                                                        f,
                                                                        ...,
                                                                        f=f,
                                                                        iz=iz,
                                                                        iz2=iz2,
                                                                        iz4=iz4,
                                                                    )

                                                                cond_0_1_2_3_4_0_1_2 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_0_1_2,
                                                                    lambda cond_0_1_2_3_4_0_1_2, r_return: (
                                                                        (
                                                                            cond_0_1_2_3_4_0_1_2
                                                                        )
                                                                        & (~(r_return))
                                                                    ),
                                                                    cond_0_1_2_3_4_0_1_2,
                                                                    ...,
                                                                    cond_0_1_2_3_4_0_1_2=cond_0_1_2_3_4_0_1_2,
                                                                    r_return=r_return,
                                                                )

                                                            if True:  # scope
                                                                cond_0_1_2_3_4_5_0: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.bool,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.bool,
                                                                    device=device,
                                                                )
                                                                cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_0_1_2,
                                                                    lambda cond_0_1_2_3_0_0: (
                                                                        ~(
                                                                            cond_0_1_2_3_0_0
                                                                        )
                                                                    ),
                                                                    cond_0_1_2_3_4_5_0,
                                                                    ...,
                                                                    cond_0_1_2_3_0_0=cond_0_1_2_3_0_0,
                                                                )
                                                                if xp.any(
                                                                    cond_0_1_2_3_4_5_0
                                                                ):
                                                                    iz4_0: utils.ShapedArray[
                                                                        Shape,
                                                                        Device,
                                                                        utils.float64,
                                                                    ] = xp.zeros(
                                                                        (),
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    )
                                                                    iz4_0 = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0,
                                                                        lambda iz2: (
                                                                            (iz2)
                                                                            * (iz2)
                                                                        ),
                                                                        iz4_0,
                                                                        ...,
                                                                        iz2=iz2,
                                                                    )
                                                                    iz8: utils.ShapedArray[
                                                                        Shape,
                                                                        Device,
                                                                        utils.float64,
                                                                    ] = xp.zeros(
                                                                        (),
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    )
                                                                    iz8 = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0,
                                                                        lambda iz4_0: (
                                                                            (iz4_0)
                                                                            * (iz4_0)
                                                                        ),
                                                                        iz8,
                                                                        ...,
                                                                        iz4_0=iz4_0,
                                                                    )
                                                                    p: utils.ShapedArray[
                                                                        Shape,
                                                                        Device,
                                                                        utils.float64,
                                                                    ] = xp.zeros(
                                                                        (),
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    )
                                                                    p = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0,
                                                                        lambda iz2, iz4_0, iz8: (
                                                                            (
                                                                                (
                                                                                    (
                                                                                        xp.full(
                                                                                            (),
                                                                                            0.08333333333309598,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        )
                                                                                    )
                                                                                    + (
                                                                                        (
                                                                                            iz2
                                                                                        )
                                                                                        * (
                                                                                            xp.full(
                                                                                                (),
                                                                                                -0.002777777717605562,
                                                                                                dtype=xp.float64,
                                                                                                device=device,
                                                                                            )
                                                                                        )
                                                                                    )
                                                                                )
                                                                                + (
                                                                                    (
                                                                                        iz4_0
                                                                                    )
                                                                                    * (
                                                                                        (
                                                                                            xp.full(
                                                                                                (),
                                                                                                0.0007936447627791816,
                                                                                                dtype=xp.float64,
                                                                                                device=device,
                                                                                            )
                                                                                        )
                                                                                        + (
                                                                                            (
                                                                                                iz2
                                                                                            )
                                                                                            * (
                                                                                                xp.full(
                                                                                                    (),
                                                                                                    -0.0005949176485969618,
                                                                                                    dtype=xp.float64,
                                                                                                    device=device,
                                                                                                )
                                                                                            )
                                                                                        )
                                                                                    )
                                                                                )
                                                                            )
                                                                            + (
                                                                                (iz8)
                                                                                * (
                                                                                    (
                                                                                        (
                                                                                            xp.full(
                                                                                                (),
                                                                                                0.0008316045241367893,
                                                                                                dtype=xp.float64,
                                                                                                device=device,
                                                                                            )
                                                                                        )
                                                                                        + (
                                                                                            (
                                                                                                iz2
                                                                                            )
                                                                                            * (
                                                                                                xp.full(
                                                                                                    (),
                                                                                                    -0.0017144163881980096,
                                                                                                    dtype=xp.float64,
                                                                                                    device=device,
                                                                                                )
                                                                                            )
                                                                                        )
                                                                                    )
                                                                                    + (
                                                                                        (
                                                                                            iz4_0
                                                                                        )
                                                                                        * (
                                                                                            (
                                                                                                xp.full(
                                                                                                    (),
                                                                                                    0.003738059988828462,
                                                                                                    dtype=xp.float64,
                                                                                                    device=device,
                                                                                                )
                                                                                            )
                                                                                            + (
                                                                                                (
                                                                                                    iz2
                                                                                                )
                                                                                                * (
                                                                                                    xp.full(
                                                                                                        (),
                                                                                                        -0.00511695529630956,
                                                                                                        dtype=xp.float64,
                                                                                                        device=device,
                                                                                                    )
                                                                                                )
                                                                                            )
                                                                                        )
                                                                                    )
                                                                                )
                                                                            )
                                                                        ),
                                                                        p,
                                                                        ...,
                                                                        iz2=iz2,
                                                                        iz4_0=iz4_0,
                                                                        iz8=iz8,
                                                                    )
                                                                    f = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0,
                                                                        lambda f, iz, p: (
                                                                            (f)
                                                                            + (
                                                                                (iz)
                                                                                * (p)
                                                                            )
                                                                        ),
                                                                        f,
                                                                        ...,
                                                                        f=f,
                                                                        iz=iz,
                                                                        p=p,
                                                                    )

                                                                cond_0_1_2_3_4_0_1_2 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_0_1_2,
                                                                    lambda cond_0_1_2_3_4_0_1_2, r_return: (
                                                                        (
                                                                            cond_0_1_2_3_4_0_1_2
                                                                        )
                                                                        & (~(r_return))
                                                                    ),
                                                                    cond_0_1_2_3_4_0_1_2,
                                                                    ...,
                                                                    cond_0_1_2_3_4_0_1_2=cond_0_1_2_3_4_0_1_2,
                                                                    r_return=r_return,
                                                                )

                                                    cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_0_1,
                                                        lambda cond_0_1_2_3_0_1, r_return: (
                                                            (cond_0_1_2_3_0_1)
                                                            & (~(r_return))
                                                        ),
                                                        cond_0_1_2_3_0_1,
                                                        ...,
                                                        cond_0_1_2_3_0_1=cond_0_1_2_3_0_1,
                                                        r_return=r_return,
                                                    )

                                        cond_0_1_2_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda cond_0_1_2_0, r_return: (
                                                (cond_0_1_2_0) & (~(r_return))
                                            ),
                                            cond_0_1_2_0,
                                            ...,
                                            cond_0_1_2_0=cond_0_1_2_0,
                                            r_return=r_return,
                                        )

                                if True:  # scope
                                    cond_0_1_2_3_0_1_2: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda x: utils._cast_bool(
                                            xp,
                                            (x)
                                            < (
                                                xp.full(
                                                    (),
                                                    0.0,
                                                    dtype=xp.float32,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_2_3_0_1_2,
                                        ...,
                                        x=x,
                                    )
                                    if xp.any(cond_0_1_2_3_0_1_2):
                                        f = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2,
                                            lambda f, lz: (
                                                (
                                                    (
                                                        xp.full(
                                                            (),
                                                            1.1447298858494002,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    - (f)
                                                )
                                                - (lz)
                                            ),
                                            f,
                                            ...,
                                            f=f,
                                            lz=lz,
                                        )
                                        lp: utils.ShapedArray[
                                            Shape, Device, utils.float64
                                        ] = xp.zeros(
                                            (), dtype=xp.float64, device=device
                                        )
                                        if True:  # scope
                                            tmp_0_0: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            tmp_0_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2,
                                                lambda x, fx: as_sinpi(
                                                    xp,
                                                    device,
                                                    xp.astype((x) - (fx), xp.float64),
                                                ),
                                                tmp_0_0,
                                                ...,
                                                x=x,
                                                fx=fx,
                                            )
                                            tmp_0_1_0: utils.ShapedArray[
                                                Shape, Device, utils.float64
                                            ] = xp.zeros(
                                                (), dtype=xp.float64, device=device
                                            )
                                            tmp_0_1_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2,
                                                lambda tmp_0_0: as_ln(
                                                    xp, device, tmp_0_0
                                                ),
                                                tmp_0_1_0,
                                                ...,
                                                tmp_0_0=tmp_0_0,
                                            )
                                            lp = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2,
                                                lambda tmp_0_1_0: tmp_0_1_0,
                                                lp,
                                                ...,
                                                tmp_0_1_0=tmp_0_1_0,
                                            )

                                        f = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0_1_2,
                                            lambda f, lp: (f) - (lp),
                                            f,
                                            ...,
                                            f=f,
                                            lp=lp,
                                        )

                                    cond_0_1_2_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda cond_0_1_2_0, r_return: (
                                            (cond_0_1_2_0) & (~(r_return))
                                        ),
                                        cond_0_1_2_0,
                                        ...,
                                        cond_0_1_2_0=cond_0_1_2_0,
                                        r_return=r_return,
                                    )

                            cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5,
                                lambda cond_0_1_0_1_2_3_4_5, r_return: (
                                    (cond_0_1_0_1_2_3_4_5) & (~(r_return))
                                ),
                                cond_0_1_0_1_2_3_4_5,
                                ...,
                                cond_0_1_0_1_2_3_4_5=cond_0_1_0_1_2_3_4_5,
                                r_return=r_return,
                            )

                        if True:  # scope
                            cond_0_1_2_0_1: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5,
                                lambda cond_0_0_0: ~(cond_0_0_0),
                                cond_0_1_2_0_1,
                                ...,
                                cond_0_0_0=cond_0_0_0,
                            )
                            if xp.any(cond_0_1_2_0_1):
                                if True:  # scope
                                    tmp_0_1_2_3_4: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    tmp_0_1_2_3_4 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda z: (
                                            (
                                                (
                                                    (z)
                                                    - (
                                                        xp.full(
                                                            (),
                                                            1.0,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                                * (
                                                    (z)
                                                    - (
                                                        xp.full(
                                                            (),
                                                            2.0,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                            * (
                                                xp.full(
                                                    (),
                                                    4.949273735344536,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        ),
                                        tmp_0_1_2_3_4,
                                        ...,
                                        z=z,
                                    )
                                    tmp_0_0_1: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    tmp_0_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda z: as_r7(
                                            xp,
                                            device,
                                            z,
                                            utils.Constant.eval(
                                                xp, device, lut_0_1_2_3_4_5_6_7_8
                                            ),
                                        ),
                                        tmp_0_0_1,
                                        ...,
                                        z=z,
                                    )
                                    tmp_0_1_0_1: utils.ShapedArray[
                                        Shape, Device, utils.float64
                                    ] = xp.zeros((), dtype=xp.float64, device=device)
                                    tmp_0_1_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda z: as_r8(
                                            xp,
                                            device,
                                            z,
                                            utils.Constant.eval(
                                                xp, device, lut_0_1_2_3_4_5_6_7_8_9
                                            ),
                                        ),
                                        tmp_0_1_0_1,
                                        ...,
                                        z=z,
                                    )
                                    f = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda tmp_0_1_2_3_4, tmp_0_0_1, tmp_0_1_0_1: (
                                            ((tmp_0_1_2_3_4) * (tmp_0_0_1))
                                            / (tmp_0_1_0_1)
                                        ),
                                        f,
                                        ...,
                                        tmp_0_1_2_3_4=tmp_0_1_2_3_4,
                                        tmp_0_0_1=tmp_0_0_1,
                                        tmp_0_1_0_1=tmp_0_1_0_1,
                                    )

                                if True:  # scope
                                    cond_0_1_2_3_0_1_2_3: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros((), dtype=xp.bool, device=device)
                                    cond_0_1_2_3_0_1_2_3 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda x: utils._cast_bool(
                                            xp,
                                            (x)
                                            < (
                                                xp.full(
                                                    (),
                                                    0.0,
                                                    dtype=xp.float32,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_2_3_0_1_2_3,
                                        ...,
                                        x=x,
                                    )
                                    if xp.any(cond_0_1_2_3_0_1_2_3):
                                        if True:  # scope
                                            cond_0_1_0_0_1_2: utils.ShapedArray[
                                                Shape, Device, utils.bool
                                            ] = xp.zeros(
                                                (), dtype=xp.bool, device=device
                                            )
                                            cond_0_1_0_0_1_2 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_0_1_2_3,
                                                lambda t: (
                                                    (
                                                        utils._cast_bool(
                                                            xp,
                                                            (
                                                                utils._view_float32_as_uint32(
                                                                    xp, t
                                                                )
                                                            )
                                                            < (
                                                                xp.full(
                                                                    (),
                                                                    1076894611,
                                                                    dtype=xp.uint32,
                                                                    device=device,
                                                                )
                                                            ),
                                                        )
                                                    )
                                                    & (
                                                        utils._cast_bool(
                                                            xp,
                                                            (
                                                                utils._view_float32_as_uint32(
                                                                    xp, t
                                                                )
                                                            )
                                                            > (
                                                                xp.full(
                                                                    (),
                                                                    1076860354,
                                                                    dtype=xp.uint32,
                                                                    device=device,
                                                                )
                                                            ),
                                                        )
                                                    )
                                                ),
                                                cond_0_1_0_0_1_2,
                                                ...,
                                                t=t,
                                            )
                                            if True:  # scope
                                                cond_0_1_2_3_4_0_1_2_3: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4_0_1_2_3 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3,
                                                    lambda cond_0_1_0_0_1_2: (
                                                        cond_0_1_0_0_1_2
                                                    ),
                                                    cond_0_1_2_3_4_0_1_2_3,
                                                    ...,
                                                    cond_0_1_0_0_1_2=cond_0_1_0_0_1_2,
                                                )
                                                if xp.any(cond_0_1_2_3_4_0_1_2_3):
                                                    h: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    h = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3,
                                                        lambda s: (
                                                            (
                                                                (s)
                                                                + (
                                                                    xp.full(
                                                                        (),
                                                                        2.7476826467274127,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    )
                                                                )
                                                            )
                                                            - (
                                                                xp.full(
                                                                    (),
                                                                    9.055340329338315e-17,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                        ),
                                                        h,
                                                        ...,
                                                        s=s,
                                                    )
                                                    h2: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    h2 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3,
                                                        lambda h: (h) * (h),
                                                        h2,
                                                        ...,
                                                        h=h,
                                                    )
                                                    h4: utils.ShapedArray[
                                                        Shape, Device, utils.float64
                                                    ] = xp.zeros(
                                                        (),
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                    h4 = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3,
                                                        lambda h2: (h2) * (h2),
                                                        h4,
                                                        ...,
                                                        h2=h2,
                                                    )
                                                    f = utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_0_1_2_3,
                                                        lambda h, h2, h4: (
                                                            (h)
                                                            * (
                                                                (
                                                                    (
                                                                        (
                                                                            xp.full(
                                                                                (),
                                                                                -1.9143501856115988,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            )
                                                                        )
                                                                        + (
                                                                            (h)
                                                                            * (
                                                                                xp.full(
                                                                                    (),
                                                                                    9.57518947570967,
                                                                                    dtype=xp.float64,
                                                                                    device=device,
                                                                                )
                                                                            )
                                                                        )
                                                                    )
                                                                    + (
                                                                        (h2)
                                                                        * (
                                                                            (
                                                                                xp.full(
                                                                                    (),
                                                                                    -20.095134916873302,
                                                                                    dtype=xp.float64,
                                                                                    device=device,
                                                                                )
                                                                            )
                                                                            + (
                                                                                (h)
                                                                                * (
                                                                                    xp.full(
                                                                                        (),
                                                                                        62.627282710722085,
                                                                                        dtype=xp.float64,
                                                                                        device=device,
                                                                                    )
                                                                                )
                                                                            )
                                                                        )
                                                                    )
                                                                )
                                                                + (
                                                                    (h4)
                                                                    * (
                                                                        (
                                                                            (
                                                                                xp.full(
                                                                                    (),
                                                                                    -194.766146075866,
                                                                                    dtype=xp.float64,
                                                                                    device=device,
                                                                                )
                                                                            )
                                                                            + (
                                                                                (h)
                                                                                * (
                                                                                    xp.full(
                                                                                        (),
                                                                                        646.9063894581668,
                                                                                        dtype=xp.float64,
                                                                                        device=device,
                                                                                    )
                                                                                )
                                                                            )
                                                                        )
                                                                        + (
                                                                            (h2)
                                                                            * (
                                                                                (
                                                                                    xp.full(
                                                                                        (),
                                                                                        -2194.0017863504936,
                                                                                        dtype=xp.float64,
                                                                                        device=device,
                                                                                    )
                                                                                )
                                                                                + (
                                                                                    (h)
                                                                                    * (
                                                                                        xp.full(
                                                                                            (),
                                                                                            7596.5102418865035,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        )
                                                                                    )
                                                                                )
                                                                            )
                                                                        )
                                                                    )
                                                                )
                                                            )
                                                        ),
                                                        f,
                                                        ...,
                                                        h=h,
                                                        h2=h2,
                                                        h4=h4,
                                                    )

                                                cond_0_1_2_3_0_1_2_3 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3,
                                                    lambda cond_0_1_2_3_0_1_2_3, r_return: (
                                                        (cond_0_1_2_3_0_1_2_3)
                                                        & (~(r_return))
                                                    ),
                                                    cond_0_1_2_3_0_1_2_3,
                                                    ...,
                                                    cond_0_1_2_3_0_1_2_3=cond_0_1_2_3_0_1_2_3,
                                                    r_return=r_return,
                                                )

                                            if True:  # scope
                                                cond_0_1_2_3_4_0_1_2_3_4: utils.ShapedArray[
                                                    Shape, Device, utils.bool
                                                ] = xp.zeros(
                                                    (), dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4_0_1_2_3_4 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3,
                                                    lambda cond_0_1_0_0_1_2: (
                                                        ~(cond_0_1_0_0_1_2)
                                                    ),
                                                    cond_0_1_2_3_4_0_1_2_3_4,
                                                    ...,
                                                    cond_0_1_0_0_1_2=cond_0_1_0_0_1_2,
                                                )
                                                if xp.any(cond_0_1_2_3_4_0_1_2_3_4):
                                                    if True:  # scope
                                                        cond_0_1_2_0_0_1: utils.ShapedArray[
                                                            Shape, Device, utils.bool
                                                        ] = xp.zeros(
                                                            (),
                                                            dtype=xp.bool,
                                                            device=device,
                                                        )
                                                        cond_0_1_2_0_0_1 = utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_0_1_2_3_4,
                                                            lambda t: (
                                                                (
                                                                    utils._cast_bool(
                                                                        xp,
                                                                        (
                                                                            utils._view_float32_as_uint32(
                                                                                xp, t
                                                                            )
                                                                        )
                                                                        > (
                                                                            xp.full(
                                                                                (),
                                                                                1075637451,
                                                                                dtype=xp.uint32,
                                                                                device=device,
                                                                            )
                                                                        ),
                                                                    )
                                                                )
                                                                & (
                                                                    utils._cast_bool(
                                                                        xp,
                                                                        (
                                                                            utils._view_float32_as_uint32(
                                                                                xp, t
                                                                            )
                                                                        )
                                                                        < (
                                                                            xp.full(
                                                                                (),
                                                                                1075680714,
                                                                                dtype=xp.uint32,
                                                                                device=device,
                                                                            )
                                                                        ),
                                                                    )
                                                                )
                                                            ),
                                                            cond_0_1_2_0_0_1,
                                                            ...,
                                                            t=t,
                                                        )
                                                        if True:  # scope
                                                            cond_0_1_2_3_4_5_0_1: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.bool,
                                                            ] = xp.zeros(
                                                                (),
                                                                dtype=xp.bool,
                                                                device=device,
                                                            )
                                                            cond_0_1_2_3_4_5_0_1 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0_1_2_3_4,
                                                                lambda cond_0_1_2_0_0_1: (
                                                                    cond_0_1_2_0_0_1
                                                                ),
                                                                cond_0_1_2_3_4_5_0_1,
                                                                ...,
                                                                cond_0_1_2_0_0_1=cond_0_1_2_0_0_1,
                                                            )
                                                            if xp.any(
                                                                cond_0_1_2_3_4_5_0_1
                                                            ):
                                                                h_0: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.float64,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                                h_0 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1,
                                                                    lambda s: (
                                                                        (
                                                                            (s)
                                                                            + (
                                                                                xp.full(
                                                                                    (),
                                                                                    2.4570247382208006,
                                                                                    dtype=xp.float64,
                                                                                    device=device,
                                                                                )
                                                                            )
                                                                        )
                                                                        + (
                                                                            xp.full(
                                                                                (),
                                                                                3.7075610815513266e-17,
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            )
                                                                        )
                                                                    ),
                                                                    h_0,
                                                                    ...,
                                                                    s=s,
                                                                )
                                                                h2_0: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.float64,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                                h2_0 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1,
                                                                    lambda h_0: (
                                                                        (h_0) * (h_0)
                                                                    ),
                                                                    h2_0,
                                                                    ...,
                                                                    h_0=h_0,
                                                                )
                                                                h4_0: utils.ShapedArray[
                                                                    Shape,
                                                                    Device,
                                                                    utils.float64,
                                                                ] = xp.zeros(
                                                                    (),
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                                h4_0 = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1,
                                                                    lambda h2_0: (
                                                                        (h2_0) * (h2_0)
                                                                    ),
                                                                    h4_0,
                                                                    ...,
                                                                    h2_0=h2_0,
                                                                )
                                                                f = utils._apply_where_with_out(
                                                                    xp,
                                                                    cond_0_1_2_3_4_5_0_1,
                                                                    lambda h_0, h2_0, h4_0: (
                                                                        (h_0)
                                                                        * (
                                                                            (
                                                                                (
                                                                                    (
                                                                                        xp.full(
                                                                                            (),
                                                                                            1.5156034480216574,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        )
                                                                                    )
                                                                                    + (
                                                                                        (
                                                                                            h_0
                                                                                        )
                                                                                        * (
                                                                                            xp.full(
                                                                                                (),
                                                                                                4.858320951634164,
                                                                                                dtype=xp.float64,
                                                                                                device=device,
                                                                                            )
                                                                                        )
                                                                                    )
                                                                                )
                                                                                + (
                                                                                    (
                                                                                        h2_0
                                                                                    )
                                                                                    * (
                                                                                        (
                                                                                            xp.full(
                                                                                                (),
                                                                                                1.411291143065722,
                                                                                                dtype=xp.float64,
                                                                                                device=device,
                                                                                            )
                                                                                        )
                                                                                        + (
                                                                                            (
                                                                                                h_0
                                                                                            )
                                                                                            * (
                                                                                                xp.full(
                                                                                                    (),
                                                                                                    8.721782533183026,
                                                                                                    dtype=xp.float64,
                                                                                                    device=device,
                                                                                                )
                                                                                            )
                                                                                        )
                                                                                    )
                                                                                )
                                                                            )
                                                                            + (
                                                                                (h4_0)
                                                                                * (
                                                                                    (
                                                                                        (
                                                                                            xp.full(
                                                                                                (),
                                                                                                5.8004160810161975,
                                                                                                dtype=xp.float64,
                                                                                                device=device,
                                                                                            )
                                                                                        )
                                                                                        + (
                                                                                            (
                                                                                                h_0
                                                                                            )
                                                                                            * (
                                                                                                xp.full(
                                                                                                    (),
                                                                                                    24.828757532203195,
                                                                                                    dtype=xp.float64,
                                                                                                    device=device,
                                                                                                )
                                                                                            )
                                                                                        )
                                                                                    )
                                                                                    + (
                                                                                        (
                                                                                            h2_0
                                                                                        )
                                                                                        * (
                                                                                            xp.full(
                                                                                                (),
                                                                                                23.995763760665245,
                                                                                                dtype=xp.float64,
                                                                                                device=device,
                                                                                            )
                                                                                        )
                                                                                    )
                                                                                )
                                                                            )
                                                                        )
                                                                    ),
                                                                    f,
                                                                    ...,
                                                                    h_0=h_0,
                                                                    h2_0=h2_0,
                                                                    h4_0=h4_0,
                                                                )

                                                            cond_0_1_2_3_4_0_1_2_3_4 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0_1_2_3_4,
                                                                lambda cond_0_1_2_3_4_0_1_2_3_4, r_return: (
                                                                    (
                                                                        cond_0_1_2_3_4_0_1_2_3_4
                                                                    )
                                                                    & (~(r_return))
                                                                ),
                                                                cond_0_1_2_3_4_0_1_2_3_4,
                                                                ...,
                                                                cond_0_1_2_3_4_0_1_2_3_4=cond_0_1_2_3_4_0_1_2_3_4,
                                                                r_return=r_return,
                                                            )

                                                        if True:  # scope
                                                            cond_0_1_2_3_4_5_0_1_2: utils.ShapedArray[
                                                                Shape,
                                                                Device,
                                                                utils.bool,
                                                            ] = xp.zeros(
                                                                (),
                                                                dtype=xp.bool,
                                                                device=device,
                                                            )
                                                            cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0_1_2_3_4,
                                                                lambda cond_0_1_2_0_0_1: (
                                                                    ~(cond_0_1_2_0_0_1)
                                                                ),
                                                                cond_0_1_2_3_4_5_0_1_2,
                                                                ...,
                                                                cond_0_1_2_0_0_1=cond_0_1_2_0_0_1,
                                                            )
                                                            if xp.any(
                                                                cond_0_1_2_3_4_5_0_1_2
                                                            ):
                                                                if True:  # scope
                                                                    cond_0_1_2_3_0_0_1: utils.ShapedArray[
                                                                        Shape,
                                                                        Device,
                                                                        utils.bool,
                                                                    ] = xp.zeros(
                                                                        (),
                                                                        dtype=xp.bool,
                                                                        device=device,
                                                                    )
                                                                    cond_0_1_2_3_0_0_1 = utils._apply_where_with_out(
                                                                        xp,
                                                                        cond_0_1_2_3_4_5_0_1_2,
                                                                        lambda t: (
                                                                            (
                                                                                utils._cast_bool(
                                                                                    xp,
                                                                                    (
                                                                                        utils._view_float32_as_uint32(
                                                                                            xp,
                                                                                            t,
                                                                                        )
                                                                                    )
                                                                                    > (
                                                                                        xp.full(
                                                                                            (),
                                                                                            1078534153,
                                                                                            dtype=xp.uint32,
                                                                                            device=device,
                                                                                        )
                                                                                    ),
                                                                                )
                                                                            )
                                                                            & (
                                                                                utils._cast_bool(
                                                                                    xp,
                                                                                    (
                                                                                        utils._view_float32_as_uint32(
                                                                                            xp,
                                                                                            t,
                                                                                        )
                                                                                    )
                                                                                    < (
                                                                                        xp.full(
                                                                                            (),
                                                                                            1078542575,
                                                                                            dtype=xp.uint32,
                                                                                            device=device,
                                                                                        )
                                                                                    ),
                                                                                )
                                                                            )
                                                                        ),
                                                                        cond_0_1_2_3_0_0_1,
                                                                        ...,
                                                                        t=t,
                                                                    )
                                                                    if True:  # scope
                                                                        cond_0_1_2_3_4_5_6: utils.ShapedArray[
                                                                            Shape,
                                                                            Device,
                                                                            utils.bool,
                                                                        ] = xp.zeros(
                                                                            (),
                                                                            dtype=xp.bool,
                                                                            device=device,
                                                                        )
                                                                        cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_0_1_2,
                                                                            lambda cond_0_1_2_3_0_0_1: (
                                                                                cond_0_1_2_3_0_0_1
                                                                            ),
                                                                            cond_0_1_2_3_4_5_6,
                                                                            ...,
                                                                            cond_0_1_2_3_0_0_1=cond_0_1_2_3_0_0_1,
                                                                        )
                                                                        if xp.any(
                                                                            cond_0_1_2_3_4_5_6
                                                                        ):
                                                                            h_0_1: utils.ShapedArray[
                                                                                Shape,
                                                                                Device,
                                                                                utils.float64,
                                                                            ] = xp.zeros(
                                                                                (),
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            )
                                                                            h_0_1 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6,
                                                                                lambda s: (
                                                                                    (
                                                                                        (
                                                                                            s
                                                                                        )
                                                                                        + (
                                                                                            xp.full(
                                                                                                (),
                                                                                                3.14358088834998,
                                                                                                dtype=xp.float64,
                                                                                                device=device,
                                                                                            )
                                                                                        )
                                                                                    )
                                                                                    + (
                                                                                        xp.full(
                                                                                            (),
                                                                                            2.1818179852331714e-16,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        )
                                                                                    )
                                                                                ),
                                                                                h_0_1,
                                                                                ...,
                                                                                s=s,
                                                                            )
                                                                            h2_0_1: utils.ShapedArray[
                                                                                Shape,
                                                                                Device,
                                                                                utils.float64,
                                                                            ] = xp.zeros(
                                                                                (),
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            )
                                                                            h2_0_1 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6,
                                                                                lambda h_0_1: (
                                                                                    (
                                                                                        h_0_1
                                                                                    )
                                                                                    * (
                                                                                        h_0_1
                                                                                    )
                                                                                ),
                                                                                h2_0_1,
                                                                                ...,
                                                                                h_0_1=h_0_1,
                                                                            )
                                                                            h4_0_1: utils.ShapedArray[
                                                                                Shape,
                                                                                Device,
                                                                                utils.float64,
                                                                            ] = xp.zeros(
                                                                                (),
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            )
                                                                            h4_0_1 = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6,
                                                                                lambda h2_0_1: (
                                                                                    (
                                                                                        h2_0_1
                                                                                    )
                                                                                    * (
                                                                                        h2_0_1
                                                                                    )
                                                                                ),
                                                                                h4_0_1,
                                                                                ...,
                                                                                h2_0_1=h2_0_1,
                                                                            )
                                                                            f = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6,
                                                                                lambda h_0_1, h2_0_1, h4_0_1: (
                                                                                    (
                                                                                        h_0_1
                                                                                    )
                                                                                    * (
                                                                                        (
                                                                                            (
                                                                                                (
                                                                                                    xp.full(
                                                                                                        (),
                                                                                                        7.781884658131351,
                                                                                                        dtype=xp.float64,
                                                                                                        device=device,
                                                                                                    )
                                                                                                )
                                                                                                + (
                                                                                                    (
                                                                                                        h_0_1
                                                                                                    )
                                                                                                    * (
                                                                                                        xp.full(
                                                                                                            (),
                                                                                                            25.831338372388036,
                                                                                                            dtype=xp.float64,
                                                                                                            device=device,
                                                                                                        )
                                                                                                    )
                                                                                                )
                                                                                            )
                                                                                            + (
                                                                                                (
                                                                                                    h2_0_1
                                                                                                )
                                                                                                * (
                                                                                                    (
                                                                                                        xp.full(
                                                                                                            (),
                                                                                                            112.26898629717154,
                                                                                                            dtype=xp.float64,
                                                                                                            device=device,
                                                                                                        )
                                                                                                    )
                                                                                                    + (
                                                                                                        (
                                                                                                            h_0_1
                                                                                                        )
                                                                                                        * (
                                                                                                            xp.full(
                                                                                                                (),
                                                                                                                588.8907416229549,
                                                                                                                dtype=xp.float64,
                                                                                                                device=device,
                                                                                                            )
                                                                                                        )
                                                                                                    )
                                                                                                )
                                                                                            )
                                                                                        )
                                                                                        + (
                                                                                            (
                                                                                                h4_0_1
                                                                                            )
                                                                                            * (
                                                                                                (
                                                                                                    (
                                                                                                        xp.full(
                                                                                                            (),
                                                                                                            3277.1937988413574,
                                                                                                            dtype=xp.float64,
                                                                                                            device=device,
                                                                                                        )
                                                                                                    )
                                                                                                    + (
                                                                                                        (
                                                                                                            h_0_1
                                                                                                        )
                                                                                                        * (
                                                                                                            xp.full(
                                                                                                                (),
                                                                                                                19024.282530470795,
                                                                                                                dtype=xp.float64,
                                                                                                                device=device,
                                                                                                            )
                                                                                                        )
                                                                                                    )
                                                                                                )
                                                                                                + (
                                                                                                    (
                                                                                                        h2_0_1
                                                                                                    )
                                                                                                    * (
                                                                                                        xp.full(
                                                                                                            (),
                                                                                                            113553.17206745526,
                                                                                                            dtype=xp.float64,
                                                                                                            device=device,
                                                                                                        )
                                                                                                    )
                                                                                                )
                                                                                            )
                                                                                        )
                                                                                    )
                                                                                ),
                                                                                f,
                                                                                ...,
                                                                                h_0_1=h_0_1,
                                                                                h2_0_1=h2_0_1,
                                                                                h4_0_1=h4_0_1,
                                                                            )

                                                                        cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_0_1_2,
                                                                            lambda cond_0_1_2_3_4_5_0_1_2, r_return: (
                                                                                (
                                                                                    cond_0_1_2_3_4_5_0_1_2
                                                                                )
                                                                                & (
                                                                                    ~(
                                                                                        r_return
                                                                                    )
                                                                                )
                                                                            ),
                                                                            cond_0_1_2_3_4_5_0_1_2,
                                                                            ...,
                                                                            cond_0_1_2_3_4_5_0_1_2=cond_0_1_2_3_4_5_0_1_2,
                                                                            r_return=r_return,
                                                                        )

                                                                    if True:  # scope
                                                                        cond_0_1_2_3_4_5_6_0: utils.ShapedArray[
                                                                            Shape,
                                                                            Device,
                                                                            utils.bool,
                                                                        ] = xp.zeros(
                                                                            (),
                                                                            dtype=xp.bool,
                                                                            device=device,
                                                                        )
                                                                        cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_0_1_2,
                                                                            lambda cond_0_1_2_3_0_0_1: (
                                                                                ~(
                                                                                    cond_0_1_2_3_0_0_1
                                                                                )
                                                                            ),
                                                                            cond_0_1_2_3_4_5_6_0,
                                                                            ...,
                                                                            cond_0_1_2_3_0_0_1=cond_0_1_2_3_0_0_1,
                                                                        )
                                                                        if xp.any(
                                                                            cond_0_1_2_3_4_5_6_0
                                                                        ):
                                                                            f = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0,
                                                                                lambda f: (
                                                                                    (
                                                                                        xp.full(
                                                                                            (),
                                                                                            1.1447298858494002,
                                                                                            dtype=xp.float64,
                                                                                            device=device,
                                                                                        )
                                                                                    )
                                                                                    - (
                                                                                        f
                                                                                    )
                                                                                ),
                                                                                f,
                                                                                ...,
                                                                                f=f,
                                                                            )
                                                                            lp_0: utils.ShapedArray[
                                                                                Shape,
                                                                                Device,
                                                                                utils.float64,
                                                                            ] = xp.zeros(
                                                                                (),
                                                                                dtype=xp.float64,
                                                                                device=device,
                                                                            )
                                                                            if (
                                                                                True
                                                                            ):  # scope
                                                                                tmp_0_1_2_0: utils.ShapedArray[
                                                                                    Shape,
                                                                                    Device,
                                                                                    utils.float64,
                                                                                ] = xp.zeros(
                                                                                    (),
                                                                                    dtype=xp.float64,
                                                                                    device=device,
                                                                                )
                                                                                tmp_0_1_2_0 = utils._apply_where_with_out(
                                                                                    xp,
                                                                                    cond_0_1_2_3_4_5_6_0,
                                                                                    lambda x, fx: (
                                                                                        as_sinpi(
                                                                                            xp,
                                                                                            device,
                                                                                            xp.astype(
                                                                                                (
                                                                                                    x
                                                                                                )
                                                                                                - (
                                                                                                    fx
                                                                                                ),
                                                                                                xp.float64,
                                                                                            ),
                                                                                        )
                                                                                    ),
                                                                                    tmp_0_1_2_0,
                                                                                    ...,
                                                                                    x=x,
                                                                                    fx=fx,
                                                                                )
                                                                                tmp_0_1_2_3_0: utils.ShapedArray[
                                                                                    Shape,
                                                                                    Device,
                                                                                    utils.float64,
                                                                                ] = xp.zeros(
                                                                                    (),
                                                                                    dtype=xp.float64,
                                                                                    device=device,
                                                                                )
                                                                                tmp_0_1_2_3_0 = utils._apply_where_with_out(
                                                                                    xp,
                                                                                    cond_0_1_2_3_4_5_6_0,
                                                                                    lambda z: (
                                                                                        z
                                                                                    ),
                                                                                    tmp_0_1_2_3_0,
                                                                                    ...,
                                                                                    z=z,
                                                                                )
                                                                                tmp_0_1_2_3_4_0: utils.ShapedArray[
                                                                                    Shape,
                                                                                    Device,
                                                                                    utils.float64,
                                                                                ] = xp.zeros(
                                                                                    (),
                                                                                    dtype=xp.float64,
                                                                                    device=device,
                                                                                )
                                                                                tmp_0_1_2_3_4_0 = utils._apply_where_with_out(
                                                                                    xp,
                                                                                    cond_0_1_2_3_4_5_6_0,
                                                                                    lambda tmp_0_1_2_0, tmp_0_1_2_3_0: (
                                                                                        as_ln(
                                                                                            xp,
                                                                                            device,
                                                                                            (
                                                                                                tmp_0_1_2_0
                                                                                            )
                                                                                            * (
                                                                                                tmp_0_1_2_3_0
                                                                                            ),
                                                                                        )
                                                                                    ),
                                                                                    tmp_0_1_2_3_4_0,
                                                                                    ...,
                                                                                    tmp_0_1_2_0=tmp_0_1_2_0,
                                                                                    tmp_0_1_2_3_0=tmp_0_1_2_3_0,
                                                                                )
                                                                                lp_0 = utils._apply_where_with_out(
                                                                                    xp,
                                                                                    cond_0_1_2_3_4_5_6_0,
                                                                                    lambda tmp_0_1_2_3_4_0: (
                                                                                        tmp_0_1_2_3_4_0
                                                                                    ),
                                                                                    lp_0,
                                                                                    ...,
                                                                                    tmp_0_1_2_3_4_0=tmp_0_1_2_3_4_0,
                                                                                )

                                                                            f = utils._apply_where_with_out(
                                                                                xp,
                                                                                cond_0_1_2_3_4_5_6_0,
                                                                                lambda f, lp_0: (
                                                                                    (f)
                                                                                    - (
                                                                                        lp_0
                                                                                    )
                                                                                ),
                                                                                f,
                                                                                ...,
                                                                                f=f,
                                                                                lp_0=lp_0,
                                                                            )

                                                                        cond_0_1_2_3_4_5_0_1_2 = utils._apply_where_with_out(
                                                                            xp,
                                                                            cond_0_1_2_3_4_5_0_1_2,
                                                                            lambda cond_0_1_2_3_4_5_0_1_2, r_return: (
                                                                                (
                                                                                    cond_0_1_2_3_4_5_0_1_2
                                                                                )
                                                                                & (
                                                                                    ~(
                                                                                        r_return
                                                                                    )
                                                                                )
                                                                            ),
                                                                            cond_0_1_2_3_4_5_0_1_2,
                                                                            ...,
                                                                            cond_0_1_2_3_4_5_0_1_2=cond_0_1_2_3_4_5_0_1_2,
                                                                            r_return=r_return,
                                                                        )

                                                            cond_0_1_2_3_4_0_1_2_3_4 = utils._apply_where_with_out(
                                                                xp,
                                                                cond_0_1_2_3_4_0_1_2_3_4,
                                                                lambda cond_0_1_2_3_4_0_1_2_3_4, r_return: (
                                                                    (
                                                                        cond_0_1_2_3_4_0_1_2_3_4
                                                                    )
                                                                    & (~(r_return))
                                                                ),
                                                                cond_0_1_2_3_4_0_1_2_3_4,
                                                                ...,
                                                                cond_0_1_2_3_4_0_1_2_3_4=cond_0_1_2_3_4_0_1_2_3_4,
                                                                r_return=r_return,
                                                            )

                                                cond_0_1_2_3_0_1_2_3 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_0_1_2_3,
                                                    lambda cond_0_1_2_3_0_1_2_3, r_return: (
                                                        (cond_0_1_2_3_0_1_2_3)
                                                        & (~(r_return))
                                                    ),
                                                    cond_0_1_2_3_0_1_2_3,
                                                    ...,
                                                    cond_0_1_2_3_0_1_2_3=cond_0_1_2_3_0_1_2_3,
                                                    r_return=r_return,
                                                )

                                    cond_0_1_2_0_1 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda cond_0_1_2_0_1, r_return: (
                                            (cond_0_1_2_0_1) & (~(r_return))
                                        ),
                                        cond_0_1_2_0_1,
                                        ...,
                                        cond_0_1_2_0_1=cond_0_1_2_0_1,
                                        r_return=r_return,
                                    )

                            cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5,
                                lambda cond_0_1_0_1_2_3_4_5, r_return: (
                                    (cond_0_1_0_1_2_3_4_5) & (~(r_return))
                                ),
                                cond_0_1_0_1_2_3_4_5,
                                ...,
                                cond_0_1_0_1_2_3_4_5=cond_0_1_0_1_2_3_4_5,
                                r_return=r_return,
                            )

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond, r_return: (cond) & (~(r_return)),
                    cond,
                    ...,
                    cond=cond,
                    r_return=r_return,
                )

        r_0: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
            (), dtype=utils._float16(xp), device=device
        )
        r_0 = utils._apply_where_with_out(
            xp, cond, lambda f: xp.astype(f, utils._float16(xp)), r_0, ..., f=f
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp, cond, lambda r_0: r_0, out, ..., r_0=r_0
            )
            if True:  # scope
                r_return = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond,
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
