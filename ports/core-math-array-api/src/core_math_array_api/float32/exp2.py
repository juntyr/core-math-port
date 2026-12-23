# Correctly-rounded 2^x function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/exp2/exp2f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

lut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[2]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), float("inf"), dtype=xp.float32, device=device),
            xp.full((), 0, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)
lut_0: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[64]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 1.0108892860517005, dtype=xp.float64, device=device),
            xp.full((), 1.0218971486541166, dtype=xp.float64, device=device),
            xp.full((), 1.0330248790212284, dtype=xp.float64, device=device),
            xp.full((), 1.0442737824274138, dtype=xp.float64, device=device),
            xp.full((), 1.0556451783605572, dtype=xp.float64, device=device),
            xp.full((), 1.0671404006768237, dtype=xp.float64, device=device),
            xp.full((), 1.0787607977571199, dtype=xp.float64, device=device),
            xp.full((), 1.0905077326652577, dtype=xp.float64, device=device),
            xp.full((), 1.102382583307841, dtype=xp.float64, device=device),
            xp.full((), 1.1143867425958924, dtype=xp.float64, device=device),
            xp.full((), 1.1265216186082418, dtype=xp.float64, device=device),
            xp.full((), 1.1387886347566916, dtype=xp.float64, device=device),
            xp.full((), 1.1511892299529827, dtype=xp.float64, device=device),
            xp.full((), 1.1637248587775775, dtype=xp.float64, device=device),
            xp.full((), 1.1763969916502812, dtype=xp.float64, device=device),
            xp.full((), 1.189207115002721, dtype=xp.float64, device=device),
            xp.full((), 1.202156731452703, dtype=xp.float64, device=device),
            xp.full((), 1.215247359980469, dtype=xp.float64, device=device),
            xp.full((), 1.22848053610687, dtype=xp.float64, device=device),
            xp.full((), 1.241857812073484, dtype=xp.float64, device=device),
            xp.full((), 1.255380757024691, dtype=xp.float64, device=device),
            xp.full((), 1.2690509571917332, dtype=xp.float64, device=device),
            xp.full((), 1.2828700160787783, dtype=xp.float64, device=device),
            xp.full((), 1.2968395546510096, dtype=xp.float64, device=device),
            xp.full((), 1.3109612115247644, dtype=xp.float64, device=device),
            xp.full((), 1.3252366431597413, dtype=xp.float64, device=device),
            xp.full((), 1.339667524053303, dtype=xp.float64, device=device),
            xp.full((), 1.3542555469368927, dtype=xp.float64, device=device),
            xp.full((), 1.3690024229745905, dtype=xp.float64, device=device),
            xp.full((), 1.383909881963832, dtype=xp.float64, device=device),
            xp.full((), 1.3989796725383112, dtype=xp.float64, device=device),
            xp.full((), 1.4142135623730951, dtype=xp.float64, device=device),
            xp.full((), 1.42961333839197, dtype=xp.float64, device=device),
            xp.full((), 1.4451808069770467, dtype=xp.float64, device=device),
            xp.full((), 1.460917794180647, dtype=xp.float64, device=device),
            xp.full((), 1.4768261459394993, dtype=xp.float64, device=device),
            xp.full((), 1.4929077282912648, dtype=xp.float64, device=device),
            xp.full((), 1.5091644275934228, dtype=xp.float64, device=device),
            xp.full((), 1.5255981507445384, dtype=xp.float64, device=device),
            xp.full((), 1.5422108254079407, dtype=xp.float64, device=device),
            xp.full((), 1.559004400237837, dtype=xp.float64, device=device),
            xp.full((), 1.5759808451078865, dtype=xp.float64, device=device),
            xp.full((), 1.593142151342267, dtype=xp.float64, device=device),
            xp.full((), 1.6104903319492543, dtype=xp.float64, device=device),
            xp.full((), 1.6280274218573478, dtype=xp.float64, device=device),
            xp.full((), 1.645755478153965, dtype=xp.float64, device=device),
            xp.full((), 1.6636765803267364, dtype=xp.float64, device=device),
            xp.full((), 1.681792830507429, dtype=xp.float64, device=device),
            xp.full((), 1.7001063537185235, dtype=xp.float64, device=device),
            xp.full((), 1.718619298122478, dtype=xp.float64, device=device),
            xp.full((), 1.7373338352737062, dtype=xp.float64, device=device),
            xp.full((), 1.7562521603732995, dtype=xp.float64, device=device),
            xp.full((), 1.7753764925265212, dtype=xp.float64, device=device),
            xp.full((), 1.7947090750031072, dtype=xp.float64, device=device),
            xp.full((), 1.8142521755003989, dtype=xp.float64, device=device),
            xp.full((), 1.8340080864093424, dtype=xp.float64, device=device),
            xp.full((), 1.8539791250833855, dtype=xp.float64, device=device),
            xp.full((), 1.8741676341103, dtype=xp.float64, device=device),
            xp.full((), 1.8945759815869656, dtype=xp.float64, device=device),
            xp.full((), 1.9152065613971474, dtype=xp.float64, device=device),
            xp.full((), 1.9360617934922943, dtype=xp.float64, device=device),
            xp.full((), 1.9571441241754002, dtype=xp.float64, device=device),
            xp.full((), 1.978456026387951, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)


