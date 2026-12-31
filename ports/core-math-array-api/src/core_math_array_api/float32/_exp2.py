# Correctly-rounded 2^x function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/exp2/exp2f.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["exp2"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[2]], _utils.float32]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, float("inf"), dtype=xp.float32, device=device),
                xp.full(shape, 0.0, dtype=xp.float32, device=device),
            ],
            axis=0,
        )
    )
)
clut_0: typing.Final[_utils.Constant[tuple[typing.Literal[64]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0108892860517005, dtype=xp.float64, device=device),
                xp.full(shape, 1.0218971486541166, dtype=xp.float64, device=device),
                xp.full(shape, 1.0330248790212284, dtype=xp.float64, device=device),
                xp.full(shape, 1.0442737824274138, dtype=xp.float64, device=device),
                xp.full(shape, 1.0556451783605572, dtype=xp.float64, device=device),
                xp.full(shape, 1.0671404006768237, dtype=xp.float64, device=device),
                xp.full(shape, 1.0787607977571199, dtype=xp.float64, device=device),
                xp.full(shape, 1.0905077326652577, dtype=xp.float64, device=device),
                xp.full(shape, 1.102382583307841, dtype=xp.float64, device=device),
                xp.full(shape, 1.1143867425958924, dtype=xp.float64, device=device),
                xp.full(shape, 1.1265216186082418, dtype=xp.float64, device=device),
                xp.full(shape, 1.1387886347566916, dtype=xp.float64, device=device),
                xp.full(shape, 1.1511892299529827, dtype=xp.float64, device=device),
                xp.full(shape, 1.1637248587775775, dtype=xp.float64, device=device),
                xp.full(shape, 1.1763969916502812, dtype=xp.float64, device=device),
                xp.full(shape, 1.189207115002721, dtype=xp.float64, device=device),
                xp.full(shape, 1.202156731452703, dtype=xp.float64, device=device),
                xp.full(shape, 1.215247359980469, dtype=xp.float64, device=device),
                xp.full(shape, 1.22848053610687, dtype=xp.float64, device=device),
                xp.full(shape, 1.241857812073484, dtype=xp.float64, device=device),
                xp.full(shape, 1.255380757024691, dtype=xp.float64, device=device),
                xp.full(shape, 1.2690509571917332, dtype=xp.float64, device=device),
                xp.full(shape, 1.2828700160787783, dtype=xp.float64, device=device),
                xp.full(shape, 1.2968395546510096, dtype=xp.float64, device=device),
                xp.full(shape, 1.3109612115247644, dtype=xp.float64, device=device),
                xp.full(shape, 1.3252366431597413, dtype=xp.float64, device=device),
                xp.full(shape, 1.339667524053303, dtype=xp.float64, device=device),
                xp.full(shape, 1.3542555469368927, dtype=xp.float64, device=device),
                xp.full(shape, 1.3690024229745905, dtype=xp.float64, device=device),
                xp.full(shape, 1.383909881963832, dtype=xp.float64, device=device),
                xp.full(shape, 1.3989796725383112, dtype=xp.float64, device=device),
                xp.full(shape, 1.4142135623730951, dtype=xp.float64, device=device),
                xp.full(shape, 1.42961333839197, dtype=xp.float64, device=device),
                xp.full(shape, 1.4451808069770467, dtype=xp.float64, device=device),
                xp.full(shape, 1.460917794180647, dtype=xp.float64, device=device),
                xp.full(shape, 1.4768261459394993, dtype=xp.float64, device=device),
                xp.full(shape, 1.4929077282912648, dtype=xp.float64, device=device),
                xp.full(shape, 1.5091644275934228, dtype=xp.float64, device=device),
                xp.full(shape, 1.5255981507445384, dtype=xp.float64, device=device),
                xp.full(shape, 1.5422108254079407, dtype=xp.float64, device=device),
                xp.full(shape, 1.559004400237837, dtype=xp.float64, device=device),
                xp.full(shape, 1.5759808451078865, dtype=xp.float64, device=device),
                xp.full(shape, 1.593142151342267, dtype=xp.float64, device=device),
                xp.full(shape, 1.6104903319492543, dtype=xp.float64, device=device),
                xp.full(shape, 1.6280274218573478, dtype=xp.float64, device=device),
                xp.full(shape, 1.645755478153965, dtype=xp.float64, device=device),
                xp.full(shape, 1.6636765803267364, dtype=xp.float64, device=device),
                xp.full(shape, 1.681792830507429, dtype=xp.float64, device=device),
                xp.full(shape, 1.7001063537185235, dtype=xp.float64, device=device),
                xp.full(shape, 1.718619298122478, dtype=xp.float64, device=device),
                xp.full(shape, 1.7373338352737062, dtype=xp.float64, device=device),
                xp.full(shape, 1.7562521603732995, dtype=xp.float64, device=device),
                xp.full(shape, 1.7753764925265212, dtype=xp.float64, device=device),
                xp.full(shape, 1.7947090750031072, dtype=xp.float64, device=device),
                xp.full(shape, 1.8142521755003989, dtype=xp.float64, device=device),
                xp.full(shape, 1.8340080864093424, dtype=xp.float64, device=device),
                xp.full(shape, 1.8539791250833855, dtype=xp.float64, device=device),
                xp.full(shape, 1.8741676341103, dtype=xp.float64, device=device),
                xp.full(shape, 1.8945759815869656, dtype=xp.float64, device=device),
                xp.full(shape, 1.9152065613971474, dtype=xp.float64, device=device),
                xp.full(shape, 1.9360617934922943, dtype=xp.float64, device=device),
                xp.full(shape, 1.9571441241754002, dtype=xp.float64, device=device),
                xp.full(shape, 1.978456026387951, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


def as_special[Shape: tuple[int, ...], Device: _utils.Device](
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
    ux: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ux = (_utils._view_float32_as_uint32(xp, t)) << (
        xp.full(shape, 1, dtype=xp.uint32, device=device)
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
            lambda shape, ux: _utils._cast_bool(
                xp, (ux) >= (xp.full(shape, 4278190080, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            ux=ux,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ux: _utils._cast_bool(
                    xp,
                    (ux) > (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                ux=ux,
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
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, t: _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    xp.astype(
                        (_utils._view_float32_as_uint32(xp, t))
                        >> (xp.full(shape, 31, dtype=xp.uint32, device=device)),
                        xp.uint64,
                    ),
                ),
                out,
                ...,
                shape=shape,
                t=t,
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
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t: _utils._cast_bool(
                xp,
                (_utils._view_float32_as_uint32(xp, t))
                >= (xp.full(shape, 3272933376, dtype=xp.uint32, device=device)),
            ),
            cond_0_1,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond_0_1):
            z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, x: xp.astype(x, xp.float64),
                z,
                ...,
                shape=shape,
                x=x,
            )
            y: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            y = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, z: (
                    (
                        xp.full(
                            shape,
                            1.401298464324817e-45,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                    + (
                        ((z) + (xp.full(shape, 149.0, dtype=xp.float64, device=device)))
                        * (
                            xp.full(
                                shape,
                                7.006492321624085e-46,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                y,
                ...,
                shape=shape,
                z=z,
            )
            y = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, y: _utils._fmax(
                    xp,
                    y,
                    xp.full(
                        shape, 3.503246160812043e-46, dtype=xp.float64, device=device
                    ),
                ),
                y,
                ...,
                shape=shape,
                y=y,
            )
            r: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            r = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, y: xp.astype(y, xp.float32),
                r,
                ...,
                shape=shape,
                y=y,
            )
            out = _utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, r: r, out, ..., shape=shape, r=r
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
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, float("inf"), dtype=xp.float32, device=device),
            out,
            ...,
            shape=shape,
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


def exp2[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    """Correctly-rounded 2^x function for binary32 value."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = exp2_impl(xp, shape, device, x)
    return out


def exp2_impl[Shape: tuple[int, ...], Device: _utils.Device](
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
            lambda shape, t: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float32_as_uint32(xp, t))
                    & (xp.full(shape, 65535, dtype=xp.uint32, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond):
            k: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            k = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, t: xp.astype(
                    (
                        (
                            (_utils._view_float32_as_uint32(xp, t))
                            >> (xp.full(shape, 23, dtype=xp.uint32, device=device))
                        )
                        & (xp.full(shape, 255, dtype=xp.uint32, device=device))
                    )
                    - (xp.full(shape, 127, dtype=xp.uint32, device=device)),
                    xp.int32,
                ),
                k,
                ...,
                shape=shape,
                t=t,
            )
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, k, t: (
                    (
                        (
                            _utils._cast_bool(
                                xp,
                                (k)
                                >= (xp.full(shape, 0, dtype=xp.int32, device=device)),
                            )
                        )
                        & (
                            _utils._cast_bool(
                                xp,
                                (k)
                                < (xp.full(shape, 9, dtype=xp.int32, device=device)),
                            )
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (
                                (_utils._view_float32_as_uint32(xp, t))
                                << (
                                    xp.astype(
                                        (
                                            xp.full(
                                                shape, 9, dtype=xp.int32, device=device
                                            )
                                        )
                                        + (k),
                                        xp.uint32,
                                    )
                                )
                            )
                            == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                        )
                    )
                ),
                cond_0,
                ...,
                shape=shape,
                k=k,
                t=t,
            )
            if xp.any(cond_0):
                msk: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                msk = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, t: (
                        (xp.astype(_utils._view_float32_as_uint32(xp, t), xp.int32))
                        >> (xp.full(shape, 31, dtype=xp.int32, device=device))
                    ),
                    msk,
                    ...,
                    shape=shape,
                    t=t,
                )
                m: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                m = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, t, k: xp.astype(
                        (
                            (
                                (_utils._view_float32_as_uint32(xp, t))
                                & (
                                    xp.full(
                                        shape, 8388607, dtype=xp.uint32, device=device
                                    )
                                )
                            )
                            | (xp.full(shape, 8388608, dtype=xp.uint32, device=device))
                        )
                        >> (
                            xp.astype(
                                (xp.full(shape, 23, dtype=xp.int32, device=device))
                                - (k),
                                xp.uint32,
                            )
                        ),
                        xp.int32,
                    ),
                    m,
                    ...,
                    shape=shape,
                    t=t,
                    k=k,
                )
                m = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, m, msk: (
                        (((m) ^ (msk)) - (msk))
                        + (xp.full(shape, 127, dtype=xp.int32, device=device))
                    ),
                    m,
                    ...,
                    shape=shape,
                    m=m,
                    msk=msk,
                )
                cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, m: (
                        (
                            _utils._cast_bool(
                                xp,
                                (m)
                                > (xp.full(shape, 0, dtype=xp.int32, device=device)),
                            )
                        )
                        & (
                            _utils._cast_bool(
                                xp,
                                (m)
                                < (xp.full(shape, 255, dtype=xp.int32, device=device)),
                            )
                        )
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    m=m,
                )
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, cond_0_1: cond_0_1,
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1=cond_0_1,
                )
                if xp.any(cond_0_1_2):
                    t = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, m: _utils._view_uint32_as_float32(
                            xp,
                            xp.astype(
                                (m)
                                << (xp.full(shape, 23, dtype=xp.int32, device=device)),
                                xp.uint32,
                            ),
                        ),
                        t,
                        ...,
                        shape=shape,
                        m=m,
                    )
                    out = _utils._apply_where_with_out(
                        xp, cond_0_1_2, lambda shape, t: t, out, ..., shape=shape, t=t
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, cond_0_1: ~(cond_0_1),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    cond_0_1=cond_0_1,
                )
                if xp.any(cond_0_1_2_0):
                    cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, m: (
                            (
                                _utils._cast_bool(
                                    xp,
                                    (m)
                                    <= (
                                        xp.full(shape, 0, dtype=xp.int32, device=device)
                                    ),
                                )
                            )
                            & (
                                _utils._cast_bool(
                                    xp,
                                    (m)
                                    > (
                                        xp.full(
                                            shape, -23, dtype=xp.int32, device=device
                                        )
                                    ),
                                )
                            )
                        ),
                        cond_0_1_2_3,
                        ...,
                        shape=shape,
                        m=m,
                    )
                    if xp.any(cond_0_1_2_3):
                        t = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, m: _utils._view_uint32_as_float32(
                                xp,
                                xp.astype(
                                    (xp.full(shape, 1, dtype=xp.int32, device=device))
                                    << (
                                        (
                                            xp.full(
                                                shape, 22, dtype=xp.int32, device=device
                                            )
                                        )
                                        + (m)
                                    ),
                                    xp.uint32,
                                ),
                            ),
                            t,
                            ...,
                            shape=shape,
                            m=m,
                        )
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, t: t,
                            out,
                            ...,
                            shape=shape,
                            t=t,
                        )
                        r_return = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_2_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )

                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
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

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        ux: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        ux = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t: (
                (_utils._view_float32_as_uint32(xp, t))
                << (xp.full(shape, 1, dtype=xp.uint32, device=device))
            ),
            ux,
            ...,
            shape=shape,
            t=t,
        )
        cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ux: (
                (
                    _utils._cast_bool(
                        xp,
                        (ux)
                        >= (xp.full(shape, 2248146944, dtype=xp.uint32, device=device)),
                    )
                )
                | (
                    _utils._cast_bool(
                        xp,
                        (ux)
                        < (xp.full(shape, 1694498816, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            ux=ux,
        )
        if xp.any(cond_0_1_2_3_4):
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, ux: _utils._cast_bool(
                    xp,
                    (ux) < (xp.full(shape, 1694498816, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                ux=ux,
            )
            if xp.any(cond_0_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, x: (
                        (xp.full(shape, 1.0, dtype=xp.float32, device=device)) + (x)
                    ),
                    out,
                    ...,
                    shape=shape,
                    x=x,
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

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, t: (
                    ~(
                        (
                            _utils._cast_bool(
                                xp,
                                (_utils._view_float32_as_uint32(xp, t))
                                >= (
                                    xp.full(
                                        shape,
                                        3271557120,
                                        dtype=xp.uint32,
                                        device=device,
                                    )
                                ),
                            )
                        )
                        & (
                            _utils._cast_bool(
                                xp,
                                (_utils._view_float32_as_uint32(xp, t))
                                < (
                                    xp.full(
                                        shape,
                                        3272933376,
                                        dtype=xp.uint32,
                                        device=device,
                                    )
                                ),
                            )
                        )
                    )
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                t=t,
            )
            if xp.any(cond_0_0_1):
                impure: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                impure = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, x: as_special(xp, shape, device, x),
                    impure,
                    ...,
                    shape=shape,
                    x=x,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, impure: impure,
                    out,
                    ...,
                    shape=shape,
                    impure=impure,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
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
        xd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        xd = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: xp.astype(x, xp.float64),
            xd,
            ...,
            shape=shape,
            x=x,
        )
        h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, xd: (
                (xd)
                - (
                    (
                        (xd)
                        + (
                            xp.full(
                                shape,
                                105553116266496.0,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                    - (
                        xp.full(
                            shape, 105553116266496.0, dtype=xp.float64, device=device
                        )
                    )
                )
            ),
            h,
            ...,
            shape=shape,
            xd=xd,
        )
        h2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h2 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, h: (h) * (h), h2, ..., shape=shape, h=h
        )
        u: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        u = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: (
                (x) + (xp.full(shape, 196608.0, dtype=xp.float32, device=device))
            ),
            u,
            ...,
            shape=shape,
            x=x,
        )
        sv: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        sv = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, u: _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut_0),
                xp.astype(
                    (_utils._view_float32_as_uint32(xp, u))
                    & (xp.full(shape, 63, dtype=xp.uint32, device=device)),
                    xp.uint64,
                ),
            ),
            sv,
            ...,
            shape=shape,
            u=u,
        )
        sv = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, sv, u: _utils._view_uint64_as_float64(
                xp,
                (_utils._view_float64_as_uint64(xp, sv))
                + (
                    (
                        xp.astype(
                            (_utils._view_float32_as_uint32(xp, u))
                            >> (xp.full(shape, 6, dtype=xp.uint32, device=device)),
                            xp.uint64,
                        )
                    )
                    << (xp.full(shape, 52, dtype=xp.uint64, device=device))
                ),
            ),
            sv,
            ...,
            shape=shape,
            sv=sv,
            u=u,
        )
        r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, sv, h, h2: (
                (sv)
                * (
                    (
                        (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                        + (
                            (h)
                            * (
                                xp.full(
                                    shape,
                                    0.6931471805202393,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    )
                    + (
                        (h2)
                        * (
                            (
                                xp.full(
                                    shape,
                                    0.2402288551437867,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (h)
                                * (
                                    xp.full(
                                        shape,
                                        0.05550459682799693,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                    )
                )
            ),
            r,
            ...,
            shape=shape,
            sv=sv,
            h=h,
            h2=h2,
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
            lambda shape, r: xp.astype(
                (r)
                - (
                    (r)
                    * (
                        xp.full(
                            shape,
                            1.4438228390645236e-10,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
                xp.float32,
            ),
            lb,
            ...,
            shape=shape,
            r=r,
        )
        cond_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ub, lb: _utils._cast_bool(xp, (ub) != (lb)),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            ub=ub,
            lb=lb,
        )
        if xp.any(cond_0_1_2_3_4_5):
            cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, ux: _utils._cast_bool(
                    xp,
                    (ux)
                    <= (xp.full(shape, 2045203054, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                ux=ux,
            )
            if xp.any(cond_0_0_1_2):
                cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, t: _utils._cast_bool(
                        xp,
                        (_utils._view_float32_as_uint32(xp, t))
                        == (xp.full(shape, 994221367, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    t=t,
                )
                if xp.any(cond_0_1_0):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape: xp.full(
                            shape, 1.0020605, dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_0,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, t: _utils._cast_bool(
                        xp,
                        (_utils._view_float32_as_uint32(xp, t))
                        == (xp.full(shape, 3170085175, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    t=t,
                )
                if xp.any(cond_0_1_0_1):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda shape: xp.full(
                            shape, 0.9795943, dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, t: _utils._cast_bool(
                        xp,
                        (_utils._view_float32_as_uint32(xp, t))
                        == (xp.full(shape, 3100889126, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_0_1_2,
                    ...,
                    shape=shape,
                    t=t,
                )
                if xp.any(cond_0_1_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda shape: xp.full(
                            shape, 0.99992996, dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            r = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, sv, h, h2: (
                    (sv)
                    + (
                        ((sv) * (h))
                        * (
                            (
                                (
                                    xp.full(
                                        shape,
                                        0.6931471805599453,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (h)
                                    * (
                                        xp.full(
                                            shape,
                                            0.24022650695910072,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                            + (
                                (h2)
                                * (
                                    (
                                        (
                                            xp.full(
                                                shape,
                                                0.05550410866402609,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (h)
                                            * (
                                                xp.full(
                                                    shape,
                                                    0.009618129107500536,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                    + (
                                        (h2)
                                        * (
                                            (
                                                xp.full(
                                                    shape,
                                                    0.001333362331326638,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (h)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        0.00015403602972146417,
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
                r,
                ...,
                shape=shape,
                sv=sv,
                h=h,
                h2=h2,
            )
            ub = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r: xp.astype(r, xp.float32),
                ub,
                ...,
                shape=shape,
                r=r,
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
