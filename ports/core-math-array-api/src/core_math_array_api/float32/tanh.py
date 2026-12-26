# Correctly-rounded hyperbolic tangent function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/tanh/tanhf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

clut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[2]], utils.Device, utils.float32]
    ]
] = utils.Constant(
    lambda xp, device, shape=(): xp.stack(
        [
            xp.full(shape, 1.0, dtype=xp.float32, device=device),
            xp.full(shape, -1.0, dtype=xp.float32, device=device),
        ],
        axis=0,
    )
)


def tanh[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded hyperbolic tangent function for binary32 value."""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = tanh_impl(xp, shape, device, x)
    return out


def tanh_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = xp.astype(x, xp.float64)
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    ux: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ux = utils._view_float32_as_uint32(xp, t)
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    e = xp.astype(
        ((ux) >> (xp.full(shape, 23, dtype=xp.uint32, device=device)))
        & (xp.full(shape, 255, dtype=xp.uint32, device=device)),
        xp.int32,
    )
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
            lambda shape, e: utils._cast_bool(
                xp, (e) == (xp.full(shape, 255, dtype=xp.int32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            e=e,
        )
        if xp.any(cond_0_1):
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ux: utils._cast_bool(
                    xp,
                    ((ux) << (xp.full(shape, 9, dtype=xp.uint32, device=device)))
                    != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2,
                ...,
                shape=shape,
                ux=ux,
            )
            if xp.any(cond_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda shape, x: (x) + (x),
                    out,
                    ...,
                    shape=shape,
                    x=x,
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
            out = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ux: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    xp.astype(
                        (ux) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)),
                        xp.uint64,
                    ),
                ),
                out,
                ...,
                shape=shape,
                ux=ux,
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
            lambda shape, e: utils._cast_bool(
                xp, (e) < (xp.full(shape, 115, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_0,
            ...,
            shape=shape,
            e=e,
        )
        if xp.any(cond_0_1_2_0):
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, e: utils._cast_bool(
                    xp, (e) < (xp.full(shape, 102, dtype=xp.int32, device=device))
                ),
                cond_0_1_2_3,
                ...,
                shape=shape,
                e=e,
            )
            if xp.any(cond_0_1_2_3):
                cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape, ux: utils._cast_bool(
                        xp,
                        ((ux) << (xp.full(shape, 1, dtype=xp.uint32, device=device)))
                        == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4,
                    ...,
                    shape=shape,
                    ux=ux,
                )
                if xp.any(cond_0_1_2_3_4):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda shape, x: x,
                        out,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4,
                        ...,
                        shape=shape,
                    )

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_2_3,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                res = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape, x: utils.mul_add_float32(xp, -(x), xp.abs(x), x),
                    res,
                    ...,
                    shape=shape,
                    x=x,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape, res: res,
                    out,
                    ...,
                    shape=shape,
                    res=res,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_2_3,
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
            x2: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            x2 = utils._apply_where_with_out(
                xp, cond_0_1_2_0, lambda shape, x: (x) * (x), x2, ..., shape=shape, x=x
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, x, x2: utils.mul_add_float32(
                    xp,
                    x,
                    (xp.full(shape, -0.33333334, dtype=xp.float32, device=device))
                    * (x2),
                    x,
                ),
                out,
                ...,
                shape=shape,
                x=x,
                x2=x2,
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
        cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ux: utils._cast_bool(
                xp,
                ((ux) << (xp.full(shape, 1, dtype=xp.uint32, device=device)))
                > (xp.full(shape, 2183158118, dtype=xp.uint32, device=device)),
            ),
            cond_0_1_2_3_0,
            ...,
            shape=shape,
            ux=ux,
        )
        if xp.any(cond_0_1_2_3_0):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda shape, x: (
                    (
                        xp.copysign(
                            xp.full(shape, 1.0, dtype=xp.float32, device=device), x
                        )
                    )
                    - (
                        xp.copysign(
                            xp.full(
                                shape, 2.9802322e-8, dtype=xp.float32, device=device
                            ),
                            x,
                        )
                    )
                ),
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

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_return: ~(r_return),
            cond_0,
            ...,
            shape=shape,
            r_return=r_return,
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(
            xp, cond_0, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
        )
        z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z4 = utils._apply_where_with_out(
            xp, cond_0, lambda shape, z2: (z2) * (z2), z4, ..., shape=shape, z2=z2
        )
        z8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z8 = utils._apply_where_with_out(
            xp, cond_0, lambda shape, z4: (z4) * (z4), z8, ..., shape=shape, z4=z4
        )
        n0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        n0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z2: (
                (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape, 0.14869591254532963, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            n0,
            ...,
            shape=shape,
            z2=z2,
        )
        n2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        n2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z2: (
                (xp.full(shape, 0.00551287098907202, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape, 7.653349704714027e-5, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            n2,
            ...,
            shape=shape,
            z2=z2,
        )
        n4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        n4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z2: (
                (xp.full(shape, 4.4724281332217524e-7, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape,
                            1.0666590627970085e-9,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            n4,
            ...,
            shape=shape,
            z2=z2,
        )
        n6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        n6 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z2: (
                (xp.full(shape, 8.352093632538344e-13, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape,
                            9.376645859884988e-17,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            n6,
            ...,
            shape=shape,
            z2=z2,
        )
        n0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, n0, z4, n2: (n0) + ((z4) * (n2)),
            n0,
            ...,
            shape=shape,
            n0=n0,
            z4=z4,
            n2=n2,
        )
        n4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, n4, z4, n6: (n4) + ((z4) * (n6)),
            n4,
            ...,
            shape=shape,
            n4=n4,
            z4=z4,
            n6=n6,
        )
        n0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, n0, z8, n4: (n0) + ((z8) * (n4)),
            n0,
            ...,
            shape=shape,
            n0=n0,
            z8=z8,
            n4=n4,
        )
        d0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        d0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z2: (
                (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape, 0.4820292458786627, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            d0,
            ...,
            shape=shape,
            z2=z2,
        )
        d2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        d2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z2: (
                (xp.full(shape, 0.03285595294862704, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape,
                            0.0007262056643542124,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            d2,
            ...,
            shape=shape,
            z2=z2,
        )
        d4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        d4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z2: (
                (xp.full(shape, 6.510296665448557e-6, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape,
                            2.4619801106746077e-8,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            d4,
            ...,
            shape=shape,
            z2=z2,
        )
        d6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        d6 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z2: (
                (
                    xp.full(
                        shape, 3.5204157099784045e-11, dtype=xp.float64, device=device
                    )
                )
                + (
                    (z2)
                    * (
                        xp.full(
                            shape,
                            1.2726168760182741e-14,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            d6,
            ...,
            shape=shape,
            z2=z2,
        )
        d0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, d0, z4, d2: (d0) + ((z4) * (d2)),
            d0,
            ...,
            shape=shape,
            d0=d0,
            z4=z4,
            d2=d2,
        )
        d4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, d4, z4, d6: (d4) + ((z4) * (d6)),
            d4,
            ...,
            shape=shape,
            d4=d4,
            z4=z4,
            d6=d6,
        )
        d0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, d0, z8, d4: (d0) + ((z8) * (d4)),
            d0,
            ...,
            shape=shape,
            d0=d0,
            z8=z8,
            d4=d4,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z, n0, d0: ((z) * (n0)) / (d0),
            r,
            ...,
            shape=shape,
            z=z,
            n0=n0,
            d0=d0,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r: xp.astype(r, xp.float32),
            out,
            ...,
            shape=shape,
            r=r,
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
