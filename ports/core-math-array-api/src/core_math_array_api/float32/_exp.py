# Correctly-rounded natural exponential function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/exp/expf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["exp"]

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
clut_0: typing.Final[_utils.Constant[tuple[typing.Literal[64]], _utils.uint64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 4607182418800017408, dtype=xp.uint64, device=device),
                xp.full(shape, 4607231459784622177, dtype=xp.uint64, device=device),
                xp.full(shape, 4607281034790536564, dtype=xp.uint64, device=device),
                xp.full(shape, 4607331149632871368, dtype=xp.uint64, device=device),
                xp.full(shape, 4607381810190059791, dtype=xp.uint64, device=device),
                xp.full(shape, 4607433022404546978, dtype=xp.uint64, device=device),
                xp.full(shape, 4607484792283487057, dtype=xp.uint64, device=device),
                xp.full(shape, 4607537125899447776, dtype=xp.uint64, device=device),
                xp.full(shape, 4607590029391122811, dtype=xp.uint64, device=device),
                xp.full(shape, 4607643508964051829, dtype=xp.uint64, device=device),
                xp.full(shape, 4607697570891348394, dtype=xp.uint64, device=device),
                xp.full(shape, 4607752221514435798, dtype=xp.uint64, device=device),
                xp.full(shape, 4607807467243790904, dtype=xp.uint64, device=device),
                xp.full(shape, 4607863314559696093, dtype=xp.uint64, device=device),
                xp.full(shape, 4607919770012999393, dtype=xp.uint64, device=device),
                xp.full(shape, 4607976840225882891, dtype=xp.uint64, device=device),
                xp.full(shape, 4608034531892639509, dtype=xp.uint64, device=device),
                xp.full(shape, 4608092851780458239, dtype=xp.uint64, device=device),
                xp.full(shape, 4608151806730217931, dtype=xp.uint64, device=device),
                xp.full(shape, 4608211403657289719, dtype=xp.uint64, device=device),
                xp.full(shape, 4608271649552348194, dtype=xp.uint64, device=device),
                xp.full(shape, 4608332551482191402, dtype=xp.uint64, device=device),
                xp.full(shape, 4608394116590569773, dtype=xp.uint64, device=device),
                xp.full(shape, 4608456352099024080, dtype=xp.uint64, device=device),
                xp.full(shape, 4608519265307732519, dtype=xp.uint64, device=device),
                xp.full(shape, 4608582863596367015, dtype=xp.uint64, device=device),
                xp.full(shape, 4608647154424958850, dtype=xp.uint64, device=device),
                xp.full(shape, 4608712145334773722, dtype=xp.uint64, device=device),
                xp.full(shape, 4608777843949196329, dtype=xp.uint64, device=device),
                xp.full(shape, 4608844257974624584, dtype=xp.uint64, device=device),
                xp.full(shape, 4608911395201373573, dtype=xp.uint64, device=device),
                xp.full(shape, 4608979263504589349, dtype=xp.uint64, device=device),
                xp.full(shape, 4609047870845172685, dtype=xp.uint64, device=device),
                xp.full(shape, 4609117225270712879, dtype=xp.uint64, device=device),
                xp.full(shape, 4609187334916431732, dtype=xp.uint64, device=device),
                xp.full(shape, 4609258208006137801, dtype=xp.uint64, device=device),
                xp.full(shape, 4609329852853191047, dtype=xp.uint64, device=device),
                xp.full(shape, 4609402277861477986, dtype=xp.uint64, device=device),
                xp.full(shape, 4609475491526397459, dtype=xp.uint64, device=device),
                xp.full(shape, 4609549502435857133, dtype=xp.uint64, device=device),
                xp.full(shape, 4609624319271280859, dtype=xp.uint64, device=device),
                xp.full(shape, 4609699950808626998, dtype=xp.uint64, device=device),
                xp.full(shape, 4609776405919417829, dtype=xp.uint64, device=device),
                xp.full(shape, 4609853693571780176, dtype=xp.uint64, device=device),
                xp.full(shape, 4609931822831497360, dtype=xp.uint64, device=device),
                xp.full(shape, 4610010802863072613, dtype=xp.uint64, device=device),
                xp.full(shape, 4610090642930804061, dtype=xp.uint64, device=device),
                xp.full(shape, 4610171352399871423, dtype=xp.uint64, device=device),
                xp.full(shape, 4610252940737434541, dtype=xp.uint64, device=device),
                xp.full(shape, 4610335417513743867, dtype=xp.uint64, device=device),
                xp.full(shape, 4610418792403263047, dtype=xp.uint64, device=device),
                xp.full(shape, 4610503075185803730, dtype=xp.uint64, device=device),
                xp.full(shape, 4610588275747672732, dtype=xp.uint64, device=device),
                xp.full(shape, 4610674404082831691, dtype=xp.uint64, device=device),
                xp.full(shape, 4610761470294069353, dtype=xp.uint64, device=device),
                xp.full(shape, 4610849484594186620, dtype=xp.uint64, device=device),
                xp.full(shape, 4610938457307194503, dtype=xp.uint64, device=device),
                xp.full(shape, 4611028398869525125, dtype=xp.uint64, device=device),
                xp.full(shape, 4611119319831255903, dtype=xp.uint64, device=device),
                xp.full(shape, 4611211230857347062, dtype=xp.uint64, device=device),
                xp.full(shape, 4611304142728892634, dtype=xp.uint64, device=device),
                xp.full(shape, 4611398066344385063, dtype=xp.uint64, device=device),
                xp.full(shape, 4611493012720993600, dtype=xp.uint64, device=device),
                xp.full(shape, 4611588992995856600, dtype=xp.uint64, device=device),
            ],
            axis=0,
        )
    )
)


