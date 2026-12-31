# Correctly-rounded logarithm of the absolute value of the gamma function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/lgamma/lgammaf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["lgamma"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[63]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.9411764705882353, dtype=xp.float64, device=device),
                xp.full(shape, 0.8888888888888888, dtype=xp.float64, device=device),
                xp.full(shape, 0.8421052631578947, dtype=xp.float64, device=device),
                xp.full(shape, 0.8, dtype=xp.float64, device=device),
                xp.full(shape, 0.7619047619047619, dtype=xp.float64, device=device),
                xp.full(shape, 0.7272727272727273, dtype=xp.float64, device=device),
                xp.full(shape, 0.6956521739130435, dtype=xp.float64, device=device),
                xp.full(shape, 0.6666666666666666, dtype=xp.float64, device=device),
                xp.full(shape, 0.64, dtype=xp.float64, device=device),
                xp.full(shape, 0.6153846153846154, dtype=xp.float64, device=device),
                xp.full(shape, 0.5925925925925926, dtype=xp.float64, device=device),
                xp.full(shape, 0.5714285714285714, dtype=xp.float64, device=device),
                xp.full(shape, 0.5517241379310345, dtype=xp.float64, device=device),
                xp.full(shape, 0.5333333333333333, dtype=xp.float64, device=device),
                xp.full(shape, 0.5161290322580645, dtype=xp.float64, device=device),
                xp.full(shape, 9.372730068330667e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.06062462181643487, dtype=xp.float64, device=device),
                xp.full(shape, 0.11778303565638353, dtype=xp.float64, device=device),
                xp.full(shape, 0.17185025692665928, dtype=xp.float64, device=device),
                xp.full(shape, 0.2231435513142097, dtype=xp.float64, device=device),
                xp.full(shape, 0.2719337154836418, dtype=xp.float64, device=device),
                xp.full(shape, 0.3184537311185346, dtype=xp.float64, device=device),
                xp.full(shape, 0.3629054936893685, dtype=xp.float64, device=device),
                xp.full(shape, 0.40546510810816444, dtype=xp.float64, device=device),
                xp.full(shape, 0.4462871026284195, dtype=xp.float64, device=device),
                xp.full(shape, 0.48550781578170077, dtype=xp.float64, device=device),
                xp.full(shape, 0.5232481437645479, dtype=xp.float64, device=device),
                xp.full(shape, 0.5596157879354228, dtype=xp.float64, device=device),
                xp.full(shape, 0.5947071077466928, dtype=xp.float64, device=device),
                xp.full(shape, 0.6286086594223742, dtype=xp.float64, device=device),
                xp.full(shape, 0.661398482245365, dtype=xp.float64, device=device),
                xp.full(shape, -21.02242974712385, dtype=xp.float64, device=device),
                xp.full(shape, -5.2778355372066486, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000000000070894, dtype=xp.float64, device=device),
                xp.full(shape, -2.5841418677193797, dtype=xp.float64, device=device),
                xp.full(shape, -1.6593264187887429, dtype=xp.float64, device=device),
                xp.full(shape, -1.291958597504499, dtype=xp.float64, device=device),
                xp.full(shape, -1.1075438471412518, dtype=xp.float64, device=device),
                xp.full(shape, -1.0223486918257203, dtype=xp.float64, device=device),
                xp.full(shape, -41.71231062445876, dtype=xp.float64, device=device),
                xp.full(shape, -8.19318858118602, dtype=xp.float64, device=device),
                xp.full(shape, -3.5633472115484848, dtype=xp.float64, device=device),
                xp.full(shape, -2.1293437187570254, dtype=xp.float64, device=device),
                xp.full(shape, -1.491491016168074, dtype=xp.float64, device=device),
                xp.full(shape, -1.2138533890414456, dtype=xp.float64, device=device),
                xp.full(shape, -1.0760801136819742, dtype=xp.float64, device=device),
                xp.full(shape, -1.0134457501866234, dtype=xp.float64, device=device),
                xp.full(shape, -44.80915068895768, dtype=xp.float64, device=device),
                xp.full(shape, -9.412835290371454, dtype=xp.float64, device=device),
                xp.full(shape, -3.443662014713007, dtype=xp.float64, device=device),
                xp.full(shape, -1.4777007076373339, dtype=xp.float64, device=device),
                xp.full(shape, -0.6141091163391442, dtype=xp.float64, device=device),
                xp.full(shape, -0.23157674609865453, dtype=xp.float64, device=device),
                xp.full(shape, -0.048874810545154704, dtype=xp.float64, device=device),
                xp.full(shape, -82.27591560063709, dtype=xp.float64, device=device),
                xp.full(shape, -14.56281571764002, dtype=xp.float64, device=device),
                xp.full(shape, -5.201990312146981, dtype=xp.float64, device=device),
                xp.full(shape, -2.293271883973741, dtype=xp.float64, device=device),
                xp.full(shape, -1.0742628098109357, dtype=xp.float64, device=device),
                xp.full(shape, -0.44083977020065385, dtype=xp.float64, device=device),
                xp.full(shape, -0.15523770855500355, dtype=xp.float64, device=device),
                xp.full(shape, -0.027342864372157546, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


def as_r7[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    c: _utils.ShapedArray[Shape, Device, _utils.usize],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    out = (
        (
            ((x) - (_utils._index_array(xp, _utils.Constant.eval(xp, device, clut), c)))
            * (
                (x)
                - (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c) + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    )
                )
            )
        )
        * (
            (
                (x)
                - (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c) + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                    )
                )
            )
            * (
                (x)
                - (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c) + (xp.full(shape, 3, dtype=xp.uint64, device=device)),
                    )
                )
            )
        )
    ) * (
        (
            (
                (x)
                - (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c) + (xp.full(shape, 4, dtype=xp.uint64, device=device)),
                    )
                )
            )
            * (
                (x)
                - (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c) + (xp.full(shape, 5, dtype=xp.uint64, device=device)),
                    )
                )
            )
        )
        * (
            (x)
            - (
                _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (c) + (xp.full(shape, 6, dtype=xp.uint64, device=device)),
                )
            )
        )
    )
    return out
    return out


