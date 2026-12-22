# Correctly-rounded hyperbolic cosine function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary32/cosh/coshf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils


def cosh[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    """Correctly-rounded hyperbolic cosine function for binary32 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = cosh_impl(xp, device, x)
    return out


def cosh_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    c: utils.ShapedArray[tuple[typing.Literal[4]], Device, utils.float64]
    c = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.021660849391257477, dtype=xp.float64, device=device),
            xp.full((), 0.0002345984913513542, dtype=xp.float64, device=device),
            xp.full((), 0.0000016938658699950235, dtype=xp.float64, device=device),
        ],
        axis=0,
    )
    ch: utils.ShapedArray[tuple[typing.Literal[7]], Device, utils.float64]
    ch = xp.stack(
        [
            xp.full((), 1, dtype=xp.float64, device=device),
            xp.full((), 0.02166084939249829, dtype=xp.float64, device=device),
            xp.full((), 0.0002345961982022468, dtype=xp.float64, device=device),
            xp.full((), 0.0000016938509724129055, dtype=xp.float64, device=device),
            xp.full((), 0.000000009172562701702629, dtype=xp.float64, device=device),
            xp.full((), 0.00000000003973729405780548, dtype=xp.float64, device=device),
            xp.full(
                (), 0.00000000000014345723178374038, dtype=xp.float64, device=device
            ),
        ],
        axis=0,
    )
    tb: utils.ShapedArray[tuple[typing.Literal[32]], Device, utils.uint64]
    tb = xp.stack(
        [
            xp.full((), 4602678819172646912, dtype=xp.uint64, device=device),
            xp.full((), 4602777435163166068, dtype=xp.uint64, device=device),
            xp.full((), 4602878210562689295, dtype=xp.uint64, device=device),
            xp.full((), 4602981192656116561, dtype=xp.uint64, device=device),
            xp.full((), 4603086429763752315, dtype=xp.uint64, device=device),
            xp.full((), 4603193971263977898, dtype=xp.uint64, device=device),
            xp.full((), 4603303867616420408, dtype=xp.uint64, device=device),
            xp.full((), 4603416170385628897, dtype=xp.uint64, device=device),
            xp.full((), 4603530932265269013, dtype=xp.uint64, device=device),
            xp.full((), 4603648207102847435, dtype=xp.uint64, device=device),
            xp.full((), 4603768049924977698, dtype=xp.uint64, device=device),
            xp.full((), 4603890516963199277, dtype=xp.uint64, device=device),
            xp.full((), 4604015665680362023, dtype=xp.uint64, device=device),
            xp.full((), 4604143554797588354, dtype=xp.uint64, device=device),
            xp.full((), 4604274244321825833, dtype=xp.uint64, device=device),
            xp.full((), 4604407795574003077, dtype=xp.uint64, device=device),
            xp.full((), 4604544271217802189, dtype=xp.uint64, device=device),
            xp.full((), 4604683735289061236, dtype=xp.uint64, device=device),
            xp.full((), 4604826253225820551, dtype=xp.uint64, device=device),
            xp.full((), 4604971891899026963, dtype=xp.uint64, device=device),
            xp.full((), 4605120719643910363, dtype=xp.uint64, device=device),
            xp.full((), 4605272806292047333, dtype=xp.uint64, device=device),
            xp.full((), 4605428223204126864, dtype=xp.uint64, device=device),
            xp.full((), 4605587043303433565, dtype=xp.uint64, device=device),
            xp.full((), 4605749341110064045, dtype=xp.uint64, device=device),
            xp.full((), 4605915192775892551, dtype=xp.uint64, device=device),
            xp.full((), 4606084676120302236, dtype=xp.uint64, device=device),
            xp.full((), 4606257870666698857, dtype=xp.uint64, device=device),
            xp.full((), 4606434857679824007, dtype=xp.uint64, device=device),
            xp.full((), 4606615720203885407, dtype=xp.uint64, device=device),
            xp.full((), 4606800543101522138, dtype=xp.uint64, device=device),
            xp.full((), 4606989413093623104, dtype=xp.uint64, device=device),
        ],
        axis=0,
    )
    iln2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    iln2 = xp.full((), 46.16624130844683, dtype=xp.float64, device=device)
    t: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    t = x
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    z = xp.astype(x, utils.float64)
    ax: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    ax = (utils._view_float32_as_uint32(xp, t)) << (
        xp.full((), 1, dtype=xp.uint32, device=device)
    )
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    if True:  # scope
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond = utils._cast_bool(
            xp, (ax) > (xp.full((), 2238032376, dtype=xp.uint32, device=device))
        )
        if xp.any(cond):
            if True:  # scope
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda ax: utils._cast_bool(
                        xp,
                        (ax)
                        >= (xp.full((), 4278190080, dtype=xp.uint32, device=device)),
                    ),
                    cond_0,
                    ...,
                    ax=ax,
                )
                if xp.any(cond_0):
                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp, cond_0, lambda x: (x) * (x), out, ..., x=x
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

            r: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            r = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), float("inf"), dtype=xp.float32, device=device),
                r,
                ...,
            )
            if True:  # scope
                out = utils._apply_where_with_out(xp, cond, lambda r: r, out, ..., r=r)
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
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1 = utils._cast_bool(
            xp, (ax) < (xp.full((), 2080374784, dtype=xp.uint32, device=device))
        )
        if xp.any(cond_0_1):
            if True:  # scope
                cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    (), dtype=xp.bool, device=device
                )
                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda ax: utils._cast_bool(
                        xp,
                        (ax)
                        < (xp.full((), 1946157056, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_0,
                    ...,
                    ax=ax,
                )
                if xp.any(cond_0_0):
                    if True:  # scope
                        cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros((), dtype=xp.bool, device=device)
                        )
                        cond_0_1_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda ax: utils._cast_bool(
                                xp,
                                (ax)
                                < (
                                    xp.full(
                                        (), 1711276032, dtype=xp.uint32, device=device
                                    )
                                ),
                            ),
                            cond_0_1_0,
                            ...,
                            ax=ax,
                        )
                        if xp.any(cond_0_1_0):
                            if True:  # scope
                                out = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda x: utils.mul_add_float32(
                                        xp,
                                        xp.abs(x),
                                        xp.full(
                                            (),
                                            0.000000029802322,
                                            dtype=xp.float32,
                                            device=device,
                                        ),
                                        xp.full((), 1, dtype=xp.float32, device=device),
                                    ),
                                    out,
                                    ...,
                                    x=x,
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

                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda cond_0_0, r_return: (cond_0_0) & (~(r_return)),
                            cond_0_0,
                            ...,
                            cond_0_0=cond_0_0,
                            r_return=r_return,
                        )

                    if True:  # scope
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda x: (
                                (
                                    (
                                        (
                                            xp.full(
                                                (), 0.5, dtype=xp.float32, device=device
                                            )
                                        )
                                        * (x)
                                    )
                                    * (x)
                                )
                                + (xp.full((), 1, dtype=xp.float32, device=device))
                            ),
                            out,
                            ...,
                            x=x,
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

                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda cond_0_1, r_return: (cond_0_1) & (~(r_return)),
                    cond_0_1,
                    ...,
                    cond_0_1=cond_0_1,
                    r_return=r_return,
                )

            cp: utils.ShapedArray[tuple[typing.Literal[4]], Device, utils.float64]
            cp = xp.stack(
                [
                    xp.full((), 0.4999999999999984, dtype=xp.float64, device=device),
                    xp.full((), 0.04166666666748819, dtype=xp.float64, device=device),
                    xp.full((), 0.0013888887416776143, dtype=xp.float64, device=device),
                    xp.full(
                        (), 0.000024812354013894482, dtype=xp.float64, device=device
                    ),
                ],
                axis=0,
            )
            z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            z2 = utils._apply_where_with_out(
                xp, cond_0_1, lambda z: (z) * (z), z2, ..., z=z
            )
            z4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            z4 = utils._apply_where_with_out(
                xp, cond_0_1, lambda z2: (z2) * (z2), z4, ..., z2=z2
            )
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda z2, cp, z4: xp.astype(
                        (xp.full((), 1, dtype=xp.float64, device=device))
                        + (
                            (z2)
                            * (
                                (((cp)[0]) + ((z2) * ((cp)[1])))
                                + ((z4) * (((cp)[2]) + ((z2) * ((cp)[3]))))
                            )
                        ),
                        utils.float32,
                    ),
                    out,
                    ...,
                    z2=z2,
                    cp=cp,
                    z4=z4,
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

    a: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    a = (iln2) * (z)
    ia: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ia = xp.round(a)
    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h = (a) - (ia)
    h2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    h2 = (h) * (h)
    ja: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    ja = (ia) + (xp.full((), 6755399441055744, dtype=xp.float64, device=device))
    jp: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    jp = xp.astype(utils._view_float64_as_uint64(xp, ja), utils.int64)
    jm: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        (), dtype=xp.int64, device=device
    )
    jm = -(jp)
    sp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    sp = utils._view_uint64_as_float64(
        xp,
        (
            (tb)[
                xp.astype(
                    (jp) & (xp.full((), 31, dtype=xp.int64, device=device)), xp.uint64
                )
            ]
        )
        + (
            (
                xp.astype(
                    (jp) >> (xp.full((), 5, dtype=xp.int64, device=device)),
                    utils.uint64,
                )
            )
            << (xp.full((), 52, dtype=xp.uint64, device=device))
        ),
    )
    sm: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    sm = utils._view_uint64_as_float64(
        xp,
        (
            (tb)[
                xp.astype(
                    (jm) & (xp.full((), 31, dtype=xp.int64, device=device)), xp.uint64
                )
            ]
        )
        + (
            (
                xp.astype(
                    (jm) >> (xp.full((), 5, dtype=xp.int64, device=device)),
                    utils.uint64,
                )
            )
            << (xp.full((), 52, dtype=xp.uint64, device=device))
        ),
    )
    te: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    te = ((c)[0]) + ((h2) * ((c)[2]))
    to: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    to = ((c)[1]) + ((h2) * ((c)[3]))
    rp: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    rp = (sp) * ((te) + ((h) * (to)))
    rm: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    rm = (sm) * ((te) - ((h) * (to)))
    r_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        (), dtype=xp.float64, device=device
    )
    r_0 = (rp) + (rm)
    ub: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    ub = xp.astype(r_0, utils.float32)
    lb: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    lb = xp.astype(
        (r_0)
        - ((xp.full((), 0.000000000145, dtype=xp.float64, device=device)) * (r_0)),
        utils.float32,
    )
    if True:  # scope
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            (), dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._cast_bool(xp, (ub) != (lb))
        if xp.any(cond_0_1_2):
            iln2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            iln2h = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda: xp.full((), 46.16624128818512, dtype=xp.float64, device=device),
                iln2h,
                ...,
            )
            iln2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                (), dtype=xp.float64, device=device
            )
            iln2l = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda: xp.full(
                    (), 0.00000002026170940661134, dtype=xp.float64, device=device
                ),
                iln2l,
                ...,
            )
            h = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda iln2h, z, ia, iln2l: (((iln2h) * (z)) - (ia)) + ((iln2l) * (z)),
                h,
                ...,
                iln2h=iln2h,
                z=z,
                ia=ia,
                iln2l=iln2l,
            )
            h2 = utils._apply_where_with_out(
                xp, cond_0_1_2, lambda h: (h) * (h), h2, ..., h=h
            )
            te = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda ch, h2: (
                    (((ch)[0]) + ((h2) * ((ch)[2])))
                    + (((h2) * (h2)) * (((ch)[4]) + ((h2) * ((ch)[6]))))
                ),
                te,
                ...,
                ch=ch,
                h2=h2,
            )
            to = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda ch, h2: ((ch)[1]) + ((h2) * (((ch)[3]) + ((h2) * ((ch)[5])))),
                to,
                ...,
                ch=ch,
                h2=h2,
            )
            r_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda sp, te, h, to, sm: (
                    ((sp) * ((te) + ((h) * (to)))) + ((sm) * ((te) - ((h) * (to))))
                ),
                r_0,
                ...,
                sp=sp,
                te=te,
                h=h,
                to=to,
                sm=sm,
            )
            ub = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda r_0: xp.astype(r_0, utils.float32),
                ub,
                ...,
                r_0=r_0,
            )

    if True:  # scope
        out = ub
        return out

    return out
