# Correctly-rounded arc-tangent of binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/atan/atanf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from .. import utils


def atan[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded arc-tangent of binary32 value."""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = atan_impl(xp, shape, device, x)
    return out


def atan_impl[Shape: tuple[int, ...], Device: utils.Device](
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
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    e = xp.astype(
        (
            (utils._view_float32_as_uint32(xp, t))
            >> (xp.full(shape, 23, dtype=xp.uint32, device=device))
        )
        & (xp.full(shape, 255, dtype=xp.uint32, device=device)),
        xp.int32,
    )
    gt: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    gt = xp.astype(
        utils._cast_bool(
            xp, (e) >= (xp.full(shape, 127, dtype=xp.int32, device=device))
        ),
        xp.uint32,
    )
    ta: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ta = (utils._view_float32_as_uint32(xp, t)) & (
        xp.full(shape, 2147483647, dtype=xp.uint32, device=device)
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
            lambda shape, ta: utils._cast_bool(
                xp, (ta) >= (xp.full(shape, 1282409752, dtype=xp.uint32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            ta=ta,
        )
        if xp.any(cond_0_1):
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, ta: utils._cast_bool(
                    xp,
                    (ta) > (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_2,
                ...,
                shape=shape,
                ta=ta,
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
                lambda shape, x: xp.astype(
                    xp.copysign(
                        xp.full(
                            shape, 1.5707963267948966, dtype=xp.float64, device=device
                        ),
                        xp.astype(x, xp.float64),
                    ),
                    xp.float32,
                ),
                out,
                ...,
                shape=shape,
                x=x,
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
                xp, (e) < (xp.full(shape, 114, dtype=xp.int32, device=device))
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
                    lambda shape, t: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float32_as_uint32(xp, t))
                            << (xp.full(shape, 1, dtype=xp.uint32, device=device))
                        )
                        == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4,
                    ...,
                    shape=shape,
                    t=t,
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
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda shape, x: utils.mul_add_float32(
                    xp,
                    (xp.full(shape, -0.33333334, dtype=xp.float32, device=device))
                    * (x),
                    (x) * (x),
                    x,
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
        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, x: xp.astype(x, xp.float64),
            z,
            ...,
            shape=shape,
            x=x,
        )
        cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, gt: utils._cast_bool(
                xp, (gt) != (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_0,
            ...,
            shape=shape,
            gt=gt,
        )
        if xp.any(cond_0_1_2_3_0):
            z = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda shape, z: (
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device)) / (z)
                ),
                z,
                ...,
                shape=shape,
                z=z,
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
        cn0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cn0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z2: (
                (xp.full(shape, 0.33000489885804146, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape, 0.8269936260181494, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            cn0,
            ...,
            shape=shape,
            z2=z2,
        )
        cn2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cn2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z2: (
                (xp.full(shape, 0.7536692267812706, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape, 0.3041250206581639, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            cn2,
            ...,
            shape=shape,
            z2=z2,
        )
        cn4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cn4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z2: (
                (xp.full(shape, 0.052585465033265374, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape,
                            0.0030928116297212196,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            cn4,
            ...,
            shape=shape,
            z2=z2,
        )
        cn0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, cn0, z4, cn2: (cn0) + ((z4) * (cn2)),
            cn0,
            ...,
            shape=shape,
            cn0=cn0,
            z4=z4,
            cn2=cn2,
        )
        cn4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, cn4, z4: (
                (cn4)
                + (
                    (z4)
                    * (
                        xp.full(
                            shape,
                            2.6680447001914062e-5,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            cn4,
            ...,
            shape=shape,
            cn4=cn4,
            z4=z4,
        )
        cn0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, cn0, z8, cn4: (cn0) + ((z8) * (cn4)),
            cn0,
            ...,
            shape=shape,
            cn0=cn0,
            z8=z8,
            cn4=cn4,
        )
        cn0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, cn0, z: (cn0) * (z),
            cn0,
            ...,
            shape=shape,
            cn0=cn0,
            z=z,
        )
        cd0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cd0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z2: (
                (xp.full(shape, 0.3300048988580414, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape, 0.9369952589708292, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            cd0,
            ...,
            shape=shape,
            z2=z2,
        )
        cd2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cd2 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z2: (
                (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape, 0.4972028591750377, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            cd2,
            ...,
            shape=shape,
            z2=z2,
        )
        cd4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cd4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z2: (
                (xp.full(shape, 0.1155090060414157, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            shape, 0.0109022453539874, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            cd4,
            ...,
            shape=shape,
            z2=z2,
        )
        cd0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, cd0, z4, cd2: (cd0) + ((z4) * (cd2)),
            cd0,
            ...,
            shape=shape,
            cd0=cd0,
            z4=z4,
            cd2=cd2,
        )
        cd4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, cd4, z4: (
                (cd4)
                + (
                    (z4)
                    * (
                        xp.full(
                            shape,
                            0.00027322693677761577,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            cd4,
            ...,
            shape=shape,
            cd4=cd4,
            z4=z4,
        )
        cd0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, cd0, z8, cd4: (cd0) + ((z8) * (cd4)),
            cd0,
            ...,
            shape=shape,
            cd0=cd0,
            z8=z8,
            cd4=cd4,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, cn0, cd0: (cn0) / (cd0),
            r,
            ...,
            shape=shape,
            cn0=cn0,
            cd0=cd0,
        )
        cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, gt: utils._cast_bool(
                xp, (gt) == (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_0,
            ...,
            shape=shape,
            gt=gt,
        )
        if xp.any(cond_0_1_2_3_4_0):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0,
                lambda shape, r: xp.astype(r, xp.float32),
                out,
                ...,
                shape=shape,
                r=r,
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

        cond_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, r_return: ~(r_return),
            cond_0,
            ...,
            shape=shape,
            r_return=r_return,
        )
        r = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, z, r: (
                (
                    (
                        xp.copysign(
                            xp.full(
                                shape,
                                0.008296326794896619,
                                dtype=xp.float64,
                                device=device,
                            ),
                            z,
                        )
                    )
                    - (r)
                )
                + (
                    xp.copysign(
                        xp.full(shape, 1.5625, dtype=xp.float64, device=device), z
                    )
                )
            ),
            r,
            ...,
            shape=shape,
            z=z,
            r=r,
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
