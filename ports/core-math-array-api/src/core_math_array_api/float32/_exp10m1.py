# Correctly-rounded base-10 exponent function biased by 1 for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/exp10m1/exp10m1f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["exp10m1"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[16]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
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
)


def exp10m1[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    """Correctly-rounded base-10 exponent function biased by 1 for binary32 value."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = exp10m1_impl(xp, shape, device, x)
    return out


def exp10m1_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = xp.astype(x, xp.float64)
    ux: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ux = _utils._view_float32_as_uint32(xp, t)
    ax: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ax = (ux) & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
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
            lambda shape, ux: _utils._cast_bool(
                xp, (ux) > (xp.full(shape, 3237008113, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            ux=ux,
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: cond,
            cond_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0):
            cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax) > (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_1,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1):
                out = _utils._apply_where_with_out(
                    xp, cond_0_1, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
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
                lambda shape: xp.full(shape, -1.0, dtype=xp.float32, device=device),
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
        cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: ~(cond),
            cond_0_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0_0):
            cond_0_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax) > (xp.full(shape, 1109008538, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_0,
                ...,
                shape=shape,
                ax=ax,
            )
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, cond_0_0_0: cond_0_0_0,
                cond_0_1_0,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0):
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, ax: _utils._cast_bool(
                        xp,
                        (ax)
                        >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                if xp.any(cond_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, x: (x) + (x),
                        out,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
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
                    lambda shape: xp.full(
                        shape, float("inf"), dtype=xp.float32, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                )

            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_0_1,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1):
                cond_0_1_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, ax: _utils._cast_bool(
                        xp,
                        (ax)
                        < (xp.full(shape, 1032439300, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_0_0,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, cond_0_1_0_0: cond_0_1_0_0,
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0):
                    z2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    z2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, z: (z) * (z),
                        z2,
                        ...,
                        shape=shape,
                        z=z,
                    )
                    r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    cond_0_1_2_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_0_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, ax: _utils._cast_bool(
                            xp,
                            (ax)
                            < (
                                xp.full(
                                    shape, 1024860923, dtype=xp.uint32, device=device
                                )
                            ),
                        ),
                        cond_0_1_2_0_0,
                        ...,
                        shape=shape,
                        ax=ax,
                    )
                    cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, cond_0_1_2_0_0: cond_0_1_2_0_0,
                        cond_0_1_2_3,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                    )
                    if xp.any(cond_0_1_2_3):
                        cond_0_1_2_3_0: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, ax: _utils._cast_bool(
                                xp,
                                (ax)
                                < (
                                    xp.full(
                                        shape,
                                        1015772835,
                                        dtype=xp.uint32,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2_3_0,
                            ...,
                            shape=shape,
                            ax=ax,
                        )
                        cond_0_1_2_3_4: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, cond_0_1_2_3_0: cond_0_1_2_3_0,
                            cond_0_1_2_3_4,
                            ...,
                            shape=shape,
                            cond_0_1_2_3_0=cond_0_1_2_3_0,
                        )
                        if xp.any(cond_0_1_2_3_4):
                            cond_0_1_2_3_4_0: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_0 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4,
                                lambda shape, ax: _utils._cast_bool(
                                    xp,
                                    (ax)
                                    < (
                                        xp.full(
                                            shape,
                                            1003285764,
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
                            cond_0_1_2_3_4_5: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4,
                                lambda shape, cond_0_1_2_3_4_0: cond_0_1_2_3_4_0,
                                cond_0_1_2_3_4_5,
                                ...,
                                shape=shape,
                                cond_0_1_2_3_4_0=cond_0_1_2_3_4_0,
                            )
                            if xp.any(cond_0_1_2_3_4_5):
                                cond_0_1_2_3_4_5_0: _utils.ShapedArray[
                                    Shape, Device, _utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_3_4_5_0 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5,
                                    lambda shape, ax: _utils._cast_bool(
                                        xp,
                                        (ax)
                                        < (
                                            xp.full(
                                                shape,
                                                986657771,
                                                dtype=xp.uint32,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3_4_5_0,
                                    ...,
                                    shape=shape,
                                    ax=ax,
                                )
                                cond_0_1_2_3_4_5_6: _utils.ShapedArray[
                                    Shape, Device, _utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5,
                                    lambda shape, cond_0_1_2_3_4_5_0: (
                                        cond_0_1_2_3_4_5_0
                                    ),
                                    cond_0_1_2_3_4_5_6,
                                    ...,
                                    shape=shape,
                                    cond_0_1_2_3_4_5_0=cond_0_1_2_3_4_5_0,
                                )
                                if xp.any(cond_0_1_2_3_4_5_6):
                                    cond_0_1_2_3_4_5_6_0: _utils.ShapedArray[
                                        Shape, Device, _utils.bool
                                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                    cond_0_1_2_3_4_5_6_0 = _utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_6,
                                        lambda shape, ax: _utils._cast_bool(
                                            xp,
                                            (ax)
                                            < (
                                                xp.full(
                                                    shape,
                                                    962238059,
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
                                    cond_0_1_2_3_4_5_6_7: _utils.ShapedArray[
                                        Shape, Device, _utils.bool
                                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                    cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_6,
                                        lambda shape, cond_0_1_2_3_4_5_6_0: (
                                            cond_0_1_2_3_4_5_6_0
                                        ),
                                        cond_0_1_2_3_4_5_6_7,
                                        ...,
                                        shape=shape,
                                        cond_0_1_2_3_4_5_6_0=cond_0_1_2_3_4_5_6_0,
                                    )
                                    if xp.any(cond_0_1_2_3_4_5_6_7):
                                        cond_0_1_2_3_4_5_6_7_0: _utils.ShapedArray[
                                            Shape, Device, _utils.bool
                                        ] = xp.zeros(
                                            shape, dtype=xp.bool, device=device
                                        )
                                        cond_0_1_2_3_4_5_6_7_0 = (
                                            _utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7,
                                                lambda shape, ax: _utils._cast_bool(
                                                    xp,
                                                    (ax)
                                                    < (
                                                        xp.full(
                                                            shape,
                                                            922634827,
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
                                        cond_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[
                                            Shape, Device, _utils.bool
                                        ] = xp.zeros(
                                            shape, dtype=xp.bool, device=device
                                        )
                                        cond_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_4_5_6_7,
                                            lambda shape, cond_0_1_2_3_4_5_6_7_0: (
                                                cond_0_1_2_3_4_5_6_7_0
                                            ),
                                            cond_0_1_2_3_4_5_6_7_8,
                                            ...,
                                            shape=shape,
                                            cond_0_1_2_3_4_5_6_7_0=cond_0_1_2_3_4_5_6_7_0,
                                        )
                                        if xp.any(cond_0_1_2_3_4_5_6_7_8):
                                            cond_0_1_2_3_4_5_6_7_8_0: _utils.ShapedArray[
                                                Shape, Device, _utils.bool
                                            ] = xp.zeros(
                                                shape, dtype=xp.bool, device=device
                                            )
                                            cond_0_1_2_3_4_5_6_7_8_0 = (
                                                _utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8,
                                                    lambda shape, ax: _utils._cast_bool(
                                                        xp,
                                                        (ax)
                                                        < (
                                                            xp.full(
                                                                shape,
                                                                843087673,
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
                                            cond_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[
                                                Shape, Device, _utils.bool
                                            ] = xp.zeros(
                                                shape, dtype=xp.bool, device=device
                                            )
                                            cond_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8,
                                                lambda shape, cond_0_1_2_3_4_5_6_7_8_0: (
                                                    cond_0_1_2_3_4_5_6_7_8_0
                                                ),
                                                cond_0_1_2_3_4_5_6_7_8_9,
                                                ...,
                                                shape=shape,
                                                cond_0_1_2_3_4_5_6_7_8_0=cond_0_1_2_3_4_5_6_7_8_0,
                                            )
                                            if xp.any(cond_0_1_2_3_4_5_6_7_8_9):
                                                cond_0_1_2_3_4_5_6_7_8_9_0: _utils.ShapedArray[
                                                    Shape, Device, _utils.bool
                                                ] = xp.zeros(
                                                    shape, dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4_5_6_7_8_9_0 = (
                                                    _utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_5_6_7_8_9,
                                                        lambda shape, ax: (
                                                            _utils._cast_bool(
                                                                xp,
                                                                (ax)
                                                                < (
                                                                    xp.full(
                                                                        shape,
                                                                        610163673,
                                                                        dtype=xp.uint32,
                                                                        device=device,
                                                                    )
                                                                ),
                                                            )
                                                        ),
                                                        cond_0_1_2_3_4_5_6_7_8_9_0,
                                                        ...,
                                                        shape=shape,
                                                        ax=ax,
                                                    )
                                                )
                                                cond_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[
                                                    Shape, Device, _utils.bool
                                                ] = xp.zeros(
                                                    shape, dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8_9,
                                                    lambda shape, cond_0_1_2_3_4_5_6_7_8_9_0: (
                                                        cond_0_1_2_3_4_5_6_7_8_9_0
                                                    ),
                                                    cond_0_1_2_3_4_5_6_7_8_9_10,
                                                    ...,
                                                    shape=shape,
                                                    cond_0_1_2_3_4_5_6_7_8_9_0=cond_0_1_2_3_4_5_6_7_8_9_0,
                                                )
                                                if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10):
                                                    r = _utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_5_6_7_8_9_10,
                                                        lambda shape: xp.full(
                                                            shape,
                                                            2.302585092994046,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        ),
                                                        r,
                                                        ...,
                                                        shape=shape,
                                                    )

                                                cond_0_1_2_3_4_5_6_7_8_9 = (
                                                    _utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_5_6_7_8_9,
                                                        lambda shape, r_return: (
                                                            ~(r_return)
                                                        ),
                                                        cond_0_1_2_3_4_5_6_7_8_9,
                                                        ...,
                                                        shape=shape,
                                                        r_return=r_return,
                                                    )
                                                )
                                                cond_0_1_2_3_4_5_6_7_8_9_10_0: _utils.ShapedArray[
                                                    Shape, Device, _utils.bool
                                                ] = xp.zeros(
                                                    shape, dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4_5_6_7_8_9_10_0 = _utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8_9,
                                                    lambda shape, cond_0_1_2_3_4_5_6_7_8_9_0: (
                                                        ~(cond_0_1_2_3_4_5_6_7_8_9_0)
                                                    ),
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                                    ...,
                                                    shape=shape,
                                                    cond_0_1_2_3_4_5_6_7_8_9_0=cond_0_1_2_3_4_5_6_7_8_9_0,
                                                )
                                                if xp.any(
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_0
                                                ):
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11: _utils.ShapedArray[
                                                        Shape, Device, _utils.bool
                                                    ] = xp.zeros(
                                                        shape,
                                                        dtype=xp.bool,
                                                        device=device,
                                                    )
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                                        lambda shape, ux: (
                                                            _utils._cast_bool(
                                                                xp,
                                                                (ux)
                                                                == (
                                                                    xp.full(
                                                                        shape,
                                                                        748243835,
                                                                        dtype=xp.uint32,
                                                                        device=device,
                                                                    )
                                                                ),
                                                            )
                                                        ),
                                                        cond_0_1_2_3_4_5_6_7_8_9_10_11,
                                                        ...,
                                                        shape=shape,
                                                        ux=ux,
                                                    )
                                                    if xp.any(
                                                        cond_0_1_2_3_4_5_6_7_8_9_10_11
                                                    ):
                                                        out = _utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_5_6_7_8_9_10_11,
                                                            lambda shape: xp.full(
                                                                shape,
                                                                1.0032137e-11,
                                                                dtype=xp.float32,
                                                                device=device,
                                                            ),
                                                            out,
                                                            ...,
                                                            shape=shape,
                                                        )
                                                        r_return = _utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_5_6_7_8_9_10_11,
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

                                                        cond_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                                                            xp,
                                                            cond_0_1_2_3_4_5_6_7_8_9_10_11,
                                                            lambda shape: xp.full(
                                                                shape,
                                                                False,
                                                                dtype=xp.bool,
                                                                device=device,
                                                            ),
                                                            cond_0_1_2_3_4_5_6_7_8_9_10_11,
                                                            ...,
                                                            shape=shape,
                                                        )

                                                    cond_0_1_2_3_4_5_6_7_8_9_10_0 = _utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                                        lambda shape, r_return: (
                                                            ~(r_return)
                                                        ),
                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                                        ...,
                                                        shape=shape,
                                                        r_return=r_return,
                                                    )
                                                    r = _utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0,
                                                        lambda shape, z: (
                                                            (
                                                                xp.full(
                                                                    shape,
                                                                    2.302585092994046,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                            + (
                                                                (z)
                                                                * (
                                                                    xp.full(
                                                                        shape,
                                                                        2.650949055239199,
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

                                                cond_0_1_2_3_4_5_6_7_8_9 = (
                                                    _utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_5_6_7_8_9,
                                                        lambda shape, r_return: (
                                                            ~(r_return)
                                                        ),
                                                        cond_0_1_2_3_4_5_6_7_8_9,
                                                        ...,
                                                        shape=shape,
                                                        r_return=r_return,
                                                    )
                                                )

                                            cond_0_1_2_3_4_5_6_7_8 = (
                                                _utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8,
                                                    lambda shape, r_return: ~(r_return),
                                                    cond_0_1_2_3_4_5_6_7_8,
                                                    ...,
                                                    shape=shape,
                                                    r_return=r_return,
                                                )
                                            )
                                            cond_0_1_2_3_4_5_6_7_8_9_0_1: _utils.ShapedArray[
                                                Shape, Device, _utils.bool
                                            ] = xp.zeros(
                                                shape, dtype=xp.bool, device=device
                                            )
                                            cond_0_1_2_3_4_5_6_7_8_9_0_1 = _utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8,
                                                lambda shape, cond_0_1_2_3_4_5_6_7_8_0: (
                                                    ~(cond_0_1_2_3_4_5_6_7_8_0)
                                                ),
                                                cond_0_1_2_3_4_5_6_7_8_9_0_1,
                                                ...,
                                                shape=shape,
                                                cond_0_1_2_3_4_5_6_7_8_0=cond_0_1_2_3_4_5_6_7_8_0,
                                            )
                                            if xp.any(cond_0_1_2_3_4_5_6_7_8_9_0_1):
                                                cond_0_1_2_3_4_5_6_7_8_9_10_0_1: _utils.ShapedArray[
                                                    Shape, Device, _utils.bool
                                                ] = xp.zeros(
                                                    shape, dtype=xp.bool, device=device
                                                )
                                                cond_0_1_2_3_4_5_6_7_8_9_10_0_1 = (
                                                    _utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_5_6_7_8_9_0_1,
                                                        lambda shape, ux: (
                                                            _utils._cast_bool(
                                                                xp,
                                                                (ux)
                                                                == (
                                                                    xp.full(
                                                                        shape,
                                                                        3069845851,
                                                                        dtype=xp.uint32,
                                                                        device=device,
                                                                    )
                                                                ),
                                                            )
                                                        ),
                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                                                        ...,
                                                        shape=shape,
                                                        ux=ux,
                                                    )
                                                )
                                                if xp.any(
                                                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1
                                                ):
                                                    out = _utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                                                        lambda shape: xp.full(
                                                            shape,
                                                            -1.716439e-5,
                                                            dtype=xp.float32,
                                                            device=device,
                                                        ),
                                                        out,
                                                        ...,
                                                        shape=shape,
                                                    )
                                                    r_return = _utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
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

                                                    cond_0_1_2_3_4_5_6_7_8_9_10_0_1 = _utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                                                        lambda shape: xp.full(
                                                            shape,
                                                            False,
                                                            dtype=xp.bool,
                                                            device=device,
                                                        ),
                                                        cond_0_1_2_3_4_5_6_7_8_9_10_0_1,
                                                        ...,
                                                        shape=shape,
                                                    )

                                                cond_0_1_2_3_4_5_6_7_8_9_0_1 = (
                                                    _utils._apply_where_with_out(
                                                        xp,
                                                        cond_0_1_2_3_4_5_6_7_8_9_0_1,
                                                        lambda shape, r_return: (
                                                            ~(r_return)
                                                        ),
                                                        cond_0_1_2_3_4_5_6_7_8_9_0_1,
                                                        ...,
                                                        shape=shape,
                                                        r_return=r_return,
                                                    )
                                                )
                                                r = _utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8_9_0_1,
                                                    lambda shape, z: (
                                                        (
                                                            xp.full(
                                                                shape,
                                                                2.302585092994046,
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
                                                                        2.6509490552896504,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    )
                                                                )
                                                                + (
                                                                    (z)
                                                                    * (
                                                                        xp.full(
                                                                            shape,
                                                                            2.034678592293455,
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

                                            cond_0_1_2_3_4_5_6_7_8 = (
                                                _utils._apply_where_with_out(
                                                    xp,
                                                    cond_0_1_2_3_4_5_6_7_8,
                                                    lambda shape, r_return: ~(r_return),
                                                    cond_0_1_2_3_4_5_6_7_8,
                                                    ...,
                                                    shape=shape,
                                                    r_return=r_return,
                                                )
                                            )

                                        cond_0_1_2_3_4_5_6_7 = (
                                            _utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7,
                                                lambda shape, r_return: ~(r_return),
                                                cond_0_1_2_3_4_5_6_7,
                                                ...,
                                                shape=shape,
                                                r_return=r_return,
                                            )
                                        )
                                        cond_0_1_2_3_4_5_6_7_8_0_1: _utils.ShapedArray[
                                            Shape, Device, _utils.bool
                                        ] = xp.zeros(
                                            shape, dtype=xp.bool, device=device
                                        )
                                        cond_0_1_2_3_4_5_6_7_8_0_1 = _utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_4_5_6_7,
                                            lambda shape, cond_0_1_2_3_4_5_6_7_0: (
                                                ~(cond_0_1_2_3_4_5_6_7_0)
                                            ),
                                            cond_0_1_2_3_4_5_6_7_8_0_1,
                                            ...,
                                            shape=shape,
                                            cond_0_1_2_3_4_5_6_7_0=cond_0_1_2_3_4_5_6_7_0,
                                        )
                                        if xp.any(cond_0_1_2_3_4_5_6_7_8_0_1):
                                            r = _utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7_8_0_1,
                                                lambda shape, z, z2: (
                                                    (
                                                        (
                                                            xp.full(
                                                                shape,
                                                                2.3025850929940455,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                        + (
                                                            (z)
                                                            * (
                                                                xp.full(
                                                                    shape,
                                                                    2.650949055239199,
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
                                                                    2.034678615732987,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                            + (
                                                                (z)
                                                                * (
                                                                    xp.full(
                                                                        shape,
                                                                        1.1712551489193503,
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

                                        cond_0_1_2_3_4_5_6_7 = (
                                            _utils._apply_where_with_out(
                                                xp,
                                                cond_0_1_2_3_4_5_6_7,
                                                lambda shape, r_return: ~(r_return),
                                                cond_0_1_2_3_4_5_6_7,
                                                ...,
                                                shape=shape,
                                                r_return=r_return,
                                            )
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
                                    cond_0_1_2_3_4_5_6_7_0_1: _utils.ShapedArray[
                                        Shape, Device, _utils.bool
                                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                    cond_0_1_2_3_4_5_6_7_0_1 = (
                                        _utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_4_5_6,
                                            lambda shape, cond_0_1_2_3_4_5_6_0: (
                                                ~(cond_0_1_2_3_4_5_6_0)
                                            ),
                                            cond_0_1_2_3_4_5_6_7_0_1,
                                            ...,
                                            shape=shape,
                                            cond_0_1_2_3_4_5_6_0=cond_0_1_2_3_4_5_6_0,
                                        )
                                    )
                                    if xp.any(cond_0_1_2_3_4_5_6_7_0_1):
                                        r = _utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2_3_4_5_6_7_0_1,
                                            lambda shape, z, z2: (
                                                (
                                                    (
                                                        xp.full(
                                                            shape,
                                                            2.302585092994046,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (z)
                                                        * (
                                                            xp.full(
                                                                shape,
                                                                2.650949055238795,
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
                                                                2.034678592293874,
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
                                                                        1.1712557955234444,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    )
                                                                )
                                                                + (
                                                                    (z)
                                                                    * (
                                                                        xp.full(
                                                                            shape,
                                                                            0.5393829294086526,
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

                                    cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_6,
                                        lambda shape, r_return: ~(r_return),
                                        cond_0_1_2_3_4_5_6,
                                        ...,
                                        shape=shape,
                                        r_return=r_return,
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
                                cond_0_1_2_3_4_5_6_0_1: _utils.ShapedArray[
                                    Shape, Device, _utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_3_4_5_6_0_1 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5,
                                    lambda shape, cond_0_1_2_3_4_5_0: (
                                        ~(cond_0_1_2_3_4_5_0)
                                    ),
                                    cond_0_1_2_3_4_5_6_0_1,
                                    ...,
                                    shape=shape,
                                    cond_0_1_2_3_4_5_0=cond_0_1_2_3_4_5_0,
                                )
                                if xp.any(cond_0_1_2_3_4_5_6_0_1):
                                    r = _utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_6_0_1,
                                        lambda shape, z, z2: (
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        2.302585092994046,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            2.6509490552391983,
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
                                                                2.0346785922348913,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                        + (
                                                            (z)
                                                            * (
                                                                xp.full(
                                                                    shape,
                                                                    1.171255148951638,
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
                                                                    0.5393869237082198,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                            + (
                                                                (z)
                                                                * (
                                                                    xp.full(
                                                                        shape,
                                                                        0.20699584816918598,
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

                                cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5,
                                    lambda shape, r_return: ~(r_return),
                                    cond_0_1_2_3_4_5,
                                    ...,
                                    shape=shape,
                                    r_return=r_return,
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
                            cond_0_1_2_3_4_5_0_1: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_0_1 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4,
                                lambda shape, cond_0_1_2_3_4_0: ~(cond_0_1_2_3_4_0),
                                cond_0_1_2_3_4_5_0_1,
                                ...,
                                shape=shape,
                                cond_0_1_2_3_4_0=cond_0_1_2_3_4_0,
                            )
                            if xp.any(cond_0_1_2_3_4_5_0_1):
                                r = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1,
                                    lambda shape, z, z2: (
                                        (
                                            (
                                                xp.full(
                                                    shape,
                                                    2.302585092994046,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        2.650949055239251,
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
                                                            2.0346785922933694,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (z)
                                                        * (
                                                            xp.full(
                                                                shape,
                                                                1.1712551474718793,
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
                                                                0.5393829299326581,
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
                                                                        0.20700578860031116,
                                                                        dtype=xp.float64,
                                                                        device=device,
                                                                    )
                                                                )
                                                                + (
                                                                    (z)
                                                                    * (
                                                                        xp.full(
                                                                            shape,
                                                                            0.06808936498242465,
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

                            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )

                        cond_0_1_2_3 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_0_1: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0_1 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, cond_0_1_2_3_0: ~(cond_0_1_2_3_0),
                            cond_0_1_2_3_4_0_1,
                            ...,
                            shape=shape,
                            cond_0_1_2_3_0=cond_0_1_2_3_0,
                        )
                        if xp.any(cond_0_1_2_3_4_0_1):
                            r = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1,
                                lambda shape, z, z2: (
                                    (
                                        (
                                            (
                                                xp.full(
                                                    shape,
                                                    2.3025850929940455,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        2.6509490552391997,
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
                                                        2.0346785922965154,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            1.1712551489080671,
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
                                                        0.5393829178836791,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            0.20699585338612078,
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
                                                            0.0681028377687012,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (z)
                                                        * (
                                                            xp.full(
                                                                shape,
                                                                0.01959769448346071,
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

                        cond_0_1_2_3 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )

                    cond_0_1_2_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, cond_0_1_2_0_0: ~(cond_0_1_2_0_0),
                        cond_0_1_2_3_0_1,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                    )
                    if xp.any(cond_0_1_2_3_0_1):
                        r = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1,
                            lambda shape, z, z2: (
                                (
                                    (
                                        (
                                            xp.full(
                                                shape,
                                                2.3025850929940455,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z)
                                            * (
                                                xp.full(
                                                    shape,
                                                    2.650949055239182,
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
                                                    2.0346785922935298,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        1.1712551489623777,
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
                                                    0.5393829291431032,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        0.20699580881200672,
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
                                                        0.06808937899251749,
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
                                                                0.019609449708105794,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                        + (
                                                            (z)
                                                            * (
                                                                xp.full(
                                                                    shape,
                                                                    0.005013928912273835,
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

                    cond_0_1_2_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    r = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, r, z: (r) * (z),
                        r,
                        ...,
                        shape=shape,
                        r=r,
                        z=z,
                    )
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, r: xp.astype(r, xp.float32),
                        out,
                        ...,
                        shape=shape,
                        r=r,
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

                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, cond_0_1_0_0: ~(cond_0_1_0_0),
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1):
                    cond_0_1_2_3_0_1_2: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, ux: _utils._cast_bool(
                            xp,
                            (
                                (ux)
                                << (xp.full(shape, 11, dtype=xp.uint32, device=device))
                            )
                            == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_2_3_0_1_2,
                        ...,
                        shape=shape,
                        ux=ux,
                    )
                    if xp.any(cond_0_1_2_3_0_1_2):
                        k: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
                            shape, dtype=xp.uint32, device=device
                        )
                        k = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2,
                            lambda shape, ux: (
                                (
                                    (ux)
                                    >> (
                                        xp.full(
                                            shape, 21, dtype=xp.uint32, device=device
                                        )
                                    )
                                )
                                - (xp.full(shape, 508, dtype=xp.uint32, device=device))
                            ),
                            k,
                            ...,
                            shape=shape,
                            ux=ux,
                        )
                        cond_0_1_2_3_4_0_1_2: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0_1_2 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2,
                            lambda shape, k: _utils._cast_bool(
                                xp,
                                (k)
                                <= (xp.full(shape, 11, dtype=xp.uint32, device=device)),
                            ),
                            cond_0_1_2_3_4_0_1_2,
                            ...,
                            shape=shape,
                            k=k,
                        )
                        if xp.any(cond_0_1_2_3_4_0_1_2):
                            cond_0_1_2_3_4_5_0_1_2: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_0_1_2 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, k: _utils._cast_bool(
                                    xp,
                                    (k)
                                    == (
                                        xp.full(
                                            shape, 0, dtype=xp.uint32, device=device
                                        )
                                    ),
                                ),
                                cond_0_1_2_3_4_5_0_1_2,
                                ...,
                                shape=shape,
                                k=k,
                            )
                            if xp.any(cond_0_1_2_3_4_5_0_1_2):
                                out = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2,
                                    lambda shape: xp.full(
                                        shape, 9.0, dtype=xp.float32, device=device
                                    ),
                                    out,
                                    ...,
                                    shape=shape,
                                )
                                r_return = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2,
                                    lambda shape: xp.full(
                                        shape, True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                    shape=shape,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_2_3_4_5_0_1_2 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2,
                                    lambda shape: xp.full(
                                        shape, False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_2_3_4_5_0_1_2,
                                    ...,
                                    shape=shape,
                                )

                            cond_0_1_2_3_4_0_1_2 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4_0_1_2,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )
                            cond_0_1_2_3_4_5_0_1_2_3: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_0_1_2_3 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, k: _utils._cast_bool(
                                    xp,
                                    (k)
                                    == (
                                        xp.full(
                                            shape, 4, dtype=xp.uint32, device=device
                                        )
                                    ),
                                ),
                                cond_0_1_2_3_4_5_0_1_2_3,
                                ...,
                                shape=shape,
                                k=k,
                            )
                            if xp.any(cond_0_1_2_3_4_5_0_1_2_3):
                                out = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2_3,
                                    lambda shape: xp.full(
                                        shape, 99.0, dtype=xp.float32, device=device
                                    ),
                                    out,
                                    ...,
                                    shape=shape,
                                )
                                r_return = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2_3,
                                    lambda shape: xp.full(
                                        shape, True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                    shape=shape,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_2_3_4_5_0_1_2_3 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2_3,
                                    lambda shape: xp.full(
                                        shape, False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_2_3_4_5_0_1_2_3,
                                    ...,
                                    shape=shape,
                                )

                            cond_0_1_2_3_4_0_1_2 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4_0_1_2,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )
                            cond_0_1_2_3_4_5_0_1_2_3_4: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_0_1_2_3_4 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, k: _utils._cast_bool(
                                    xp,
                                    (k)
                                    == (
                                        xp.full(
                                            shape, 6, dtype=xp.uint32, device=device
                                        )
                                    ),
                                ),
                                cond_0_1_2_3_4_5_0_1_2_3_4,
                                ...,
                                shape=shape,
                                k=k,
                            )
                            if xp.any(cond_0_1_2_3_4_5_0_1_2_3_4):
                                out = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2_3_4,
                                    lambda shape: xp.full(
                                        shape, 999.0, dtype=xp.float32, device=device
                                    ),
                                    out,
                                    ...,
                                    shape=shape,
                                )
                                r_return = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2_3_4,
                                    lambda shape: xp.full(
                                        shape, True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                    shape=shape,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_2_3_4_5_0_1_2_3_4 = (
                                    _utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_0_1_2_3_4,
                                        lambda shape: xp.full(
                                            shape, False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_3_4_5_0_1_2_3_4,
                                        ...,
                                        shape=shape,
                                    )
                                )

                            cond_0_1_2_3_4_0_1_2 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4_0_1_2,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )
                            cond_0_1_2_3_4_5_0_1_2_3_4_5: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_0_1_2_3_4_5 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, k: _utils._cast_bool(
                                    xp,
                                    (k)
                                    == (
                                        xp.full(
                                            shape, 8, dtype=xp.uint32, device=device
                                        )
                                    ),
                                ),
                                cond_0_1_2_3_4_5_0_1_2_3_4_5,
                                ...,
                                shape=shape,
                                k=k,
                            )
                            if xp.any(cond_0_1_2_3_4_5_0_1_2_3_4_5):
                                out = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2_3_4_5,
                                    lambda shape: xp.full(
                                        shape, 9999.0, dtype=xp.float32, device=device
                                    ),
                                    out,
                                    ...,
                                    shape=shape,
                                )
                                r_return = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2_3_4_5,
                                    lambda shape: xp.full(
                                        shape, True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                    shape=shape,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_2_3_4_5_0_1_2_3_4_5 = (
                                    _utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_0_1_2_3_4_5,
                                        lambda shape: xp.full(
                                            shape, False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_3_4_5_0_1_2_3_4_5,
                                        ...,
                                        shape=shape,
                                    )
                                )

                            cond_0_1_2_3_4_0_1_2 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4_0_1_2,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )
                            cond_0_1_2_3_4_5_0_1_2_3_4_5_6: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_0_1_2_3_4_5_6 = (
                                _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_0_1_2,
                                    lambda shape, k: _utils._cast_bool(
                                        xp,
                                        (k)
                                        == (
                                            xp.full(
                                                shape, 9, dtype=xp.uint32, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3_4_5_0_1_2_3_4_5_6,
                                    ...,
                                    shape=shape,
                                    k=k,
                                )
                            )
                            if xp.any(cond_0_1_2_3_4_5_0_1_2_3_4_5_6):
                                out = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2_3_4_5_6,
                                    lambda shape: xp.full(
                                        shape, 99999.0, dtype=xp.float32, device=device
                                    ),
                                    out,
                                    ...,
                                    shape=shape,
                                )
                                r_return = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2_3_4_5_6,
                                    lambda shape: xp.full(
                                        shape, True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                    shape=shape,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_2_3_4_5_0_1_2_3_4_5_6 = (
                                    _utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_0_1_2_3_4_5_6,
                                        lambda shape: xp.full(
                                            shape, False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_3_4_5_0_1_2_3_4_5_6,
                                        ...,
                                        shape=shape,
                                    )
                                )

                            cond_0_1_2_3_4_0_1_2 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4_0_1_2,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )
                            cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7 = (
                                _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_0_1_2,
                                    lambda shape, k: _utils._cast_bool(
                                        xp,
                                        (k)
                                        == (
                                            xp.full(
                                                shape,
                                                10,
                                                dtype=xp.uint32,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7,
                                    ...,
                                    shape=shape,
                                    k=k,
                                )
                            )
                            if xp.any(cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7):
                                out = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7,
                                    lambda shape: xp.full(
                                        shape, 999999.0, dtype=xp.float32, device=device
                                    ),
                                    out,
                                    ...,
                                    shape=shape,
                                )
                                r_return = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7,
                                    lambda shape: xp.full(
                                        shape, True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                    shape=shape,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7 = (
                                    _utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7,
                                        lambda shape: xp.full(
                                            shape, False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7,
                                        ...,
                                        shape=shape,
                                    )
                                )

                            cond_0_1_2_3_4_0_1_2 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4_0_1_2,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )
                            cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7_8 = (
                                _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_0_1_2,
                                    lambda shape, k: _utils._cast_bool(
                                        xp,
                                        (k)
                                        == (
                                            xp.full(
                                                shape,
                                                11,
                                                dtype=xp.uint32,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7_8,
                                    ...,
                                    shape=shape,
                                    k=k,
                                )
                            )
                            if xp.any(cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7_8):
                                out = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7_8,
                                    lambda shape: xp.full(
                                        shape,
                                        9999999.0,
                                        dtype=xp.float32,
                                        device=device,
                                    ),
                                    out,
                                    ...,
                                    shape=shape,
                                )
                                r_return = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7_8,
                                    lambda shape: xp.full(
                                        shape, True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                    shape=shape,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7_8 = (
                                    _utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7_8,
                                        lambda shape: xp.full(
                                            shape, False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_3_4_5_0_1_2_3_4_5_6_7_8,
                                        ...,
                                        shape=shape,
                                    )
                                )

                            cond_0_1_2_3_4_0_1_2 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4_0_1_2,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )

                        cond_0_1_2_3_0_1_2 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0_1_2,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )

                    cond_0_1_2_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    a: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    a = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, z: (
                            (
                                xp.full(
                                    shape,
                                    53.15084946155548,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (z)
                        ),
                        a,
                        ...,
                        shape=shape,
                        z=z,
                    )
                    ia: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    ia = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, a: xp.floor(a),
                        ia,
                        ...,
                        shape=shape,
                        a=a,
                    )
                    h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    h = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, a, ia, z: (
                            ((a) - (ia))
                            + (
                                (
                                    xp.full(
                                        shape,
                                        5.664231660889386e-8,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                * (z)
                            )
                        ),
                        h,
                        ...,
                        shape=shape,
                        a=a,
                        ia=ia,
                        z=z,
                    )
                    i: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                        shape, dtype=xp.int64, device=device
                    )
                    i = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, ia: xp.astype(ia, xp.int64),
                        i,
                        ...,
                        shape=shape,
                        ia=ia,
                    )
                    j: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                        shape, dtype=xp.int64, device=device
                    )
                    j = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, i: (
                            (i) & (xp.full(shape, 15, dtype=xp.int64, device=device))
                        ),
                        j,
                        ...,
                        shape=shape,
                        i=i,
                    )
                    e: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                        shape, dtype=xp.int64, device=device
                    )
                    e = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, i, j: (i) - (j),
                        e,
                        ...,
                        shape=shape,
                        i=i,
                        j=j,
                    )
                    e = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, e: (
                            (e) >> (xp.full(shape, 4, dtype=xp.int64, device=device))
                        ),
                        e,
                        ...,
                        shape=shape,
                        e=e,
                    )
                    s: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    s = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, j: _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            xp.astype(j, xp.uint64),
                        ),
                        s,
                        ...,
                        shape=shape,
                        j=j,
                    )
                    su: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    su = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, e: _utils._view_uint64_as_float64(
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
                    s = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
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
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, h: (h) * (h),
                        h2,
                        ...,
                        shape=shape,
                        h=h,
                    )
                    c0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    c0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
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
                    c2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    c2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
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
                    c4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    c4 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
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
                    c0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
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
                    w: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    w = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, s, h: (s) * (h),
                        w,
                        ...,
                        shape=shape,
                        s=s,
                        h=h,
                    )
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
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

                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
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

    return out
