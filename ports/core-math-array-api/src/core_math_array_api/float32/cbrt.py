# Correctly-rounded cubic root of binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/d088505854ae58ecc4e5ef3448d397281bdd8765/src/binary32/cbrt/cbrtf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

lut: typing.Final[
    utils.Constant[
        utils.ShapedArray[tuple[typing.Literal[3]], utils.Device, utils.float64]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 1.2599210498948732, dtype=xp.float64, device=device),
            xp.full((), 1.5874010519681996, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
)


def cbrt[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded cubic root of binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = cbrt_impl(xp, device, x)
    return out


def cbrt_impl[Shape: tuple[int, ...], Device: utils.Device](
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
    u: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    u = utils._view_float32_as_uint32(xp, t)
    au: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    au = (u) << (xp.full((), 1, dtype=xp.uint32, device=device))
    sgn: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    sgn = (u) >> (xp.full((), 31, dtype=xp.uint32, device=device))
    e: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    e = (au) >> (xp.full((), 24, dtype=xp.uint32, device=device))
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
                lambda au: (
                    (
                        utils._cast_bool(
                            xp,
                            (au)
                            < (xp.full((), 16777216, dtype=xp.uint32, device=device)),
                        )
                    )
                    | (
                        utils._cast_bool(
                            xp,
                            (au)
                            >= (
                                xp.full((), 4278190080, dtype=xp.uint32, device=device)
                            ),
                        )
                    )
                ),
                cond_0,
                ...,
                au=au,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda au: utils._cast_bool(
                            xp,
                            (au)
                            >= (
                                xp.full((), 4278190080, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1,
                        ...,
                        au=au,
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
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda au: utils._cast_bool(
                            xp, (au) == (xp.full((), 0, dtype=xp.uint32, device=device))
                        ),
                        cond_0_1_0,
                        ...,
                        au=au,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp, cond_0_1_0, lambda x: x, out, ..., x=x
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

                    cond_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda cond_0, r_return: (cond_0) & (~(r_return)),
                        cond_0,
                        ...,
                        cond_0=cond_0,
                        r_return=r_return,
                    )

                nz: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                    (), dtype=xp.int32, device=device
                )
                nz = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda au: (
                        (xp.astype(utils.count_leading_zeros_uint32(xp, au), xp.int32))
                        - (xp.full((), 7, dtype=xp.int32, device=device))
                    ),
                    nz,
                    ...,
                    au=au,
                )
                au = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda au, nz: (au) << (xp.astype(nz, xp.uint32)),
                    au,
                    ...,
                    au=au,
                    nz=nz,
                )
                e = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda e, nz: (
                        (e)
                        - (
                            xp.astype(
                                (nz) - (xp.full((), 1, dtype=xp.int32, device=device)),
                                xp.uint32,
                            )
                        )
                    ),
                    e,
                    ...,
                    e=e,
                    nz=nz,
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

        mant: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        mant = utils._apply_where_with_out(
            xp,
            cond,
            lambda au: (au) & (xp.full((), 16777215, dtype=xp.uint32, device=device)),
            mant,
            ...,
            au=au,
        )
        cvt1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        cvt1 = utils._apply_where_with_out(
            xp,
            cond,
            lambda mant: utils._view_uint64_as_float64(
                xp,
                (
                    (xp.astype(mant, xp.uint64))
                    << (xp.full((), 28, dtype=xp.uint64, device=device))
                )
                | (xp.full((), 4607182418800017408, dtype=xp.uint64, device=device)),
            ),
            cvt1,
            ...,
            mant=mant,
        )
        e = utils._apply_where_with_out(
            xp,
            cond,
            lambda e: (e) + (xp.full((), 899, dtype=xp.uint32, device=device)),
            e,
            ...,
            e=e,
        )
        et: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        et = utils._apply_where_with_out(
            xp,
            cond,
            lambda e: (e) // (xp.full((), 3, dtype=xp.uint32, device=device)),
            et,
            ...,
            e=e,
        )
        it: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            (), dtype=xp.uint32, device=device
        )
        it = utils._apply_where_with_out(
            xp,
            cond,
            lambda e: (e) % (xp.full((), 3, dtype=xp.uint32, device=device)),
            it,
            ...,
            e=e,
        )
        isc: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            (), dtype=xp.uint64, device=device
        )
        isc = utils._apply_where_with_out(
            xp,
            cond,
            lambda it: utils._view_float64_as_uint64(
                xp, (utils.Constant.eval(xp, device, lut))[xp.astype(it, xp.uint64)]
            ),
            isc,
            ...,
            it=it,
        )
        isc = utils._apply_where_with_out(
            xp,
            cond,
            lambda isc, et: (
                (isc)
                + (
                    (
                        xp.astype(
                            (et) - (xp.full((), 342, dtype=xp.uint32, device=device)),
                            xp.uint64,
                        )
                    )
                    << (xp.full((), 52, dtype=xp.uint64, device=device))
                )
            ),
            isc,
            ...,
            isc=isc,
            et=et,
        )
        isc = utils._apply_where_with_out(
            xp,
            cond,
            lambda isc, sgn: (
                (isc)
                | (
                    (xp.astype(sgn, xp.uint64))
                    << (xp.full((), 63, dtype=xp.uint64, device=device))
                )
            ),
            isc,
            ...,
            isc=isc,
            sgn=sgn,
        )
        cvt2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        cvt2 = utils._apply_where_with_out(
            xp,
            cond,
            lambda isc: utils._view_uint64_as_float64(xp, isc),
            cvt2,
            ...,
            isc=isc,
        )
        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(xp, cond, lambda cvt1: cvt1, z, ..., cvt1=cvt1)
        r0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda z: (
                (xp.full((), -0.024975246527242426, dtype=xp.float64, device=device))
                / (z)
            ),
            r0,
            ...,
            z=z,
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(xp, cond, lambda z: (z) * (z), z2, ..., z=z)
        z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        z4 = utils._apply_where_with_out(
            xp, cond, lambda z2: (z2) * (z2), z4, ..., z2=z2
        )
        f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        f = utils._apply_where_with_out(
            xp,
            cond,
            lambda z, z2, z4, r0: (
                (
                    (
                        (
                            (
                                xp.full(
                                    (),
                                    0.5685564078059381,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (z)
                                * (
                                    xp.full(
                                        (),
                                        0.7024960185339382,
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
                                        (),
                                        -0.39381000363475277,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z)
                                    * (
                                        xp.full(
                                            (),
                                            0.21397507019181075,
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
                                        (),
                                        -0.08593966563932363,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z)
                                    * (
                                        xp.full(
                                            (),
                                            0.023134567971640832,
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
                                            (),
                                            -0.003702862366439682,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (z)
                                        * (
                                            xp.full(
                                                (),
                                                0.00026571366637555694,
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
                + (r0)
            ),
            f,
            ...,
            z=z,
            z2=z2,
            z4=z4,
            r0=r0,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp, cond, lambda f, cvt2: (f) * (cvt2), r, ..., f=f, cvt2=cvt2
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
            lambda r, cvt2: xp.astype(
                (r)
                - (
                    (cvt2)
                    * (xp.full((), 0.0000000014182, dtype=xp.float64, device=device))
                ),
                xp.float32,
            ),
            lb,
            ...,
            r=r,
            cvt2=cvt2,
        )
        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda ub, lb: utils._cast_bool(xp, (ub) == (lb)),
                cond_0_0,
                ...,
                ub=ub,
                lb=lb,
            )
            if xp.any(cond_0_0):
                cvt2 = utils._apply_where_with_out(
                    xp, cond_0_0, lambda r: r, cvt2, ..., r=r
                )
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0, lambda ub: ub, out, ..., ub=ub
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

        h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            (), dtype=xp.float64, device=device
        )
        h = utils._apply_where_with_out(
            xp, cond, lambda f, z: (((f) * (f)) * (f)) - (z), h, ..., f=f, z=z
        )
        f = utils._apply_where_with_out(
            xp,
            cond,
            lambda f, r0, h: (
                (f)
                - (
                    (
                        ((f) * (r0))
                        * (
                            xp.full(
                                (), -13.34654827009379, dtype=xp.float64, device=device
                            )
                        )
                    )
                    * (h)
                )
            ),
            f,
            ...,
            f=f,
            r0=r0,
            h=h,
        )
        r = utils._apply_where_with_out(
            xp, cond, lambda f, cvt2: (f) * (cvt2), r, ..., f=f, cvt2=cvt2
        )
        cvt1 = utils._apply_where_with_out(xp, cond, lambda r: r, cvt1, ..., r=r)
        ub = utils._apply_where_with_out(
            xp, cond, lambda r: xp.astype(r, xp.float32), ub, ..., r=r
        )
        m0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        m0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda cvt1: xp.astype(
                (utils._view_float64_as_uint64(xp, cvt1))
                << (xp.full((), 19, dtype=xp.uint64, device=device)),
                xp.int64,
            ),
            m0,
            ...,
            cvt1=cvt1,
        )
        m1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            (), dtype=xp.int64, device=device
        )
        m1 = utils._apply_where_with_out(
            xp,
            cond,
            lambda m0: (m0) >> (xp.full((), 63, dtype=xp.int64, device=device)),
            m1,
            ...,
            m0=m0,
        )
        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda m0, m1: utils._cast_bool(
                    xp,
                    ((m0) ^ (m1))
                    < (xp.full((), 2147483648, dtype=xp.int64, device=device)),
                ),
                cond_0_0_1,
                ...,
                m0=m0,
                m1=m1,
            )
            if xp.any(cond_0_0_1):
                cvt1 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda cvt1: utils._view_uint64_as_float64(
                        xp,
                        (
                            (utils._view_float64_as_uint64(xp, cvt1))
                            + (xp.full((), 2147483648, dtype=xp.uint64, device=device))
                        )
                        & (
                            xp.full(
                                (), 18446744069414584320, dtype=xp.uint64, device=device
                            )
                        ),
                    ),
                    cvt1,
                    ...,
                    cvt1=cvt1,
                )
                ub = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda cvt1: xp.astype(cvt1, xp.float32),
                    ub,
                    ...,
                    cvt1=cvt1,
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
