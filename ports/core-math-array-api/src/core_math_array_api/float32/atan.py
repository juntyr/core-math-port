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
    out = atan_impl(xp, device, x)
    return xp.broadcast_to(out, shape)


def atan_impl[Shape: tuple[int, ...], Device: utils.Device](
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
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    e = xp.astype(
        (
            (utils._view_float32_as_uint32(xp, t))
            >> (xp.full((), 23, dtype=xp.uint32, device=device))
        )
        & (xp.full((), 255, dtype=xp.uint32, device=device)),
        xp.int32,
    )
    gt: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        (), dtype=xp.int32, device=device
    )
    gt = xp.astype(
        utils._cast_bool(xp, (e) >= (xp.full((), 127, dtype=xp.int32, device=device))),
        xp.uint32,
    )
    ta: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ta = (utils._view_float32_as_uint32(xp, t)) & (
        xp.full((), 2147483647, dtype=xp.uint32, device=device)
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
            lambda ta: utils._cast_bool(
                xp, (ta) >= (xp.full((), 1282409752, dtype=xp.uint32, device=device))
            ),
            cond_0_1,
            ...,
            ta=ta,
        )
        if xp.any(cond_0_1):
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda ta: utils._cast_bool(
                    xp, (ta) > (xp.full((), 2139095040, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2,
                ...,
                ta=ta,
            )
            if xp.any(cond_0_1_2):
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2, lambda x: (x) + (x), out, ..., x=x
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
            out = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda x: xp.astype(
                    xp.copysign(
                        xp.full(
                            (), 1.5707963267948966, dtype=xp.float64, device=device
                        ),
                        xp.astype(x, xp.float64),
                    ),
                    xp.float32,
                ),
                out,
                ...,
                x=x,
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
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda e: utils._cast_bool(
                xp, (e) < (xp.full((), 114, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_0,
            ...,
            e=e,
        )
        if xp.any(cond_0_1_2_0):
            cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda e: utils._cast_bool(
                    xp, (e) < (xp.full((), 102, dtype=xp.int32, device=device))
                ),
                cond_0_1_2_3,
                ...,
                e=e,
            )
            if xp.any(cond_0_1_2_3):
                cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda t: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float32_as_uint32(xp, t))
                            << (xp.full((), 1, dtype=xp.uint32, device=device))
                        )
                        == (xp.full((), 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4,
                    ...,
                    t=t,
                )
                if xp.any(cond_0_1_2_3_4):
                    out = utils._apply_where_with_out(
                        xp, cond_0_1_2_3_4, lambda x: x, out, ..., x=x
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
                res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    (), dtype=xp.float32, device=device
                )
                res = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3,
                    lambda x: utils.mul_add_float32(xp, -(x), xp.abs(x), x),
                    res,
                    ...,
                    x=x,
                )
                out = utils._apply_where_with_out(
                    xp, cond_0_1_2_3, lambda res: res, out, ..., res=res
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

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda x: utils.mul_add_float32(
                    xp,
                    (xp.full((), -0.33333334, dtype=xp.float32, device=device)) * (x),
                    (x) * (x),
                    x,
                ),
                out,
                ...,
                x=x,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_0,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(
            xp, cond_0, lambda x: xp.astype(x, xp.float64), z, ..., x=x
        )
        cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda gt: utils._cast_bool(
                xp, (gt) != (xp.full((), 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_0,
            ...,
            gt=gt,
        )
        if xp.any(cond_0_1_2_3_0):
            z = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0,
                lambda z: (xp.full((), 1.0, dtype=xp.float64, device=device)) / (z),
                z,
                ...,
                z=z,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(xp, cond_0, lambda z: (z) * (z), z2, ..., z=z)
        z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z4 = utils._apply_where_with_out(
            xp, cond_0, lambda z2: (z2) * (z2), z4, ..., z2=z2
        )
        z8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z8 = utils._apply_where_with_out(
            xp, cond_0, lambda z4: (z4) * (z4), z8, ..., z4=z4
        )
        cn0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        cn0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z2: (
                (xp.full((), 0.33000489885804146, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (xp.full((), 0.8269936260181494, dtype=xp.float64, device=device))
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
            cond_0,
            lambda z2: (
                (xp.full((), 0.7536692267812706, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (xp.full((), 0.3041250206581639, dtype=xp.float64, device=device))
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
            cond_0,
            lambda z2: (
                (xp.full((), 0.052585465033265374, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (
                        xp.full(
                            (), 0.0030928116297212196, dtype=xp.float64, device=device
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
            cond_0,
            lambda cn0, z4, cn2: (cn0) + ((z4) * (cn2)),
            cn0,
            ...,
            cn0=cn0,
            z4=z4,
            cn2=cn2,
        )
        cn4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda cn4, z4: (
                (cn4)
                + (
                    (z4)
                    * (
                        xp.full(
                            (), 2.6680447001914062e-5, dtype=xp.float64, device=device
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
            cond_0,
            lambda cn0, z8, cn4: (cn0) + ((z8) * (cn4)),
            cn0,
            ...,
            cn0=cn0,
            z8=z8,
            cn4=cn4,
        )
        cn0 = utils._apply_where_with_out(
            xp, cond_0, lambda cn0, z: (cn0) * (z), cn0, ..., cn0=cn0, z=z
        )
        cd0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        cd0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z2: (
                (xp.full((), 0.3300048988580414, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (xp.full((), 0.9369952589708292, dtype=xp.float64, device=device))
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
            cond_0,
            lambda z2: (
                (xp.full((), 1.0, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (xp.full((), 0.4972028591750377, dtype=xp.float64, device=device))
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
            cond_0,
            lambda z2: (
                (xp.full((), 0.1155090060414157, dtype=xp.float64, device=device))
                + (
                    (z2)
                    * (xp.full((), 0.0109022453539874, dtype=xp.float64, device=device))
                )
            ),
            cd4,
            ...,
            z2=z2,
        )
        cd0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda cd0, z4, cd2: (cd0) + ((z4) * (cd2)),
            cd0,
            ...,
            cd0=cd0,
            z4=z4,
            cd2=cd2,
        )
        cd4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda cd4, z4: (
                (cd4)
                + (
                    (z4)
                    * (
                        xp.full(
                            (), 0.00027322693677761577, dtype=xp.float64, device=device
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
            cond_0,
            lambda cd0, z8, cd4: (cd0) + ((z8) * (cd4)),
            cd0,
            ...,
            cd0=cd0,
            z8=z8,
            cd4=cd4,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp, cond_0, lambda cn0, cd0: (cn0) / (cd0), r, ..., cn0=cn0, cd0=cd0
        )
        cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda gt: utils._cast_bool(
                xp, (gt) == (xp.full((), 0, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4_0,
            ...,
            gt=gt,
        )
        if xp.any(cond_0_1_2_3_4_0):
            out = utils._apply_where_with_out(
                xp, cond_0_1_2_3_4_0, lambda r: xp.astype(r, xp.float32), out, ..., r=r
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

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        r = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z, r: (
                (
                    (
                        xp.copysign(
                            xp.full(
                                (),
                                0.008296326794896619,
                                dtype=xp.float64,
                                device=device,
                            ),
                            z,
                        )
                    )
                    - (r)
                )
                + (xp.copysign(xp.full((), 1.5625, dtype=xp.float64, device=device), z))
            ),
            r,
            ...,
            z=z,
            r=r,
        )
        out = utils._apply_where_with_out(
            xp, cond_0, lambda r: xp.astype(r, xp.float32), out, ..., r=r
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
