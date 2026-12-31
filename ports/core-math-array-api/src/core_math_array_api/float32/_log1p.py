# Correctly-rounded biased argument natural logarithm function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/aa7673af82c86099079846d8b76e3fe9d2f8a58c/src/binary32/log1p/log1pf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["log1p"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[64]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0.9846153259277344, dtype=xp.float64, device=device),
                xp.full(shape, 0.9552239179611206, dtype=xp.float64, device=device),
                xp.full(shape, 0.9275362491607666, dtype=xp.float64, device=device),
                xp.full(shape, 0.9014084339141846, dtype=xp.float64, device=device),
                xp.full(shape, 0.8767123222351074, dtype=xp.float64, device=device),
                xp.full(shape, 0.8533333539962769, dtype=xp.float64, device=device),
                xp.full(shape, 0.8311688899993896, dtype=xp.float64, device=device),
                xp.full(shape, 0.810126543045044, dtype=xp.float64, device=device),
                xp.full(shape, 0.790123462677002, dtype=xp.float64, device=device),
                xp.full(shape, 0.7710843086242676, dtype=xp.float64, device=device),
                xp.full(shape, 0.7529411315917969, dtype=xp.float64, device=device),
                xp.full(shape, 0.7356321811676025, dtype=xp.float64, device=device),
                xp.full(shape, 0.719101071357727, dtype=xp.float64, device=device),
                xp.full(shape, 0.7032966613769531, dtype=xp.float64, device=device),
                xp.full(shape, 0.6881721019744873, dtype=xp.float64, device=device),
                xp.full(shape, 0.6736842393875122, dtype=xp.float64, device=device),
                xp.full(shape, 0.6597938537597656, dtype=xp.float64, device=device),
                xp.full(shape, 0.6464647054672241, dtype=xp.float64, device=device),
                xp.full(shape, 0.6336634159088135, dtype=xp.float64, device=device),
                xp.full(shape, 0.6213592290878296, dtype=xp.float64, device=device),
                xp.full(shape, 0.6095237731933594, dtype=xp.float64, device=device),
                xp.full(shape, 0.5981308221817017, dtype=xp.float64, device=device),
                xp.full(shape, 0.5871559381484985, dtype=xp.float64, device=device),
                xp.full(shape, 0.5765765905380249, dtype=xp.float64, device=device),
                xp.full(shape, 0.5663716793060303, dtype=xp.float64, device=device),
                xp.full(shape, 0.5565217733383179, dtype=xp.float64, device=device),
                xp.full(shape, 0.5470085144042969, dtype=xp.float64, device=device),
                xp.full(shape, 0.5378150939941406, dtype=xp.float64, device=device),
                xp.full(shape, 0.5289256572723389, dtype=xp.float64, device=device),
                xp.full(shape, 0.5203251838684082, dtype=xp.float64, device=device),
                xp.full(shape, 0.5119999647140503, dtype=xp.float64, device=device),
                xp.full(shape, 0.5039370059967041, dtype=xp.float64, device=device),
                xp.full(shape, 0.015504246151250851, dtype=xp.float64, device=device),
                xp.full(shape, 0.04580949692638588, dtype=xp.float64, device=device),
                xp.full(shape, 0.07522340262177525, dtype=xp.float64, device=device),
                xp.full(shape, 0.10379681231873428, dtype=xp.float64, device=device),
                xp.full(shape, 0.13157636524993893, dtype=xp.float64, device=device),
                xp.full(shape, 0.15860500597289098, dtype=xp.float64, device=device),
                xp.full(shape, 0.18492226772413786, dtype=xp.float64, device=device),
                xp.full(shape, 0.21056481754676373, dtype=xp.float64, device=device),
                xp.full(shape, 0.2355660638728254, dtype=xp.float64, device=device),
                xp.full(shape, 0.2599575617004688, dtype=xp.float64, device=device),
                xp.full(shape, 0.2837682327459302, dtype=xp.float64, device=device),
                xp.full(shape, 0.3070250390308412, dtype=xp.float64, device=device),
                xp.full(shape, 0.3297533590262705, dtype=xp.float64, device=device),
                xp.full(shape, 0.3519764827724638, dtype=xp.float64, device=device),
                xp.full(shape, 0.37371632412254996, dtype=xp.float64, device=device),
                xp.full(shape, 0.3949937654106705, dtype=xp.float64, device=device),
                xp.full(shape, 0.41582783554970704, dtype=xp.float64, device=device),
                xp.full(shape, 0.43623667551594897, dtype=xp.float64, device=device),
                xp.full(shape, 0.45623735526113346, dtype=xp.float64, device=device),
                xp.full(shape, 0.4758458955673773, dtype=xp.float64, device=device),
                xp.full(shape, 0.4950773264131371, dtype=xp.float64, device=device),
                xp.full(shape, 0.5139457827778414, dtype=xp.float64, device=device),
                xp.full(shape, 0.5324648417209502, dtype=xp.float64, device=device),
                xp.full(shape, 0.5506470937489146, dtype=xp.float64, device=device),
                xp.full(shape, 0.5685047390885981, dtype=xp.float64, device=device),
                xp.full(shape, 0.5860489835469292, dtype=xp.float64, device=device),
                xp.full(shape, 0.6032909110533698, dtype=xp.float64, device=device),
                xp.full(shape, 0.6202404693671432, dtype=xp.float64, device=device),
                xp.full(shape, 0.6369073914671951, dtype=xp.float64, device=device),
                xp.full(shape, 0.6533013092762884, dtype=xp.float64, device=device),
                xp.full(shape, 0.6694307228711411, dtype=xp.float64, device=device),
                xp.full(shape, 0.6853040068348488, dtype=xp.float64, device=device),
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
                (_utils._view_float32_as_uint32(xp, t))
                == (xp.full(shape, 3212836864, dtype=xp.uint32, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond):
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(
                    shape, float("-inf"), dtype=xp.float32, device=device
                ),
                out,
                ...,
                shape=shape,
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
            lambda shape, t: _utils._cast_bool(
                xp,
                (_utils._view_float32_as_uint32(xp, t))
                == (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
            ),
            cond_0,
            ...,
            shape=shape,
            t=t,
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
        ax: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        ax = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t: (
                (_utils._view_float32_as_uint32(xp, t))
                << (xp.full(shape, 1, dtype=xp.uint32, device=device))
            ),
            ax,
            ...,
            shape=shape,
            t=t,
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils._cast_bool(
                xp, (ax) > (xp.full(shape, 4278190080, dtype=xp.uint32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0_1):
            out = _utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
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
            lambda shape: xp.full(shape, float("nan"), dtype=xp.float32, device=device),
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


def log1p[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    """Correctly-rounded biased argument natural logarithm function for binary32 value."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = log1p_impl(xp, shape, device, x)
    return out


def log1p_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = xp.astype(x, xp.float64)
    t: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = x
    ux: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ux = _utils._view_float32_as_uint32(xp, t)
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
                xp, (ux) >= (xp.full(shape, 3212836864, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            ux=ux,
        )
        if xp.any(cond):
            impure: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            impure = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: as_special(xp, shape, device, x),
                impure,
                ...,
                shape=shape,
                x=x,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, impure: impure,
                out,
                ...,
                shape=shape,
                impure=impure,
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
        ax: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        ax = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ux: (
                (ux) & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
            ),
            ax,
            ...,
            shape=shape,
            ux=ux,
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils._cast_bool(
                xp, (ax) >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device))
            ),
            cond_0,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0):
            impure_0: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            impure_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x: as_special(xp, shape, device, x),
                impure_0,
                ...,
                shape=shape,
                x=x,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0: impure_0,
                out,
                ...,
                shape=shape,
                impure_0=impure_0,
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
            lambda shape, ax: _utils._cast_bool(
                xp, (ax) < (xp.full(shape, 1015545856, dtype=xp.uint32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            ax=ax,
        )
        cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1: cond_0_1,
            cond_0_0,
            ...,
            shape=shape,
            cond_0_1=cond_0_1,
        )
        if xp.any(cond_0_0):
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax) < (xp.full(shape, 855638016, dtype=xp.uint32, device=device)),
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1_0):
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, ax: _utils._cast_bool(
                        xp, (ax) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                if xp.any(cond_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp, cond_0_1_2, lambda shape, x: x, out, ..., shape=shape, x=x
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

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                res: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                res = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x: _utils.mul_add_float32(xp, x, -(x), x),
                    res,
                    ...,
                    shape=shape,
                    x=x,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, res: res,
                    out,
                    ...,
                    shape=shape,
                    res=res,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                )

            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            z2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z2 = _utils._apply_where_with_out(
                xp, cond_0_0, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
            )
            z4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z4 = _utils._apply_where_with_out(
                xp, cond_0_0, lambda shape, z2: (z2) * (z2), z4, ..., shape=shape, z2=z2
            )
            f: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            f = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, z2, z, z4: (
                    (z2)
                    * (
                        (
                            (
                                (xp.full(shape, -0.5, dtype=xp.float64, device=device))
                                + (
                                    (z)
                                    * (
                                        xp.full(
                                            shape,
                                            0.333333333333704,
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
                                            -0.2500000000005929,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (z)
                                        * (
                                            xp.full(
                                                shape,
                                                0.1999999921853749,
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
                                    xp.full(
                                        shape,
                                        -0.16666665744658113,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z)
                                    * (
                                        (
                                            xp.full(
                                                shape,
                                                0.1429098594542405,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z)
                                            * (
                                                xp.full(
                                                    shape,
                                                    -0.125052714602758,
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
                ),
                f,
                ...,
                shape=shape,
                z2=z2,
                z=z,
                z4=z4,
            )
            r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            r = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, z, f: (z) + (f),
                r,
                ...,
                shape=shape,
                z=z,
                f=f,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r: _utils._cast_bool(
                    xp,
                    (
                        (_utils._view_float64_as_uint64(xp, r))
                        & (xp.full(shape, 268435455, dtype=xp.uint64, device=device))
                    )
                    == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_1_0_1,
                ...,
                shape=shape,
                r=r,
            )
            if xp.any(cond_0_1_0_1):
                r = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r, f, z: (
                        (r)
                        + (
                            (xp.full(shape, 16384.0, dtype=xp.float64, device=device))
                            * ((f) + ((z) - (r)))
                        )
                    ),
                    r,
                    ...,
                    shape=shape,
                    r=r,
                    f=f,
                    z=z,
                )

            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r: xp.astype(r, xp.float32),
                out,
                ...,
                shape=shape,
                r=r,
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

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1: ~(cond_0_1),
            cond_0_0_1,
            ...,
            shape=shape,
            cond_0_1=cond_0_1,
        )
        if xp.any(cond_0_0_1):
            tp: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            tp = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, z: (
                    (z) + (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                ),
                tp,
                ...,
                shape=shape,
                z=z,
            )
            e: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            e = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, tp: xp.astype(
                    (
                        (_utils._view_float64_as_uint64(xp, tp))
                        >> (xp.full(shape, 52, dtype=xp.uint64, device=device))
                    )
                    - (xp.full(shape, 1023, dtype=xp.uint64, device=device)),
                    xp.int32,
                ),
                e,
                ...,
                shape=shape,
                tp=tp,
            )
            m52: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                shape, dtype=xp.uint64, device=device
            )
            m52 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, tp: (
                    (_utils._view_float64_as_uint64(xp, tp))
                    & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device))
                ),
                m52,
                ...,
                shape=shape,
                tp=tp,
            )
            j: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
                shape, dtype=xp.uint32, device=device
            )
            j = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, tp: xp.astype(
                    (
                        (_utils._view_float64_as_uint64(xp, tp))
                        >> (xp.full(shape, 47, dtype=xp.uint64, device=device))
                    )
                    & (xp.full(shape, 31, dtype=xp.uint64, device=device)),
                    xp.uint32,
                ),
                j,
                ...,
                shape=shape,
                tp=tp,
            )
            xd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            xd = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, m52: _utils._view_uint64_as_float64(
                    xp,
                    (m52)
                    | (
                        xp.full(
                            shape, 4607182418800017408, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                xd,
                ...,
                shape=shape,
                m52=m52,
            )
            z = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, xd, j: (
                    (
                        (xd)
                        * (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                xp.astype(j, xp.uint64),
                            )
                        )
                    )
                    - (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                ),
                z,
                ...,
                shape=shape,
                xd=xd,
                j=j,
            )
            z2_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z2_0 = _utils._apply_where_with_out(
                xp, cond_0_0_1, lambda shape, z: (z) * (z), z2_0, ..., shape=shape, z=z
            )
            r_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            r_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, e, j, z, z2_0: (
                    (
                        (
                            (
                                xp.full(
                                    shape,
                                    0.6931471805599453,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (xp.astype(e, xp.float64))
                        )
                        + (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 32, dtype=xp.uint64, device=device))
                                + (xp.astype(j, xp.uint64)),
                            )
                        )
                    )
                    + (
                        (z)
                        * (
                            (
                                (
                                    xp.full(
                                        shape,
                                        0.9999999964978914,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z)
                                    * (
                                        xp.full(
                                            shape,
                                            -0.49999999241150506,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                            + (
                                (z2_0)
                                * (
                                    (
                                        xp.full(
                                            shape,
                                            0.33339251544971726,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (z)
                                        * (
                                            xp.full(
                                                shape,
                                                -0.2500690494115668,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    )
                ),
                r_0,
                ...,
                shape=shape,
                e=e,
                j=j,
                z=z,
                z2_0=z2_0,
            )
            ub: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            ub = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_0: xp.astype(r_0, xp.float32),
                ub,
                ...,
                shape=shape,
                r_0=r_0,
            )
            lb: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            lb = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_0: xp.astype(
                    (r_0)
                    - (xp.full(shape, 2.1555e-11, dtype=xp.float64, device=device)),
                    xp.float32,
                ),
                lb,
                ...,
                shape=shape,
                r_0=r_0,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, ub, lb: _utils._cast_bool(xp, (ub) != (lb)),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                ub=ub,
                lb=lb,
            )
            if xp.any(cond_0_1_0_1_2):
                z4_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                z4_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, z2_0: (z2_0) * (z2_0),
                    z4_0,
                    ...,
                    shape=shape,
                    z2_0=z2_0,
                )
                f_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                f_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, z2_0, z, z4_0: (
                        (z2_0)
                        * (
                            (
                                (
                                    (
                                        xp.full(
                                            shape, -0.5, dtype=xp.float64, device=device
                                        )
                                    )
                                    + (
                                        (z)
                                        * (
                                            xp.full(
                                                shape,
                                                0.333333333333704,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                                + (
                                    (z2_0)
                                    * (
                                        (
                                            xp.full(
                                                shape,
                                                -0.2500000000005929,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z)
                                            * (
                                                xp.full(
                                                    shape,
                                                    0.1999999921853749,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                )
                            )
                            + (
                                (z4_0)
                                * (
                                    (
                                        xp.full(
                                            shape,
                                            -0.16666665744658113,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (z)
                                        * (
                                            (
                                                xp.full(
                                                    shape,
                                                    0.1429098594542405,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (z)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        -0.125052714602758,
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
                    ),
                    f_0,
                    ...,
                    shape=shape,
                    z2_0=z2_0,
                    z=z,
                    z4_0=z4_0,
                )
                lj: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                lj = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, j: (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 32, dtype=xp.uint64, device=device))
                                + (xp.astype(j, xp.uint64)),
                            )
                        )
                        - (
                            xp.full(
                                shape,
                                1.063904520037795e-11,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    ),
                    lj,
                    ...,
                    shape=shape,
                    j=j,
                )
                Lh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                Lh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, e: (
                        (
                            xp.full(
                                shape,
                                0.693145751953125,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (xp.astype(e, xp.float64))
                    ),
                    Lh,
                    ...,
                    shape=shape,
                    e=e,
                )
                Ll: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                Ll = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, e: (
                        (
                            xp.full(
                                shape,
                                1.4286068203094173e-6,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (xp.astype(e, xp.float64))
                    ),
                    Ll,
                    ...,
                    shape=shape,
                    e=e,
                )
                Ll = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, Ll, z: (Ll) + (z),
                    Ll,
                    ...,
                    shape=shape,
                    Ll=Ll,
                    z=z,
                )
                rh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                rh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, Lh, lj: (Lh) + (lj),
                    rh,
                    ...,
                    shape=shape,
                    Lh=Lh,
                    lj=lj,
                )
                rl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                rl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, Lh, rh, lj, Ll, f_0: (
                        (((Lh) - (rh)) + (lj)) + ((Ll) + (f_0))
                    ),
                    rl,
                    ...,
                    shape=shape,
                    Lh=Lh,
                    rh=rh,
                    lj=lj,
                    Ll=Ll,
                    f_0=f_0,
                )
                fh: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                fh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, rh, rl: xp.astype((rh) + (rl), xp.float32),
                    fh,
                    ...,
                    shape=shape,
                    rh=rh,
                    rl=rl,
                )
                Fl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                Fl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, rh, fh, rl: (
                        ((rh) - (xp.astype(fh, xp.float64))) + (rl)
                    ),
                    Fl,
                    ...,
                    shape=shape,
                    rh=rh,
                    fh=fh,
                    rl=rl,
                )
                fl: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                fl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, Fl: xp.astype(Fl, xp.float32),
                    fl,
                    ...,
                    shape=shape,
                    Fl=Fl,
                )
                tfl: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                tfl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, fl: (
                        (fl) * (xp.full(shape, 2.0, dtype=xp.float32, device=device))
                    ),
                    tfl,
                    ...,
                    shape=shape,
                    fl=fl,
                )
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, fh, tfl: _utils._cast_bool(
                        xp, (((fh) + (tfl)) - (fh)) == (tfl)
                    ),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    fh=fh,
                    tfl=tfl,
                )
                if xp.any(cond_0_1_2_0):
                    fl = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, fl, Fl: (
                            (fl)
                            + (
                                (
                                    xp.copysign(
                                        xp.full(
                                            shape, 0.5, dtype=xp.float32, device=device
                                        ),
                                        xp.astype(
                                            (Fl) - (xp.astype(fl, xp.float64)),
                                            xp.float32,
                                        ),
                                    )
                                )
                                * (xp.abs(fl))
                            )
                        ),
                        fl,
                        ...,
                        shape=shape,
                        fl=fl,
                        Fl=Fl,
                    )

                cond_0_1_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                ub = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, fh, fl: (fh) + (fl),
                    ub,
                    ...,
                    shape=shape,
                    fh=fh,
                    fl=fl,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp, cond_0_0_1, lambda shape, ub: ub, out, ..., shape=shape, ub=ub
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

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )

    return out
