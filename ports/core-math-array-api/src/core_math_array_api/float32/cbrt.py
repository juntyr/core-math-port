# Correctly-rounded cubic root of binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/d088505854ae58ecc4e5ef3448d397281bdd8765/src/binary32/cbrt/cbrtf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["cbrt"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[3]], utils.float64]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.2599210498948732, dtype=xp.float64, device=device),
                xp.full(shape, 1.5874010519681996, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


def cbrt[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded cubic root of binary32 value."""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = cbrt_impl(xp, shape, device, x)
    return out


def cbrt_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    u: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    u = utils._view_float32_as_uint32(xp, t)
    au: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    au = (u) << (xp.full(shape, 1, dtype=xp.uint32, device=device))
    sgn: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    sgn = (u) >> (xp.full(shape, 31, dtype=xp.uint32, device=device))
    e: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    e = (au) >> (xp.full(shape, 24, dtype=xp.uint32, device=device))
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, au: (
                (
                    utils._cast_bool(
                        xp,
                        (au)
                        < (xp.full(shape, 16777216, dtype=xp.uint32, device=device)),
                    )
                )
                | (
                    utils._cast_bool(
                        xp,
                        (au)
                        >= (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond,
            ...,
            shape=shape,
            au=au,
        )
        if xp.any(cond):
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, au: utils._cast_bool(
                    xp,
                    (au)
                    >= (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0):
                out = utils._apply_where_with_out(
                    xp, cond_0, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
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

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, au: utils._cast_bool(
                    xp, (au) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                ),
                cond_0_0,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_0):
                out = utils._apply_where_with_out(
                    xp, cond_0_0, lambda shape, x: x, out, ..., shape=shape, x=x
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0,
                    ...,
                    shape=shape,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            nz: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            nz = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, au: (
                    (xp.astype(utils.count_leading_zeros_uint32(xp, au), xp.int32))
                    - (xp.full(shape, 7, dtype=xp.int32, device=device))
                ),
                nz,
                ...,
                shape=shape,
                au=au,
            )
            au = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, au, nz: (au) << (xp.astype(nz, xp.uint32)),
                au,
                ...,
                shape=shape,
                au=au,
                nz=nz,
            )
            e = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, e, nz: (
                    (e)
                    - (
                        xp.astype(
                            (nz) - (xp.full(shape, 1, dtype=xp.int32, device=device)),
                            xp.uint32,
                        )
                    )
                ),
                e,
                ...,
                shape=shape,
                e=e,
                nz=nz,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        mant: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        mant = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, au: (
                (au) & (xp.full(shape, 16777215, dtype=xp.uint32, device=device))
            ),
            mant,
            ...,
            shape=shape,
            au=au,
        )
        cvt1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cvt1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, mant: utils._view_uint64_as_float64(
                xp,
                (
                    (xp.astype(mant, xp.uint64))
                    << (xp.full(shape, 28, dtype=xp.uint64, device=device))
                )
                | (xp.full(shape, 4607182418800017408, dtype=xp.uint64, device=device)),
            ),
            cvt1,
            ...,
            shape=shape,
            mant=mant,
        )
        e = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: (
                (e) + (xp.full(shape, 899, dtype=xp.uint32, device=device))
            ),
            e,
            ...,
            shape=shape,
            e=e,
        )
        et: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        et = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: (e) // (xp.full(shape, 3, dtype=xp.uint32, device=device)),
            et,
            ...,
            shape=shape,
            e=e,
        )
        it: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        it = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: (e) % (xp.full(shape, 3, dtype=xp.uint32, device=device)),
            it,
            ...,
            shape=shape,
            e=e,
        )
        isc: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        isc = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, it: utils._view_float64_as_uint64(
                xp,
                utils._index_array(
                    xp, utils.Constant.eval(xp, device, clut), xp.astype(it, xp.uint64)
                ),
            ),
            isc,
            ...,
            shape=shape,
            it=it,
        )
        isc = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, isc, et: (
                (isc)
                + (
                    (
                        xp.astype(
                            (et)
                            - (xp.full(shape, 342, dtype=xp.uint32, device=device)),
                            xp.uint64,
                        )
                    )
                    << (xp.full(shape, 52, dtype=xp.uint64, device=device))
                )
            ),
            isc,
            ...,
            shape=shape,
            isc=isc,
            et=et,
        )
        isc = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, isc, sgn: (
                (isc)
                | (
                    (xp.astype(sgn, xp.uint64))
                    << (xp.full(shape, 63, dtype=xp.uint64, device=device))
                )
            ),
            isc,
            ...,
            shape=shape,
            isc=isc,
            sgn=sgn,
        )
        cvt2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cvt2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, isc: utils._view_uint64_as_float64(xp, isc),
            cvt2,
            ...,
            shape=shape,
            isc=isc,
        )
        z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, cvt1: cvt1, z, ..., shape=shape, cvt1=cvt1
        )
        r0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: (
                (xp.full(shape, -0.024975246527242426, dtype=xp.float64, device=device))
                / (z)
            ),
            r0,
            ...,
            shape=shape,
            z=z,
        )
        z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z2 = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
        )
        z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z4 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: (z2) * (z2),
            z4,
            ...,
            shape=shape,
            z2=z2,
        )
        f: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        f = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z, z2, z4, r0: (
                (
                    (
                        (
                            (
                                xp.full(
                                    shape,
                                    0.5685564078059381,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (z)
                                * (
                                    xp.full(
                                        shape,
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
                                        shape,
                                        -0.39381000363475277,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z)
                                    * (
                                        xp.full(
                                            shape,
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
                                        shape,
                                        -0.08593966563932363,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z)
                                    * (
                                        xp.full(
                                            shape,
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
                                            shape,
                                            -0.003702862366439682,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (z)
                                        * (
                                            xp.full(
                                                shape,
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
            shape=shape,
            z=z,
            z2=z2,
            z4=z4,
            r0=r0,
        )
        r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f, cvt2: (f) * (cvt2),
            r,
            ...,
            shape=shape,
            f=f,
            cvt2=cvt2,
        )
        ub: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        ub = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r: xp.astype(r, xp.float32),
            ub,
            ...,
            shape=shape,
            r=r,
        )
        lb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        lb = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r, cvt2: xp.astype(
                (r)
                - (
                    (cvt2)
                    * (xp.full(shape, 1.4182e-9, dtype=xp.float64, device=device))
                ),
                xp.float32,
            ),
            lb,
            ...,
            shape=shape,
            r=r,
            cvt2=cvt2,
        )
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ub, lb: utils._cast_bool(xp, (ub) == (lb)),
            cond_0_1,
            ...,
            shape=shape,
            ub=ub,
            lb=lb,
        )
        if xp.any(cond_0_1):
            cvt2 = utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, r: r, cvt2, ..., shape=shape, r=r
            )
            out = utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, ub: ub, out, ..., shape=shape, ub=ub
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

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f, z: (((f) * (f)) * (f)) - (z),
            h,
            ...,
            shape=shape,
            f=f,
            z=z,
        )
        f = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f, r0, h: (
                (f)
                - (
                    (
                        ((f) * (r0))
                        * (
                            xp.full(
                                shape,
                                -13.34654827009379,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                    * (h)
                )
            ),
            f,
            ...,
            shape=shape,
            f=f,
            r0=r0,
            h=h,
        )
        r = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f, cvt2: (f) * (cvt2),
            r,
            ...,
            shape=shape,
            f=f,
            cvt2=cvt2,
        )
        cvt1 = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, r: r, cvt1, ..., shape=shape, r=r
        )
        ub = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r: xp.astype(r, xp.float32),
            ub,
            ...,
            shape=shape,
            r=r,
        )
        m0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        m0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cvt1: xp.astype(
                (utils._view_float64_as_uint64(xp, cvt1))
                << (xp.full(shape, 19, dtype=xp.uint64, device=device)),
                xp.int64,
            ),
            m0,
            ...,
            shape=shape,
            cvt1=cvt1,
        )
        m1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        m1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m0: (
                (m0) >> (xp.full(shape, 63, dtype=xp.int64, device=device))
            ),
            m1,
            ...,
            shape=shape,
            m0=m0,
        )
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m0, m1: utils._cast_bool(
                xp,
                ((m0) ^ (m1))
                < (xp.full(shape, 2147483648, dtype=xp.int64, device=device)),
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            m0=m0,
            m1=m1,
        )
        if xp.any(cond_0_1_2):
            cvt1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, cvt1: utils._view_uint64_as_float64(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, cvt1))
                        + (xp.full(shape, 2147483648, dtype=xp.uint64, device=device))
                    )
                    & (
                        xp.full(
                            shape, 18446744069414584320, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cvt1,
                ...,
                shape=shape,
                cvt1=cvt1,
            )
            ub = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, cvt1: xp.astype(cvt1, xp.float32),
                ub,
                ...,
                shape=shape,
                cvt1=cvt1,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, ub: ub, out, ..., shape=shape, ub=ub
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    r_return = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.all(r_return):
        return out

    cond_noreturn = xp.full(shape, False, dtype=xp.bool, device=device)
    print("not all control flow returned in cr_cbrtf\n", end="")
    raise RuntimeError()
