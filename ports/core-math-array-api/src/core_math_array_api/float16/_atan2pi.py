# Correctly-rounded half revolution arctangent function of two binary16 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/atan2pi/atan2pif16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["atan2pi"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[80]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.5, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.5, dtype=xp.float64, device=device),
                xp.full(shape, -0.0, dtype=xp.float64, device=device),
                xp.full(shape, -0.5, dtype=xp.float64, device=device),
                xp.full(shape, -1.0, dtype=xp.float64, device=device),
                xp.full(shape, -0.5, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, -1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.25, dtype=xp.float64, device=device),
                xp.full(shape, 0.75, dtype=xp.float64, device=device),
                xp.full(shape, -0.25, dtype=xp.float64, device=device),
                xp.full(shape, -0.75, dtype=xp.float64, device=device),
                xp.full(shape, 0.3183098861837907, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9678676678365386e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.1061032953945969, dtype=xp.float64, device=device),
                xp.full(shape, 6.559565574705387e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.06366197723675814, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1625142324443452e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.04547284088339867, dtype=xp.float64, device=device),
                xp.full(shape, 1.6330933027767818e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.035367765131532274, dtype=xp.float64, device=device),
                xp.full(shape, -9.869723873189076e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.02893726238034349, dtype=xp.float64, device=device),
                xp.full(shape, -9.662744851500827e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.024485375860256887, dtype=xp.float64, device=device),
                xp.full(shape, -1.149537084009613e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.02122065907814378, dtype=xp.float64, device=device),
                xp.full(shape, 1.7059737274086658e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.018724110938995286, dtype=xp.float64, device=device),
                xp.full(shape, 8.81510938898954e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.016753151736008654, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3202448604516062e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.015157611897126696, dtype=xp.float64, device=device),
                xp.full(shape, 6.75954372683546e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.01383954589266639, dtype=xp.float64, device=device),
                xp.full(shape, 8.078526646412535e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.012732297425997631, dtype=xp.float64, device=device),
                xp.full(shape, 1.7919213416430043e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.011788699545460008, dtype=xp.float64, device=device),
                xp.full(shape, 6.66037210651152e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.010973559311688615, dtype=xp.float64, device=device),
                xp.full(shape, 4.52760332181136e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.01025740427988246, dtype=xp.float64, device=device),
                xp.full(shape, 5.715852605373118e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.00960910459824051, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6666946471079842e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.008986355259023526, dtype=xp.float64, device=device),
                xp.full(shape, -3.20433976550847e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.008327115997597955, dtype=xp.float64, device=device),
                xp.full(shape, 8.618694896373386e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.007551468176501432, dtype=xp.float64, device=device),
                xp.full(shape, -8.492307901900414e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.006585343763712261, dtype=xp.float64, device=device),
                xp.full(shape, 2.224514552737167e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.005405453291432151, dtype=xp.float64, device=device),
                xp.full(shape, -3.141319316546961e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.00407993240560434, dtype=xp.float64, device=device),
                xp.full(shape, 1.6362318030205914e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.0027652579189205322, dtype=xp.float64, device=device),
                xp.full(shape, 1.658177124739989e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.0016436307978093597, dtype=xp.float64, device=device),
                xp.full(shape, -5.343077563297589e-21, dtype=xp.float64, device=device),
                xp.full(shape, -0.0008361742639658701, dtype=xp.float64, device=device),
                xp.full(shape, -1.949710672957039e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.00035446593346812673, dtype=xp.float64, device=device),
                xp.full(shape, -5.638324403413975e-21, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00012121521420485887, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.168177557928168e-21, dtype=xp.float64, device=device),
                xp.full(shape, 3.201152607657205e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1919997370531597e-21, dtype=xp.float64, device=device
                ),
                xp.full(shape, -6.110125403746142e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.333824885359168e-22, dtype=xp.float64, device=device),
                xp.full(shape, 7.485604805690301e-7, dtype=xp.float64, device=device),
                xp.full(shape, -9.591512195984102e-24, dtype=xp.float64, device=device),
                xp.full(shape, -4.4129183432426896e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.786021469414917e-24, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)
