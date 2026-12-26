# Correctly-rounded cubic root of binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/23d519cf41317e3a733d38f7c642fb961bd00da6/src/binary16/cbrt/cbrtf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

clut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[32]], utils.Device, utils.uint16]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0, dtype=xp.uint16, device=device),
            xp.full((), 255, dtype=xp.uint16, device=device),
            xp.full((), 255, dtype=xp.uint16, device=device),
            xp.full((), 255, dtype=xp.uint16, device=device),
            xp.full((), 51, dtype=xp.uint16, device=device),
            xp.full((), 28, dtype=xp.uint16, device=device),
            xp.full((), 50, dtype=xp.uint16, device=device),
            xp.full((), 255, dtype=xp.uint16, device=device),
            xp.full((), 255, dtype=xp.uint16, device=device),
            xp.full((), 255, dtype=xp.uint16, device=device),
            xp.full((), 255, dtype=xp.uint16, device=device),
            xp.full((), 0, dtype=xp.uint16, device=device),
            xp.full((), 255, dtype=xp.uint16, device=device),
            xp.full((), 255, dtype=xp.uint16, device=device),
            xp.full((), 255, dtype=xp.uint16, device=device),
            xp.full((), 16, dtype=xp.uint16, device=device),
            xp.full((), 15360, dtype=xp.uint16, device=device),
            xp.full((), 0, dtype=xp.uint16, device=device),
            xp.full((), 0, dtype=xp.uint16, device=device),
            xp.full((), 0, dtype=xp.uint16, device=device),
            xp.full((), 15744, dtype=xp.uint16, device=device),
            xp.full((), 16128, dtype=xp.uint16, device=device),
            xp.full((), 15488, dtype=xp.uint16, device=device),
            xp.full((), 0, dtype=xp.uint16, device=device),
            xp.full((), 0, dtype=xp.uint16, device=device),
            xp.full((), 0, dtype=xp.uint16, device=device),
            xp.full((), 0, dtype=xp.uint16, device=device),
            xp.full((), 15872, dtype=xp.uint16, device=device),
            xp.full((), 0, dtype=xp.uint16, device=device),
            xp.full((), 0, dtype=xp.uint16, device=device),
            xp.full((), 0, dtype=xp.uint16, device=device),
            xp.full((), 15616, dtype=xp.uint16, device=device),
        ],
        axis=0,
    )
)
clut_0: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[16]], utils.Device, utils.int32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0, dtype=xp.int32, device=device),
            xp.full((), 0, dtype=xp.int32, device=device),
            xp.full((), 0, dtype=xp.int32, device=device),
            xp.full((), 0, dtype=xp.int32, device=device),
            xp.full((), 1, dtype=xp.int32, device=device),
            xp.full((), 2, dtype=xp.int32, device=device),
            xp.full((), 0, dtype=xp.int32, device=device),
            xp.full((), 0, dtype=xp.int32, device=device),
            xp.full((), 0, dtype=xp.int32, device=device),
            xp.full((), 0, dtype=xp.int32, device=device),
            xp.full((), 0, dtype=xp.int32, device=device),
            xp.full((), 1, dtype=xp.int32, device=device),
            xp.full((), 0, dtype=xp.int32, device=device),
            xp.full((), 0, dtype=xp.int32, device=device),
            xp.full((), 0, dtype=xp.int32, device=device),
            xp.full((), 0, dtype=xp.int32, device=device),
        ],
        axis=0,
    )
)
clut_0_1: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[66]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1.0, dtype=xp.float32, device=device),
            xp.full((), -1.0, dtype=xp.float32, device=device),
            xp.full((), 1.0, dtype=xp.float32, device=device),
            xp.full((), 1.0051814, dtype=xp.float32, device=device),
            xp.full((), 1.01031, dtype=xp.float32, device=device),
            xp.full((), 1.015387, dtype=xp.float32, device=device),
            xp.full((), 1.0204138, dtype=xp.float32, device=device),
            xp.full((), 1.0253915, dtype=xp.float32, device=device),
            xp.full((), 1.0303214, dtype=xp.float32, device=device),
            xp.full((), 1.0352044, dtype=xp.float32, device=device),
            xp.full((), 1.0400419, dtype=xp.float32, device=device),
            xp.full((), 1.0448349, dtype=xp.float32, device=device),
            xp.full((), 1.0495842, dtype=xp.float32, device=device),
            xp.full((), 1.0542909, dtype=xp.float32, device=device),
            xp.full((), 1.0589559, dtype=xp.float32, device=device),
            xp.full((), 1.0635803, dtype=xp.float32, device=device),
            xp.full((), 1.0681647, dtype=xp.float32, device=device),
            xp.full((), 1.0727102, dtype=xp.float32, device=device),
            xp.full((), 1.0772173, dtype=xp.float32, device=device),
            xp.full((), 1.0816872, dtype=xp.float32, device=device),
            xp.full((), 1.0861204, dtype=xp.float32, device=device),
            xp.full((), 1.0905176, dtype=xp.float32, device=device),
            xp.full((), 1.0948797, dtype=xp.float32, device=device),
            xp.full((), 1.0992074, dtype=xp.float32, device=device),
            xp.full((), 1.1035012, dtype=xp.float32, device=device),
            xp.full((), 1.1077619, dtype=xp.float32, device=device),
            xp.full((), 1.1119901, dtype=xp.float32, device=device),
            xp.full((), 1.1161863, dtype=xp.float32, device=device),
            xp.full((), 1.1203512, dtype=xp.float32, device=device),
            xp.full((), 1.1244854, dtype=xp.float32, device=device),
            xp.full((), 1.1285894, dtype=xp.float32, device=device),
            xp.full((), 1.1326637, dtype=xp.float32, device=device),
            xp.full((), 1.136709, dtype=xp.float32, device=device),
            xp.full((), 1.1407256, dtype=xp.float32, device=device),
            xp.full((), 1.1447142, dtype=xp.float32, device=device),
            xp.full((), 1.1486752, dtype=xp.float32, device=device),
            xp.full((), 1.1526091, dtype=xp.float32, device=device),
            xp.full((), 1.1565162, dtype=xp.float32, device=device),
            xp.full((), 1.1603972, dtype=xp.float32, device=device),
            xp.full((), 1.1642524, dtype=xp.float32, device=device),
            xp.full((), 1.1680822, dtype=xp.float32, device=device),
            xp.full((), 1.171887, dtype=xp.float32, device=device),
            xp.full((), 1.1756673, dtype=xp.float32, device=device),
            xp.full((), 1.1794235, dtype=xp.float32, device=device),
            xp.full((), 1.1831559, dtype=xp.float32, device=device),
            xp.full((), 1.1868649, dtype=xp.float32, device=device),
            xp.full((), 1.1905508, dtype=xp.float32, device=device),
            xp.full((), 1.194214, dtype=xp.float32, device=device),
            xp.full((), 1.197855, dtype=xp.float32, device=device),
            xp.full((), 1.2014738, dtype=xp.float32, device=device),
            xp.full((), 1.2050711, dtype=xp.float32, device=device),
            xp.full((), 1.208647, dtype=xp.float32, device=device),
            xp.full((), 1.212202, dtype=xp.float32, device=device),
            xp.full((), 1.215736, dtype=xp.float32, device=device),
            xp.full((), 1.2192497, dtype=xp.float32, device=device),
            xp.full((), 1.2227433, dtype=xp.float32, device=device),
            xp.full((), 1.226217, dtype=xp.float32, device=device),
            xp.full((), 1.2296712, dtype=xp.float32, device=device),
            xp.full((), 1.233106, dtype=xp.float32, device=device),
            xp.full((), 1.2365218, dtype=xp.float32, device=device),
            xp.full((), 1.239919, dtype=xp.float32, device=device),
            xp.full((), 1.2432975, dtype=xp.float32, device=device),
            xp.full((), 1.2466577, dtype=xp.float32, device=device),
            xp.full((), 1.25, dtype=xp.float32, device=device),
            xp.full((), 1.2533245, dtype=xp.float32, device=device),
            xp.full((), 1.2566314, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)
