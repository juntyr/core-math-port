# Correctly-rounded cubic root of binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/d088505854ae58ecc4e5ef3448d397281bdd8765/src/binary32/cbrt/cbrtf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["cbrt"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[3]], _utils.float64]] = (
    _utils.Constant(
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


def cbrt[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    """Correctly-rounded cubic root of binary32 value."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = cbrt_impl(xp, shape, device, x)
    return out


def cbrt_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    u: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    u = _utils._view_float32_as_uint32(xp, t)
    au: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    au = (u) << (xp.full(shape, 1, dtype=xp.uint32, device=device))
    sgn: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    sgn = (u) >> (xp.full(shape, 31, dtype=xp.uint32, device=device))
    e: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    e = (au) >> (xp.full(shape, 24, dtype=xp.uint32, device=device))
    r_return: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, au: (
                (
                    _utils._cast_bool(
                        xp,
                        (au)
                        < (xp.full(shape, 16777216, dtype=xp.uint32, device=device)),
                    )
                )
                | (
                    _utils._cast_bool(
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
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, au: _utils._cast_bool(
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
                out = _utils._apply_where_with_out(
                    xp, cond_0, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0,
                    ...,
                    shape=shape,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, au: _utils._cast_bool(
                    xp, (au) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                ),
                cond_0_0,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_0):
                out = _utils._apply_where_with_out(
                    xp, cond_0_0, lambda shape, x: x, out, ..., shape=shape, x=x
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0,
                    ...,
                    shape=shape,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            nz: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            nz = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, au: (
                    (xp.astype(_utils.count_leading_zeros_uint32(xp, au), xp.int32))
                    - (xp.full(shape, 7, dtype=xp.int32, device=device))
                ),
                nz,
                ...,
                shape=shape,
                au=au,
            )
            au = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, au, nz: (au) << (xp.astype(nz, xp.uint32)),
                au,
                ...,
                shape=shape,
                au=au,
                nz=nz,
            )
            e = _utils._apply_where_with_out(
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

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        mant: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        mant = _utils._apply_where_with_out(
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
        cvt1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cvt1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, mant: _utils._view_uint64_as_float64(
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
        e = _utils._apply_where_with_out(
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
        et: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        et = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: (e) // (xp.full(shape, 3, dtype=xp.uint32, device=device)),
            et,
            ...,
            shape=shape,
            e=e,
        )
        it: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        it = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: (e) % (xp.full(shape, 3, dtype=xp.uint32, device=device)),
            it,
            ...,
            shape=shape,
            e=e,
        )
        isc: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        isc = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, it: _utils._view_float64_as_uint64(
                xp,
                _utils._index_array(
                    xp, _utils.Constant.eval(xp, device, clut), xp.astype(it, xp.uint64)
                ),
            ),
            isc,
            ...,
            shape=shape,
            it=it,
        )
        isc = _utils._apply_where_with_out(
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
        isc = _utils._apply_where_with_out(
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
        cvt2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cvt2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, isc: _utils._view_uint64_as_float64(xp, isc),
            cvt2,
            ...,
            shape=shape,
            isc=isc,
        )
        z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, cvt1: cvt1, z, ..., shape=shape, cvt1=cvt1
        )
        r0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r0 = _utils._apply_where_with_out(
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
        z2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z2 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
        )
        z4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: (z2) * (z2),
            z4,
            ...,
            shape=shape,
            z2=z2,
        )
        f: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        f = _utils._apply_where_with_out(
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
        r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f, cvt2: (f) * (cvt2),
            r,
            ...,
            shape=shape,
            f=f,
            cvt2=cvt2,
        )
        ub: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        ub = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r: xp.astype(r, xp.float32),
            ub,
            ...,
            shape=shape,
            r=r,
        )
        lb: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        lb = _utils._apply_where_with_out(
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
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ub, lb: _utils._cast_bool(xp, (ub) == (lb)),
            cond_0_1,
            ...,
            shape=shape,
            ub=ub,
            lb=lb,
        )
        if xp.any(cond_0_1):
            cvt2 = _utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, r: r, cvt2, ..., shape=shape, r=r
            )
            out = _utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, ub: ub, out, ..., shape=shape, ub=ub
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f, z: (((f) * (f)) * (f)) - (z),
            h,
            ...,
            shape=shape,
            f=f,
            z=z,
        )
        f = _utils._apply_where_with_out(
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
        r = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f, cvt2: (f) * (cvt2),
            r,
            ...,
            shape=shape,
            f=f,
            cvt2=cvt2,
        )
        cvt1 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, r: r, cvt1, ..., shape=shape, r=r
        )
        ub = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r: xp.astype(r, xp.float32),
            ub,
            ...,
            shape=shape,
            r=r,
        )
        m0: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        m0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cvt1: xp.astype(
                (_utils._view_float64_as_uint64(xp, cvt1))
                << (xp.full(shape, 19, dtype=xp.uint64, device=device)),
                xp.int64,
            ),
            m0,
            ...,
            shape=shape,
            cvt1=cvt1,
        )
        m1: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        m1 = _utils._apply_where_with_out(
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
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m0, m1: _utils._cast_bool(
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
            cvt1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, cvt1: _utils._view_uint64_as_float64(
                    xp,
                    (
                        (_utils._view_float64_as_uint64(xp, cvt1))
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
            ub = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, cvt1: xp.astype(cvt1, xp.float32),
                ub,
                ...,
                shape=shape,
                cvt1=cvt1,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, ub: ub, out, ..., shape=shape, ub=ub
        )
        r_return = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    return out
