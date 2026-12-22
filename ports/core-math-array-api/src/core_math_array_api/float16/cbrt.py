# Correctly-rounded cubic root of binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/23d519cf41317e3a733d38f7c642fb961bd00da6/src/binary16/cbrt/cbrtf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

T1: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[64]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1, dtype=xp.float32, device=device),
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


def cbrt[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded cubic root of binary16 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = cbrt_impl(xp, device, x)
    return out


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
                cond_0,
                ...,
                e=e,
            )
            if xp.any(cond_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0, lambda x: (x) + (x), out, ..., x=x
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
                lambda xf: utils._cast_bool(
                    xp, (xf) == (xp.full((), 0, dtype=xp.float32, device=device))
                ),
                cond_0_0,
                ...,
                xf=xf,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0, lambda x: x, out, ..., x=x
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0,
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

        tm: utils.ShapedArray[tuple[typing.Literal[16]], Device, utils.uint16]
        tm = xp.stack(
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
            ],
            axis=0,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda tm, xf: utils._cast_bool(
                    xp,
                    (
                        xp.astype(
                            utils._index_flat(
                                xp,
                                tm,
                                xp.astype(
                                    (
                                        (utils._view_float32_as_uint32(xp, xf))
                                        >> (
                                            xp.full(
                                                (), 19, dtype=xp.uint32, device=device
                                            )
                                        )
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
                cond_0_0_1,
                ...,
                tm=tm,
                xf=xf,
            )
            if xp.any(cond_0_0_1):
                expo: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                expo = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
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
                te: utils.ShapedArray[tuple[typing.Literal[16]], Device, utils.int32]
                te = xp.stack(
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
                tf: utils.ShapedArray[tuple[typing.Literal[16]], Device, utils.uint16]
                tf = xp.stack(
                    [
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
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda te, xf, expo: utils._cast_bool(
                            xp,
                            (
                                utils._index_flat(
                                    xp,
                                    te,
                                    xp.astype(
                                        (
                                            (utils._view_float32_as_uint32(xp, xf))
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
                                                (), 16, dtype=xp.uint32, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    ),
                                )
                            )
                            == (
                                (
                                    (expo)
                                    + (xp.full((), 2, dtype=xp.int32, device=device))
                                )
                                % (xp.full((), 3, dtype=xp.int32, device=device))
                            ),
                        ),
                        cond_0_1,
                        ...,
                        te=te,
                        xf=xf,
                        expo=expo,
                    )
                    if xp.any(cond_0_1):
                        t = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda t, expo, te, xf, tf: utils._view_uint16_as_float16(
                                xp,
                                xp.astype(
                                    (
                                        (
                                            xp.astype(
                                                (
                                                    xp.astype(
                                                        utils._view_float16_as_uint16(
                                                            xp, t
                                                        ),
                                                        xp.int32,
                                                    )
                                                )
                                                & (
                                                    xp.full(
                                                        (),
                                                        32768,
                                                        dtype=xp.int32,
                                                        device=device,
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
                                                            utils._index_flat(
                                                                xp,
                                                                te,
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
                                                            (),
                                                            3,
                                                            dtype=xp.int32,
                                                            device=device,
                                                        )
                                                    ),
                                                    xp.uint32,
                                                )
                                            )
                                            << (
                                                xp.full(
                                                    (),
                                                    10,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                    + (
                                        xp.astype(
                                            utils._index_flat(
                                                xp,
                                                tf,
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
                            te=te,
                            xf=xf,
                            tf=tf,
                        )
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1, lambda t: t, out, ..., t=t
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
                                    return out

                                cond_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1,
                                    ...,
                                )

                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda cond_0_0_1, r_return: (cond_0_0_1) & (~(r_return)),
                        cond_0_0_1,
                        ...,
                        cond_0_0_1=cond_0_0_1,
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

        S: utils.ShapedArray[tuple[typing.Literal[2]], Device, utils.float32]
        S = xp.stack(
            [
                xp.full((), 1, dtype=xp.float32, device=device),
                xp.full((), -1, dtype=xp.float32, device=device),
            ],
            axis=0,
        )
        sgn: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        sgn = utils._apply_where_with_out(
            xp,
            cond,
            lambda S, xf: utils._index_flat(
                xp,
                S,
                xp.astype(
                    (utils._view_float32_as_uint32(xp, xf))
                    >> (xp.full((), 31, dtype=xp.uint32, device=device)),
                    xp.uint64,
                ),
            ),
            sgn,
            ...,
            S=S,
            xf=xf,
        )
        xf = utils._apply_where_with_out(
            xp,
            cond,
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
            cond,
            lambda e: (
                ((e) & (xp.full((), 255, dtype=xp.int32, device=device)))
                + (xp.full((), 2, dtype=xp.int32, device=device))
            ),
            e,
            ...,
            e=e,
        )
        T0: utils.ShapedArray[tuple[typing.Literal[3]], Device, utils.float64]
        T0 = xp.stack(
            [
                xp.full((), 1, dtype=xp.float64, device=device),
                xp.full((), 1.2599210739135742, dtype=xp.float64, device=device),
                xp.full((), 1.5874011516571045, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
        k: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        k = utils._apply_where_with_out(
            xp,
            cond,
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
            cond,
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
            cond,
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
            cond,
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
            cond,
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
            cond,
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
            cond,
            lambda xf: (xf) - (xp.full((), 1, dtype=xp.float32, device=device)),
            x2,
            ...,
            xf=xf,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp,
            cond,
            lambda x2, x1: xp.astype((x2) / (x1), xp.float64),
            r,
            ...,
            x2=x2,
            x1=x1,
        )
        r = utils._apply_where_with_out(
            xp,
            cond,
            lambda r: (
                (xp.full((), 1, dtype=xp.float64, device=device))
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
        if True:  # scope
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda sgn, T0, i, j, r: xp.astype(
                    (
                        (
                            (xp.astype(sgn, xp.float64))
                            * (utils._index_flat(xp, T0, xp.astype(i, xp.uint64)))
                        )
                        * (
                            xp.astype(
                                utils._index_flat(
                                    xp,
                                    utils.Constant.eval(xp, device, T1),
                                    xp.astype(j, xp.uint64),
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
                T0=T0,
                i=i,
                j=j,
                r=r,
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