clut_0_1_2: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[3]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1.0, dtype=xp.float64, device=device),
            xp.full((), 1.2599210739135742, dtype=xp.float64, device=device),
            xp.full((), 1.5874011516571045, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)


def cbrt[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded cubic root of binary16 value."""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = cbrt_impl(xp, device, x)
    return xp.broadcast_to(out, shape)


def cbrt_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    t = x
    xf: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    xf = xp.astype(x, xp.float32)
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    e = xp.astype(
        (utils._view_float32_as_uint32(xp, xf))
        >> (xp.full((), 23, dtype=xp.uint32, device=device)),
        xp.int32,
    )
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
            lambda e: (
                (
                    utils._cast_bool(
                        xp, (e) == (xp.full((), 255, dtype=xp.int32, device=device))
                    )
                )
                | (
                    utils._cast_bool(
                        xp, (e) == (xp.full((), 511, dtype=xp.int32, device=device))
                    )
                )
            ),
            cond_0_1,
            ...,
            e=e,
        )
        if xp.any(cond_0_1):
            out = utils._apply_where_with_out(
                xp, cond_0_1, lambda x: (x) + (x), out, ..., x=x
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
            lambda xf: utils._cast_bool(
                xp, (xf) == (xp.full((), 0.0, dtype=xp.float32, device=device))
            ),
            cond_0_1_2,
            ...,
            xf=xf,
        )
        if xp.any(cond_0_1_2):
            out = utils._apply_where_with_out(
                xp, cond_0_1_2, lambda x: x, out, ..., x=x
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
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda xf: utils._cast_bool(
                xp,
                (
                    xp.astype(
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            xp.astype(
                                (
                                    (utils._view_float32_as_uint32(xp, xf))
                                    >> (xp.full((), 19, dtype=xp.uint32, device=device))
                                )
                                % (xp.full((), 16, dtype=xp.uint32, device=device)),
                                xp.uint64,
                            ),
                        ),
                        xp.uint32,
                    )
                )
                == (
                    (
                        (utils._view_float32_as_uint32(xp, xf))
                        >> (xp.full((), 13, dtype=xp.uint32, device=device))
                    )
                    % (xp.full((), 64, dtype=xp.uint32, device=device))
                ),
            ),
            cond_0_1_2_3,
            ...,
            xf=xf,
        )
        if xp.any(cond_0_1_2_3):
            expo: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            expo = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda xf: xp.astype(
                    (
                        (utils._view_float32_as_uint32(xp, xf))
                        & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
                    )
                    >> (xp.full((), 23, dtype=xp.uint32, device=device)),
                    xp.int32,
                ),
                expo,
                ...,
                xf=xf,
            )
            cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda xf, expo: utils._cast_bool(
                    xp,
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut_0),
                            xp.astype(
                                (
                                    (utils._view_float32_as_uint32(xp, xf))
                                    >> (xp.full((), 19, dtype=xp.uint32, device=device))
                                )
                                % (xp.full((), 16, dtype=xp.uint32, device=device)),
                                xp.uint64,
                            ),
                        )
                    )
                    == (
                        ((expo) + (xp.full((), 2, dtype=xp.int32, device=device)))
                        % (xp.full((), 3, dtype=xp.int32, device=device))
                    ),
                ),
                cond_0_1_2_3_4,
                ...,
                xf=xf,
                expo=expo,
            )
            if xp.any(cond_0_1_2_3_4):
                t = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda t, expo, xf: utils._view_uint16_as_float16(
                        xp,
                        xp.astype(
                            (
                                (
                                    xp.astype(
                                        (
                                            xp.astype(
                                                utils._view_float16_as_uint16(xp, t),
                                                xp.int32,
                                            )
                                        )
                                        & (
                                            xp.full(
                                                (), 32768, dtype=xp.int32, device=device
                                            )
                                        ),
                                        xp.uint32,
                                    )
                                )
                                + (
                                    (
                                        xp.astype(
                                            (
                                                (
                                                    (expo)
                                                    - (
                                                        xp.full(
                                                            (),
                                                            127,
                                                            dtype=xp.int32,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                                - (
                                                    utils._index_array(
                                                        xp,
                                                        utils.Constant.eval(
                                                            xp, device, clut_0
                                                        ),
                                                        xp.astype(
                                                            (
                                                                (
                                                                    utils._view_float32_as_uint32(
                                                                        xp, xf
                                                                    )
                                                                )
                                                                >> (
                                                                    xp.full(
                                                                        (),
                                                                        19,
                                                                        dtype=xp.uint32,
                                                                        device=device,
                                                                    )
                                                                )
                                                            )
                                                            % (
                                                                xp.full(
                                                                    (),
                                                                    16,
                                                                    dtype=xp.uint32,
                                                                    device=device,
                                                                )
                                                            ),
                                                            xp.uint64,
                                                        ),
                                                    )
                                                )
                                            )
                                            // (
                                                xp.full(
                                                    (), 3, dtype=xp.int32, device=device
                                                )
                                            ),
                                            xp.uint32,
                                        )
                                    )
                                    << (xp.full((), 10, dtype=xp.uint32, device=device))
                                )
                            )
                            + (
                                xp.astype(
                                    utils._index_array(
                                        xp,
                                        utils.Constant.eval(xp, device, clut),
                                        (
                                            xp.full(
                                                (), 16, dtype=xp.uint64, device=device
                                            )
                                        )
                                        + (
                                            xp.astype(
                                                (
                                                    (
                                                        utils._view_float32_as_uint32(
                                                            xp, xf
                                                        )
                                                    )
                                                    >> (
                                                        xp.full(
                                                            (),
                                                            19,
                                                            dtype=xp.uint32,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                                % (
                                                    xp.full(
                                                        (),
                                                        16,
                                                        dtype=xp.uint32,
                                                        device=device,
                                                    )
                                                ),
                                                xp.uint64,
                                            )
                                        ),
                                    ),
                                    xp.uint32,
                                )
                            ),
                            xp.uint16,
                        ),
                    ),
                    t,
                    ...,
                    t=t,
                    expo=expo,
                    xf=xf,
                )
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2_3_4, lambda t: t, out, ..., t=t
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

            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                r_return=r_return,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        sgn: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        sgn = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda xf: utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut_0_1),
                xp.astype(
                    (utils._view_float32_as_uint32(xp, xf))
                    >> (xp.full((), 31, dtype=xp.uint32, device=device)),
                    xp.uint64,
                ),
            ),
            sgn,
            ...,
            xf=xf,
        )
        xf = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda xf: utils._view_uint32_as_float32(
                xp,
                (utils._view_float32_as_uint32(xp, xf))
                & (xp.full((), 2147483647, dtype=xp.uint32, device=device)),
            ),
            xf,
            ...,
            xf=xf,
        )
        e = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda e: (
                ((e) & (xp.full((), 255, dtype=xp.int32, device=device)))
                + (xp.full((), 2, dtype=xp.int32, device=device))
            ),
            e,
            ...,
            e=e,
        )
        k: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        k = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda e: xp.astype(
                ((e) // (xp.full((), 3, dtype=xp.int32, device=device)))
                - (xp.full((), 43, dtype=xp.int32, device=device)),
                xp.uint32,
            ),
            k,
            ...,
            e=e,
        )
        sgn = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda sgn, k: utils._view_uint32_as_float32(
                xp,
                (utils._view_float32_as_uint32(xp, sgn))
                + ((k) << (xp.full((), 23, dtype=xp.uint32, device=device))),
            ),
            sgn,
            ...,
            sgn=sgn,
            k=k,
        )
        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda e: (e) % (xp.full((), 3, dtype=xp.int32, device=device)),
            i,
            ...,
            e=e,
        )
        j: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        j = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda xf: xp.astype(
                (
                    (utils._view_float32_as_uint32(xp, xf))
                    >> (xp.full((), 17, dtype=xp.uint32, device=device))
                )
                & (xp.full((), 63, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            j,
            ...,
            xf=xf,
        )
        x1: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        x1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda xf: utils._view_uint32_as_float32(
                xp,
                (xp.full((), 1065353216, dtype=xp.uint32, device=device))
                | (
                    (utils._view_float32_as_uint32(xp, xf))
                    & (xp.full((), 16646144, dtype=xp.uint32, device=device))
                ),
            ),
            x1,
            ...,
            xf=xf,
        )
        xf = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda xf: utils._view_uint32_as_float32(
                xp,
                (xp.full((), 1065353216, dtype=xp.uint32, device=device))
                | (
                    (utils._view_float32_as_uint32(xp, xf))
                    & (xp.full((), 131071, dtype=xp.uint32, device=device))
                ),
            ),
            xf,
            ...,
            xf=xf,
        )
        x2: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        x2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda xf: (xf) - (xp.full((), 1.0, dtype=xp.float32, device=device)),
            x2,
            ...,
            xf=xf,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda x2, x1: xp.astype((x2) / (x1), xp.float64),
            r,
            ...,
            x2=x2,
            x1=x1,
        )
        r = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda r: (
                (xp.full((), 1.0, dtype=xp.float64, device=device))
                + (
                    (r)
                    * (
                        (
                            xp.full(
                                (), 0.3333268463611603, dtype=xp.float64, device=device
                            )
                        )
                        - (
                            (
                                xp.full(
                                    (),
                                    0.1097768023610115,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (r)
                        )
                    )
                )
            ),
            r,
            ...,
            r=r,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda sgn, i, j, r: xp.astype(
                (
                    (
                        (xp.astype(sgn, xp.float64))
                        * (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut_0_1_2),
                                xp.astype(i, xp.uint64),
                            )
                        )
                    )
                    * (
                        xp.astype(
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut_0_1),
                                (xp.full((), 2, dtype=xp.uint64, device=device))
                                + (xp.astype(j, xp.uint64)),
                            ),
                            xp.float64,
                        )
                    )
                )
                * (r),
                utils._float16(xp),
            ),
            out,
            ...,
            sgn=sgn,
            i=i,
            j=j,
            r=r,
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
