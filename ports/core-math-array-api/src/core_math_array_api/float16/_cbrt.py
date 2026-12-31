# Correctly-rounded cubic root of binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/23d519cf41317e3a733d38f7c642fb961bd00da6/src/binary16/cbrt/cbrtf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["cbrt"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[32]], _utils.uint16]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 255, dtype=xp.uint16, device=device),
                xp.full(shape, 255, dtype=xp.uint16, device=device),
                xp.full(shape, 255, dtype=xp.uint16, device=device),
                xp.full(shape, 51, dtype=xp.uint16, device=device),
                xp.full(shape, 28, dtype=xp.uint16, device=device),
                xp.full(shape, 50, dtype=xp.uint16, device=device),
                xp.full(shape, 255, dtype=xp.uint16, device=device),
                xp.full(shape, 255, dtype=xp.uint16, device=device),
                xp.full(shape, 255, dtype=xp.uint16, device=device),
                xp.full(shape, 255, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 255, dtype=xp.uint16, device=device),
                xp.full(shape, 255, dtype=xp.uint16, device=device),
                xp.full(shape, 255, dtype=xp.uint16, device=device),
                xp.full(shape, 16, dtype=xp.uint16, device=device),
                xp.full(shape, 15360, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 15744, dtype=xp.uint16, device=device),
                xp.full(shape, 16128, dtype=xp.uint16, device=device),
                xp.full(shape, 15488, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 15872, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 0, dtype=xp.uint16, device=device),
                xp.full(shape, 15616, dtype=xp.uint16, device=device),
            ],
            axis=0,
        )
    )
)
clut_0: typing.Final[_utils.Constant[tuple[typing.Literal[16]], _utils.int32]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0, dtype=xp.int32, device=device),
                xp.full(shape, 0, dtype=xp.int32, device=device),
                xp.full(shape, 0, dtype=xp.int32, device=device),
                xp.full(shape, 0, dtype=xp.int32, device=device),
                xp.full(shape, 1, dtype=xp.int32, device=device),
                xp.full(shape, 2, dtype=xp.int32, device=device),
                xp.full(shape, 0, dtype=xp.int32, device=device),
                xp.full(shape, 0, dtype=xp.int32, device=device),
                xp.full(shape, 0, dtype=xp.int32, device=device),
                xp.full(shape, 0, dtype=xp.int32, device=device),
                xp.full(shape, 0, dtype=xp.int32, device=device),
                xp.full(shape, 1, dtype=xp.int32, device=device),
                xp.full(shape, 0, dtype=xp.int32, device=device),
                xp.full(shape, 0, dtype=xp.int32, device=device),
                xp.full(shape, 0, dtype=xp.int32, device=device),
                xp.full(shape, 0, dtype=xp.int32, device=device),
            ],
            axis=0,
        )
    )
)
clut_0_1: typing.Final[_utils.Constant[tuple[typing.Literal[66]], _utils.float32]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.0, dtype=xp.float32, device=device),
                xp.full(shape, -1.0, dtype=xp.float32, device=device),
                xp.full(shape, 1.0, dtype=xp.float32, device=device),
                xp.full(shape, 1.0051814, dtype=xp.float32, device=device),
                xp.full(shape, 1.01031, dtype=xp.float32, device=device),
                xp.full(shape, 1.015387, dtype=xp.float32, device=device),
                xp.full(shape, 1.0204138, dtype=xp.float32, device=device),
                xp.full(shape, 1.0253915, dtype=xp.float32, device=device),
                xp.full(shape, 1.0303214, dtype=xp.float32, device=device),
                xp.full(shape, 1.0352044, dtype=xp.float32, device=device),
                xp.full(shape, 1.0400419, dtype=xp.float32, device=device),
                xp.full(shape, 1.0448349, dtype=xp.float32, device=device),
                xp.full(shape, 1.0495842, dtype=xp.float32, device=device),
                xp.full(shape, 1.0542909, dtype=xp.float32, device=device),
                xp.full(shape, 1.0589559, dtype=xp.float32, device=device),
                xp.full(shape, 1.0635803, dtype=xp.float32, device=device),
                xp.full(shape, 1.0681647, dtype=xp.float32, device=device),
                xp.full(shape, 1.0727102, dtype=xp.float32, device=device),
                xp.full(shape, 1.0772173, dtype=xp.float32, device=device),
                xp.full(shape, 1.0816872, dtype=xp.float32, device=device),
                xp.full(shape, 1.0861204, dtype=xp.float32, device=device),
                xp.full(shape, 1.0905176, dtype=xp.float32, device=device),
                xp.full(shape, 1.0948797, dtype=xp.float32, device=device),
                xp.full(shape, 1.0992074, dtype=xp.float32, device=device),
                xp.full(shape, 1.1035012, dtype=xp.float32, device=device),
                xp.full(shape, 1.1077619, dtype=xp.float32, device=device),
                xp.full(shape, 1.1119901, dtype=xp.float32, device=device),
                xp.full(shape, 1.1161863, dtype=xp.float32, device=device),
                xp.full(shape, 1.1203512, dtype=xp.float32, device=device),
                xp.full(shape, 1.1244854, dtype=xp.float32, device=device),
                xp.full(shape, 1.1285894, dtype=xp.float32, device=device),
                xp.full(shape, 1.1326637, dtype=xp.float32, device=device),
                xp.full(shape, 1.136709, dtype=xp.float32, device=device),
                xp.full(shape, 1.1407256, dtype=xp.float32, device=device),
                xp.full(shape, 1.1447142, dtype=xp.float32, device=device),
                xp.full(shape, 1.1486752, dtype=xp.float32, device=device),
                xp.full(shape, 1.1526091, dtype=xp.float32, device=device),
                xp.full(shape, 1.1565162, dtype=xp.float32, device=device),
                xp.full(shape, 1.1603972, dtype=xp.float32, device=device),
                xp.full(shape, 1.1642524, dtype=xp.float32, device=device),
                xp.full(shape, 1.1680822, dtype=xp.float32, device=device),
                xp.full(shape, 1.171887, dtype=xp.float32, device=device),
                xp.full(shape, 1.1756673, dtype=xp.float32, device=device),
                xp.full(shape, 1.1794235, dtype=xp.float32, device=device),
                xp.full(shape, 1.1831559, dtype=xp.float32, device=device),
                xp.full(shape, 1.1868649, dtype=xp.float32, device=device),
                xp.full(shape, 1.1905508, dtype=xp.float32, device=device),
                xp.full(shape, 1.194214, dtype=xp.float32, device=device),
                xp.full(shape, 1.197855, dtype=xp.float32, device=device),
                xp.full(shape, 1.2014738, dtype=xp.float32, device=device),
                xp.full(shape, 1.2050711, dtype=xp.float32, device=device),
                xp.full(shape, 1.208647, dtype=xp.float32, device=device),
                xp.full(shape, 1.212202, dtype=xp.float32, device=device),
                xp.full(shape, 1.215736, dtype=xp.float32, device=device),
                xp.full(shape, 1.2192497, dtype=xp.float32, device=device),
                xp.full(shape, 1.2227433, dtype=xp.float32, device=device),
                xp.full(shape, 1.226217, dtype=xp.float32, device=device),
                xp.full(shape, 1.2296712, dtype=xp.float32, device=device),
                xp.full(shape, 1.233106, dtype=xp.float32, device=device),
                xp.full(shape, 1.2365218, dtype=xp.float32, device=device),
                xp.full(shape, 1.239919, dtype=xp.float32, device=device),
                xp.full(shape, 1.2432975, dtype=xp.float32, device=device),
                xp.full(shape, 1.2466577, dtype=xp.float32, device=device),
                xp.full(shape, 1.25, dtype=xp.float32, device=device),
                xp.full(shape, 1.2533245, dtype=xp.float32, device=device),
                xp.full(shape, 1.2566314, dtype=xp.float32, device=device),
            ],
            axis=0,
        )
    )
)
clut_0_1_2: typing.Final[_utils.Constant[tuple[typing.Literal[3]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.2599210739135742, dtype=xp.float64, device=device),
                xp.full(shape, 1.5874011516571045, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


def cbrt[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    """Correctly-rounded cubic root of binary16 value."""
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
    x: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
        shape, dtype=_utils._float16(xp), device=device
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
        shape, dtype=_utils._float16(xp), device=device
    )
    t = x
    xf: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    xf = xp.astype(x, xp.float32)
    e: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    e = xp.astype(
        (_utils._view_float32_as_uint32(xp, xf))
        >> (xp.full(shape, 23, dtype=xp.uint32, device=device)),
        xp.int32,
    )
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
            lambda shape, e: (
                (
                    _utils._cast_bool(
                        xp, (e) == (xp.full(shape, 255, dtype=xp.int32, device=device))
                    )
                )
                | (
                    _utils._cast_bool(
                        xp, (e) == (xp.full(shape, 511, dtype=xp.int32, device=device))
                    )
                )
            ),
            cond,
            ...,
            shape=shape,
            e=e,
        )
        if xp.any(cond):
            out = _utils._apply_where_with_out(
                xp, cond, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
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
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xf: _utils._cast_bool(
                xp, (xf) == (xp.full(shape, 0.0, dtype=xp.float32, device=device))
            ),
            cond_0,
            ...,
            shape=shape,
            xf=xf,
        )
        if xp.any(cond_0):
            out = _utils._apply_where_with_out(
                xp, cond_0, lambda shape, x: x, out, ..., shape=shape, x=x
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

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xf: _utils._cast_bool(
                xp,
                (
                    xp.astype(
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            xp.astype(
                                (
                                    (_utils._view_float32_as_uint32(xp, xf))
                                    >> (
                                        xp.full(
                                            shape, 19, dtype=xp.uint32, device=device
                                        )
                                    )
                                )
                                % (xp.full(shape, 16, dtype=xp.uint32, device=device)),
                                xp.uint64,
                            ),
                        ),
                        xp.uint32,
                    )
                )
                == (
                    (
                        (_utils._view_float32_as_uint32(xp, xf))
                        >> (xp.full(shape, 13, dtype=xp.uint32, device=device))
                    )
                    % (xp.full(shape, 64, dtype=xp.uint32, device=device))
                ),
            ),
            cond_0_1,
            ...,
            shape=shape,
            xf=xf,
        )
        if xp.any(cond_0_1):
            expo: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            expo = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, xf: xp.astype(
                    (
                        (_utils._view_float32_as_uint32(xp, xf))
                        & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
                    )
                    >> (xp.full(shape, 23, dtype=xp.uint32, device=device)),
                    xp.int32,
                ),
                expo,
                ...,
                shape=shape,
                xf=xf,
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, xf, expo: _utils._cast_bool(
                    xp,
                    (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut_0),
                            xp.astype(
                                (
                                    (_utils._view_float32_as_uint32(xp, xf))
                                    >> (
                                        xp.full(
                                            shape, 19, dtype=xp.uint32, device=device
                                        )
                                    )
                                )
                                % (xp.full(shape, 16, dtype=xp.uint32, device=device)),
                                xp.uint64,
                            ),
                        )
                    )
                    == (
                        ((expo) + (xp.full(shape, 2, dtype=xp.int32, device=device)))
                        % (xp.full(shape, 3, dtype=xp.int32, device=device))
                    ),
                ),
                cond_0_0,
                ...,
                shape=shape,
                xf=xf,
                expo=expo,
            )
            if xp.any(cond_0_0):
                t = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, t, expo, xf: _utils._view_uint16_as_float16(
                        xp,
                        xp.astype(
                            (
                                (
                                    xp.astype(
                                        (
                                            xp.astype(
                                                _utils._view_float16_as_uint16(xp, t),
                                                xp.int32,
                                            )
                                        )
                                        & (
                                            xp.full(
                                                shape,
                                                32768,
                                                dtype=xp.int32,
                                                device=device,
                                            )
                                        ),
                                        xp.uint32,
                                    )
                                )
                                + (
                                    (
                                        xp.astype(
                                            (
                                                (
                                                    (expo)
                                                    - (
                                                        xp.full(
                                                            shape,
                                                            127,
                                                            dtype=xp.int32,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                                - (
                                                    _utils._index_array(
                                                        xp,
                                                        _utils.Constant.eval(
                                                            xp, device, clut_0
                                                        ),
                                                        xp.astype(
                                                            (
                                                                (
                                                                    _utils._view_float32_as_uint32(
                                                                        xp, xf
                                                                    )
                                                                )
                                                                >> (
                                                                    xp.full(
                                                                        shape,
                                                                        19,
                                                                        dtype=xp.uint32,
                                                                        device=device,
                                                                    )
                                                                )
                                                            )
                                                            % (
                                                                xp.full(
                                                                    shape,
                                                                    16,
                                                                    dtype=xp.uint32,
                                                                    device=device,
                                                                )
                                                            ),
                                                            xp.uint64,
                                                        ),
                                                    )
                                                )
                                            )
                                            // (
                                                xp.full(
                                                    shape,
                                                    3,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            ),
                                            xp.uint32,
                                        )
                                    )
                                    << (
                                        xp.full(
                                            shape, 10, dtype=xp.uint32, device=device
                                        )
                                    )
                                )
                            )
                            + (
                                xp.astype(
                                    _utils._index_array(
                                        xp,
                                        _utils.Constant.eval(xp, device, clut),
                                        (
                                            xp.full(
                                                shape,
                                                16,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            xp.astype(
                                                (
                                                    (
                                                        _utils._view_float32_as_uint32(
                                                            xp, xf
                                                        )
                                                    )
                                                    >> (
                                                        xp.full(
                                                            shape,
                                                            19,
                                                            dtype=xp.uint32,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                                % (
                                                    xp.full(
                                                        shape,
                                                        16,
                                                        dtype=xp.uint32,
                                                        device=device,
                                                    )
                                                ),
                                                xp.uint64,
                                            )
                                        ),
                                    ),
                                    xp.uint32,
                                )
                            ),
                            xp.uint16,
                        ),
                    ),
                    t,
                    ...,
                    shape=shape,
                    t=t,
                    expo=expo,
                    xf=xf,
                )
                out = _utils._apply_where_with_out(
                    xp, cond_0_0, lambda shape, t: t, out, ..., shape=shape, t=t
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

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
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
        sgn: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        sgn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xf: _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut_0_1),
                xp.astype(
                    (_utils._view_float32_as_uint32(xp, xf))
                    >> (xp.full(shape, 31, dtype=xp.uint32, device=device)),
                    xp.uint64,
                ),
            ),
            sgn,
            ...,
            shape=shape,
            xf=xf,
        )
        xf = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xf: _utils._view_uint32_as_float32(
                xp,
                (_utils._view_float32_as_uint32(xp, xf))
                & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device)),
            ),
            xf,
            ...,
            shape=shape,
            xf=xf,
        )
        e = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: (
                ((e) & (xp.full(shape, 255, dtype=xp.int32, device=device)))
                + (xp.full(shape, 2, dtype=xp.int32, device=device))
            ),
            e,
            ...,
            shape=shape,
            e=e,
        )
        k: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        k = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: xp.astype(
                ((e) // (xp.full(shape, 3, dtype=xp.int32, device=device)))
                - (xp.full(shape, 43, dtype=xp.int32, device=device)),
                xp.uint32,
            ),
            k,
            ...,
            shape=shape,
            e=e,
        )
        sgn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, sgn, k: _utils._view_uint32_as_float32(
                xp,
                (_utils._view_float32_as_uint32(xp, sgn))
                + ((k) << (xp.full(shape, 23, dtype=xp.uint32, device=device))),
            ),
            sgn,
            ...,
            shape=shape,
            sgn=sgn,
            k=k,
        )
        i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        i = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: (e) % (xp.full(shape, 3, dtype=xp.int32, device=device)),
            i,
            ...,
            shape=shape,
            e=e,
        )
        j: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        j = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xf: xp.astype(
                (
                    (_utils._view_float32_as_uint32(xp, xf))
                    >> (xp.full(shape, 17, dtype=xp.uint32, device=device))
                )
                & (xp.full(shape, 63, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            j,
            ...,
            shape=shape,
            xf=xf,
        )
        x1: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        x1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xf: _utils._view_uint32_as_float32(
                xp,
                (xp.full(shape, 1065353216, dtype=xp.uint32, device=device))
                | (
                    (_utils._view_float32_as_uint32(xp, xf))
                    & (xp.full(shape, 16646144, dtype=xp.uint32, device=device))
                ),
            ),
            x1,
            ...,
            shape=shape,
            xf=xf,
        )
        xf = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xf: _utils._view_uint32_as_float32(
                xp,
                (xp.full(shape, 1065353216, dtype=xp.uint32, device=device))
                | (
                    (_utils._view_float32_as_uint32(xp, xf))
                    & (xp.full(shape, 131071, dtype=xp.uint32, device=device))
                ),
            ),
            xf,
            ...,
            shape=shape,
            xf=xf,
        )
        x2: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        x2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xf: (
                (xf) - (xp.full(shape, 1.0, dtype=xp.float32, device=device))
            ),
            x2,
            ...,
            shape=shape,
            xf=xf,
        )
        r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x2, x1: xp.astype((x2) / (x1), xp.float64),
            r,
            ...,
            shape=shape,
            x2=x2,
            x1=x1,
        )
        r = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r: (
                (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                + (
                    (r)
                    * (
                        (
                            xp.full(
                                shape,
                                0.3333268463611603,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        - (
                            (
                                xp.full(
                                    shape,
                                    0.1097768023610115,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (r)
                        )
                    )
                )
            ),
            r,
            ...,
            shape=shape,
            r=r,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, sgn, i, j, r: xp.astype(
                (
                    (
                        (xp.astype(sgn, xp.float64))
                        * (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut_0_1_2),
                                xp.astype(i, xp.uint64),
                            )
                        )
                    )
                    * (
                        xp.astype(
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut_0_1),
                                (xp.full(shape, 2, dtype=xp.uint64, device=device))
                                + (xp.astype(j, xp.uint64)),
                            ),
                            xp.float64,
                        )
                    )
                )
                * (r),
                _utils._float16(xp),
            ),
            out,
            ...,
            shape=shape,
            sgn=sgn,
            i=i,
            j=j,
            r=r,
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
