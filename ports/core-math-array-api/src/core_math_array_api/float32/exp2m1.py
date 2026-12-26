# Correctly-rounded base-2 exponent function biased by 1 for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/exp2m1/exp2m1f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

clut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[16]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device, shape=(): xp.stack(
        [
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
            xp.full(shape, 1.5422108254079405, dtype=xp.float64, device=device),
            xp.full(shape, 1.6104903319492543, dtype=xp.float64, device=device),
            xp.full(shape, 1.681792830507429, dtype=xp.float64, device=device),
            xp.full(shape, 1.7562521603732995, dtype=xp.float64, device=device),
            xp.full(shape, 1.8340080864093424, dtype=xp.float64, device=device),
            xp.full(shape, 1.9152065613971474, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)


def exp2m1[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded base-2 exponent function biased by 1 for binary32 value."""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = exp2m1_impl(xp, shape, device, x)
    return out


def exp2m1_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = xp.astype(x, xp.float64)
    ux: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ux = utils._view_float32_as_uint32(xp, t)
    ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ax = (ux) & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_1_2 = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_0_1_2):
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda shape, ux: utils._cast_bool(
                xp, (ux) >= (xp.full(shape, 3251109888, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            ux=ux,
        )
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda shape, cond_0_1_2_3: cond_0_1_2_3,
            cond,
            ...,
            shape=shape,
            cond_0_1_2_3=cond_0_1_2_3,
        )
        if xp.any(cond):
            cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ax: utils._cast_bool(
                    xp,
                    (ax) > (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_0,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1_2_3_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda shape, x: (x) + (x),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_0,
                    ...,
                    shape=shape,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, -1.0, dtype=xp.float32, device=device),
                out,
                ...,
                shape=shape,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
                ...,
                shape=shape,
            )

        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda shape, r_return: ~(r_return),
            cond_0_1_2,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_3_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0_0 = utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda shape, cond: ~(cond),
            cond_0_1_2_3_0_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0_1_2_3_0_0):
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0,
                lambda shape, ax: utils._cast_bool(
                    xp,
                    (ax)
                    >= (xp.full(shape, 1124073472, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                ax=ax,
            )
            cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0,
                lambda shape, cond_0_0: cond_0_0,
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_2_3_4):
                cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda shape, ax: utils._cast_bool(
                        xp,
                        (ax)
                        > (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                if xp.any(cond_0_1_2_3_4_5):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5,
                        lambda shape, x: (x) + (x),
                        out,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4_5,
                        ...,
                        shape=shape,
                    )

                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_2_3_4,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda shape, ux, x: xp.where(
                        utils._cast_bool(
                            xp,
                            (ux)
                            == (
                                xp.full(
                                    shape, 2139095040, dtype=xp.uint32, device=device
                                )
                            ),
                        ),
                        x,
                        xp.full(shape, float("inf"), dtype=xp.float32, device=device),
                    ),
                    out,
                    ...,
                    shape=shape,
                    ux=ux,
                    x=x,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0,
                lambda shape, cond_0_0: ~(cond_0_0),
                cond_0_1_2_3_4_5_0,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_2_3_4_5_0):
                cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda shape, ax: utils._cast_bool(
                        xp,
                        (ax)
                        < (xp.full(shape, 1039752991, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda shape, cond_0_1_0: cond_0_1_0,
                    cond_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                    cond_0_1_0=cond_0_1_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6):
                    z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    z2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda shape, z: (z) * (z),
                        z2,
                        ...,
                        shape=shape,
                        z=z,
                    )
                    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda shape, ax: utils._cast_bool(
                            xp,
                            (ax)
                            < (
                                xp.full(
                                    shape, 1030202572, dtype=xp.uint32, device=device
                                )
                            ),
                        ),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                        ax=ax,
                    )
                    cond_0_1_2_3_4_5_6_7: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda shape, cond_0_1_2_0: cond_0_1_2_0,
                        cond_0_1_2_3_4_5_6_7,
                        ...,
                        shape=shape,
                        cond_0_1_2_0=cond_0_1_2_0,
                    )
                    if xp.any(cond_0_1_2_3_4_5_6_7):
                        cond_0_1_2_3_0_0_0: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_0_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7,
                            lambda shape, ax: utils._cast_bool(
                                xp,
                                (ax)
                                < (
                                    xp.full(
                                        shape,
                                        1017786350,
                                        dtype=xp.uint32,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2_3_0_0_0,
                            ...,
                            shape=shape,
                            ax=ax,
                        )
                        cond_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7,
                            lambda shape, cond_0_1_2_3_0_0_0: cond_0_1_2_3_0_0_0,
                            cond_0_1_2_3_4_5_6_7_8,
                            ...,
                            shape=shape,
                            cond_0_1_2_3_0_0_0=cond_0_1_2_3_0_0_0,
                        )
                        if xp.any(cond_0_1_2_3_4_5_6_7_8):
                            cond_0_1_2_3_4_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8,
                                lambda shape, ax: utils._cast_bool(
                                    xp,
                                    (ax)
                                    < (
                                        xp.full(
                                            shape,
                                            1001133061,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                ),
                                cond_0_1_2_3_4_0,
                                ...,
                                shape=shape,
                                ax=ax,
                            )
                            cond_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8,
                                lambda shape, cond_0_1_2_3_4_0: cond_0_1_2_3_4_0,
                                cond_0_1_2_3_4_5_6_7_8_9,
                                ...,
                                shape=shape,
                                cond_0_1_2_3_4_0=cond_0_1_2_3_4_0,
                            )
                            if xp.any(cond_0_1_2_3_4_5_6_7_8_9):
                                cond_0_1_2_3_4_5_0_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_3_4_5_0_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_8_9,
                                    lambda shape, ax: utils._cast_bool(
                                        xp,
                                        (ax)
                                        < (
                                            xp.full(
                                                shape,
                                                976586870,
                                                dtype=xp.uint32,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3_4_5_0_0,
                                    ...,
                                    shape=shape,
                                    ax=ax,
                                )
                                cond_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_3_4_5_6_7_8_9_10 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_6_7_8_9,
                                        lambda shape, cond_0_1_2_3_4_5_0_0: (
                                            cond_0_1_2_3_4_5_0_0
                                        ),
                                        cond_0_1_2_3_4_5_6_7_8_9_10,
                                        ...,
                                        shape=shape,
                                        cond_0_1_2_3_4_5_0_0=cond_0_1_2_3_4_5_0_0,
                                    )
                                )
                                if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10):
                                    cond_0_1_2_3_4_5_6_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                    cond_0_1_2_3_4_5_6_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_6_7_8_9_10,
                                        lambda shape, ax: utils._cast_bool(
                                            xp,
                                            (ax)
                                            < (
                                                xp.full(
                                                    shape,
                                                    936586998,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        cond_0_1_2_3_4_5_6_0,
                                        ...,
                                        shape=shape,
                                        ax=ax,
                                    )
                                    cond_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                    cond_0_1_2_3_4_5_6_7_8_9_10_11 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_4_5_6_7_8_9_10,
                                            lambda shape, cond_0_1_2_3_4_5_6_0: (
                                                cond_0_1_2_3_4_5_6_0
                                            ),
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11,
                                            ...,
                                            shape=shape,
                                            cond_0_1_2_3_4_5_6_0=cond_0_1_2_3_4_5_6_0,
                                        )
                                    )
                                    if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11):
                                        cond_0_1_2_3_4_5_6_7_0: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros(
                                            shape, dtype=xp.bool, device=device
                                        )
                                        cond_0_1_2_3_4_5_6_7_0 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                                                lambda shape, ax: utils._cast_bool(
                                                    xp,
                                                    (ax)
                                                    < (
                                                        xp.full(
                                                            shape,
                                                            857726338,
                                                            dtype=xp.uint32,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                cond_0_1_2_3_4_5_6_7_0,
                                                ...,
                                                shape=shape,
                                                ax=ax,
                                            )
                                        )
                                        cond_0_1_2_3_4_5_6_7_8_9_10_11_12: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros(
                                            shape, dtype=xp.bool, device=device
                                        )
                                        cond_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11,
                                            lambda shape, cond_0_1_2_3_4_5_6_7_0: (
                                                cond_0_1_2_3_4_5_6_7_0
                                            ),
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                            ...,
                                            shape=shape,
                                            cond_0_1_2_3_4_5_6_7_0=cond_0_1_2_3_4_5_6_7_0,
                                        )
                                        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12):
                                            cond_0_1_2_3_4_5_6_7_8_0: utils.ShapedArray[
                                                Shape, Device, utils.bool
                                            ] = xp.zeros(
                                                shape, dtype=xp.bool, device=device
                                            )
                                            cond_0_1_2_3_4_5_6_7_8_0 = (
                                                utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                                    lambda shape, ax: utils._cast_bool(
                                                        xp,
                                                        (ax)
                                                        < (
                                                            xp.full(
                                                                shape,
                                                                624470587,
                                                                dtype=xp.uint32,
                                                                device=device,
                                                            )
                                                        ),
                                                    ),
                                                    cond_0_1_2_3_4_5_6_7_8_0,
                                                    ...,
                                                    shape=shape,
                                                    ax=ax,
                                                )
                                            )
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13: utils.ShapedArray[
                                                Shape, Device, utils.bool
                                            ] = xp.zeros(
                                                shape, dtype=xp.bool, device=device
                                            )
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                                lambda shape, cond_0_1_2_3_4_5_6_7_8_0: (
                                                    cond_0_1_2_3_4_5_6_7_8_0
                                                ),
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                                ...,
                                                shape=shape,
                                                cond_0_1_2_3_4_5_6_7_8_0=cond_0_1_2_3_4_5_6_7_8_0,
                                            )
                                            if xp.any(
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13
                                            ):
                                                r = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                                                    lambda shape: xp.full(
                                                        shape,
                                                        0.6931471805599453,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    ),
                                                    r,
                                                    ...,
                                                    shape=shape,
                                                )

                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12 = (
                                                utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                                    lambda shape, r_return: ~(r_return),
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                                    ...,
                                                    shape=shape,
                                                    r_return=r_return,
                                                )
                                            )
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: utils.ShapedArray[
                                                Shape, Device, utils.bool
                                            ] = xp.zeros(
                                                shape, dtype=xp.bool, device=device
                                            )
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                                lambda shape, cond_0_1_2_3_4_5_6_7_8_0: (
                                                    ~(cond_0_1_2_3_4_5_6_7_8_0)
                                                ),
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                                ...,
                                                shape=shape,
                                                cond_0_1_2_3_4_5_6_7_8_0=cond_0_1_2_3_4_5_6_7_8_0,
                                            )
                                            if xp.any(
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14
                                            ):
                                                r = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                                                    lambda shape, z: (
                                                        (
                                                            xp.full(
                                                                shape,
                                                                0.6931471805599454,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                        + (
                                                            (z)
                                                            * (
                                                                xp.full(
                                                                    shape,
                                                                    0.24022650695910072,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                        )
                                                    ),
                                                    r,
                                                    ...,
                                                    shape=shape,
                                                    z=z,
                                                )

                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12 = (
                                                utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                                    lambda shape, r_return: ~(r_return),
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12,
                                                    ...,
                                                    shape=shape,
                                                    r_return=r_return,
                                                )
                                            )

                                        cond_0_1_2_3_4_5_6_7_8_9_10_11 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                                                lambda shape, r_return: ~(r_return),
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                                                ...,
                                                shape=shape,
                                                r_return=r_return,
                                            )
                                        )
                                        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros(
                                            shape, dtype=xp.bool, device=device
                                        )
                                        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11,
                                            lambda shape, cond_0_1_2_3_4_5_6_7_0: (
                                                ~(cond_0_1_2_3_4_5_6_7_0)
                                            ),
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0,
                                            ...,
                                            shape=shape,
                                            cond_0_1_2_3_4_5_6_7_0=cond_0_1_2_3_4_5_6_7_0,
                                        )
                                        if xp.any(
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0
                                        ):
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_0: utils.ShapedArray[
                                                Shape, Device, utils.bool
                                            ] = xp.zeros(
                                                shape, dtype=xp.bool, device=device
                                            )
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0,
                                                lambda shape, ux: utils._cast_bool(
                                                    xp,
                                                    (ux)
                                                    == (
                                                        xp.full(
                                                            shape,
                                                            3017297925,
                                                            dtype=xp.uint32,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_0,
                                                ...,
                                                shape=shape,
                                                ux=ux,
                                            )
                                            if xp.any(
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_0
                                            ):
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_0,
                                                    lambda shape: xp.full(
                                                        shape,
                                                        -6.98196e-8,
                                                        dtype=xp.float32,
                                                        device=device,
                                                    ),
                                                    out,
                                                    ...,
                                                    shape=shape,
                                                )
                                                r_return = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_0,
                                                    lambda shape: xp.full(
                                                        shape,
                                                        True,
                                                        dtype=xp.bool,
                                                        device=device,
                                                    ),
                                                    r_return,
                                                    ...,
                                                    shape=shape,
                                                )
                                                if xp.all(r_return):
                                                    return out

                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_0 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_0,
                                                    lambda shape: xp.full(
                                                        shape,
                                                        False,
                                                        dtype=xp.bool,
                                                        device=device,
                                                    ),
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_0,
                                                    ...,
                                                    shape=shape,
                                                )

                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0,
                                                lambda shape, r_return: ~(r_return),
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0,
                                                ...,
                                                shape=shape,
                                                r_return=r_return,
                                            )
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: utils.ShapedArray[
                                                Shape, Device, utils.bool
                                            ] = xp.zeros(
                                                shape, dtype=xp.bool, device=device
                                            )
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0,
                                                lambda shape, ux: utils._cast_bool(
                                                    xp,
                                                    (ux)
                                                    == (
                                                        xp.full(
                                                            shape,
                                                            859325069,
                                                            dtype=xp.uint32,
                                                            device=device,
                                                        )
                                                    ),
                                                ),
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                                ...,
                                                shape=shape,
                                                ux=ux,
                                            )
                                            if xp.any(
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15
                                            ):
                                                out = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                                    lambda shape: xp.full(
                                                        shape,
                                                        2.9736961e-8,
                                                        dtype=xp.float32,
                                                        device=device,
                                                    ),
                                                    out,
                                                    ...,
                                                    shape=shape,
                                                )
                                                r_return = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                                    lambda shape: xp.full(
                                                        shape,
                                                        True,
                                                        dtype=xp.bool,
                                                        device=device,
                                                    ),
                                                    r_return,
                                                    ...,
                                                    shape=shape,
                                                )
                                                if xp.all(r_return):
                                                    return out

                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                                    lambda shape: xp.full(
                                                        shape,
                                                        False,
                                                        dtype=xp.bool,
                                                        device=device,
                                                    ),
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                                                    ...,
                                                    shape=shape,
                                                )

                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0,
                                                lambda shape, r_return: ~(r_return),
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0,
                                                ...,
                                                shape=shape,
                                                r_return=r_return,
                                            )
                                            r = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0,
                                                lambda shape, z: (
                                                    (
                                                        xp.full(
                                                            shape,
                                                            0.6931471805599453,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (z)
                                                        * (
                                                            (
                                                                xp.full(
                                                                    shape,
                                                                    0.24022650696367256,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                            + (
                                                                (z)
                                                                * (
                                                                    xp.full(
                                                                        shape,
                                                                        0.05550410866482101,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    )
                                                                )
                                                            )
                                                        )
                                                    )
                                                ),
                                                r,
                                                ...,
                                                shape=shape,
                                                z=z,
                                            )

                                        cond_0_1_2_3_4_5_6_7_8_9_10_11 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                                                lambda shape, r_return: ~(r_return),
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11,
                                                ...,
                                                shape=shape,
                                                r_return=r_return,
                                            )
                                        )

                                    cond_0_1_2_3_4_5_6_7_8_9_10 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_4_5_6_7_8_9_10,
                                            lambda shape, r_return: ~(r_return),
                                            cond_0_1_2_3_4_5_6_7_8_9_10,
                                            ...,
                                            shape=shape,
                                            r_return=r_return,
                                        )
                                    )
                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0: utils.ShapedArray[
                                        Shape, Device, utils.bool
                                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                    cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_4_5_6_7_8_9_10,
                                            lambda shape, cond_0_1_2_3_4_5_6_0: (
                                                ~(cond_0_1_2_3_4_5_6_0)
                                            ),
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0,
                                            ...,
                                            shape=shape,
                                            cond_0_1_2_3_4_5_6_0=cond_0_1_2_3_4_5_6_0,
                                        )
                                    )
                                    if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0):
                                        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0_1: utils.ShapedArray[
                                            Shape, Device, utils.bool
                                        ] = xp.zeros(
                                            shape, dtype=xp.bool, device=device
                                        )
                                        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0_1 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0,
                                            lambda shape, ux: utils._cast_bool(
                                                xp,
                                                (ux)
                                                == (
                                                    xp.full(
                                                        shape,
                                                        948685391,
                                                        dtype=xp.uint32,
                                                        device=device,
                                                    )
                                                ),
                                            ),
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0_1,
                                            ...,
                                            shape=shape,
                                            ux=ux,
                                        )
                                        if xp.any(
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0_1
                                        ):
                                            out = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0_1,
                                                lambda shape: xp.full(
                                                    shape,
                                                    4.6204314e-5,
                                                    dtype=xp.float32,
                                                    device=device,
                                                ),
                                                out,
                                                ...,
                                                shape=shape,
                                            )
                                            r_return = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0_1,
                                                lambda shape: xp.full(
                                                    shape,
                                                    True,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                r_return,
                                                ...,
                                                shape=shape,
                                            )
                                            if xp.all(r_return):
                                                return out

                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0_1 = utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0_1,
                                                lambda shape: xp.full(
                                                    shape,
                                                    False,
                                                    dtype=xp.bool,
                                                    device=device,
                                                ),
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_13_0_1,
                                                ...,
                                                shape=shape,
                                            )

                                        cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0 = (
                                            utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0,
                                                lambda shape, r_return: ~(r_return),
                                                cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0,
                                                ...,
                                                shape=shape,
                                                r_return=r_return,
                                            )
                                        )
                                        r = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_4_5_6_7_8_9_10_11_12_0,
                                            lambda shape, z, z2: (
                                                (
                                                    (
                                                        xp.full(
                                                            shape,
                                                            0.6931471805599453,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (z)
                                                        * (
                                                            xp.full(
                                                                shape,
                                                                0.24022650695910072,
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
                                                                shape,
                                                                0.05550410930422927,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                        + (
                                                            (z)
                                                            * (
                                                                xp.full(
                                                                    shape,
                                                                    0.009618129107686644,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                        )
                                                    )
                                                )
                                            ),
                                            r,
                                            ...,
                                            shape=shape,
                                            z=z,
                                            z2=z2,
                                        )

                                    cond_0_1_2_3_4_5_6_7_8_9_10 = (
                                        utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_4_5_6_7_8_9_10,
                                            lambda shape, r_return: ~(r_return),
                                            cond_0_1_2_3_4_5_6_7_8_9_10,
                                            ...,
                                            shape=shape,
                                            r_return=r_return,
                                        )
                                    )

                                cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_8_9,
                                    lambda shape, r_return: ~(r_return),
                                    cond_0_1_2_3_4_5_6_7_8_9,
                                    ...,
                                    shape=shape,
                                    r_return=r_return,
                                )
                                cond_0_1_2_3_4_5_6_7_8_9_10_11_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_3_4_5_6_7_8_9_10_11_0 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_6_7_8_9,
                                        lambda shape, cond_0_1_2_3_4_5_0_0: (
                                            ~(cond_0_1_2_3_4_5_0_0)
                                        ),
                                        cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                                        ...,
                                        shape=shape,
                                        cond_0_1_2_3_4_5_0_0=cond_0_1_2_3_4_5_0_0,
                                    )
                                )
                                if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_11_0):
                                    r = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_6_7_8_9_10_11_0,
                                        lambda shape, z, z2: (
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        0.6931471805599453,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            0.2402265069590641,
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
                                                            shape,
                                                            0.055504108664832436,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (z)
                                                        * (
                                                            (
                                                                xp.full(
                                                                    shape,
                                                                    0.009618134417479019,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                            + (
                                                                (z)
                                                                * (
                                                                    xp.full(
                                                                        shape,
                                                                        0.001333355815169557,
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
                                        r,
                                        ...,
                                        shape=shape,
                                        z=z,
                                        z2=z2,
                                    )

                                cond_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_8_9,
                                    lambda shape, r_return: ~(r_return),
                                    cond_0_1_2_3_4_5_6_7_8_9,
                                    ...,
                                    shape=shape,
                                    r_return=r_return,
                                )

                            cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4_5_6_7_8,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )
                            cond_0_1_2_3_4_5_6_7_8_9_10_0: utils.ShapedArray[
                                Shape, Device, utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_6_7_8_9_10_0 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8,
                                lambda shape, cond_0_1_2_3_4_0: ~(cond_0_1_2_3_4_0),
                                cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                ...,
                                shape=shape,
                                cond_0_1_2_3_4_0=cond_0_1_2_3_4_0,
                            )
                            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10_0):
                                r = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                    lambda shape, z, z2: (
                                        (
                                            (
                                                xp.full(
                                                    shape,
                                                    0.6931471805599454,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        0.24022650695910067,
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
                                                    (
                                                        xp.full(
                                                            shape,
                                                            0.05550410866322344,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (z)
                                                        * (
                                                            xp.full(
                                                                shape,
                                                                0.009618129107951784,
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
                                                                shape,
                                                                0.0013333656890870747,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                        + (
                                                            (z)
                                                            * (
                                                                xp.full(
                                                                    shape,
                                                                    0.0001540353035411431,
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
                                    r,
                                    ...,
                                    shape=shape,
                                    z=z,
                                    z2=z2,
                                )

                            cond_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4_5_6_7_8,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )

                        cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_4_5_6_7,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_5_6_7_8_9_0: utils.ShapedArray[
                            Shape, Device, utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_5_6_7_8_9_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7,
                            lambda shape, cond_0_1_2_3_0_0_0: ~(cond_0_1_2_3_0_0_0),
                            cond_0_1_2_3_4_5_6_7_8_9_0,
                            ...,
                            shape=shape,
                            cond_0_1_2_3_0_0_0=cond_0_1_2_3_0_0_0,
                        )
                        if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0):
                            r = utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_5_6_7_8_9_0,
                                lambda shape, z, z2: (
                                    (
                                        (
                                            xp.full(
                                                shape,
                                                0.6931471805599453,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z)
                                            * (
                                                xp.full(
                                                    shape,
                                                    0.24022650695910544,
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
                                                (
                                                    xp.full(
                                                        shape,
                                                        0.05550410866481867,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            0.009618129095800282,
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
                                                            shape,
                                                            0.0013333558164648996,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (z)
                                                        * (
                                                            (
                                                                xp.full(
                                                                    shape,
                                                                    0.0001540427006814203,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                            + (
                                                                (z)
                                                                * (
                                                                    xp.full(
                                                                        shape,
                                                                        1.5252733783448092e-5,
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
                                shape=shape,
                                z=z,
                                z2=z2,
                            )

                        cond_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_4_5_6_7,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )

                    cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_3_4_5_6,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_4_5_6_7_8_0_1: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_4_5_6_7_8_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda shape, cond_0_1_2_0: ~(cond_0_1_2_0),
                        cond_0_1_2_3_4_5_6_7_8_0_1,
                        ...,
                        shape=shape,
                        cond_0_1_2_0=cond_0_1_2_0,
                    )
                    if xp.any(cond_0_1_2_3_4_5_6_7_8_0_1):
                        r = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_4_5_6_7_8_0_1,
                            lambda shape, z, z2: (
                                (
                                    (
                                        (
                                            xp.full(
                                                shape,
                                                0.6931471805599453,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z)
                                            * (
                                                xp.full(
                                                    shape,
                                                    0.24022650695910078,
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
                                                    shape,
                                                    0.05550410866490448,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        0.009618129107593989,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                        )
                                    )
                                )
                                + (
                                    ((z2) * (z2))
                                    * (
                                        (
                                            (
                                                xp.full(
                                                    shape,
                                                    0.0013333557866797964,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        0.0001540353074233086,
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
                                                        shape,
                                                        1.5255751829253785e-5,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            1.3215486693701843e-6,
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
                            r,
                            ...,
                            shape=shape,
                            z=z,
                            z2=z2,
                        )

                    cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_3_4_5_6,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    r = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda shape, r, z: (r) * (z),
                        r,
                        ...,
                        shape=shape,
                        r=r,
                        z=z,
                    )
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda shape, r: xp.astype(r, xp.float32),
                        out,
                        ...,
                        shape=shape,
                        r=r,
                    )
                    r_return = utils._apply_where_with_out(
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

                    cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4_5_6,
                        ...,
                        shape=shape,
                    )

                cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_2_3_4_5_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_3_4_5_6_7_0_1: utils.ShapedArray[
                    Shape, Device, utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda shape, cond_0_1_0: ~(cond_0_1_0),
                    cond_0_1_2_3_4_5_6_7_0_1,
                    ...,
                    shape=shape,
                    cond_0_1_0=cond_0_1_0,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_0_1):
                    a: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    a = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, z: (
                            (xp.full(shape, 16.0, dtype=xp.float64, device=device))
                            * (z)
                        ),
                        a,
                        ...,
                        shape=shape,
                        z=z,
                    )
                    ia: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    ia = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, a: xp.floor(a),
                        ia,
                        ...,
                        shape=shape,
                        a=a,
                    )
                    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    h = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, a, ia: (a) - (ia),
                        h,
                        ...,
                        shape=shape,
                        a=a,
                        ia=ia,
                    )
                    h2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    h2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, h: (h) * (h),
                        h2,
                        ...,
                        shape=shape,
                        h=h,
                    )
                    i: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        shape, dtype=xp.int64, device=device
                    )
                    i = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, ia: xp.astype(ia, xp.int64),
                        i,
                        ...,
                        shape=shape,
                        ia=ia,
                    )
                    j: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        shape, dtype=xp.int64, device=device
                    )
                    j = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, i: (
                            (i) & (xp.full(shape, 15, dtype=xp.int64, device=device))
                        ),
                        j,
                        ...,
                        shape=shape,
                        i=i,
                    )
                    e: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                        shape, dtype=xp.int64, device=device
                    )
                    e = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, i, j: (i) - (j),
                        e,
                        ...,
                        shape=shape,
                        i=i,
                        j=j,
                    )
                    e = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, e: (
                            (e) >> (xp.full(shape, 4, dtype=xp.int64, device=device))
                        ),
                        e,
                        ...,
                        shape=shape,
                        e=e,
                    )
                    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    s = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, j: utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            xp.astype(j, xp.uint64),
                        ),
                        s,
                        ...,
                        shape=shape,
                        j=j,
                    )
                    su: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    su = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, e: utils._view_uint64_as_float64(
                            xp,
                            xp.astype(
                                (
                                    (e)
                                    + (
                                        xp.full(
                                            shape, 1023, dtype=xp.int64, device=device
                                        )
                                    )
                                )
                                << (xp.full(shape, 52, dtype=xp.int64, device=device)),
                                xp.uint64,
                            ),
                        ),
                        su,
                        ...,
                        shape=shape,
                        e=e,
                    )
                    s = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, s, su: (s) * (su),
                        s,
                        ...,
                        shape=shape,
                        s=s,
                        su=su,
                    )
                    c0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    c0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, h: (
                            (
                                xp.full(
                                    shape,
                                    0.043321698784995886,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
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
                    c2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    c2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, h: (
                            (
                                xp.full(
                                    shape,
                                    1.3550807712983854e-5,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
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
                    c4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    c4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, h: (
                            (
                                xp.full(
                                    shape,
                                    1.271309415715539e-9,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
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
                    c0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, c0, h2, c2, c4: (
                            (c0) + ((h2) * ((c2) + ((h2) * (c4))))
                        ),
                        c0,
                        ...,
                        shape=shape,
                        c0=c0,
                        h2=h2,
                        c2=c2,
                        c4=c4,
                    )
                    w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    w = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, s, h: (s) * (h),
                        w,
                        ...,
                        shape=shape,
                        s=s,
                        h=h,
                    )
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape, s, w, c0: xp.astype(
                            (
                                (s)
                                - (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                            )
                            + ((w) * (c0)),
                            xp.float32,
                        ),
                        out,
                        ...,
                        shape=shape,
                        s=s,
                        w=w,
                        c0=c0,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4_5_6_7_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_2_3_4_5_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_1_2_3_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_0_1_2,
            lambda shape, r_return: ~(r_return),
            cond_0_1_2,
            ...,
            shape=shape,
            r_return=r_return,
        )

    sanity: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    sanity = ~(r_return)
    if xp.any(sanity):
        print("not all paths returned", end="")
        raise RuntimeError()

    return out