def as_r8[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    c: _utils.ShapedArray[Shape, Device, _utils.usize],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    out = (
        (
            ((x) - (_utils._index_array(xp, _utils.Constant.eval(xp, device, clut), c)))
            * (
                (x)
                - (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c) + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    )
                )
            )
        )
        * (
            (
                (x)
                - (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c) + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                    )
                )
            )
            * (
                (x)
                - (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c) + (xp.full(shape, 3, dtype=xp.uint64, device=device)),
                    )
                )
            )
        )
    ) * (
        (
            (
                (x)
                - (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c) + (xp.full(shape, 4, dtype=xp.uint64, device=device)),
                    )
                )
            )
            * (
                (x)
                - (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c) + (xp.full(shape, 5, dtype=xp.uint64, device=device)),
                    )
                )
            )
        )
        * (
            (
                (x)
                - (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c) + (xp.full(shape, 6, dtype=xp.uint64, device=device)),
                    )
                )
            )
            * (
                (x)
                - (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c) + (xp.full(shape, 7, dtype=xp.uint64, device=device)),
                    )
                )
            )
        )
    )
    return out
    return out


def as_sinpi[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x = (x) - (xp.full(shape, 0.5, dtype=xp.float64, device=device))
    x2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x2 = (x) * (x)
    x4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x4 = (x2) * (x2)
    x8: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x8 = (x4) * (x4)
    out = ((xp.full(shape, 0.25, dtype=xp.float64, device=device)) - (x2)) * (
        (
            (
                (xp.full(shape, 4.0, dtype=xp.float64, device=device))
                + (
                    (x2)
                    * (
                        xp.full(
                            shape, -3.7392088021786822, dtype=xp.float64, device=device
                        )
                    )
                )
            )
            + (
                (x4)
                * (
                    (
                        xp.full(
                            shape, 1.2780132969493234, dtype=xp.float64, device=device
                        )
                    )
                    + (
                        (x2)
                        * (
                            xp.full(
                                shape,
                                -0.22899788751887007,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                )
            )
        )
        + (
            (x8)
            * (
                (
                    (
                        xp.full(
                            shape, 0.025330969591019943, dtype=xp.float64, device=device
                        )
                    )
                    + (
                        (x2)
                        * (
                            xp.full(
                                shape,
                                -0.0019036696909283705,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                )
                + (
                    (x4)
                    * (
                        (
                            xp.full(
                                shape,
                                0.00010351520901665411,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (x2)
                            * (
                                xp.full(
                                    shape,
                                    -4.131827870010798e-6,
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
    return out
    return out


def as_ln[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = x
    e: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    e = xp.astype(
        (
            (_utils._view_float64_as_uint64(xp, t))
            >> (xp.full(shape, 52, dtype=xp.uint64, device=device))
        )
        - (xp.full(shape, 1023, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = xp.astype(
        (
            (_utils._view_float64_as_uint64(xp, t))
            >> (xp.full(shape, 48, dtype=xp.uint64, device=device))
        )
        & (xp.full(shape, 15, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    t = _utils._view_uint64_as_float64(
        xp,
        (
            (_utils._view_float64_as_uint64(xp, t))
            & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device))
        )
        | (xp.full(shape, 4607182418800017408, dtype=xp.uint64, device=device)),
    )
    z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = (
        (
            _utils._index_array(
                xp, _utils.Constant.eval(xp, device, clut), xp.astype(i, xp.uint64)
            )
        )
        * (t)
    ) - (xp.full(shape, 1.0, dtype=xp.float64, device=device))
    z2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z2 = (z) * (z)
    z4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z4 = (z2) * (z2)
    out = (
        (
            (xp.astype(e, xp.float64))
            * (xp.full(shape, 0.6931471805599453, dtype=xp.float64, device=device))
        )
        + (
            _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut),
                (xp.full(shape, 16, dtype=xp.uint64, device=device))
                + (xp.astype(i, xp.uint64)),
            )
        )
    ) + (
        (z)
        * (
            (
                (
                    (
                        xp.full(
                            shape, 0.9999999999999756, dtype=xp.float64, device=device
                        )
                    )
                    + (
                        (z)
                        * (
                            xp.full(
                                shape,
                                -0.4999999999895039,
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
                                0.33333333159684553,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (z)
                            * (
                                xp.full(
                                    shape,
                                    -0.2499998558809608,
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
                                0.19999326364239384,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (z)
                            * (
                                xp.full(
                                    shape,
                                    -0.16648082067582767,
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
                                    0.13983949497072432,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (z)
                                * (
                                    xp.full(
                                        shape,
                                        -0.09792103500684109,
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
    return out
    return out


def lgamma[Shape: tuple[int, ...], Device: _utils.Device](
    xf16: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> tuple[
    _utils.ShapedArray[Shape, Device, _utils.float16],
    _utils.ShapedArray[Shape, Device, _utils.int32],
]:
    """Correctly-rounded logarithm of the absolute value of the gamma function for binary16 value."""
    xp = _utils.array_namespace(xf16)
    (xf16,) = xp.broadcast_arrays(xf16)
    shape = xf16.shape
    device = xf16.device
    signgam = [xp.zeros(shape, dtype=xp.int32, device=device)]
    out = lgamma_impl(xp, shape, device, xf16, signgam)
    return out, signgam[0]


def lgamma_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xf16: _utils.ShapedArray[Shape, Device, _utils.float16],
    signgam: list[_utils.ShapedArray[Shape, Device, _utils.int32]],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    xf16 = _utils._copy_array(xp, xf16)
    out: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
        shape, dtype=_utils._float16(xp), device=device
    )
    x: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    x = xp.astype(xf16, xp.float32)
    fx: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    fx = xp.astype(xp.floor(xp.astype(x, xp.float64)), xp.float32)
    ax: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ax = xp.abs(x)
    t: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    t = ax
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
                >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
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
                signgam[0] = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, 1, dtype=xp.int32, device=device),
                    signgam[0],
                    ...,
                    shape=shape,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(
                        shape, float("inf"), dtype=_utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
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
                lambda shape, x: xp.astype((x) + (x), _utils._float16(xp)),
                out,
                ...,
                shape=shape,
                x=x,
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
            lambda shape, fx, x: _utils._cast_bool(xp, (fx) == (x)),
            cond_0_1,
            ...,
            shape=shape,
            fx=fx,
            x=x,
        )
        if xp.any(cond_0_1):
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, x: _utils._cast_bool(
                    xp, (x) <= (xp.full(shape, 0.0, dtype=xp.float32, device=device))
                ),
                cond_0_0,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0_0):
                t = _utils._apply_where_with_out(
                    xp, cond_0_0, lambda shape, x: x, t, ..., shape=shape, x=x
                )
                cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, t: _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float32_as_uint32(xp, t))
                            << (xp.full(shape, 1, dtype=xp.uint32, device=device))
                        )
                        == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    t=t,
                )
                if xp.any(cond_0_1_0):
                    signgam[0] = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, t: xp.astype(
                            (xp.full(shape, 1, dtype=xp.uint32, device=device))
                            - (
                                (xp.full(shape, 2, dtype=xp.uint32, device=device))
                                * (
                                    (_utils._view_float32_as_uint32(xp, t))
                                    >> (
                                        xp.full(
                                            shape, 31, dtype=xp.uint32, device=device
                                        )
                                    )
                                )
                            ),
                            xp.int32,
                        ),
                        signgam[0],
                        ...,
                        shape=shape,
                        t=t,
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
                    lambda shape: xp.full(
                        shape, float("inf"), dtype=_utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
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
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, x: (
                    (
                        _utils._cast_bool(
                            xp,
                            (x)
                            == (xp.full(shape, 1.0, dtype=xp.float32, device=device)),
                        )
                    )
                    | (
                        _utils._cast_bool(
                            xp,
                            (x)
                            == (xp.full(shape, 2.0, dtype=xp.float32, device=device)),
                        )
                    )
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0_0_1):
                signgam[0] = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, 1, dtype=xp.int32, device=device),
                    signgam[0],
                    ...,
                    shape=shape,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(
                        shape, 0.0, dtype=_utils._float16(xp), device=device
                    ),
                    out,
                    ...,
                    shape=shape,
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
        s: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        s = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: xp.astype(x, xp.float64),
            s,
            ...,
            shape=shape,
            x=x,
        )
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, fx: _utils._cast_bool(
                xp, (fx) >= (xp.full(shape, 0.0, dtype=xp.float32, device=device))
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            fx=fx,
        )
        cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: cond_0_1_2,
            cond_0_0_1_2,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1_2):
            signgam[0] = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape: xp.full(shape, 1, dtype=xp.int32, device=device),
                signgam[0],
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
        cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2: ~(cond_0_1_2),
            cond_0_0_1_2_3,
            ...,
            shape=shape,
            cond_0_1_2=cond_0_1_2,
        )
        if xp.any(cond_0_0_1_2_3):
            signgam[0] = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, fx: (
                    (xp.full(shape, 1, dtype=xp.int32, device=device))
                    - (
                        (
                            (xp.astype(fx, xp.int32))
                            & (xp.full(shape, 1, dtype=xp.int32, device=device))
                        )
                        << (xp.full(shape, 1, dtype=xp.int32, device=device))
                    )
                ),
                signgam[0],
                ...,
                shape=shape,
                fx=fx,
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
        z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: xp.astype(ax, xp.float64),
            z,
            ...,
            shape=shape,
            ax=ax,
        )
        f: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils._cast_bool(
                xp, (ax) < (xp.full(shape, 0.66015625, dtype=xp.float32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            ax=ax,
        )
        cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3: cond_0_1_2_3,
            cond_0_0_1_2_3_4,
            ...,
            shape=shape,
            cond_0_1_2_3=cond_0_1_2_3,
        )
        if xp.any(cond_0_0_1_2_3_4):
            impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, s: (
                    (xp.full(shape, 4.246153550603663, dtype=xp.float64, device=device))
                    * (s)
                ),
                impure,
                ...,
                shape=shape,
                s=s,
            )
            impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, s: as_r8(
                    xp,
                    shape,
                    device,
                    s,
                    xp.full(shape, 32, dtype=xp.uint64, device=device),
                ),
                impure_0,
                ...,
                shape=shape,
                s=s,
            )
            impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, s: as_r8(
                    xp,
                    shape,
                    device,
                    s,
                    xp.full(shape, 40, dtype=xp.uint64, device=device),
                ),
                impure_0_1,
                ...,
                shape=shape,
                s=s,
            )
            impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, z: as_ln(xp, shape, device, z),
                impure_0_1_2,
                ...,
                shape=shape,
                z=z,
            )
            f = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, impure, impure_0, impure_0_1, impure_0_1_2: (
                    (((impure) * (impure_0)) / (impure_0_1)) - (impure_0_1_2)
                ),
                f,
                ...,
                shape=shape,
                impure=impure,
                impure_0=impure_0,
                impure_0_1=impure_0_1,
                impure_0_1_2=impure_0_1_2,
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
        cond_0_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3: ~(cond_0_1_2_3),
            cond_0_0_1_2_3_4_5,
            ...,
            shape=shape,
            cond_0_1_2_3=cond_0_1_2_3,
        )
        if xp.any(cond_0_0_1_2_3_4_5):
            cond_0_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax) > (xp.full(shape, 3.3730965, dtype=xp.float32, device=device)),
                ),
                cond_0_0_0,
                ...,
                shape=shape,
                ax=ax,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, cond_0_0_0: cond_0_0_0,
                cond_0_1_0_1,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1):
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, x: _utils._cast_bool(
                        xp,
                        (x)
                        >= (xp.full(shape, 8180.0, dtype=xp.float32, device=device)),
                    ),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    x=x,
                )
                if xp.any(cond_0_1_2_0):
                    r: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
                        shape, dtype=_utils._float16(xp), device=device
                    )
                    cond_0_1_2_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_0_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, x: _utils._cast_bool(
                            xp,
                            (x)
                            > (xp.full(shape, 8180.0, dtype=xp.float32, device=device)),
                        ),
                        cond_0_1_2_0_0,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    cond_0_1_2_3_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, cond_0_1_2_0_0: cond_0_1_2_0_0,
                        cond_0_1_2_3_0,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                    )
                    if xp.any(cond_0_1_2_3_0):
                        r = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape,
                                float("inf"),
                                dtype=_utils._float16(xp),
                                device=device,
                            ),
                            r,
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
                    cond_0_1_2_3_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, cond_0_1_2_0_0: ~(cond_0_1_2_0_0),
                        cond_0_1_2_3_0_1,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                    )
                    if xp.any(cond_0_1_2_3_0_1):
                        r = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1,
                            lambda shape: xp.full(
                                shape, 65500.0, dtype=_utils._float16(xp), device=device
                            ),
                            r,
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
                    out = _utils._apply_where_with_out(
                        xp, cond_0_1_2_0, lambda shape, r: r, out, ..., shape=shape, r=r
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                lz: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                impure_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, z: as_ln(xp, shape, device, z),
                    impure_0_1_2_3,
                    ...,
                    shape=shape,
                    z=z,
                )
                lz = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, impure_0_1_2_3: impure_0_1_2_3,
                    lz,
                    ...,
                    shape=shape,
                    impure_0_1_2_3=impure_0_1_2_3,
                )
                f = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, z, lz: (
                        (
                            (
                                (z)
                                - (xp.full(shape, 0.5, dtype=xp.float64, device=device))
                            )
                            * (
                                (lz)
                                - (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                            )
                        )
                        + (
                            xp.full(
                                shape,
                                0.4189385332046727,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    ),
                    f,
                    ...,
                    shape=shape,
                    z=z,
                    lz=lz,
                )
                iz: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                iz = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, z: (
                        (xp.full(shape, 1.0, dtype=xp.float64, device=device)) / (z)
                    ),
                    iz,
                    ...,
                    shape=shape,
                    z=z,
                )
                iz2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                iz2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, iz: (iz) * (iz),
                    iz2,
                    ...,
                    shape=shape,
                    iz=iz,
                )
                cond_0_1_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, ax: _utils._cast_bool(
                        xp,
                        (ax)
                        > (xp.full(shape, 1198.0, dtype=xp.float32, device=device)),
                    ),
                    cond_0_1_0_0,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, cond_0_1_0_0: cond_0_1_0_0,
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1):
                    f = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, f, iz: (
                            (f)
                            + (
                                (iz)
                                * (
                                    xp.full(
                                        shape,
                                        0.08333333333333333,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        ),
                        f,
                        ...,
                        shape=shape,
                        f=f,
                        iz=iz,
                    )

                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, cond_0_1_0_0: ~(cond_0_1_0_0),
                    cond_0_1_2_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1_2):
                    cond_0_1_2_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_0_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, ax: _utils._cast_bool(
                            xp,
                            (ax)
                            > (
                                xp.full(
                                    shape, 73.90082, dtype=xp.float32, device=device
                                )
                            ),
                        ),
                        cond_0_1_2_0_0_1,
                        ...,
                        shape=shape,
                        ax=ax,
                    )
                    cond_0_1_2_3_0_1_2: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, cond_0_1_2_0_0_1: cond_0_1_2_0_0_1,
                        cond_0_1_2_3_0_1_2,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0_1=cond_0_1_2_0_0_1,
                    )
                    if xp.any(cond_0_1_2_3_0_1_2):
                        f = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2,
                            lambda shape, f, iz, iz2: (
                                (f)
                                + (
                                    (iz)
                                    * (
                                        (
                                            xp.full(
                                                shape,
                                                0.08333333332119137,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (iz2)
                                            * (
                                                xp.full(
                                                    shape,
                                                    -0.002777571142708969,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                )
                            ),
                            f,
                            ...,
                            shape=shape,
                            f=f,
                            iz=iz,
                            iz2=iz2,
                        )

                    cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0_1_2_3: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, cond_0_1_2_0_0_1: ~(cond_0_1_2_0_0_1),
                        cond_0_1_2_3_0_1_2_3,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0_1=cond_0_1_2_0_0_1,
                    )
                    if xp.any(cond_0_1_2_3_0_1_2_3):
                        cond_0_1_2_3_0_0: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_0_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3,
                            lambda shape, ax: _utils._cast_bool(
                                xp,
                                (ax)
                                > (
                                    xp.full(
                                        shape,
                                        10.666667,
                                        dtype=xp.float32,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2_3_0_0,
                            ...,
                            shape=shape,
                            ax=ax,
                        )
                        cond_0_1_2_3_4: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3,
                            lambda shape, cond_0_1_2_3_0_0: cond_0_1_2_3_0_0,
                            cond_0_1_2_3_4,
                            ...,
                            shape=shape,
                            cond_0_1_2_3_0_0=cond_0_1_2_3_0_0,
                        )
                        if xp.any(cond_0_1_2_3_4):
                            iz4: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                                xp.zeros(shape, dtype=xp.float64, device=device)
                            )
                            iz4 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4,
                                lambda shape, iz2: (iz2) * (iz2),
                                iz4,
                                ...,
                                shape=shape,
                                iz2=iz2,
                            )
                            f = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4,
                                lambda shape, f, iz, iz2, iz4: (
                                    (f)
                                    + (
                                        (iz)
                                        * (
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        0.08333333333290953,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (iz2)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            -0.0027777773522524095,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                            + (
                                                (iz4)
                                                * (
                                                    (
                                                        xp.full(
                                                            shape,
                                                            0.0007935128869641844,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (iz2)
                                                        * (
                                                            xp.full(
                                                                shape,
                                                                -0.0005771890268644819,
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
                                f,
                                ...,
                                shape=shape,
                                f=f,
                                iz=iz,
                                iz2=iz2,
                                iz4=iz4,
                            )

                        cond_0_1_2_3_0_1_2_3 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0_1_2_3,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_0: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3,
                            lambda shape, cond_0_1_2_3_0_0: ~(cond_0_1_2_3_0_0),
                            cond_0_1_2_3_4_0,
                            ...,
                            shape=shape,
                            cond_0_1_2_3_0_0=cond_0_1_2_3_0_0,
                        )
                        if xp.any(cond_0_1_2_3_4_0):
                            iz4_0: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                                xp.zeros(shape, dtype=xp.float64, device=device)
                            )
                            iz4_0 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0,
                                lambda shape, iz2: (iz2) * (iz2),
                                iz4_0,
                                ...,
                                shape=shape,
                                iz2=iz2,
                            )
                            iz8: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                                xp.zeros(shape, dtype=xp.float64, device=device)
                            )
                            iz8 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0,
                                lambda shape, iz4_0: (iz4_0) * (iz4_0),
                                iz8,
                                ...,
                                shape=shape,
                                iz4_0=iz4_0,
                            )
                            p: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                                xp.zeros(shape, dtype=xp.float64, device=device)
                            )
                            p = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0,
                                lambda shape, iz2, iz4_0, iz8: (
                                    (
                                        (
                                            (
                                                xp.full(
                                                    shape,
                                                    0.08333333333309598,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (iz2)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        -0.002777777717605562,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                        )
                                        + (
                                            (iz4_0)
                                            * (
                                                (
                                                    xp.full(
                                                        shape,
                                                        0.0007936447627791816,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (iz2)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            -0.0005949176485969618,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                        )
                                    )
                                    + (
                                        (iz8)
                                        * (
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        0.0008316045241367893,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (iz2)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            -0.0017144163881980096,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                            + (
                                                (iz4_0)
                                                * (
                                                    (
                                                        xp.full(
                                                            shape,
                                                            0.003738059988828462,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (iz2)
                                                        * (
                                                            xp.full(
                                                                shape,
                                                                -0.00511695529630956,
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
                                p,
                                ...,
                                shape=shape,
                                iz2=iz2,
                                iz4_0=iz4_0,
                                iz8=iz8,
                            )
                            f = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0,
                                lambda shape, f, iz, p: (f) + ((iz) * (p)),
                                f,
                                ...,
                                shape=shape,
                                f=f,
                                iz=iz,
                                p=p,
                            )

                        cond_0_1_2_3_0_1_2_3 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0_1_2_3,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )

                    cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )

                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, x: _utils._cast_bool(
                        xp, (x) < (xp.full(shape, 0.0, dtype=xp.float32, device=device))
                    ),
                    cond_0_1_2_0_1_2_3,
                    ...,
                    shape=shape,
                    x=x,
                )
                if xp.any(cond_0_1_2_0_1_2_3):
                    f = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, f, lz: (
                            (
                                (
                                    xp.full(
                                        shape,
                                        1.1447298858494002,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                - (f)
                            )
                            - (lz)
                        ),
                        f,
                        ...,
                        shape=shape,
                        f=f,
                        lz=lz,
                    )
                    lp: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    impure_0_1_2_3_4: _utils.ShapedArray[
                        Shape, Device, _utils.float64
                    ] = xp.zeros(shape, dtype=xp.float64, device=device)
                    impure_0_1_2_3_4 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, x, fx: as_sinpi(
                            xp, shape, device, xp.astype((x) - (fx), xp.float64)
                        ),
                        impure_0_1_2_3_4,
                        ...,
                        shape=shape,
                        x=x,
                        fx=fx,
                    )
                    impure_0_0: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                        xp.zeros(shape, dtype=xp.float64, device=device)
                    )
                    impure_0_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, impure_0_1_2_3_4: as_ln(
                            xp, shape, device, impure_0_1_2_3_4
                        ),
                        impure_0_0,
                        ...,
                        shape=shape,
                        impure_0_1_2_3_4=impure_0_1_2_3_4,
                    )
                    lp = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, impure_0_0: impure_0_0,
                        lp,
                        ...,
                        shape=shape,
                        impure_0_0=impure_0_0,
                    )
                    f = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, f, lp: (f) - (lp),
                        f,
                        ...,
                        shape=shape,
                        f=f,
                        lp=lp,
                    )

                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2):
                impure_0_1_2_3_4_5: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                impure_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, z: (
                        (
                            (
                                (z)
                                - (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                            )
                            * (
                                (z)
                                - (xp.full(shape, 2.0, dtype=xp.float64, device=device))
                            )
                        )
                        * (
                            xp.full(
                                shape,
                                4.949273735344536,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    ),
                    impure_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    z=z,
                )
                impure_0_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                impure_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, z: as_r7(
                        xp,
                        shape,
                        device,
                        z,
                        xp.full(shape, 48, dtype=xp.uint64, device=device),
                    ),
                    impure_0_0_1,
                    ...,
                    shape=shape,
                    z=z,
                )
                impure_0_1_0: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                impure_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, z: as_r8(
                        xp,
                        shape,
                        device,
                        z,
                        xp.full(shape, 55, dtype=xp.uint64, device=device),
                    ),
                    impure_0_1_0,
                    ...,
                    shape=shape,
                    z=z,
                )
                f = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, impure_0_1_2_3_4_5, impure_0_0_1, impure_0_1_0: (
                        ((impure_0_1_2_3_4_5) * (impure_0_0_1)) / (impure_0_1_0)
                    ),
                    f,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5=impure_0_1_2_3_4_5,
                    impure_0_0_1=impure_0_0_1,
                    impure_0_1_0=impure_0_1_0,
                )
                cond_0_1_2_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, x: _utils._cast_bool(
                        xp, (x) < (xp.full(shape, 0.0, dtype=xp.float32, device=device))
                    ),
                    cond_0_1_2_0_1_2_3_4,
                    ...,
                    shape=shape,
                    x=x,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4):
                    cond_0_1_2_0_0_1_2: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_0_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, t: (
                            (
                                _utils._cast_bool(
                                    xp,
                                    (_utils._view_float32_as_uint32(xp, t))
                                    < (
                                        xp.full(
                                            shape,
                                            1076894611,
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
                                    > (
                                        xp.full(
                                            shape,
                                            1076860354,
                                            dtype=xp.uint32,
                                            device=device,
                                        )
                                    ),
                                )
                            )
                        ),
                        cond_0_1_2_0_0_1_2,
                        ...,
                        shape=shape,
                        t=t,
                    )
                    cond_0_1_2_3_0_1_2_3_4: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_0_1_2_3_4 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, cond_0_1_2_0_0_1_2: cond_0_1_2_0_0_1_2,
                        cond_0_1_2_3_0_1_2_3_4,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0_1_2=cond_0_1_2_0_0_1_2,
                    )
                    if xp.any(cond_0_1_2_3_0_1_2_3_4):
                        h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                            shape, dtype=xp.float64, device=device
                        )
                        h = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4,
                            lambda shape, s: (
                                (
                                    (s)
                                    + (
                                        xp.full(
                                            shape,
                                            2.7476826467274127,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                                - (
                                    xp.full(
                                        shape,
                                        9.055340329338315e-17,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            ),
                            h,
                            ...,
                            shape=shape,
                            s=s,
                        )
                        h2: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                            xp.zeros(shape, dtype=xp.float64, device=device)
                        )
                        h2 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4,
                            lambda shape, h: (h) * (h),
                            h2,
                            ...,
                            shape=shape,
                            h=h,
                        )
                        h4: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                            xp.zeros(shape, dtype=xp.float64, device=device)
                        )
                        h4 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4,
                            lambda shape, h2: (h2) * (h2),
                            h4,
                            ...,
                            shape=shape,
                            h2=h2,
                        )
                        f = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4,
                            lambda shape, h, h2, h4: (
                                (h)
                                * (
                                    (
                                        (
                                            (
                                                xp.full(
                                                    shape,
                                                    -1.9143501856115988,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (h)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        9.57518947570967,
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
                                                        -20.095134916873302,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (h)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            62.627282710722085,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                        )
                                    )
                                    + (
                                        (h4)
                                        * (
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        -194.766146075866,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (h)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            646.9063894581668,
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
                                                            -2194.0017863504936,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (h)
                                                        * (
                                                            xp.full(
                                                                shape,
                                                                7596.5102418865035,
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
                            h=h,
                            h2=h2,
                            h4=h4,
                        )

                    cond_0_1_2_0_1_2_3_4 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2_3_4,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0_1_2_3_4_5: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_0_1_2_3_4_5 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, cond_0_1_2_0_0_1_2: ~(cond_0_1_2_0_0_1_2),
                        cond_0_1_2_3_0_1_2_3_4_5,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0_1_2=cond_0_1_2_0_0_1_2,
                    )
                    if xp.any(cond_0_1_2_3_0_1_2_3_4_5):
                        cond_0_1_2_3_0_0_1: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_0_0_1 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5,
                            lambda shape, t: (
                                (
                                    _utils._cast_bool(
                                        xp,
                                        (_utils._view_float32_as_uint32(xp, t))
                                        > (
                                            xp.full(
                                                shape,
                                                1075637451,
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
                                                1075680714,
                                                dtype=xp.uint32,
                                                device=device,
                                            )
                                        ),
                                    )
                                )
                            ),
                            cond_0_1_2_3_0_0_1,
                            ...,
                            shape=shape,
                            t=t,
                        )
                        cond_0_1_2_3_4_0_1: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0_1 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5,
                            lambda shape, cond_0_1_2_3_0_0_1: cond_0_1_2_3_0_0_1,
                            cond_0_1_2_3_4_0_1,
                            ...,
                            shape=shape,
                            cond_0_1_2_3_0_0_1=cond_0_1_2_3_0_0_1,
                        )
                        if xp.any(cond_0_1_2_3_4_0_1):
                            h_0: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                                xp.zeros(shape, dtype=xp.float64, device=device)
                            )
                            h_0 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1,
                                lambda shape, s: (
                                    (
                                        (s)
                                        + (
                                            xp.full(
                                                shape,
                                                2.4570247382208006,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                    + (
                                        xp.full(
                                            shape,
                                            3.7075610815513266e-17,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                ),
                                h_0,
                                ...,
                                shape=shape,
                                s=s,
                            )
                            h2_0: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                                xp.zeros(shape, dtype=xp.float64, device=device)
                            )
                            h2_0 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1,
                                lambda shape, h_0: (h_0) * (h_0),
                                h2_0,
                                ...,
                                shape=shape,
                                h_0=h_0,
                            )
                            h4_0: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                                xp.zeros(shape, dtype=xp.float64, device=device)
                            )
                            h4_0 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1,
                                lambda shape, h2_0: (h2_0) * (h2_0),
                                h4_0,
                                ...,
                                shape=shape,
                                h2_0=h2_0,
                            )
                            f = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1,
                                lambda shape, h_0, h2_0, h4_0: (
                                    (h_0)
                                    * (
                                        (
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        1.5156034480216574,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (h_0)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            4.858320951634164,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                            + (
                                                (h2_0)
                                                * (
                                                    (
                                                        xp.full(
                                                            shape,
                                                            1.411291143065722,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (h_0)
                                                        * (
                                                            xp.full(
                                                                shape,
                                                                8.721782533183026,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                )
                                            )
                                        )
                                        + (
                                            (h4_0)
                                            * (
                                                (
                                                    (
                                                        xp.full(
                                                            shape,
                                                            5.8004160810161975,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (h_0)
                                                        * (
                                                            xp.full(
                                                                shape,
                                                                24.828757532203195,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                )
                                                + (
                                                    (h2_0)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            23.995763760665245,
                                                            dtype=xp.float64,
                                                            device=device,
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
                                h_0=h_0,
                                h2_0=h2_0,
                                h4_0=h4_0,
                            )

                        cond_0_1_2_3_0_1_2_3_4_5 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0_1_2_3_4_5,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_0_1_2: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0_1_2 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5,
                            lambda shape, cond_0_1_2_3_0_0_1: ~(cond_0_1_2_3_0_0_1),
                            cond_0_1_2_3_4_0_1_2,
                            ...,
                            shape=shape,
                            cond_0_1_2_3_0_0_1=cond_0_1_2_3_0_0_1,
                        )
                        if xp.any(cond_0_1_2_3_4_0_1_2):
                            cond_0_1_2_3_4_0_0: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_0_0 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, t: (
                                    (
                                        _utils._cast_bool(
                                            xp,
                                            (_utils._view_float32_as_uint32(xp, t))
                                            > (
                                                xp.full(
                                                    shape,
                                                    1078534153,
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
                                                    1078542575,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    )
                                ),
                                cond_0_1_2_3_4_0_0,
                                ...,
                                shape=shape,
                                t=t,
                            )
                            cond_0_1_2_3_4_5: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, cond_0_1_2_3_4_0_0: cond_0_1_2_3_4_0_0,
                                cond_0_1_2_3_4_5,
                                ...,
                                shape=shape,
                                cond_0_1_2_3_4_0_0=cond_0_1_2_3_4_0_0,
                            )
                            if xp.any(cond_0_1_2_3_4_5):
                                h_0_1: _utils.ShapedArray[
                                    Shape, Device, _utils.float64
                                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                                h_0_1 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5,
                                    lambda shape, s: (
                                        (
                                            (s)
                                            + (
                                                xp.full(
                                                    shape,
                                                    3.14358088834998,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                        + (
                                            xp.full(
                                                shape,
                                                2.1818179852331714e-16,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    ),
                                    h_0_1,
                                    ...,
                                    shape=shape,
                                    s=s,
                                )
                                h2_0_1: _utils.ShapedArray[
                                    Shape, Device, _utils.float64
                                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                                h2_0_1 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5,
                                    lambda shape, h_0_1: (h_0_1) * (h_0_1),
                                    h2_0_1,
                                    ...,
                                    shape=shape,
                                    h_0_1=h_0_1,
                                )
                                h4_0_1: _utils.ShapedArray[
                                    Shape, Device, _utils.float64
                                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                                h4_0_1 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5,
                                    lambda shape, h2_0_1: (h2_0_1) * (h2_0_1),
                                    h4_0_1,
                                    ...,
                                    shape=shape,
                                    h2_0_1=h2_0_1,
                                )
                                f = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5,
                                    lambda shape, h_0_1, h2_0_1, h4_0_1: (
                                        (h_0_1)
                                        * (
                                            (
                                                (
                                                    (
                                                        xp.full(
                                                            shape,
                                                            7.781884658131351,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                    + (
                                                        (h_0_1)
                                                        * (
                                                            xp.full(
                                                                shape,
                                                                25.831338372388036,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                    )
                                                )
                                                + (
                                                    (h2_0_1)
                                                    * (
                                                        (
                                                            xp.full(
                                                                shape,
                                                                112.26898629717154,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                        + (
                                                            (h_0_1)
                                                            * (
                                                                xp.full(
                                                                    shape,
                                                                    588.8907416229549,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                        )
                                                    )
                                                )
                                            )
                                            + (
                                                (h4_0_1)
                                                * (
                                                    (
                                                        (
                                                            xp.full(
                                                                shape,
                                                                3277.1937988413574,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                        + (
                                                            (h_0_1)
                                                            * (
                                                                xp.full(
                                                                    shape,
                                                                    19024.282530470795,
                                                                    dtype=xp.float64,
                                                                    device=device,
                                                                )
                                                            )
                                                        )
                                                    )
                                                    + (
                                                        (h2_0_1)
                                                        * (
                                                            xp.full(
                                                                shape,
                                                                113553.17206745526,
                                                                dtype=xp.float64,
                                                                device=device,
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
                                    h_0_1=h_0_1,
                                    h2_0_1=h2_0_1,
                                    h4_0_1=h4_0_1,
                                )

                            cond_0_1_2_3_4_0_1_2 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4_0_1_2,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )
                            cond_0_1_2_3_4_5_0: _utils.ShapedArray[
                                Shape, Device, _utils.bool
                            ] = xp.zeros(shape, dtype=xp.bool, device=device)
                            cond_0_1_2_3_4_5_0 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, cond_0_1_2_3_4_0_0: ~(cond_0_1_2_3_4_0_0),
                                cond_0_1_2_3_4_5_0,
                                ...,
                                shape=shape,
                                cond_0_1_2_3_4_0_0=cond_0_1_2_3_4_0_0,
                            )
                            if xp.any(cond_0_1_2_3_4_5_0):
                                f = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0,
                                    lambda shape, f: (
                                        (
                                            xp.full(
                                                shape,
                                                1.1447298858494002,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        - (f)
                                    ),
                                    f,
                                    ...,
                                    shape=shape,
                                    f=f,
                                )
                                lp_0: _utils.ShapedArray[
                                    Shape, Device, _utils.float64
                                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                                impure_0_1_2_3_4_5_6: _utils.ShapedArray[
                                    Shape, Device, _utils.float64
                                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                                impure_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0,
                                    lambda shape, x, fx: as_sinpi(
                                        xp,
                                        shape,
                                        device,
                                        xp.astype((x) - (fx), xp.float64),
                                    ),
                                    impure_0_1_2_3_4_5_6,
                                    ...,
                                    shape=shape,
                                    x=x,
                                    fx=fx,
                                )
                                impure_0_0_1_2: _utils.ShapedArray[
                                    Shape, Device, _utils.float64
                                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                                impure_0_0_1_2 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0,
                                    lambda shape, z: z,
                                    impure_0_0_1_2,
                                    ...,
                                    shape=shape,
                                    z=z,
                                )
                                impure_0_1_0_1: _utils.ShapedArray[
                                    Shape, Device, _utils.float64
                                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                                impure_0_1_0_1 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0,
                                    lambda shape, impure_0_1_2_3_4_5_6, impure_0_0_1_2: (
                                        as_ln(
                                            xp,
                                            shape,
                                            device,
                                            (impure_0_1_2_3_4_5_6) * (impure_0_0_1_2),
                                        )
                                    ),
                                    impure_0_1_0_1,
                                    ...,
                                    shape=shape,
                                    impure_0_1_2_3_4_5_6=impure_0_1_2_3_4_5_6,
                                    impure_0_0_1_2=impure_0_0_1_2,
                                )
                                lp_0 = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0,
                                    lambda shape, impure_0_1_0_1: impure_0_1_0_1,
                                    lp_0,
                                    ...,
                                    shape=shape,
                                    impure_0_1_0_1=impure_0_1_0_1,
                                )
                                f = _utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_2_3_4_5_0,
                                    lambda shape, f, lp_0: (f) - (lp_0),
                                    f,
                                    ...,
                                    shape=shape,
                                    f=f,
                                    lp_0=lp_0,
                                )

                            cond_0_1_2_3_4_0_1_2 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2,
                                lambda shape, r_return: ~(r_return),
                                cond_0_1_2_3_4_0_1_2,
                                ...,
                                shape=shape,
                                r_return=r_return,
                            )

                        cond_0_1_2_3_0_1_2_3_4_5 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0_1_2_3_4_5,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )

                    cond_0_1_2_0_1_2_3_4 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2_3_4,
                        ...,
                        shape=shape,
                        r_return=r_return,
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

            cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4_5,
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
        r_0: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
            shape, dtype=_utils._float16(xp), device=device
        )
        r_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f: xp.astype(f, _utils._float16(xp)),
            r_0,
            ...,
            shape=shape,
            f=f,
        )
        out = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, r_0: r_0, out, ..., shape=shape, r_0=r_0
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
