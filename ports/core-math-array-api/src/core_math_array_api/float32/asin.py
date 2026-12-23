# Correctly-rounded arc-sine function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/asin/asinf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

lut_0: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[12]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 0.1666666666666473, dtype=xp.float64, device=device),
            xp.full((), 0.07500000000425495, dtype=xp.float64, device=device),
            xp.full((), 0.044642856775806136, dtype=xp.float64, device=device),
            xp.full((), 0.030381960865898193, dtype=xp.float64, device=device),
            xp.full((), 0.022371723076598973, dtype=xp.float64, device=device),
            xp.full((), 0.01736016508415668, dtype=xp.float64, device=device),
            xp.full((), 0.01388117521087077, dtype=xp.float64, device=device),
            xp.full((), 0.012193412697105537, dtype=xp.float64, device=device),
            xp.full((), 0.0064317722535114155, dtype=xp.float64, device=device),
            xp.full((), 0.019772599269663224, dtype=xp.float64, device=device),
            xp.full((), -0.016582844751635805, dtype=xp.float64, device=device),
            xp.full((), 0.03214361520381252, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)
lut_0_1: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[12]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1.4142135623730947, dtype=xp.float64, device=device),
            xp.full((), 0.11785113019794026, dtype=xp.float64, device=device),
            xp.full((), 0.026516504277464867, dtype=xp.float64, device=device),
            xp.full((), 0.007891817376506467, dtype=xp.float64, device=device),
            xp.full((), 0.0026853981502991025, dtype=xp.float64, device=device),
            xp.full((), 0.000988848836905083, dtype=xp.float64, device=device),
            xp.full((), 0.00038253952347123667, dtype=xp.float64, device=device),
            xp.full((), 0.00015842231966484147, dtype=xp.float64, device=device),
            xp.full((), 0.00005141249514992934, dtype=xp.float64, device=device),
            xp.full((), 0.00005100236375743145, dtype=xp.float64, device=device),
            xp.full((), -0.0000166352623873716, dtype=xp.float64, device=device),
            xp.full((), 0.000021931983490736225, dtype=xp.float64, device=device),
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
                    xp, (ax) > (xp.full((), 4278190080, dtype=xp.uint32, device=device))
                ),
                cond_0,
                ...,
                ax=ax,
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
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), float("nan"), dtype=xp.float32, device=device),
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
                    return xp.full((), float("nan"), dtype=xp.float32, device=device)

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
                return xp.full((), float("nan"), dtype=xp.float32, device=device)

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond,
                ...,
            )