def as_special[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    t = x
    ux: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ux = (utils._view_float32_as_uint32(xp, t)) << (
        xp.full((), 1, dtype=xp.uint32, device=device)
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
                lambda ux: utils._cast_bool(
                    xp,
                    (ux) >= (xp.full((), 4278190080, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                ux=ux,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda ux: utils._cast_bool(
                            xp,
                            (ux)
                            > (xp.full((), 4278190080, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1,
                        ...,
                        ux=ux,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1, lambda x: (x) + (x), out, ..., x=x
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
                        lambda t: (utils.Constant.eval(xp, device, lut))[
                            xp.astype(
                                (utils._view_float32_as_uint32(xp, t))
                                >> (xp.full((), 31, dtype=xp.uint32, device=device)),
                                xp.uint64,
                            )
                        ],
                        out,
                        ...,
                        t=t,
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
                lambda t: utils._cast_bool(
                    xp,
                    (utils._view_float32_as_uint32(xp, t))
                    >= (xp.full((), 3272933376, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                t=t,
            )
            if xp.any(cond_0_0):
                z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z = utils._apply_where_with_out(
                    xp, cond_0_0, lambda x: xp.astype(x, xp.float64), z, ..., x=x
                )
                y: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda z: (
                        (
                            xp.full(
                                (),
                                0.000000000000000000000000000000000000000000001401298464324817,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            ((z) + (xp.full((), 149, dtype=xp.float64, device=device)))
                            * (
                                xp.full(
                                    (),
                                    0.0000000000000000000000000000000000000000000007006492321624085,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    ),
                    y,
                    ...,
                    z=z,
                )
                y = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda y: utils._fmax(
                        xp,
                        y,
                        xp.full(
                            (),
                            0.0000000000000000000000000000000000000000000003503246160812043,
                            dtype=xp.float64,
                            device=device,
                        ),
                    ),
                    y,
                    ...,
                    y=y,
                )
                r: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    (), dtype=xp.float32, device=device
                )
                r = utils._apply_where_with_out(
                    xp, cond_0_0, lambda y: xp.astype(y, xp.float32), r, ..., y=y
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0, lambda r: r, out, ..., r=r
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

        if True:  # scope
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), float("inf"), dtype=xp.float32, device=device),
                out,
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
                    return xp.full((), float("inf"), dtype=xp.float32, device=device)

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
                return xp.full((), float("inf"), dtype=xp.float32, device=device)

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond,
                ...,
            )


def exp2[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded 2^x function for binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = exp2_impl(xp, device, x)
    return out


def exp2_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    t = x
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
                    (
                        (utils._view_float32_as_uint32(xp, t))
                        & (xp.full((), 65535, dtype=xp.uint32, device=device))
                    )
                    == (xp.full((), 0, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                t=t,
            )
            if xp.any(cond_0):
                k: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                k = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda t: xp.astype(
                        (
                            (
                                (utils._view_float32_as_uint32(xp, t))
                                >> (xp.full((), 23, dtype=xp.uint32, device=device))
                            )
                            & (xp.full((), 255, dtype=xp.uint32, device=device))
                        )
                        - (xp.full((), 127, dtype=xp.uint32, device=device)),
                        xp.int32,
                    ),
                    k,
                    ...,
                    t=t,
                )
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda k, t: (
                            (
                                (
                                    utils._cast_bool(
                                        xp,
                                        (k)
                                        >= (
                                            xp.full(
                                                (), 0, dtype=xp.int32, device=device
                                            )
                                        ),
                                    )
                                )
                                & (
                                    utils._cast_bool(
                                        xp,
                                        (k)
                                        < (
                                            xp.full(
                                                (), 9, dtype=xp.int32, device=device
                                            )
                                        ),
                                    )
                                )
                            )
                            & (
                                utils._cast_bool(
                                    xp,
                                    (
                                        (utils._view_float32_as_uint32(xp, t))
                                        << (
                                            xp.astype(
                                                (
                                                    xp.full(
                                                        (),
                                                        9,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                )
                                                + (k),
                                                xp.uint32,
                                            )
                                        )
                                    )
                                    == (xp.full((), 0, dtype=xp.uint32, device=device)),
                                )
                            )
                        ),
                        cond_0_1,
                        ...,
                        k=k,
                        t=t,
                    )
                    if xp.any(cond_0_1):
                        msk: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                            (), dtype=xp.int32, device=device
                        )
                        msk = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda t: (
                                (
                                    xp.astype(
                                        utils._view_float32_as_uint32(xp, t), xp.int32
                                    )
                                )
                                >> (xp.full((), 31, dtype=xp.int32, device=device))
                            ),
                            msk,
                            ...,
                            t=t,
                        )
                        m: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                            (), dtype=xp.int32, device=device
                        )
                        m = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda t, k: xp.astype(
                                (
                                    (
                                        (utils._view_float32_as_uint32(xp, t))
                                        & (
                                            xp.full(
                                                (),
                                                8388607,
                                                dtype=xp.uint32,
                                                device=device,
                                            )
                                        )
                                    )
                                    | (
                                        xp.full(
                                            (), 8388608, dtype=xp.uint32, device=device
                                        )
                                    )
                                )
                                >> (
                                    xp.astype(
                                        (xp.full((), 23, dtype=xp.int32, device=device))
                                        - (k),
                                        xp.uint32,
                                    )
                                ),
                                xp.int32,
                            ),
                            m,
                            ...,
                            t=t,
                            k=k,
                        )
                        m = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda m, msk: (
                                (((m) ^ (msk)) - (msk))
                                + (xp.full((), 127, dtype=xp.int32, device=device))
                            ),
                            m,
                            ...,
                            m=m,
                            msk=msk,
                        )
                        if True:  # scope
                            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda m: (
                                    (
                                        utils._cast_bool(
                                            xp,
                                            (m)
                                            > (
                                                xp.full(
                                                    (), 0, dtype=xp.int32, device=device
                                                )
                                            ),
                                        )
                                    )
                                    & (
                                        utils._cast_bool(
                                            xp,
                                            (m)
                                            < (
                                                xp.full(
                                                    (),
                                                    255,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    )
                                ),
                                cond_0_1_2,
                                ...,
                                m=m,
                            )
                            if True:  # scope
                                cond_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda cond_0_1_2: cond_0_1_2,
                                    cond_0_1_2_3,
                                    ...,
                                    cond_0_1_2=cond_0_1_2,
                                )
                                if xp.any(cond_0_1_2_3):
                                    t = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3,
                                        lambda m: utils._view_uint32_as_float32(
                                            xp,
                                            xp.astype(
                                                (m)
                                                << (
                                                    xp.full(
                                                        (),
                                                        23,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                ),
                                                xp.uint32,
                                            ),
                                        ),
                                        t,
                                        ...,
                                        m=m,
                                    )
                                    if True:  # scope
                                        out = utils._apply_where_with_out(
                                            xp, cond_0_1_2_3, lambda t: t, out, ..., t=t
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

                                            cond_0_1_2_3 = utils._apply_where_with_out(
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

                                cond_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda cond_0_1, r_return: (
                                        (cond_0_1) & (~(r_return))
                                    ),
                                    cond_0_1,
                                    ...,
                                    cond_0_1=cond_0_1,
                                    r_return=r_return,
                                )

                            if True:  # scope
                                cond_0_1_2_3_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_2_3_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda cond_0_1_2: ~(cond_0_1_2),
                                    cond_0_1_2_3_0,
                                    ...,
                                    cond_0_1_2=cond_0_1_2,
                                )
                                if xp.any(cond_0_1_2_3_0):
                                    if True:  # scope
                                        cond_0_1_2_3_4: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros((), dtype=xp.bool, device=device)
                                        cond_0_1_2_3_4 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0,
                                            lambda m: (
                                                (
                                                    utils._cast_bool(
                                                        xp,
                                                        (m)
                                                        <= (
                                                            xp.full(
                                                                (),
                                                                0,
                                                                dtype=xp.int32,
                                                                device=device,
                                                            )
                                                        ),
                                                    )
                                                )
                                                & (
                                                    utils._cast_bool(
                                                        xp,
                                                        (m)
                                                        > (
                                                            xp.full(
                                                                (),
                                                                -23,
                                                                dtype=xp.int32,
                                                                device=device,
                                                            )
                                                        ),
                                                    )
                                                )
                                            ),
                                            cond_0_1_2_3_4,
                                            ...,
                                            m=m,
                                        )
                                        if xp.any(cond_0_1_2_3_4):
                                            t = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4,
                                                lambda m: utils._view_uint32_as_float32(
                                                    xp,
                                                    xp.astype(
                                                        (
                                                            xp.full(
                                                                (),
                                                                1,
                                                                dtype=xp.int32,
                                                                device=device,
                                                            )
                                                        )
                                                        << (
                                                            (
                                                                xp.full(
                                                                    (),
                                                                    22,
                                                                    dtype=xp.int32,
                                                                    device=device,
                                                                )
                                                            )
                                                            + (m)
                                                        ),
                                                        xp.uint32,
                                                    ),
                                                ),
                                                t,
                                                ...,
                                                m=m,
                                            )
                                            if True:  # scope
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4,
                                                    lambda t: t,
                                                    out,
                                                    ...,
                                                    t=t,
                                                )
                                                if True:  # scope
                                                    r_return = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
                                                            lambda: xp.full(
                                                                (),
                                                                True,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            r_return,
                                                            ...,
                                                        )
                                                    )
                                                    if xp.all(r_return):
                                                        return out

                                                    cond_0_1_2_3_4 = (
                                                        utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4,
                                                            lambda: xp.full(
                                                                (),
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_4,
                                                            ...,
                                                        )
                                                    )

                                        cond_0_1_2_3_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_0,
                                            lambda cond_0_1_2_3_0, r_return: (
                                                (cond_0_1_2_3_0) & (~(r_return))
                                            ),
                                            cond_0_1_2_3_0,
                                            ...,
                                            cond_0_1_2_3_0=cond_0_1_2_3_0,
                                            r_return=r_return,
                                        )

                                cond_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda cond_0_1, r_return: (
                                        (cond_0_1) & (~(r_return))
                                    ),
                                    cond_0_1,
                                    ...,
                                    cond_0_1=cond_0_1,
                                    r_return=r_return,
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

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        ux: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        ux = utils._apply_where_with_out(
            xp,
            cond,
            lambda t: (
                (utils._view_float32_as_uint32(xp, t))
                << (xp.full((), 1, dtype=xp.uint32, device=device))
            ),
            ux,
            ...,
            t=t,
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ux: (
                    (
                        utils._cast_bool(
                            xp,
                            (ux)
                            >= (
                                xp.full((), 2248146944, dtype=xp.uint32, device=device)
                            ),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (ux)
                            < (xp.full((), 1694498816, dtype=xp.uint32, device=device)),
                        )
                    )
                ),
                cond_0_0,
                ...,
                ux=ux,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda ux: utils._cast_bool(
                            xp,
                            (ux)
                            < (xp.full((), 1694498816, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0,
                        ...,
                        ux=ux,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda x: (
                                    (xp.full((), 1, dtype=xp.float32, device=device))
                                    + (x)
                                ),
                                out,
                                ...,
                                x=x,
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
                                    return out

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
                        lambda t: (
                            ~(
                                (
                                    utils._cast_bool(
                                        xp,
                                        (utils._view_float32_as_uint32(xp, t))
                                        >= (
                                            xp.full(
                                                (),
                                                3271557120,
                                                dtype=xp.uint32,
                                                device=device,
                                            )
                                        ),
                                    )
                                )
                                & (
                                    utils._cast_bool(
                                        xp,
                                        (utils._view_float32_as_uint32(xp, t))
                                        < (
                                            xp.full(
                                                (),
                                                3272933376,
                                                dtype=xp.uint32,
                                                device=device,
                                            )
                                        ),
                                    )
                                )
                            )
                        ),
                        cond_0_1_0_1,
                        ...,
                        t=t,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            tmp: utils.ShapedArray[Shape, Device, utils.float32] = (
                                xp.zeros((), dtype=xp.float32, device=device)
                            )
                            tmp = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda x: as_special(xp, device, x),
                                tmp,
                                ...,
                                x=x,
                            )
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp, cond_0_1_0_1, lambda tmp: tmp, out, ..., tmp=tmp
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
                                        return out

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

        xd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        xd = utils._apply_where_with_out(
            xp, cond, lambda x: xp.astype(x, xp.float64), xd, ..., x=x
        )
        h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h = utils._apply_where_with_out(
            xp,
            cond,
            lambda xd: (
                (xd)
                - (
                    (
                        (xd)
                        + (
                            xp.full(
                                (), 105553116266496, dtype=xp.float64, device=device
                            )
                        )
                    )
                    - (xp.full((), 105553116266496, dtype=xp.float64, device=device))
                )
            ),
            h,
            ...,
            xd=xd,
        )
        h2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h2 = utils._apply_where_with_out(xp, cond, lambda h: (h) * (h), h2, ..., h=h)
        u: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        u = utils._apply_where_with_out(
            xp,
            cond,
            lambda x: (x) + (xp.full((), 196608, dtype=xp.float32, device=device)),
            u,
            ...,
            x=x,
        )
        sv: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        sv = utils._apply_where_with_out(
            xp,
            cond,
            lambda u: (utils.Constant.eval(xp, device, lut_0))[
                xp.astype(
                    (utils._view_float32_as_uint32(xp, u))
                    & (xp.full((), 63, dtype=xp.uint32, device=device)),
                    xp.uint64,
                )
            ],
            sv,
            ...,
            u=u,
        )
        sv = utils._apply_where_with_out(
            xp,
            cond,
            lambda sv, u: utils._view_uint64_as_float64(
                xp,
                (utils._view_float64_as_uint64(xp, sv))
                + (
                    (
                        xp.astype(
                            (utils._view_float32_as_uint32(xp, u))
                            >> (xp.full((), 6, dtype=xp.uint32, device=device)),
                            xp.uint64,
                        )
                    )
                    << (xp.full((), 52, dtype=xp.uint64, device=device))
                ),
            ),
            sv,
            ...,
            sv=sv,
            u=u,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp,
            cond,
            lambda sv, h, h2: (
                (sv)
                * (
                    (
                        (xp.full((), 1, dtype=xp.float64, device=device))
                        + (
                            (h)
                            * (
                                xp.full(
                                    (),
                                    0.6931471805202393,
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
                                    0.2402288551437867,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (h)
                                * (
                                    xp.full(
                                        (),
                                        0.05550459682799693,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                    )
                )
            ),
            r,
            ...,
            sv=sv,
            h=h,
            h2=h2,
        )
        ub: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        ub = utils._apply_where_with_out(
            xp, cond, lambda r: xp.astype(r, xp.float32), ub, ..., r=r
        )
        lb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        lb = utils._apply_where_with_out(
            xp,
            cond,
            lambda r: xp.astype(
                (r)
                - (
                    (r)
                    * (
                        xp.full(
                            (),
                            0.00000000014438228390645236,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
                xp.float32,
            ),
            lb,
            ...,
            r=r,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ub, lb: utils._cast_bool(xp, (ub) != (lb)),
                cond_0_0_1,
                ...,
                ub=ub,
                lb=lb,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda ux: utils._cast_bool(
                            xp,
                            (ux)
                            <= (
                                xp.full((), 2045203054, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0_1_2,
                        ...,
                        ux=ux,
                    )
                    if xp.any(cond_0_1_0_1_2):
                        if True:  # scope
                            cond_0_1_2_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda t: utils._cast_bool(
                                    xp,
                                    (utils._view_float32_as_uint32(xp, t))
                                    == (
                                        xp.full(
                                            (),
                                            994221367,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                cond_0_1_2_0,
                                ...,
                                t=t,
                            )
                            if xp.any(cond_0_1_2_0):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda: xp.full(
                                            (),
                                            1.0020605,
                                            dtype=xp.float32,
                                            device=device,
                                        ),
                                        out,
                                        ...,
                                    )
                                    if True:  # scope
                                        r_return = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            r_return,
                                            ...,
                                        )
                                        if xp.all(r_return):
                                            return xp.full(
                                                (),
                                                1.0020605,
                                                dtype=xp.float32,
                                                device=device,
                                            )

                                        cond_0_1_2_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_2_0,
                                            ...,
                                        )

                            cond_0_1_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda cond_0_1_0_1_2, r_return: (
                                    (cond_0_1_0_1_2) & (~(r_return))
                                ),
                                cond_0_1_0_1_2,
                                ...,
                                cond_0_1_0_1_2=cond_0_1_0_1_2,
                                r_return=r_return,
                            )

                        if True:  # scope
                            cond_0_1_2_0_1: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda t: utils._cast_bool(
                                    xp,
                                    (utils._view_float32_as_uint32(xp, t))
                                    == (
                                        xp.full(
                                            (),
                                            3170085175,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                cond_0_1_2_0_1,
                                ...,
                                t=t,
                            )
                            if xp.any(cond_0_1_2_0_1):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1,
                                        lambda: xp.full(
                                            (),
                                            0.9795943,
                                            dtype=xp.float32,
                                            device=device,
                                        ),
                                        out,
                                        ...,
                                    )
                                    if True:  # scope
                                        r_return = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            r_return,
                                            ...,
                                        )
                                        if xp.all(r_return):
                                            return xp.full(
                                                (),
                                                0.9795943,
                                                dtype=xp.float32,
                                                device=device,
                                            )

                                        cond_0_1_2_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_2_0_1,
                                            ...,
                                        )

                            cond_0_1_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda cond_0_1_0_1_2, r_return: (
                                    (cond_0_1_0_1_2) & (~(r_return))
                                ),
                                cond_0_1_0_1_2,
                                ...,
                                cond_0_1_0_1_2=cond_0_1_0_1_2,
                                r_return=r_return,
                            )

                        if True:  # scope
                            cond_0_1_2_0_1_2: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros((), dtype=xp.bool, device=device)
                            cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda t: utils._cast_bool(
                                    xp,
                                    (utils._view_float32_as_uint32(xp, t))
                                    == (
                                        xp.full(
                                            (),
                                            3100889126,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                cond_0_1_2_0_1_2,
                                ...,
                                t=t,
                            )
                            if xp.any(cond_0_1_2_0_1_2):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0_1_2,
                                        lambda: xp.full(
                                            (),
                                            0.99992996,
                                            dtype=xp.float32,
                                            device=device,
                                        ),
                                        out,
                                        ...,
                                    )
                                    if True:  # scope
                                        r_return = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            r_return,
                                            ...,
                                        )
                                        if xp.all(r_return):
                                            return xp.full(
                                                (),
                                                0.99992996,
                                                dtype=xp.float32,
                                                device=device,
                                            )

                                        cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_0_1_2,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_2_0_1_2,
                                            ...,
                                        )

                            cond_0_1_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda cond_0_1_0_1_2, r_return: (
                                    (cond_0_1_0_1_2) & (~(r_return))
                                ),
                                cond_0_1_0_1_2,
                                ...,
                                cond_0_1_0_1_2=cond_0_1_0_1_2,
                                r_return=r_return,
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

                r = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda sv, h, h2: (
                        (sv)
                        + (
                            ((sv) * (h))
                            * (
                                (
                                    (
                                        xp.full(
                                            (),
                                            0.6931471805599453,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (h)
                                        * (
                                            xp.full(
                                                (),
                                                0.24022650695910072,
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
                                            (
                                                xp.full(
                                                    (),
                                                    0.05550410866402609,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (h)
                                                * (
                                                    xp.full(
                                                        (),
                                                        0.009618129107500536,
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
                                                        0.001333362331326638,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (h)
                                                    * (
                                                        xp.full(
                                                            (),
                                                            0.00015403602972146417,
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
                    ),
                    r,
                    ...,
                    sv=sv,
                    h=h,
                    h2=h2,
                )
                ub = utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda r: xp.astype(r, xp.float32), ub, ..., r=r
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
            out = utils._apply_where_with_out(xp, cond, lambda ub: ub, out, ..., ub=ub)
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