clut_0: typing.Final[_utils.Constant[tuple[typing.Literal[6]], _utils.float32]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.0, dtype=xp.float32, device=device),
                xp.full(shape, -1.0, dtype=xp.float32, device=device),
                xp.full(shape, 0.25, dtype=xp.float32, device=device),
                xp.full(shape, 0.75, dtype=xp.float32, device=device),
                xp.full(shape, -0.25, dtype=xp.float32, device=device),
                xp.full(shape, -0.75, dtype=xp.float32, device=device),
            ],
            axis=0,
        )
    )
)


def muldd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    ch: _utils.ShapedArray[Shape, Device, _utils.float64],
    cl: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    ch = _utils._copy_array(xp, ch)
    cl = _utils._copy_array(xp, cl)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahlh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahlh = (ch) * (xl)
    alhh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    alhh = (cl) * (xh)
    ahhh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    ahhl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhl = _utils.mul_add_float64(xp, ch, xh, -(ahhh))
    ahhl = (ahhl) + ((alhh) + (ahlh))
    ch = (ahhh) + (ahhl)
    l[0] = ((ahhh) - (ch)) + (ahhl)
    out = ch
    return out
    return out


def polydd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    n: _utils.ShapedArray[Shape, Device, _utils.int32],
    c: _utils.ShapedArray[Shape, Device, _utils.usize],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    n = _utils._copy_array(xp, n)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = (n) - (xp.full(shape, 1, dtype=xp.int32, device=device))
    ch: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ch = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (c)
        + (
            (xp.astype(i, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        ),
    )
    cl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cl = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (
            (c)
            + (
                (xp.astype(i, xp.uint64))
                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
            )
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    r_break: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    r_break = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak):
            impure: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            impure = (i := _utils._assign_pre_decrement(xp, i, cond_nobreak))
            cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure: _utils._cast_bool(
                    xp, (impure) < (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond,
                ...,
                shape=shape,
                impure=impure,
            )
            if xp.any(cond):
                r_break = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                    shape=shape,
                )
                if xp.all(r_break):
                    break

                cond = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond,
                    ...,
                    shape=shape,
                )

            cond_nobreak = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_cl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_cl = [cl]
            impure_0 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, xh, xl, ch, cl, l_cl: muldd(
                    xp, shape, device, xh, xl, ch, cl, l_cl
                ),
                impure_0,
                ...,
                shape=shape,
                xh=xh,
                xl=xl,
                ch=ch,
                cl=cl,
                l_cl=l_cl,
            )
            cl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, l_cl: l_cl[0],
                cl,
                ...,
                shape=shape,
                l_cl=l_cl,
            )
            ch = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0: impure_0,
                ch,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, ch, c, i: (
                    (ch)
                    + (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (c)
                            + (
                                (xp.astype(i, xp.uint64))
                                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            ),
                        )
                    )
                ),
                th,
                ...,
                shape=shape,
                ch=ch,
                c=c,
                i=i,
            )
            tl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, c, i, th, ch: (
                    (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (c)
                                + (
                                    (xp.astype(i, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 2, dtype=xp.uint64, device=device
                                        )
                                    )
                                ),
                            )
                        )
                        - (th)
                    )
                    + (ch)
                ),
                tl,
                ...,
                shape=shape,
                c=c,
                i=i,
                th=th,
                ch=ch,
            )
            ch = _utils._apply_where_with_out(
                xp, cond_nobreak, lambda shape, th: th, ch, ..., shape=shape, th=th
            )
            cl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, cl, tl, c, i: (
                    (cl)
                    + (
                        (tl)
                        + (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (
                                    (c)
                                    + (
                                        (xp.astype(i, xp.uint64))
                                        * (
                                            xp.full(
                                                shape, 2, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                )
                                + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                ),
                cl,
                ...,
                shape=shape,
                cl=cl,
                tl=tl,
                c=c,
                i=i,
            )

        if xp.all(r_break):
            break

    l[0] = cl
    out = ch
    return out
    return out


def atan2pi[Shape: tuple[int, ...], Device: _utils.Device](
    yf16: _utils.ShapedArray[Shape, Device, _utils.float16],
    xf16: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    """Correctly-rounded half revolution arctangent function of two binary16 values."""
    xp = _utils.array_namespace(yf16, xf16)
    (
        yf16,
        xf16,
    ) = xp.broadcast_arrays(yf16, xf16)
    shape = yf16.shape
    device = yf16.device
    out = atan2pi_impl(xp, shape, device, yf16, xf16)
    return out


def atan2pi_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    yf16: _utils.ShapedArray[Shape, Device, _utils.float16],
    xf16: _utils.ShapedArray[Shape, Device, _utils.float16],
) -> _utils.ShapedArray[Shape, Device, _utils.float16]:
    yf16 = _utils._copy_array(xp, yf16)
    xf16 = _utils._copy_array(xp, xf16)
    out: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
        shape, dtype=_utils._float16(xp), device=device
    )
    y: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    y = xp.astype(yf16, xp.float32)
    x: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    x = xp.astype(xf16, xp.float32)
    tx: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    tx = x
    ty: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ty = y
    ux: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ux = _utils._view_float32_as_uint32(xp, tx)
    uy: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    uy = _utils._view_float32_as_uint32(xp, ty)
    ax: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ax = (ux) & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
    ay: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ay = (uy) & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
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
            lambda shape, ay, ax: (
                (
                    _utils._cast_bool(
                        xp,
                        (ay)
                        >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                    )
                )
                | (
                    _utils._cast_bool(
                        xp,
                        (ax)
                        >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond,
            ...,
            shape=shape,
            ay=ay,
            ax=ax,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ay: _utils._cast_bool(
                    xp,
                    (ay) > (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                ay=ay,
            )
            if xp.any(cond_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, x, y: xp.astype((x) + (y), _utils._float16(xp)),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                    y=y,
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
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax) > (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, x, y: xp.astype((x) + (y), _utils._float16(xp)),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                    y=y,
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
            yinf: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
                shape, dtype=xp.uint32, device=device
            )
            yinf = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ay: xp.astype(
                    _utils._cast_bool(
                        xp,
                        (ay)
                        == (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                    ),
                    xp.uint32,
                ),
                yinf,
                ...,
                shape=shape,
                ay=ay,
            )
            xinf: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
                shape, dtype=xp.uint32, device=device
            )
            xinf = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ax: xp.astype(
                    _utils._cast_bool(
                        xp,
                        (ax)
                        == (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
                    ),
                    xp.uint32,
                ),
                xinf,
                ...,
                shape=shape,
                ax=ax,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, yinf, xinf: _utils._cast_bool(
                    xp,
                    ((yinf) & (xinf))
                    != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                yinf=yinf,
                xinf=xinf,
            )
            if xp.any(cond_0_0_1):
                cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, ux: _utils._cast_bool(
                        xp,
                        ((ux) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                        != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    ux=ux,
                )
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, cond_0_1: cond_0_1,
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1=cond_0_1,
                )
                if xp.any(cond_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, uy: xp.astype(
                            (xp.full(shape, 0.75, dtype=xp.float32, device=device))
                            * (
                                _utils._index_array(
                                    xp,
                                    _utils.Constant.eval(xp, device, clut_0),
                                    xp.astype(
                                        (uy)
                                        >> (
                                            xp.full(
                                                shape,
                                                31,
                                                dtype=xp.uint32,
                                                device=device,
                                            )
                                        ),
                                        xp.uint64,
                                    ),
                                )
                            ),
                            _utils._float16(xp),
                        ),
                        out,
                        ...,
                        shape=shape,
                        uy=uy,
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

                cond_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, cond_0_1: ~(cond_0_1),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    cond_0_1=cond_0_1,
                )
                if xp.any(cond_0_1_2_0):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, uy: xp.astype(
                            (xp.full(shape, 0.25, dtype=xp.float32, device=device))
                            * (
                                _utils._index_array(
                                    xp,
                                    _utils.Constant.eval(xp, device, clut_0),
                                    xp.astype(
                                        (uy)
                                        >> (
                                            xp.full(
                                                shape,
                                                31,
                                                dtype=xp.uint32,
                                                device=device,
                                            )
                                        ),
                                        xp.uint64,
                                    ),
                                )
                            ),
                            _utils._float16(xp),
                        ),
                        out,
                        ...,
                        shape=shape,
                        uy=uy,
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

                cond_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1,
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
            cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, xinf: _utils._cast_bool(
                    xp, (xinf) != (xp.full(shape, 0, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                xinf=xinf,
            )
            if xp.any(cond_0_0_1_2):
                cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, ux: _utils._cast_bool(
                        xp,
                        ((ux) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                        != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    ux=ux,
                )
                cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, cond_0_1_0: cond_0_1_0,
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    cond_0_1_0=cond_0_1_0,
                )
                if xp.any(cond_0_1_2_0_1):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, uy: xp.astype(
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut_0),
                                xp.astype(
                                    (uy)
                                    >> (
                                        xp.full(
                                            shape, 31, dtype=xp.uint32, device=device
                                        )
                                    ),
                                    xp.uint64,
                                ),
                            ),
                            _utils._float16(xp),
                        ),
                        out,
                        ...,
                        shape=shape,
                        uy=uy,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1,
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
                cond_0_1_2_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, cond_0_1_0: ~(cond_0_1_0),
                    cond_0_1_2_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1_0=cond_0_1_0,
                )
                if xp.any(cond_0_1_2_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, uy: xp.astype(
                            (xp.full(shape, 0.0, dtype=xp.float32, device=device))
                            * (
                                _utils._index_array(
                                    xp,
                                    _utils.Constant.eval(xp, device, clut_0),
                                    xp.astype(
                                        (uy)
                                        >> (
                                            xp.full(
                                                shape,
                                                31,
                                                dtype=xp.uint32,
                                                device=device,
                                            )
                                        ),
                                        xp.uint64,
                                    ),
                                )
                            ),
                            _utils._float16(xp),
                        ),
                        out,
                        ...,
                        shape=shape,
                        uy=uy,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2,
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

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, yinf: _utils._cast_bool(
                    xp, (yinf) != (xp.full(shape, 0, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                yinf=yinf,
            )
            if xp.any(cond_0_0_1_2_3):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape, uy: xp.astype(
                        (xp.full(shape, 0.5, dtype=xp.float32, device=device))
                        * (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut_0),
                                xp.astype(
                                    (uy)
                                    >> (
                                        xp.full(
                                            shape, 31, dtype=xp.uint32, device=device
                                        )
                                    ),
                                    xp.uint64,
                                ),
                            )
                        ),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    uy=uy,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3,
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

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ay: _utils._cast_bool(
                xp, (ay) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            ay=ay,
        )
        if xp.any(cond_0_1_2_3):
            cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, ay, ax: _utils._cast_bool(
                    xp,
                    ((ay) | (ax))
                    == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                ay=ay,
                ax=ax,
            )
            if xp.any(cond_0_0_1_2_3_4):
                i: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
                    shape, dtype=xp.uint32, device=device
                )
                i = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, uy, ux: (
                        (
                            (
                                (uy)
                                >> (xp.full(shape, 31, dtype=xp.uint32, device=device))
                            )
                            * (xp.full(shape, 4, dtype=xp.uint32, device=device))
                        )
                        + (
                            (
                                (ux)
                                >> (xp.full(shape, 31, dtype=xp.uint32, device=device))
                            )
                            * (xp.full(shape, 2, dtype=xp.uint32, device=device))
                        )
                    ),
                    i,
                    ...,
                    shape=shape,
                    uy=uy,
                    ux=ux,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, i: xp.astype(
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            xp.astype(i, xp.uint64),
                        ),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    i=i,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, ux: _utils._cast_bool(
                    xp,
                    ((ux) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                    == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5,
                ...,
                shape=shape,
                ux=ux,
            )
            if xp.any(cond_0_0_1_2_3_4_5):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape, uy: xp.astype(
                        (xp.full(shape, 0.0, dtype=xp.float32, device=device))
                        * (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut_0),
                                xp.astype(
                                    (uy)
                                    >> (
                                        xp.full(
                                            shape, 31, dtype=xp.uint32, device=device
                                        )
                                    ),
                                    xp.uint64,
                                ),
                            )
                        ),
                        _utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    uy=uy,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3,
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
        cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax, ay: _utils._cast_bool(xp, (ax) == (ay)),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            ax=ax,
            ay=ay,
        )
        if xp.any(cond_0_1_2_3_4):
            i_0: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
                shape, dtype=xp.uint32, device=device
            )
            i_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, uy, ux: (
                    (
                        ((uy) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                        * (xp.full(shape, 2, dtype=xp.uint32, device=device))
                    )
                    + ((ux) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                ),
                i_0,
                ...,
                shape=shape,
                uy=uy,
                ux=ux,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, i_0: xp.astype(
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut_0),
                        (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        + (xp.astype(i_0, xp.uint64)),
                    ),
                    _utils._float16(xp),
                ),
                out,
                ...,
                shape=shape,
                i_0=i_0,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4,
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
        gt: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        gt = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ay, ax: xp.astype(
                _utils._cast_bool(xp, (ay) > (ax)), xp.uint32
            ),
            gt,
            ...,
            shape=shape,
            ay=ay,
            ax=ax,
        )
        i_0_1: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        i_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, uy, ux, gt: (
                (
                    (
                        ((uy) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                        * (xp.full(shape, 4, dtype=xp.uint32, device=device))
                    )
                    + (
                        ((ux) >> (xp.full(shape, 31, dtype=xp.uint32, device=device)))
                        * (xp.full(shape, 2, dtype=xp.uint32, device=device))
                    )
                )
                + (gt)
            ),
            i_0_1,
            ...,
            shape=shape,
            uy=uy,
            ux=ux,
            gt=gt,
        )
        zx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        zx = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: xp.astype(x, xp.float64),
            zx,
            ...,
            shape=shape,
            x=x,
        )
        zy: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        zy = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y: xp.astype(y, xp.float64),
            zy,
            ...,
            shape=shape,
            y=y,
        )
        z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, gt, zx, zy: (
                (
                    (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 8, dtype=xp.uint64, device=device))
                                + (xp.astype(gt, xp.uint64)),
                            )
                        )
                        * (zx)
                    )
                    + (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 8, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (
                                            xp.full(
                                                shape, 1, dtype=xp.uint32, device=device
                                            )
                                        )
                                        - (gt),
                                        xp.uint64,
                                    )
                                ),
                            )
                        )
                        * (zy)
                    )
                )
                / (
                    (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 8, dtype=xp.uint64, device=device))
                                + (xp.astype(gt, xp.uint64)),
                            )
                        )
                        * (zy)
                    )
                    + (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 8, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (
                                            xp.full(
                                                shape, 1, dtype=xp.uint32, device=device
                                            )
                                        )
                                        - (gt),
                                        xp.uint64,
                                    )
                                ),
                            )
                        )
                        * (zx)
                    )
                )
            ),
            z,
            ...,
            shape=shape,
            gt=gt,
            zx=zx,
            zy=zy,
        )
        r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(
                shape, 0.3183098861837907, dtype=xp.float64, device=device
            ),
            r,
            ...,
            shape=shape,
        )
        z2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z2 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
        )
        z = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z, gt: (
                (z)
                * (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 10, dtype=xp.uint64, device=device))
                        + (xp.astype(gt, xp.uint64)),
                    )
                )
            ),
            z,
            ...,
            shape=shape,
            z=z,
            gt=gt,
        )
        cond_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z2: _utils._cast_bool(
                xp,
                (z2)
                > (
                    xp.full(
                        shape, 5.551115123125783e-17, dtype=xp.float64, device=device
                    )
                ),
            ),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            z2=z2,
        )
        if xp.any(cond_0_1_2_3_4_5):
            z4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, z2: (z2) * (z2),
                z4,
                ...,
                shape=shape,
                z2=z2,
            )
            z8: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z8 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, z4: (z4) * (z4),
                z8,
                ...,
                shape=shape,
                z4=z4,
            )
            cn0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cn0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, z2: (
                    (
                        xp.full(
                            shape, 0.3183098861837907, dtype=xp.float64, device=device
                        )
                    )
                    + (
                        (z2)
                        * (
                            xp.full(
                                shape,
                                0.7979546675063276,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cn0,
                ...,
                shape=shape,
                z2=z2,
            )
            cn2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cn2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, z2: (
                    (
                        xp.full(
                            shape, 0.7275079475448462, dtype=xp.float64, device=device
                        )
                    )
                    + (
                        (z2)
                        * (
                            xp.full(
                                shape,
                                0.29372174016793834,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cn2,
                ...,
                shape=shape,
                z2=z2,
            )
            cn4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cn4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, z2: (
                    (
                        xp.full(
                            shape, 0.05082040362397926, dtype=xp.float64, device=device
                        )
                    )
                    + (
                        (z2)
                        * (
                            xp.full(
                                shape,
                                0.0029915422604631704,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cn4,
                ...,
                shape=shape,
                z2=z2,
            )
            cn0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, cn0, z4, cn2: (cn0) + ((z4) * (cn2)),
                cn0,
                ...,
                shape=shape,
                cn0=cn0,
                z4=z4,
                cn2=cn2,
            )
            cn4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, cn4, z4: (
                    (cn4)
                    + (
                        (z4)
                        * (
                            xp.full(
                                shape,
                                2.583487828867586e-5,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cn4,
                ...,
                shape=shape,
                cn4=cn4,
                z4=z4,
            )
            cn0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, cn0, z8, cn4: (cn0) + ((z8) * (cn4)),
                cn0,
                ...,
                shape=shape,
                cn0=cn0,
                z8=z8,
                cn4=cn4,
            )
            cd0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cd0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, z2: (
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                    + (
                        (z2)
                        * (
                            xp.full(
                                shape,
                                2.840181854668896,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cd0,
                ...,
                shape=shape,
                z2=z2,
            )
            cd2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cd2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, z2: (
                    (xp.full(shape, 3.03226090832491, dtype=xp.float64, device=device))
                    + (
                        (z2)
                        * (
                            xp.full(
                                shape,
                                1.5083284691366383,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cd2,
                ...,
                shape=shape,
                z2=z2,
            )
            cd4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cd4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, z2: (
                    (
                        xp.full(
                            shape, 0.35061013533424623, dtype=xp.float64, device=device
                        )
                    )
                    + (
                        (z2)
                        * (
                            xp.full(
                                shape,
                                0.03311601651598859,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cd4,
                ...,
                shape=shape,
                z2=z2,
            )
            cd0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, cd0, z4, cd2: (cd0) + ((z4) * (cd2)),
                cd0,
                ...,
                shape=shape,
                cd0=cd0,
                z4=z4,
                cd2=cd2,
            )
            cd4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, cd4, z4: (
                    (cd4)
                    + (
                        (z4)
                        * (
                            xp.full(
                                shape,
                                0.0008307046818566012,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                cd4,
                ...,
                shape=shape,
                cd4=cd4,
                z4=z4,
            )
            cd0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, cd0, z8, cd4: (cd0) + ((z8) * (cd4)),
                cd0,
                ...,
                shape=shape,
                cd0=cd0,
                z8=z8,
                cd4=cd4,
            )
            r = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, cn0, cd0: (cn0) / (cd0),
                r,
                ...,
                shape=shape,
                cn0=cn0,
                cd0=cd0,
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
        r = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z, r, i_0_1: (
                ((z) * (r))
                + (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        xp.astype(i_0_1, xp.uint64),
                    )
                )
            ),
            r,
            ...,
            shape=shape,
            z=z,
            r=r,
            i_0_1=i_0_1,
        )
        res: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        res = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, r: r, res, ..., shape=shape, r=r
        )
        cond_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, res: (
                (
                    _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float64_as_uint64(xp, res))
                            << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                        )
                        > (
                            xp.full(
                                shape,
                                7872292148643627008,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (
                            (
                                (_utils._view_float64_as_uint64(xp, res))
                                + (xp.full(shape, 8, dtype=xp.uint64, device=device))
                            )
                            & (
                                xp.full(
                                    shape, 268435455, dtype=xp.uint64, device=device
                                )
                            )
                        )
                        <= (xp.full(shape, 16, dtype=xp.uint64, device=device)),
                    )
                )
            ),
            cond_0_1_2_3_4_5_6,
            ...,
            shape=shape,
            res=res,
        )
        if xp.any(cond_0_1_2_3_4_5_6):
            cond_0_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, ax, ay: _utils._cast_bool(xp, (ax) == (ay)),
                cond_0_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                ax=ax,
                ay=ay,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, cond_0_0_1_2_3_4_5_6: cond_0_0_1_2_3_4_5_6,
                cond_0_1_0_1,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5_6=cond_0_0_1_2_3_4_5_6,
            )
            if xp.any(cond_0_1_0_1):
                r = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, uy, ux: _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 12, dtype=xp.uint64, device=device))
                        + (
                            xp.astype(
                                (
                                    (
                                        (uy)
                                        >> (
                                            xp.full(
                                                shape,
                                                31,
                                                dtype=xp.uint32,
                                                device=device,
                                            )
                                        )
                                    )
                                    * (
                                        xp.full(
                                            shape, 2, dtype=xp.uint32, device=device
                                        )
                                    )
                                )
                                + (
                                    (ux)
                                    >> (
                                        xp.full(
                                            shape, 31, dtype=xp.uint32, device=device
                                        )
                                    )
                                ),
                                xp.uint64,
                            )
                        ),
                    ),
                    r,
                    ...,
                    shape=shape,
                    uy=uy,
                    ux=ux,
                )

            cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, cond_0_0_1_2_3_4_5_6: ~(cond_0_0_1_2_3_4_5_6),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5_6=cond_0_0_1_2_3_4_5_6,
            )
            if xp.any(cond_0_1_0_1_2):
                zh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                zl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                cond_0_1_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, gt: _utils._cast_bool(
                        xp, (gt) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                    ),
                    cond_0_1_0_0,
                    ...,
                    shape=shape,
                    gt=gt,
                )
                cond_0_1_2_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, cond_0_1_0_0: cond_0_1_0_0,
                    cond_0_1_2_0_1_2_3,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1_2_3):
                    zh = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, zy, zx: (zy) / (zx),
                        zh,
                        ...,
                        shape=shape,
                        zy=zy,
                        zx=zx,
                    )
                    zl = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, zh, zx, zy: (
                            (_utils.mul_add_float64(xp, zh, -(zx), zy)) / (zx)
                        ),
                        zl,
                        ...,
                        shape=shape,
                        zh=zh,
                        zx=zx,
                        zy=zy,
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
                cond_0_1_2_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, cond_0_1_0_0: ~(cond_0_1_0_0),
                    cond_0_1_2_0_1_2_3_4,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4):
                    zh = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, zx, zy: (zx) / (zy),
                        zh,
                        ...,
                        shape=shape,
                        zx=zx,
                        zy=zy,
                    )
                    zl = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, zh, zy, zx: (
                            (_utils.mul_add_float64(xp, zh, -(zy), zx)) / (zy)
                        ),
                        zl,
                        ...,
                        shape=shape,
                        zh=zh,
                        zy=zy,
                        zx=zx,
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
                z2l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                z2h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                l_z2l: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                l_z2l = [z2l]
                impure = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, zh, zl, l_z2l: muldd(
                        xp, shape, device, zh, zl, zh, zl, l_z2l
                    ),
                    impure,
                    ...,
                    shape=shape,
                    zh=zh,
                    zl=zl,
                    l_z2l=l_z2l,
                )
                z2l = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, l_z2l: l_z2l[0],
                    z2l,
                    ...,
                    shape=shape,
                    l_z2l=l_z2l,
                )
                z2h = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, impure: impure,
                    z2h,
                    ...,
                    shape=shape,
                    impure=impure,
                )
                pl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                ph: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                l_pl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                l_pl = [pl]
                impure_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, z2h, z2l, l_pl: polydd(
                        xp,
                        shape,
                        device,
                        z2h,
                        z2l,
                        xp.full(shape, 32, dtype=xp.int32, device=device),
                        xp.full(shape, 16, dtype=xp.uint64, device=device),
                        l_pl,
                    ),
                    impure_0,
                    ...,
                    shape=shape,
                    z2h=z2h,
                    z2l=z2l,
                    l_pl=l_pl,
                )
                pl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, l_pl: l_pl[0],
                    pl,
                    ...,
                    shape=shape,
                    l_pl=l_pl,
                )
                ph = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, impure_0: impure_0,
                    ph,
                    ...,
                    shape=shape,
                    impure_0=impure_0,
                )
                zh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, zh, gt: (
                        (zh)
                        * (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 10, dtype=xp.uint64, device=device))
                                + (xp.astype(gt, xp.uint64)),
                            )
                        )
                    ),
                    zh,
                    ...,
                    shape=shape,
                    zh=zh,
                    gt=gt,
                )
                zl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, zl, gt: (
                        (zl)
                        * (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 10, dtype=xp.uint64, device=device))
                                + (xp.astype(gt, xp.uint64)),
                            )
                        )
                    ),
                    zl,
                    ...,
                    shape=shape,
                    zl=zl,
                    gt=gt,
                )
                impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                l_pl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                l_pl_0 = [pl]
                impure_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, zh, zl, ph, pl, l_pl_0: muldd(
                        xp, shape, device, zh, zl, ph, pl, l_pl_0
                    ),
                    impure_0_1,
                    ...,
                    shape=shape,
                    zh=zh,
                    zl=zl,
                    ph=ph,
                    pl=pl,
                    l_pl_0=l_pl_0,
                )
                pl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, l_pl_0: l_pl_0[0],
                    pl,
                    ...,
                    shape=shape,
                    l_pl_0=l_pl_0,
                )
                ph = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, impure_0_1: impure_0_1,
                    ph,
                    ...,
                    shape=shape,
                    impure_0_1=impure_0_1,
                )
                sh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                sh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, ph, i_0_1: (
                        (ph)
                        + (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                xp.astype(i_0_1, xp.uint64),
                            )
                        )
                    ),
                    sh,
                    ...,
                    shape=shape,
                    ph=ph,
                    i_0_1=i_0_1,
                )
                sl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                sl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, i_0_1, sh, ph, pl: (
                        (
                            (
                                (
                                    _utils._index_array(
                                        xp,
                                        _utils.Constant.eval(xp, device, clut),
                                        xp.astype(i_0_1, xp.uint64),
                                    )
                                )
                                - (sh)
                            )
                            + (ph)
                        )
                        + (pl)
                    ),
                    sl,
                    ...,
                    shape=shape,
                    i_0_1=i_0_1,
                    sh=sh,
                    ph=ph,
                    pl=pl,
                )
                rf: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                rf = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, sh: xp.astype(sh, xp.float32),
                    rf,
                    ...,
                    shape=shape,
                    sh=sh,
                )
                th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                th = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, rf: xp.astype(rf, xp.float64),
                    th,
                    ...,
                    shape=shape,
                    rf=rf,
                )
                dh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                dh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, sh, th: (sh) - (th),
                    dh,
                    ...,
                    shape=shape,
                    sh=sh,
                    th=th,
                )
                tm: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                tm = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, dh, sl: (dh) + (sl),
                    tm,
                    ...,
                    shape=shape,
                    dh=dh,
                    sl=sl,
                )
                r = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, th, tm: (th) + (tm),
                    r,
                    ...,
                    shape=shape,
                    th=th,
                    tm=tm,
                )
                d: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                d = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, r, th: (r) - (th),
                    d,
                    ...,
                    shape=shape,
                    r=r,
                    th=th,
                )
                cond_0_1_2_0_1_2_3_4_5: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_2_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, d: _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float64_as_uint64(xp, d))
                            << (xp.full(shape, 12, dtype=xp.uint64, device=device))
                        )
                        == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1_2_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    d=d,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4_5):
                    ad: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    ad = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape, d: xp.abs(d),
                        ad,
                        ...,
                        shape=shape,
                        d=d,
                    )
                    am: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    am = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape, tm: xp.abs(tm),
                        am,
                        ...,
                        shape=shape,
                        tm=tm,
                    )
                    cond_0_1_2_3_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape, ad, am: _utils._cast_bool(xp, (ad) > (am)),
                        cond_0_1_2_3_0,
                        ...,
                        shape=shape,
                        ad=ad,
                        am=am,
                    )
                    if xp.any(cond_0_1_2_3_0):
                        r = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, r, d: (
                                (r)
                                - (
                                    (d)
                                    * (
                                        xp.full(
                                            shape,
                                            0.0009765625,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            ),
                            r,
                            ...,
                            shape=shape,
                            r=r,
                            d=d,
                        )

                    cond_0_1_2_0_1_2_3_4_5 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2_3_4_5,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape, ad, am: _utils._cast_bool(xp, (ad) < (am)),
                        cond_0_1_2_3_0_1,
                        ...,
                        shape=shape,
                        ad=ad,
                        am=am,
                    )
                    if xp.any(cond_0_1_2_3_0_1):
                        r = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1,
                            lambda shape, r, d: (
                                (r)
                                + (
                                    (d)
                                    * (
                                        xp.full(
                                            shape,
                                            0.0009765625,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            ),
                            r,
                            ...,
                            shape=shape,
                            r=r,
                            d=d,
                        )

                    cond_0_1_2_0_1_2_3_4_5 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2_3_4_5,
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

            cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6,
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
        rf_0: _utils.ShapedArray[Shape, Device, _utils.float16] = xp.zeros(
            shape, dtype=_utils._float16(xp), device=device
        )
        rf_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r: xp.astype(r, _utils._float16(xp)),
            rf_0,
            ...,
            shape=shape,
            r=r,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, rf_0: rf_0,
            out,
            ...,
            shape=shape,
            rf_0=rf_0,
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
