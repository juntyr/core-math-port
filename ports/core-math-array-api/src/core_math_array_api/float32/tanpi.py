# Correctly-rounded tangent of binary32 value for angles in half-revolutions
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/tanpi/tanpif.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from .. import utils


def tanpi[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded tangent of binary32 value for angles in half-revolutions"""
    xp = utils.array_namespace(x)  # type: ignore
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = tanpi_impl(xp, device, x)
    return xp.broadcast_to(out, shape)


def tanpi_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ix: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ix = x
    e: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    e = (utils._view_float32_as_uint32(xp, ix)) & (
        xp.full((), 2139095040, dtype=xp.uint32, device=device)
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
            lambda e: utils._cast_bool(
                xp, (e) > (xp.full((), 1258291200, dtype=xp.uint32, device=device))
            ),
            cond_0_1,
            ...,
            e=e,
        )
        if xp.any(cond_0_1):
            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda e: utils._cast_bool(
                    xp, (e) == (xp.full((), 2139095040, dtype=xp.uint32, device=device))
                ),
                cond_0_1_2,
                ...,
                e=e,
            )
            if xp.any(cond_0_1_2):
                cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda ix: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float32_as_uint32(xp, ix))
                            << (xp.full((), 9, dtype=xp.uint32, device=device))
                        )
                        == (xp.full((), 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3,
                    ...,
                    ix=ix,
                )
                if xp.any(cond_0_1_2_3):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3,
                        lambda: xp.full(
                            (), float("nan"), dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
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

                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2,
                    lambda r_return: ~(r_return),
                    cond_0_1_2,
                    ...,
                    r_return=r_return,
                )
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
                        xp.full((), 0.0, dtype=xp.float64, device=device),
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
        x4: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        x4 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda x: (xp.full((), 4.0, dtype=xp.float32, device=device)) * (x),
            x4,
            ...,
            x=x,
        )
        nx4: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        nx4 = utils._apply_where_with_out(
            xp, cond_0, lambda x4: xp.round(x4), nx4, ..., x4=x4
        )
        dx4: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        dx4 = utils._apply_where_with_out(
            xp, cond_0, lambda x4, nx4: (x4) - (nx4), dx4, ..., x4=x4, nx4=nx4
        )
        ni: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        ni = utils._apply_where_with_out(
            xp, cond_0, lambda x: xp.round(x), ni, ..., x=x
        )
        zf: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        zf = utils._apply_where_with_out(
            xp, cond_0, lambda x, ni: (x) - (ni), zf, ..., x=x, ni=ni
        )
        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda dx4: utils._cast_bool(
                xp, (dx4) == (xp.full((), 0.0, dtype=xp.float32, device=device))
            ),
            cond_0_1_2_0,
            ...,
            dx4=dx4,
        )
        if xp.any(cond_0_1_2_0):
            k: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            k = utils._apply_where_with_out(
                xp, cond_0_1_2_0, lambda x4: xp.astype(x4, xp.int32), k, ..., x4=x4
            )
            cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda k: utils._cast_bool(
                    xp,
                    ((k) & (xp.full((), 1, dtype=xp.int32, device=device)))
                    != (xp.full((), 0, dtype=xp.int32, device=device)),
                ),
                cond_0_1_2_3_0,
                ...,
                k=k,
            )
            if xp.any(cond_0_1_2_3_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda zf: xp.copysign(
                        xp.full((), 1.0, dtype=xp.float32, device=device), zf
                    ),
                    out,
                    ...,
                    zf=zf,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_0,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_0,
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
            k = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda k: (k) & (xp.full((), 6, dtype=xp.int32, device=device)),
                k,
                ...,
                k=k,
            )
            cond_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda k: utils._cast_bool(
                    xp, (k) == (xp.full((), 0, dtype=xp.int32, device=device))
                ),
                cond_0_1_2_3_4,
                ...,
                k=k,
            )
            if xp.any(cond_0_1_2_3_4):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4,
                    lambda x: xp.copysign(
                        xp.full((), 0.0, dtype=xp.float32, device=device), x
                    ),
                    out,
                    ...,
                    x=x,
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

            cond_0_1_2_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda r_return: ~(r_return),
                cond_0_1_2_0,
                ...,
                r_return=r_return,
            )
            cond_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda k: utils._cast_bool(
                    xp, (k) == (xp.full((), 4, dtype=xp.int32, device=device))
                ),
                cond_0_1_2_3_4_5,
                ...,
                k=k,
            )
            if xp.any(cond_0_1_2_3_4_5):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda x: (
                        -(
                            xp.copysign(
                                xp.full((), 0.0, dtype=xp.float32, device=device), x
                            )
                        )
                    ),
                    out,
                    ...,
                    x=x,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5,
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
            cond_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_0,
                lambda k: utils._cast_bool(
                    xp, (k) == (xp.full((), 2, dtype=xp.int32, device=device))
                ),
                cond_0_1_2_3_4_5_6,
                ...,
                k=k,
            )
            if xp.any(cond_0_1_2_3_4_5_6):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda: xp.full((), float("inf"), dtype=xp.float32, device=device),
                    out,
                    ...,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda: xp.full((), True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_2_3_4_5_6,
                    lambda: xp.full((), False, dtype=xp.bool, device=device),
                    cond_0_1_2_3_4_5_6,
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
                lambda: xp.full((), float("-inf"), dtype=xp.float32, device=device),
                out,
                ...,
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
        ix = utils._apply_where_with_out(xp, cond_0, lambda zf: zf, ix, ..., zf=zf)
        a: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        a = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda ix: (
                (utils._view_float32_as_uint32(xp, ix))
                & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
            ),
            a,
            ...,
            ix=ix,
        )
        cond_0_1_2_3_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_0_1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda a: utils._cast_bool(
                xp, (a) == (xp.full((), 1049835522, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3_0_1,
            ...,
            a=a,
        )
        if xp.any(cond_0_1_2_3_0_1):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda zf: (
                    (
                        xp.copysign(
                            xp.full((), 1.2687947, dtype=xp.float32, device=device), zf
                        )
                    )
                    + (
                        xp.copysign(
                            xp.full((), 2.9802322e-8, dtype=xp.float32, device=device),
                            zf,
                        )
                    )
                ),
                out,
                ...,
                zf=zf,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_0_1,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond_0_1_2_3_0_1,
                ...,
            )

        cond_0 = utils._apply_where_with_out(
            xp, cond_0, lambda r_return: ~(r_return), cond_0, ..., r_return=r_return
        )
        cond_0_1_2_3_4_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda a: utils._cast_bool(
                xp, (a) == (xp.full((), 955410053, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3_4_0,
            ...,
            a=a,
        )
        if xp.any(cond_0_1_2_3_4_0):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_0,
                lambda zf: (
                    (
                        xp.copysign(
                            xp.full((), 0.00036312273, dtype=xp.float32, device=device),
                            zf,
                        )
                    )
                    + (
                        xp.copysign(
                            xp.full((), 7.275958e-12, dtype=xp.float32, device=device),
                            zf,
                        )
                    )
                ),
                out,
                ...,
                zf=zf,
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
        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(
            xp, cond_0, lambda zf: xp.astype(zf, xp.float64), z, ..., zf=zf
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
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda z, z2, z4: (
                (
                    ((z) - ((z) * (z2)))
                    * (
                        (
                            (
                                xp.full(
                                    (),
                                    0.7853981633974484,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (z2)
                                * (
                                    xp.full(
                                        (),
                                        -0.2805387264887832,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (
                            (z4)
                            * (
                                (
                                    xp.full(
                                        (),
                                        0.02201158908691473,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z2)
                                    * (
                                        xp.full(
                                            (),
                                            -0.00023103959012326923,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                )
                / (
                    (
                        (
                            (xp.full((), 1.0, dtype=xp.float64, device=device))
                            + (
                                (z2)
                                * (
                                    xp.full(
                                        (),
                                        -0.6470611340915767,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (
                            (z4)
                            * (
                                (
                                    xp.full(
                                        (),
                                        0.0973140255480054,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z2)
                                    * (
                                        xp.full(
                                            (),
                                            -0.0032269805489163333,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                    * ((xp.full((), 0.25, dtype=xp.float64, device=device)) - (z2))
                )
            ),
            r,
            ...,
            z=z,
            z2=z2,
            z4=z4,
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
