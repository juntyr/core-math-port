# Correctly-rounded cubic root of binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/d088505854ae58ecc4e5ef3448d397281bdd8765/src/binary32/cbrt/cbrtf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils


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
    escale: utils.ShapedArray[tuple[typing.Literal[3]], Device, utils.float64]
    escale = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 1.2599210498948732, dtype=xp.float64, device=device),
            xp.full((), 1.5874010519681996, dtype=xp.float64, device=device),
        ],
        axis=0,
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
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = (
            utils._cast_bool(
                xp, (au) < (xp.full((), 16777216, dtype=xp.uint32, device=device))
            )
        ) | (
            utils._cast_bool(
                xp, (au) >= (xp.full((), 4278190080, dtype=xp.uint32, device=device))
            )
        )
        if xp.any(cond):
            if True:  # scope
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda au: utils._cast_bool(
                        xp,
                        (au)
                        >= (xp.full((), 4278190080, dtype=xp.uint32, device=device)),
                    ),
                    cond_0,
                    ...,
                    au=au,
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
                    lambda au: utils._cast_bool(
                        xp, (au) == (xp.full((), 0, dtype=xp.uint32, device=device))
                    ),
                    cond_0_0,
                    ...,
                    au=au,
                )
                if xp.any(cond_0_0):
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp, cond_0_0, lambda x: x, out, ..., x=x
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
                                lambda: xp.full(
                                    (), False, dtype=xp.bool, device=device
                                ),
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

            nz: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                (), dtype=xp.int32, device=device
            )
            nz = utils._apply_where_with_out(
                xp,
                cond,
                lambda au: (
                    (xp.astype(utils.count_leading_zeros_uint32(xp, au), utils.int32))
                    - (xp.full((), 7, dtype=xp.int32, device=device))
                ),
                nz,
                ...,
                au=au,
            )
            au = utils._apply_where_with_out(
                xp,
                cond,
                lambda au, nz: (au) << (xp.astype(nz, utils.uint32)),
                au,
                ...,
                au=au,
                nz=nz,
            )
            e = utils._apply_where_with_out(
                xp,
                cond,
                lambda e, nz: (
                    (e)
                    - (
                        xp.astype(
                            (nz) - (xp.full((), 1, dtype=xp.int32, device=device)),
                            utils.uint32,
                        )
                    )
                ),
                e,
                ...,
                e=e,
                nz=nz,
            )

    mant: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    mant = (au) & (xp.full((), 16777215, dtype=xp.uint32, device=device))
    cvt1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cvt1 = utils._view_uint64_as_float64(
        xp,
        (
            (xp.astype(mant, utils.uint64))
            << (xp.full((), 28, dtype=xp.uint64, device=device))
        )
        | (xp.full((), 4607182418800017408, dtype=xp.uint64, device=device)),
    )
    e = (e) + (xp.full((), 899, dtype=xp.uint32, device=device))
    et: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    et = (e) // (xp.full((), 3, dtype=xp.uint32, device=device))
    it: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    it = (e) % (xp.full((), 3, dtype=xp.uint32, device=device))
    isc: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        (), dtype=xp.uint64, device=device
    )
    isc = utils._view_float64_as_uint64(xp, (escale)[xp.astype(it, xp.uint64)])
    isc = (isc) + (
        (
            xp.astype(
                (et) - (xp.full((), 342, dtype=xp.uint32, device=device)), utils.uint64
            )
        )
        << (xp.full((), 52, dtype=xp.uint64, device=device))
    )
    isc = (isc) | (
        (xp.astype(sgn, utils.uint64))
        << (xp.full((), 63, dtype=xp.uint64, device=device))
    )
    cvt2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    cvt2 = utils._view_uint64_as_float64(xp, isc)
    c: utils.ShapedArray[tuple[typing.Literal[8]], Device, utils.float64]
    c = xp.stack(
        [
            xp.full((), 0.5685564078059381, dtype=xp.float64, device=device),
            xp.full((), 0.7024960185339382, dtype=xp.float64, device=device),
            xp.full((), -0.39381000363475277, dtype=xp.float64, device=device),
            xp.full((), 0.21397507019181075, dtype=xp.float64, device=device),
            xp.full((), -0.08593966563932363, dtype=xp.float64, device=device),
            xp.full((), 0.023134567971640832, dtype=xp.float64, device=device),
            xp.full((), -0.003702862366439682, dtype=xp.float64, device=device),
            xp.full((), 0.00026571366637555694, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = cvt1
    r0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r0 = (xp.full((), -0.024975246527242426, dtype=xp.float64, device=device)) / (z)
    z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z2 = (z) * (z)
    z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z4 = (z2) * (z2)
    f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    f = (
        ((((c)[0]) + ((z) * ((c)[1]))) + ((z2) * (((c)[2]) + ((z) * ((c)[3])))))
        + (
            (z4)
            * ((((c)[4]) + ((z) * ((c)[5]))) + ((z2) * (((c)[6]) + ((z) * ((c)[7])))))
        )
    ) + (r0)
    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r = (f) * (cvt2)
    ub: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ub = xp.astype(r, utils.float32)
    lb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    lb = xp.astype(
        (r)
        - ((cvt2) * (xp.full((), 0.0000000014182, dtype=xp.float64, device=device))),
        utils.float32,
    )
    if True:  # scope
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._cast_bool(xp, (ub) == (lb))
        if xp.any(cond_0_1):
            cvt2 = utils._apply_where_with_out(
                xp, cond_0_1, lambda r: r, cvt2, ..., r=r
            )
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp, cond_0_1, lambda ub: ub, out, ..., ub=ub
                )
                if True:  # scope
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

    u0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    u0 = xp.full((), -13.34654827009379, dtype=xp.float64, device=device)
    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h = (((f) * (f)) * (f)) - (z)
    f = (f) - ((((f) * (r0)) * (u0)) * (h))
    r = (f) * (cvt2)
    cvt1 = r
    ub = xp.astype(r, utils.float32)
    m0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    m0 = xp.astype(
        (utils._view_float64_as_uint64(xp, cvt1))
        << (xp.full((), 19, dtype=xp.uint64, device=device)),
        utils.int64,
    )
    m1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    m1 = (m0) >> (xp.full((), 63, dtype=xp.int64, device=device))
    if True:  # scope
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._cast_bool(
            xp, ((m0) ^ (m1)) < (xp.full((), 2147483648, dtype=xp.int64, device=device))
        )
        if xp.any(cond_0_1_2):
            cvt1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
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
                cond_0_1_2,
                lambda cvt1: xp.astype(cvt1, utils.float32),
                ub,
                ...,
                cvt1=cvt1,
            )

    if True:  # scope
        out = ub
        return out

    return out
