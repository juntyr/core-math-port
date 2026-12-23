# Correctly-rounded true gamma function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary16/tgamma/tgammaf16.c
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
            xp.full(
                (),
                0.000000000000000000000000000000000000005877472,
                dtype=xp.float32,
                device=device,
            ),
            xp.full(
                (),
                -0.000000000000000000000000000000000000005877472,
                dtype=xp.float32,
                device=device,
            ),
        ],
        axis=0,
    )
)


def tgamma[Shape: tuple[int, ...], Device: utils.Device](
    xf16: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded true gamma function for binary16 value."""
    xp = utils.array_namespace(xf16)
    device = xf16.device
    out = tgamma_impl(xp, device, xf16)
    return out


def tgamma_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    xf16: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    xf16 = xp.asarray(xf16, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    x: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    x = xp.astype(xf16, xp.float32)
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    t = x
    ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ax = (utils._view_float32_as_uint32(xp, t)) << (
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
                lambda ax: utils._cast_bool(
                    xp,
                    (ax) >= (xp.full((), 4278190080, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                ax=ax,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda ax: utils._cast_bool(
                            xp,
                            (ax)
                            == (
                                xp.full((), 4278190080, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1,
                        ...,
                        ax=ax,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                                xp.zeros((), dtype=xp.bool, device=device)
                            )
                            cond_0_1_2 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda t: utils._cast_bool(
                                    xp,
                                    (
                                        (utils._view_float32_as_uint32(xp, t))
                                        >> (
                                            xp.full(
                                                (), 31, dtype=xp.uint32, device=device
                                            )
                                        )
                                    )
                                    != (xp.full((), 0, dtype=xp.uint32, device=device)),
                                ),
                                cond_0_1_2,
                                ...,
                                t=t,
                            )
                            if xp.any(cond_0_1_2):
                                if True:  # scope
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda x: xp.astype(
                                            (x) / (x), utils._float16(xp)
                                        ),
                                        out,
                                        ...,
                                        x=x,
                                    )
                                    if True:  # scope
                                        r_return = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            r_return,
                                            ...,
                                        )
                                        if xp.all(r_return):
                                            return out

                                        cond_0_1_2 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_2,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_2,
                                            ...,
                                        )

                            cond_0_1 = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda cond_0_1, r_return: (cond_0_1) & (~(r_return)),
                                cond_0_1,
                                ...,
                                cond_0_1=cond_0_1,
                                r_return=r_return,
                            )

                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x: xp.astype(x, utils._float16(xp)),
                                out,
                                ...,
                                x=x,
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
                        lambda x: xp.astype((x) + (x), utils._float16(xp)),
                        out,
                        ...,
                        x=x,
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

        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(
            xp, cond, lambda x: xp.astype(x, xp.float64), z, ..., x=x
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ax: utils._cast_bool(
                    xp,
                    (ax) <= (xp.full((), 1862270976, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                ax=ax,
            )
            if xp.any(cond_0_0):
                d: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                d = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda z: (
                        (
                            (
                                (
                                    xp.full(
                                        (),
                                        0.9890559953279725,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                - (
                                    (
                                        xp.full(
                                            (),
                                            0.9074790760808863,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    * (z)
                                )
                            )
                            * (z)
                        )
                        - (
                            xp.full(
                                (), 0.5772156649015329, dtype=xp.float64, device=device
                            )
                        )
                    ),
                    d,
                    ...,
                    z=z,
                )
                f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                f = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda z, d: (
                        ((xp.full((), 1, dtype=xp.float64, device=device)) / (z)) + (d)
                    ),
                    f,
                    ...,
                    z=z,
                    d=d,
                )
                r: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
                    (), dtype=utils._float16(xp), device=device
                )
                r = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda f: xp.astype(f, utils._float16(xp)),
                    r,
                    ...,
                    f=f,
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

        fx: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        fx = utils._apply_where_with_out(xp, cond, lambda x: xp.floor(x), fx, ..., x=x)
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda x: utils._cast_bool(
                    xp, (x) >= (xp.full((), 9.2265625, dtype=xp.float32, device=device))
                ),
                cond_0_0_1,
                ...,
                x=x,
            )
            if xp.any(cond_0_0_1):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda: xp.full(
                            (), float("inf"), dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return xp.full(
                                (),
                                float("inf"),
                                dtype=utils._float16(xp),
                                device=device,
                            )

                        cond_0_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1,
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

        k: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        k = utils._apply_where_with_out(
            xp, cond, lambda fx: xp.astype(fx, xp.int32), k, ..., fx=fx
        )
        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda fx, x: utils._cast_bool(xp, (fx) == (x)),
                cond_0_0_1_2,
                ...,
                fx=fx,
                x=x,
            )
            if xp.any(cond_0_0_1_2):
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda x: utils._cast_bool(
                            xp, (x) == (xp.full((), 0, dtype=xp.float32, device=device))
                        ),
                        cond_0_1_0,
                        ...,
                        x=x,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda x: xp.astype(
                                    (xp.full((), 1, dtype=xp.float32, device=device))
                                    / (x),
                                    utils._float16(xp),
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

                    cond_0_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda cond_0_0_1_2, r_return: (cond_0_0_1_2) & (~(r_return)),
                        cond_0_0_1_2,
                        ...,
                        cond_0_0_1_2=cond_0_0_1_2,
                        r_return=r_return,
                    )

                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda x: utils._cast_bool(
                            xp, (x) < (xp.full((), 0, dtype=xp.float32, device=device))
                        ),
                        cond_0_1_0_1,
                        ...,
                        x=x,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda: xp.full(
                                    (),
                                    float("nan"),
                                    dtype=utils._float16(xp),
                                    device=device,
                                ),
                                out,
                                ...,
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
                                    return xp.full(
                                        (),
                                        float("nan"),
                                        dtype=utils._float16(xp),
                                        device=device,
                                    )

                                cond_0_1_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1,
                                    ...,
                                )

                    cond_0_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda cond_0_0_1_2, r_return: (cond_0_0_1_2) & (~(r_return)),
                        cond_0_0_1_2,
                        ...,
                        cond_0_0_1_2=cond_0_0_1_2,
                        r_return=r_return,
                    )

                t0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                t0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda: xp.full((), 1, dtype=xp.float64, device=device),
                    t0,
                    ...,
                )
                x0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                x0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda: xp.full((), 1, dtype=xp.float64, device=device),
                    x0,
                    ...,
                )
                if True:  # scope
                    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    i = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda: xp.full((), 1, dtype=xp.int32, device=device),
                        i,
                        ...,
                    )
                    if True:  # scope
                        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                            (), dtype=xp.bool, device=device
                        )
                        r_break = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            r_break,
                            ...,
                        )
                        while True:
                            if True:  # scope
                                cond_0_1_0_1_2: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2,
                                    lambda i, k: utils._cast_bool(xp, (i) >= (k)),
                                    cond_0_1_0_1_2,
                                    ...,
                                    i=i,
                                    k=k,
                                )
                                if xp.any(cond_0_1_0_1_2):
                                    if True:  # scope
                                        r_break = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_0_1_2,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            r_break,
                                            ...,
                                        )
                                        if xp.all(r_break):
                                            break

                                        cond_0_1_0_1_2 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_0_1_2,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_0_1_2,
                                            ...,
                                        )

                                cond_0_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2,
                                    lambda cond_0_0_1_2, r_break: (
                                        (cond_0_0_1_2) & (~(r_break))
                                    ),
                                    cond_0_0_1_2,
                                    ...,
                                    cond_0_0_1_2=cond_0_0_1_2,
                                    r_break=r_break,
                                )

                            t0 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2,
                                lambda t0, x0: (t0) * (x0),
                                t0,
                                ...,
                                t0=t0,
                                x0=x0,
                            )
                            i = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2,
                                lambda i: (
                                    (i)
                                    + (xp.full((), 1, dtype=xp.int32, device=device))
                                ),
                                i,
                                ...,
                                i=i,
                            )
                            x0 = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2,
                                lambda x0: (
                                    (x0)
                                    + (xp.full((), 1, dtype=xp.float64, device=device))
                                ),
                                x0,
                                ...,
                                x0=x0,
                            )
                            if xp.all(r_break):
                                break

                        cond_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda cond_0_0_1_2, r_return: (
                                (cond_0_0_1_2) & (~(r_return))
                            ),
                            cond_0_0_1_2,
                            ...,
                            cond_0_0_1_2=cond_0_0_1_2,
                            r_return=r_return,
                        )

                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda t0: xp.astype(t0, utils._float16(xp)),
                        out,
                        ...,
                        t0=t0,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2,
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
            cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda x: utils._cast_bool(
                    xp, (x) < (xp.full((), -16, dtype=xp.float32, device=device))
                ),
                cond_0_0_1_2_3,
                ...,
                x=x,
            )
            if xp.any(cond_0_0_1_2_3):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3,
                        lambda k: xp.astype(
                            (
                                xp.full(
                                    (),
                                    0.000000000000000000000000000000000000005877472,
                                    dtype=xp.float32,
                                    device=device,
                                )
                            )
                            * (
                                (utils.Constant.eval(xp, device, lut))[
                                    xp.astype(
                                        (k)
                                        & (
                                            xp.full(
                                                (), 1, dtype=xp.int32, device=device
                                            )
                                        ),
                                        xp.uint64,
                                    )
                                ]
                            ),
                            utils._float16(xp),
                        ),
                        out,
                        ...,
                        k=k,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2_3,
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

        m: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        m = utils._apply_where_with_out(
            xp,
            cond,
            lambda z: (z) - (xp.full((), 2.875, dtype=xp.float64, device=device)),
            m,
            ...,
            z=z,
        )
        i_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        i_0 = utils._apply_where_with_out(
            xp, cond, lambda m: xp.round(m), i_0, ..., m=m
        )
        step: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        step = utils._apply_where_with_out(
            xp,
            cond,
            lambda i_0: xp.copysign(
                xp.full((), 1, dtype=xp.float64, device=device), i_0
            ),
            step,
            ...,
            i_0=i_0,
        )
        d_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        d_0 = utils._apply_where_with_out(
            xp, cond, lambda m, i_0: (m) - (i_0), d_0, ..., m=m, i_0=i_0
        )
        d2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        d2 = utils._apply_where_with_out(
            xp, cond, lambda d_0: (d_0) * (d_0), d2, ..., d_0=d_0
        )
        d4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        d4 = utils._apply_where_with_out(
            xp, cond, lambda d2: (d2) * (d2), d4, ..., d2=d2
        )
        d8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        d8 = utils._apply_where_with_out(
            xp, cond, lambda d4: (d4) * (d4), d8, ..., d4=d4
        )
        f_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        f_0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda d_0, d2, d4, d8: (
                (
                    (
                        (
                            (
                                xp.full(
                                    (),
                                    1.7877108988969403,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (d_0)
                                * (
                                    xp.full(
                                        (),
                                        1.5591939012079508,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (
                            (d2)
                            * (
                                (
                                    xp.full(
                                        (),
                                        1.0510493266811867,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (d_0)
                                    * (
                                        xp.full(
                                            (),
                                            0.47065801829337245,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                    + (
                        (d4)
                        * (
                            (
                                (
                                    xp.full(
                                        (),
                                        0.18881863831977497,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (d_0)
                                    * (
                                        xp.full(
                                            (),
                                            0.058831548411746724,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                            + (
                                (d2)
                                * (
                                    (
                                        xp.full(
                                            (),
                                            0.017825943652294146,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (d_0)
                                        * (
                                            xp.full(
                                                (),
                                                0.004228758148929772,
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
                + (
                    (d8)
                    * (
                        (
                            (
                                (
                                    xp.full(
                                        (),
                                        0.001097917853717287,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (d_0)
                                    * (
                                        xp.full(
                                            (),
                                            0.00019456568933897892,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                            + (
                                (d2)
                                * (
                                    (
                                        xp.full(
                                            (),
                                            0.00005197131759674315,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (d_0)
                                        * (
                                            xp.full(
                                                (),
                                                0.000004914144140610218,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                            )
                        )
                        + (
                            (d4)
                            * (
                                (
                                    (
                                        xp.full(
                                            (),
                                            0.000002437173471710669,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (d_0)
                                        * (
                                            xp.full(
                                                (),
                                                -0.00000014461519623063317,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                                + (
                                    (d2)
                                    * (
                                        (
                                            xp.full(
                                                (),
                                                0.00000018260131876052383,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (d_0)
                                            * (
                                                xp.full(
                                                    (),
                                                    -0.00000004919948895618967,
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
            f_0,
            ...,
            d_0=d_0,
            d2=d2,
            d4=d4,
            d8=d8,
        )
        jm: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        jm = utils._apply_where_with_out(
            xp, cond, lambda i_0: xp.astype(xp.abs(i_0), xp.int32), jm, ..., i_0=i_0
        )
        w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        w = utils._apply_where_with_out(
            xp, cond, lambda: xp.full((), 1, dtype=xp.float64, device=device), w, ...
        )
        if True:  # scope
            cond_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond,
                lambda jm: utils._cast_bool(
                    xp, (jm) != (xp.full((), 0, dtype=xp.int32, device=device))
                ),
                cond_0_0_1_2_3_4,
                ...,
                jm=jm,
            )
            if xp.any(cond_0_0_1_2_3_4):
                z = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda z, step: (
                        (z)
                        - (
                            (xp.full((), 0.5, dtype=xp.float64, device=device))
                            + (
                                (step)
                                * (xp.full((), 0.5, dtype=xp.float64, device=device))
                            )
                        )
                    ),
                    z,
                    ...,
                    z=z,
                    step=step,
                )
                w = utils._apply_where_with_out(
                    xp, cond_0_0_1_2_3_4, lambda z: z, w, ..., z=z
                )
                if True:  # scope
                    j: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                        (), dtype=xp.int32, device=device
                    )
                    j = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4,
                        lambda jm: (
                            (jm) - (xp.full((), 1, dtype=xp.int32, device=device))
                        ),
                        j,
                        ...,
                        jm=jm,
                    )
                    if True:  # scope
                        break_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                            (), dtype=xp.bool, device=device
                        )
                        break_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            break_0,
                            ...,
                        )
                        while True:
                            if True:  # scope
                                cond_0_1_0_1_2_3: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros((), dtype=xp.bool, device=device)
                                cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4,
                                    lambda j: utils._cast_bool(
                                        xp,
                                        (j)
                                        == (
                                            xp.full(
                                                (), 0, dtype=xp.int32, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_0_1_2_3,
                                    ...,
                                    j=j,
                                )
                                if xp.any(cond_0_1_0_1_2_3):
                                    if True:  # scope
                                        break_0 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_0_1_2_3,
                                            lambda: xp.full(
                                                (), True, dtype=xp.bool, device=device
                                            ),
                                            break_0,
                                            ...,
                                        )
                                        if xp.all(break_0):
                                            break

                                        cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                                            xp,
                                            cond_0_1_0_1_2_3,
                                            lambda: xp.full(
                                                (), False, dtype=xp.bool, device=device
                                            ),
                                            cond_0_1_0_1_2_3,
                                            ...,
                                        )

                                cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4,
                                    lambda cond_0_0_1_2_3_4, break_0: (
                                        (cond_0_0_1_2_3_4) & (~(break_0))
                                    ),
                                    cond_0_0_1_2_3_4,
                                    ...,
                                    cond_0_0_1_2_3_4=cond_0_0_1_2_3_4,
                                    break_0=break_0,
                                )

                            if True:  # scope
                                z = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4,
                                    lambda z, step: (z) - (step),
                                    z,
                                    ...,
                                    z=z,
                                    step=step,
                                )
                                w = utils._apply_where_with_out(
                                    xp,
                                    cond_0_0_1_2_3_4,
                                    lambda w, z: (w) * (z),
                                    w,
                                    ...,
                                    w=w,
                                    z=z,
                                )

                            j = utils._apply_where_with_out(
                                xp,
                                cond_0_0_1_2_3_4,
                                lambda j: (
                                    (j)
                                    - (xp.full((), 1, dtype=xp.int32, device=device))
                                ),
                                j,
                                ...,
                                j=j,
                            )
                            if xp.all(break_0):
                                break

                        cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda cond_0_0_1_2_3_4, r_return: (
                                (cond_0_0_1_2_3_4) & (~(r_return))
                            ),
                            cond_0_0_1_2_3_4,
                            ...,
                            cond_0_0_1_2_3_4=cond_0_0_1_2_3_4,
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

        if True:  # scope
            cond_0_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond,
                lambda i_0: utils._cast_bool(
                    xp, (i_0) <= (xp.full((), -0.5, dtype=xp.float64, device=device))
                ),
                cond_0_0_1_2_3_4_5,
                ...,
                i_0=i_0,
            )
            if xp.any(cond_0_0_1_2_3_4_5):
                w = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda w: (xp.full((), 1, dtype=xp.float64, device=device)) / (w),
                    w,
                    ...,
                    w=w,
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

        f_0 = utils._apply_where_with_out(
            xp, cond, lambda f_0, w: (f_0) * (w), f_0, ..., f_0=f_0, w=w
        )
        r_0: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
            (), dtype=utils._float16(xp), device=device
        )
        r_0 = utils._apply_where_with_out(
            xp, cond, lambda f_0: xp.astype(f_0, utils._float16(xp)), r_0, ..., f_0=f_0
        )
        if True:  # scope
            out = utils._apply_where_with_out(
                xp, cond, lambda r_0: r_0, out, ..., r_0=r_0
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