def exp[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    """Correctly-rounded natural exponential function for binary32 value."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = exp_impl(xp, shape, device, x)
    return out


def exp_impl[Shape: tuple[int, ...], Device: _utils.Device](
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
    z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = xp.astype(x, xp.float64)
    a: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    a = (xp.full(shape, 1.4426950408889634, dtype=xp.float64, device=device)) * (z)
    u: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    u = (a) + (xp.full(shape, 105553116266496.0, dtype=xp.float64, device=device))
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
            lambda shape, ux: (
                (
                    _utils._cast_bool(
                        xp,
                        (ux)
                        > (xp.full(shape, 2237850670, dtype=xp.uint32, device=device)),
                    )
                )
                | (
                    _utils._cast_bool(
                        xp,
                        (ux)
                        < (xp.full(shape, 1871937854, dtype=xp.uint32, device=device)),
                    )
                )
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
                    (ux) < (xp.full(shape, 1871937854, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                ux=ux,
            )
            if xp.any(cond_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, z: xp.astype(
                        (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                        + (
                            (z)
                            * (
                                (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                                + (
                                    (z)
                                    * (
                                        xp.full(
                                            shape, 0.5, dtype=xp.float64, device=device
                                        )
                                    )
                                )
                            )
                        ),
                        xp.float32,
                    ),
                    out,
                    ...,
                    shape=shape,
                    z=z,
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
                lambda shape, ux: _utils._cast_bool(
                    xp,
                    (ux)
                    >= (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                ux=ux,
            )
            if xp.any(cond_0_0):
                cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, ux: _utils._cast_bool(
                        xp,
                        (ux)
                        > (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    ux=ux,
                )
                if xp.any(cond_0_1):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape, x: (x) + (x),
                        out,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1,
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
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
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
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, t: _utils._cast_bool(
                    xp,
                    (_utils._view_float32_as_uint32(xp, t))
                    > (xp.full(shape, 3268316864, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                t=t,
            )
            if xp.any(cond_0_0_1):
                y: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                y = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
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
                            (
                                (z)
                                + (
                                    xp.full(
                                        shape,
                                        103.27892990343184,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                            * (
                                xp.full(
                                    shape,
                                    1.0108231726433641e-45,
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
                    cond_0_0_1,
                    lambda shape, y: _utils._fmax(
                        xp,
                        y,
                        xp.full(
                            shape,
                            3.503246160812043e-46,
                            dtype=xp.float64,
                            device=device,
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
                    cond_0_0_1,
                    lambda shape, y: xp.astype(y, xp.float32),
                    r,
                    ...,
                    shape=shape,
                    y=y,
                )
                out = _utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda shape, r: r, out, ..., shape=shape, r=r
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
                lambda shape, t: (
                    (
                        _utils._cast_bool(
                            xp,
                            (
                                (_utils._view_float32_as_uint32(xp, t))
                                >> (xp.full(shape, 31, dtype=xp.uint32, device=device))
                            )
                            == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (_utils._view_float32_as_uint32(xp, t))
                            > (
                                xp.full(
                                    shape, 1118925335, dtype=xp.uint32, device=device
                                )
                            ),
                        )
                    )
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                t=t,
            )
            if xp.any(cond_0_0_1_2):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(
                        shape, float("inf"), dtype=xp.float32, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2,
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
        ia: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ia = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, u: (
                (xp.full(shape, 105553116266496.0, dtype=xp.float64, device=device))
                - (u)
            ),
            ia,
            ...,
            shape=shape,
            u=u,
        )
        h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, a, ia: (a) + (ia),
            h,
            ...,
            shape=shape,
            a=a,
            ia=ia,
        )
        sv: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        sv = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, u: _utils._view_uint64_as_float64(
                xp,
                (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut_0),
                        (_utils._view_float64_as_uint64(xp, u))
                        & (xp.full(shape, 63, dtype=xp.uint64, device=device)),
                    )
                )
                + (
                    (
                        (_utils._view_float64_as_uint64(xp, u))
                        >> (xp.full(shape, 6, dtype=xp.uint64, device=device))
                    )
                    << (xp.full(shape, 52, dtype=xp.uint64, device=device))
                ),
            ),
            sv,
            ...,
            shape=shape,
            u=u,
        )
        h2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h2 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, h: (h) * (h), h2, ..., shape=shape, h=h
        )
        r_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, h2, sv: (
                (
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
                * (sv)
            ),
            r_0_1,
            ...,
            shape=shape,
            h=h,
            h2=h2,
            sv=sv,
        )
        ub: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        ub = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_0_1: xp.astype(r_0_1, xp.float32),
            ub,
            ...,
            shape=shape,
            r_0_1=r_0_1,
        )
        lb: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        lb = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_0_1: xp.astype(
                (r_0_1)
                - (
                    (r_0_1)
                    * (xp.full(shape, 1.45e-10, dtype=xp.float64, device=device))
                ),
                xp.float32,
            ),
            lb,
            ...,
            shape=shape,
            r_0_1=r_0_1,
        )
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ub, lb: _utils._cast_bool(xp, (ub) != (lb)),
            cond_0_1_2,
            ...,
            shape=shape,
            ub=ub,
            lb=lb,
        )
        if xp.any(cond_0_1_2):
            h = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, z, ia: (
                    (
                        (
                            (
                                xp.full(
                                    shape,
                                    1.442695040255785,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (z)
                        )
                        + (ia)
                    )
                    + (
                        (
                            xp.full(
                                shape,
                                6.331784189566044e-10,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (z)
                    )
                ),
                h,
                ...,
                shape=shape,
                z=z,
                ia=ia,
            )
            s: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            s = _utils._apply_where_with_out(
                xp, cond_0_1_2, lambda shape, sv: sv, s, ..., shape=shape, sv=sv
            )
            h2 = _utils._apply_where_with_out(
                xp, cond_0_1_2, lambda shape, h: (h) * (h), h2, ..., shape=shape, h=h
            )
            w: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            w = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, s, h: (s) * (h),
                w,
                ...,
                shape=shape,
                s=s,
                h=h,
            )
            r_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, s, w, h, h2: (
                    (s)
                    + (
                        (w)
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
                r_0_1,
                ...,
                shape=shape,
                s=s,
                w=w,
                h=h,
                h2=h2,
            )
            ub = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_0_1: xp.astype(r_0_1, xp.float32),
                ub,
                ...,
                shape=shape,
                r_0_1=r_0_1,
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