def poly12[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    z: utils.ShapedArray[Shape, Device, utils.float64],
    c: utils.ShapedArray[tuple[int], Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    z = xp.asarray(z, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z2 = (z) * (z)
    z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z4 = (z2) * (z2)
    c0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c0 = ((c)[0]) + ((z) * ((c)[1]))
    c2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c2 = ((c)[2]) + ((z) * ((c)[3]))
    c4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c4 = ((c)[4]) + ((z) * ((c)[5]))
    c6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c6 = ((c)[6]) + ((z) * ((c)[7]))
    c8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c8 = ((c)[8]) + ((z) * ((c)[9]))
    c10: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    c10 = ((c)[10]) + ((z) * ((c)[11]))
    c0 = (c0) + ((c2) * (z2))
    c4 = (c4) + ((c6) * (z2))
    c8 = (c8) + ((z2) * (c10))
    c0 = (c0) + ((z4) * ((c4) + ((z4) * (c8))))
    if True:  # scope
        out = c0
        return out

    return out


def asin[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded arc-sine function for binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = asin_impl(xp, device, x)
    return out


def asin_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    xs: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    xs = xp.astype(x, xp.float64)
    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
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
                    xp, (ax) > (xp.full((), 2130706432, dtype=xp.uint32, device=device))
                ),
                cond_0,
                ...,
                ax=ax,
            )
            if xp.any(cond_0):
                if True:  # scope
                    tmp: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                        (), dtype=xp.float32, device=device
                    )
                    tmp = utils._apply_where_with_out(
                        xp, cond_0, lambda x: as_special(xp, device, x), tmp, ..., x=x
                    )
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp, cond_0, lambda tmp: tmp, out, ..., tmp=tmp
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
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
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
                lambda ax: utils._cast_bool(
                    xp, (ax) < (xp.full((), 2126680064, dtype=xp.uint32, device=device))
                ),
                cond_0_0,
                ...,
                ax=ax,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda ax: utils._cast_bool(
                            xp,
                            (ax)
                            < (xp.full((), 1929379840, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1,
                        ...,
                        ax=ax,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda x: utils.mul_add_float32(
                                    xp,
                                    x,
                                    xp.full(
                                        (),
                                        0.000000029802322,
                                        dtype=xp.float32,
                                        device=device,
                                    ),
                                    x,
                                ),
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

                    cond_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda cond_0_0, r_return: (cond_0_0) & (~(r_return)),
                        cond_0_0,
                        ...,
                        cond_0_0=cond_0_0,
                        r_return=r_return,
                    )

                z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z = utils._apply_where_with_out(
                    xp, cond_0_0, lambda xs: xs, z, ..., xs=xs
                )
                z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z2 = utils._apply_where_with_out(
                    xp, cond_0_0, lambda z: (z) * (z), z2, ..., z=z
                )
                z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z4 = utils._apply_where_with_out(
                    xp, cond_0_0, lambda z2: (z2) * (z2), z4, ..., z2=z2
                )
                z8: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z8 = utils._apply_where_with_out(
                    xp, cond_0_0, lambda z4: (z4) * (z4), z8, ..., z4=z4
                )
                z16: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    (), dtype=xp.float64, device=device
                )
                z16 = utils._apply_where_with_out(
                    xp, cond_0_0, lambda z8: (z8) * (z8), z16, ..., z8=z8
                )
                r = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda z, z2, z4, z8, z16: (
                        (z)
                        * (
                            (
                                (
                                    (
                                        (
                                            xp.full(
                                                (),
                                                1.000000000000001,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z2)
                                            * (
                                                xp.full(
                                                    (),
                                                    0.16666694674143204,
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
                                                    0.07497112542795417,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    xp.full(
                                                        (),
                                                        0.0458179575336707,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                        )
                                    )
                                )
                                + (
                                    (z8)
                                    * (
                                        (
                                            (
                                                xp.full(
                                                    (),
                                                    0.005331008900413985,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    xp.full(
                                                        (),
                                                        0.34410258152367046,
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
                                                        -2.680930042099564,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z2)
                                                    * (
                                                        xp.full(
                                                            (),
                                                            15.541270760972983,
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
                                (z16)
                                * (
                                    (
                                        (
                                            (
                                                xp.full(
                                                    (),
                                                    -63.17329833405016,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z2)
                                                * (
                                                    xp.full(
                                                        (),
                                                        184.79515144873312,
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
                                                        -390.0198166803775,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z2)
                                                    * (
                                                        xp.full(
                                                            (),
                                                            589.2790780950768,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                        )
                                    )
                                    + (
                                        (z8)
                                        * (
                                            (
                                                (
                                                    xp.full(
                                                        (),
                                                        -621.89777643639,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (z2)
                                                    * (
                                                        xp.full(
                                                            (),
                                                            435.8403729646551,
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
                                                            -182.48552714860514,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (z2)
                                                        * (
                                                            xp.full(
                                                                (),
                                                                34.63705332873756,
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
                        )
                    ),
                    r,
                    ...,
                    z=z,
                    z2=z2,
                    z4=z4,
                    z8=z8,
                    z16=z16,
                )
                ub: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    (), dtype=xp.float32, device=device
                )
                ub = utils._apply_where_with_out(
                    xp, cond_0_0, lambda r: xp.astype(r, xp.float32), ub, ..., r=r
                )
                lb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    (), dtype=xp.float32, device=device
                )
                lb = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda r, z: xp.astype(
                        (r)
                        - (
                            (z)
                            * (
                                xp.full(
                                    (),
                                    0.0000000009015999891115456,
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
                    z=z,
                )
                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda ub, lb: utils._cast_bool(xp, (ub) == (lb)),
                        cond_0_1_0,
                        ...,
                        ub=ub,
                        lb=lb,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0, lambda ub: ub, out, ..., ub=ub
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
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ax: utils._cast_bool(
                    xp, (ax) < (xp.full((), 2113929216, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1,
                ...,
                ax=ax,
            )
            if True:  # scope
                cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: cond_0_0_1,
                    cond_0_1_0_1,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1_0_1):
                    z_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z_0 = utils._apply_where_with_out(
                        xp, cond_0_1_0_1, lambda xs: xs, z_0, ..., xs=xs
                    )
                    z2_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z2_0 = utils._apply_where_with_out(
                        xp, cond_0_1_0_1, lambda z_0: (z_0) * (z_0), z2_0, ..., z_0=z_0
                    )
                    c0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    if True:  # scope
                        tmp_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        tmp_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1,
                            lambda z2_0: poly12(
                                xp, device, z2_0, utils.Constant.eval(xp, device, lut_0)
                            ),
                            tmp_0,
                            ...,
                            z2_0=z2_0,
                        )
                        c0 = utils._apply_where_with_out(
                            xp, cond_0_1_0_1, lambda tmp_0: tmp_0, c0, ..., tmp_0=tmp_0
                        )

                    r = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda z_0, z2_0, c0: (z_0) + (((z_0) * (z2_0)) * (c0)),
                        r,
                        ...,
                        z_0=z_0,
                        z2_0=z2_0,
                        c0=c0,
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
                cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_1_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda cond_0_0_1: ~(cond_0_0_1),
                    cond_0_1_0_1_2,
                    ...,
                    cond_0_0_1=cond_0_0_1,
                )
                if xp.any(cond_0_1_0_1_2):
                    if True:  # scope
                        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda ax: utils._cast_bool(
                                xp,
                                (ax)
                                == (
                                    xp.full(
                                        (), 2119526538, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_2,
                            ...,
                            ax=ax,
                        )
                        if xp.any(cond_0_1_2):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2,
                                    lambda x: (
                                        (
                                            xp.copysign(
                                                xp.full(
                                                    (),
                                                    0.72992426,
                                                    dtype=xp.float32,
                                                    device=device,
                                                ),
                                                x,
                                            )
                                        )
                                        + (
                                            xp.copysign(
                                                xp.full(
                                                    (),
                                                    0.000000014901161,
                                                    dtype=xp.float32,
                                                    device=device,
                                                ),
                                                x,
                                            )
                                        )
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
                        cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_2_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda ax: utils._cast_bool(
                                xp,
                                (ax)
                                == (
                                    xp.full(
                                        (), 2115007540, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_2_0,
                            ...,
                            ax=ax,
                        )
                        if xp.any(cond_0_1_2_0):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_0,
                                    lambda x: (
                                        (
                                            xp.copysign(
                                                xp.full(
                                                    (),
                                                    0.56112206,
                                                    dtype=xp.float32,
                                                    device=device,
                                                ),
                                                x,
                                            )
                                        )
                                        + (
                                            xp.copysign(
                                                xp.full(
                                                    (),
                                                    0.000000014901161,
                                                    dtype=xp.float32,
                                                    device=device,
                                                ),
                                                x,
                                            )
                                        )
                                    ),
                                    out,
                                    ...,
                                    x=x,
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
                                        return out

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

                    bx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    bx = utils._apply_where_with_out(
                        xp, cond_0_1_0_1_2, lambda xs: xp.abs(xs), bx, ..., xs=xs
                    )
                    z_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    z_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda bx: (
                            (xp.full((), 1, dtype=xp.float64, device=device)) - (bx)
                        ),
                        z_0_1,
                        ...,
                        bx=bx,
                    )
                    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                        (), dtype=xp.float64, device=device
                    )
                    s = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda z_0_1: xp.sqrt(z_0_1),
                        s,
                        ...,
                        z_0_1=z_0_1,
                    )
                    if True:  # scope
                        tmp_0_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        tmp_0_0 = utils._apply_where_with_out(
                            xp, cond_0_1_0_1_2, lambda s: s, tmp_0_0, ..., s=s
                        )
                        tmp_0_1_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                            xp.zeros((), dtype=xp.float64, device=device)
                        )
                        tmp_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda z_0_1: poly12(
                                xp,
                                device,
                                z_0_1,
                                utils.Constant.eval(xp, device, lut_0_1),
                            ),
                            tmp_0_1_0,
                            ...,
                            z_0_1=z_0_1,
                        )
                        r = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0_1_2,
                            lambda tmp_0_1_0, tmp_0_0: (
                                (tmp_0_1_0) - ((tmp_0_0) * (tmp_0_1_0))
                            ),
                            r,
                            ...,
                            tmp_0_1_0=tmp_0_1_0,
                            tmp_0_0=tmp_0_0,
                        )

                    r = utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda r, xs: xp.copysign(r, xs),
                        r,
                        ...,
                        r=r,
                        xs=xs,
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
                xp, cond, lambda r: xp.astype(r, xp.float32), out, ..., r=r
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
