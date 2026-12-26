# Correctly-rounded exponential function biased by 1 for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/1851882b0f85ed581af9185cfa020992cec9e7a1/src/binary32/expm1/expm1f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

clut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[32]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device, shape=(): xp.stack(
        [
            xp.full(shape, 1.0, dtype=xp.float64, device=device),
            xp.full(shape, 1.0218971486541166, dtype=xp.float64, device=device),
            xp.full(shape, 1.0442737824274138, dtype=xp.float64, device=device),
            xp.full(shape, 1.0671404006768237, dtype=xp.float64, device=device),
            xp.full(shape, 1.0905077326652577, dtype=xp.float64, device=device),
            xp.full(shape, 1.1143867425958924, dtype=xp.float64, device=device),
            xp.full(shape, 1.1387886347566916, dtype=xp.float64, device=device),
            xp.full(shape, 1.1637248587775775, dtype=xp.float64, device=device),
            xp.full(shape, 1.189207115002721, dtype=xp.float64, device=device),
            xp.full(shape, 1.215247359980469, dtype=xp.float64, device=device),
            xp.full(shape, 1.241857812073484, dtype=xp.float64, device=device),
            xp.full(shape, 1.2690509571917332, dtype=xp.float64, device=device),
            xp.full(shape, 1.2968395546510096, dtype=xp.float64, device=device),
            xp.full(shape, 1.3252366431597413, dtype=xp.float64, device=device),
            xp.full(shape, 1.3542555469368927, dtype=xp.float64, device=device),
            xp.full(shape, 1.383909881963832, dtype=xp.float64, device=device),
            xp.full(shape, 1.4142135623730951, dtype=xp.float64, device=device),
            xp.full(shape, 1.4451808069770467, dtype=xp.float64, device=device),
            xp.full(shape, 1.4768261459394993, dtype=xp.float64, device=device),
            xp.full(shape, 1.5091644275934228, dtype=xp.float64, device=device),
            xp.full(shape, 1.5422108254079407, dtype=xp.float64, device=device),
            xp.full(shape, 1.5759808451078865, dtype=xp.float64, device=device),
            xp.full(shape, 1.6104903319492543, dtype=xp.float64, device=device),
            xp.full(shape, 1.645755478153965, dtype=xp.float64, device=device),
            xp.full(shape, 1.681792830507429, dtype=xp.float64, device=device),
            xp.full(shape, 1.718619298122478, dtype=xp.float64, device=device),
            xp.full(shape, 1.7562521603732995, dtype=xp.float64, device=device),
            xp.full(shape, 1.7947090750031072, dtype=xp.float64, device=device),
            xp.full(shape, 1.8340080864093424, dtype=xp.float64, device=device),
            xp.full(shape, 1.8741676341103, dtype=xp.float64, device=device),
            xp.full(shape, 1.9152065613971474, dtype=xp.float64, device=device),
            xp.full(shape, 1.9571441241754002, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)


def expm1[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded exponential function biased by 1 for binary32 value."""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = expm1_impl(xp, shape, device, x)
    return out


def expm1_impl[Shape: tuple[int, ...], Device: utils.Device](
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
    ax = (ux) << (xp.full(shape, 1, dtype=xp.uint32, device=device))
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0 = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_0):
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ax: utils._cast_bool(
                xp, (ax) < (xp.full(shape, 2084569088, dtype=xp.uint32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0_1):
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ax: utils._cast_bool(
                    xp,
                    (ax) < (xp.full(shape, 1735002600, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1_2):
                cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape, ax: utils._cast_bool(
                        xp, (ax) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                    ),
                    cond_0_1_2_3,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                if xp.any(cond_0_1_2_3):
                    out = utils._apply_where_with_out(
                        xp, cond_0_1_2_3, lambda shape, x: x, out, ..., shape=shape, x=x
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3,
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
                res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                res = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape, x: utils.mul_add_float32(
                        xp,
                        xp.abs(x),
                        xp.full(shape, 2.9802322e-8, dtype=xp.float32, device=device),
                        x,
                    ),
                    res,
                    ...,
                    shape=shape,
                    x=x,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape, res: res,
                    out,
                    ...,
                    shape=shape,
                    res=res,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                )

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z2 = utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
            )
            z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z4 = utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, z2: (z2) * (z2), z4, ..., shape=shape, z2=z2
            )
            r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            r = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, z, z2, z4: (
                    (z)
                    + (
                        (z2)
                        * (
                            (
                                (
                                    (
                                        xp.full(
                                            shape,
                                            0.49999999999999656,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (z)
                                        * (
                                            xp.full(
                                                shape,
                                                0.16666666666667135,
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
                                                0.041666666668544565,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z)
                                            * (
                                                xp.full(
                                                    shape,
                                                    0.008333333332479211,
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
                                                shape,
                                                0.0013888886118215516,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z)
                                            * (
                                                xp.full(
                                                    shape,
                                                    0.00019841274040338812,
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
                                                    2.4816724201894197e-5,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        2.755731951095977e-6,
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
                z4=z4,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r: xp.astype(r, xp.float32),
                out,
                ...,
                shape=shape,
                r=r,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1,
                ...,
                shape=shape,
            )

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_return: ~(r_return),
            cond_0,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ax: utils._cast_bool(
                xp, (ax) >= (xp.full(shape, 2237850672, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_0,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0_1_2_0):
            cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, ax: utils._cast_bool(
                    xp,
                    (ax) > (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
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

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, ux: utils._cast_bool(
                    xp,
                    ((ux) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                    != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                ux=ux,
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
                        == (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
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
                        lambda shape: xp.full(
                            shape, -1.0, dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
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
                    lambda shape: xp.full(shape, -1.0, dtype=xp.float32, device=device),
                    out,
                    ...,
                    shape=shape,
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

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, ax: utils._cast_bool(
                    xp,
                    (ax)
                    == (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4_5_0,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1_2_3_4_5_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda shape, x: (x) * (x),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_0,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, x: (
                    (xp.full(shape, 3.4028235e38, dtype=xp.float32, device=device))
                    * (x)
                ),
                out,
                ...,
                shape=shape,
                x=x,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_0,
                ...,
                shape=shape,
            )

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_return: ~(r_return),
            cond_0,
            ...,
            shape=shape,
            r_return=r_return,
        )
        a: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        a = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z: (
                (xp.full(shape, 46.16624130844683, dtype=xp.float64, device=device))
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
            xp, cond_0, lambda shape, a: xp.round(a), ia, ..., shape=shape, a=a
        )
        h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h = utils._apply_where_with_out(
            xp, cond_0, lambda shape, a, ia: (a) - (ia), h, ..., shape=shape, a=a, ia=ia
        )
        h2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h2 = utils._apply_where_with_out(
            xp, cond_0, lambda shape, h: (h) * (h), h2, ..., shape=shape, h=h
        )
        u: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        u = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ia: (
                (ia)
                + (xp.full(shape, 6755399441055744.0, dtype=xp.float64, device=device))
            ),
            u,
            ...,
            shape=shape,
            ia=ia,
        )
        c2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        c2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, h: (
                (xp.full(shape, 0.0002345984913513542, dtype=xp.float64, device=device))
                + (
                    (h)
                    * (
                        xp.full(
                            shape,
                            1.6938658699950235e-6,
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
        c0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        c0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, h: (
                (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                + (
                    (h)
                    * (
                        xp.full(
                            shape, 0.021660849391257477, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            c0,
            ...,
            shape=shape,
            h=h,
        )
        sv: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        sv = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, u: utils._view_uint64_as_float64(
                xp,
                (
                    utils._view_float64_as_uint64(
                        xp,
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            (utils._view_float64_as_uint64(xp, u))
                            & (xp.full(shape, 31, dtype=xp.uint64, device=device)),
                        ),
                    )
                )
                + (
                    (
                        (utils._view_float64_as_uint64(xp, u))
                        >> (xp.full(shape, 5, dtype=xp.uint64, device=device))
                    )
                    << (xp.full(shape, 52, dtype=xp.uint64, device=device))
                ),
            ),
            sv,
            ...,
            shape=shape,
            u=u,
        )
        r_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, c0, h2, c2, sv: (
                (((c0) + ((h2) * (c2))) * (sv))
                - (xp.full(shape, 1.0, dtype=xp.float64, device=device))
            ),
            r_0,
            ...,
            shape=shape,
            c0=c0,
            h2=h2,
            c2=c2,
            sv=sv,
        )
        ub: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        ub = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_0: xp.astype(r_0, xp.float32),
            ub,
            ...,
            shape=shape,
            r_0=r_0,
        )
        lb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        lb = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_0, sv: xp.astype(
                (r_0)
                - (
                    (sv)
                    * (
                        xp.full(
                            shape,
                            1.433306806575274e-10,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
                xp.float32,
            ),
            lb,
            ...,
            shape=shape,
            r_0=r_0,
            sv=sv,
        )
        cond_0_1_2_3_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ub, lb: utils._cast_bool(xp, (ub) != (lb)),
            cond_0_1_2_3_0_1,
            ...,
            shape=shape,
            ub=ub,
            lb=lb,
        )
        if xp.any(cond_0_1_2_3_0_1):
            cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda shape, ux: utils._cast_bool(
                    xp,
                    (ux) > (xp.full(shape, 3247087907, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2_3_4_0,
                ...,
                shape=shape,
                ux=ux,
            )
            if xp.any(cond_0_1_2_3_4_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda shape: xp.full(shape, -1.0, dtype=xp.float32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_0,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            s = utils._apply_where_with_out(
                xp, cond_0_1_2_3_0_1, lambda shape, sv: sv, s, ..., shape=shape, sv=sv
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda shape, z, ia: (
                    (
                        (
                            (
                                xp.full(
                                    shape,
                                    46.16624128818512,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (z)
                        )
                        - (ia)
                    )
                    + (
                        (
                            xp.full(
                                shape,
                                2.026170940661134e-8,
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
                z=z,
                ia=ia,
            )
            h2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda shape, h: (h) * (h),
                h2,
                ...,
                shape=shape,
                h=h,
            )
            w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            w = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda shape, s, h: (s) * (h),
                w,
                ...,
                shape=shape,
                s=s,
                h=h,
            )
            r_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda shape, s, w, h, h2: (
                    ((s) - (xp.full(shape, 1.0, dtype=xp.float64, device=device)))
                    + (
                        (w)
                        * (
                            (
                                (
                                    xp.full(
                                        shape,
                                        0.02166084939249829,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (h)
                                    * (
                                        xp.full(
                                            shape,
                                            0.0002345961982022468,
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
                                                shape,
                                                1.6938509724129055e-6,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (h)
                                            * (
                                                xp.full(
                                                    shape,
                                                    9.172562701702629e-9,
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
                                                    shape,
                                                    3.973729405780548e-11,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (h)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        1.4345723178374038e-13,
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
                r_0,
                ...,
                shape=shape,
                s=s,
                w=w,
                h=h,
                h2=h2,
            )
            ub = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda shape, r_0: xp.astype(r_0, xp.float32),
                ub,
                ...,
                shape=shape,
                r_0=r_0,
            )

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_return: ~(r_return),
            cond_0,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = utils._apply_where_with_out(
            xp, cond_0, lambda shape, ub: ub, out, ..., shape=shape, ub=ub
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_0,
            ...,
            shape=shape,
        )

    sanity: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    sanity = ~(r_return)
    if xp.any(sanity):
        print("not all paths returned", end="")
        raise RuntimeError()

    return out
