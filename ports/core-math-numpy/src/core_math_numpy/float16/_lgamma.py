# Correctly-rounded logarithm of the absolute value of the gamma function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/lgamma/lgammaf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["lgamma"]

import typing

import numpy

from .. import _utils

lut_0_1_2: typing.Final[
    numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(1.0),
        numpy.float64(0.9411764705882353),
        numpy.float64(0.8888888888888888),
        numpy.float64(0.8421052631578947),
        numpy.float64(0.8),
        numpy.float64(0.7619047619047619),
        numpy.float64(0.7272727272727273),
        numpy.float64(0.6956521739130435),
        numpy.float64(0.6666666666666666),
        numpy.float64(0.64),
        numpy.float64(0.6153846153846154),
        numpy.float64(0.5925925925925926),
        numpy.float64(0.5714285714285714),
        numpy.float64(0.5517241379310345),
        numpy.float64(0.5333333333333333),
        numpy.float64(0.5161290322580645),
    ],
    shape=(16,),
    dtype=numpy.float64,
)
lut_0_1: typing.Final[
    numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(9.372730068330667e-18),
        numpy.float64(0.06062462181643487),
        numpy.float64(0.11778303565638353),
        numpy.float64(0.17185025692665928),
        numpy.float64(0.2231435513142097),
        numpy.float64(0.2719337154836418),
        numpy.float64(0.3184537311185346),
        numpy.float64(0.3629054936893685),
        numpy.float64(0.40546510810816444),
        numpy.float64(0.4462871026284195),
        numpy.float64(0.48550781578170077),
        numpy.float64(0.5232481437645479),
        numpy.float64(0.5596157879354228),
        numpy.float64(0.5947071077466928),
        numpy.float64(0.6286086594223742),
        numpy.float64(0.661398482245365),
    ],
    shape=(16,),
    dtype=numpy.float64,
)
lut_0_1_2_3: typing.Final[
    numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(-21.02242974712385),
        numpy.float64(-5.2778355372066486),
        numpy.float64(1.0000000000070894),
        numpy.float64(-2.5841418677193797),
        numpy.float64(-1.6593264187887429),
        numpy.float64(-1.291958597504499),
        numpy.float64(-1.1075438471412518),
        numpy.float64(-1.0223486918257203),
    ],
    shape=(8,),
    dtype=numpy.float64,
)
lut_0_1_2_3_4: typing.Final[
    numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(-41.71231062445876),
        numpy.float64(-8.19318858118602),
        numpy.float64(-3.5633472115484848),
        numpy.float64(-2.1293437187570254),
        numpy.float64(-1.491491016168074),
        numpy.float64(-1.2138533890414456),
        numpy.float64(-1.0760801136819742),
        numpy.float64(-1.0134457501866234),
    ],
    shape=(8,),
    dtype=numpy.float64,
)
lut_0_1_2_3_4_5_6_7_8: typing.Final[
    numpy.ndarray[tuple[typing.Literal[7]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(-44.80915068895768),
        numpy.float64(-9.412835290371454),
        numpy.float64(-3.443662014713007),
        numpy.float64(-1.4777007076373339),
        numpy.float64(-0.6141091163391442),
        numpy.float64(-0.23157674609865453),
        numpy.float64(-0.048874810545154704),
    ],
    shape=(7,),
    dtype=numpy.float64,
)
lut_0_1_2_3_4_5_6_7_8_9: typing.Final[
    numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(-82.27591560063709),
        numpy.float64(-14.56281571764002),
        numpy.float64(-5.201990312146981),
        numpy.float64(-2.293271883973741),
        numpy.float64(-1.0742628098109357),
        numpy.float64(-0.44083977020065385),
        numpy.float64(-0.15523770855500355),
        numpy.float64(-0.027342864372157546),
    ],
    shape=(8,),
    dtype=numpy.float64,
)


def as_r7(
    x: _utils.Scalar[numpy.float64],
    c: numpy.ndarray[tuple[int], numpy.dtype[numpy.float64]],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    return numpy.array(
        (
            (((x) - ((c)[numpy.uintp(0)])) * ((x) - ((c)[numpy.uintp(1)])))
            * (((x) - ((c)[numpy.uintp(2)])) * ((x) - ((c)[numpy.uintp(3)])))
        )
        * (
            (((x) - ((c)[numpy.uintp(4)])) * ((x) - ((c)[numpy.uintp(5)])))
            * ((x) - ((c)[numpy.uintp(6)]))
        )
    )


def as_r8(
    x: _utils.Scalar[numpy.float64],
    c: numpy.ndarray[tuple[int], numpy.dtype[numpy.float64]],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    return numpy.array(
        (
            (((x) - ((c)[numpy.uintp(0)])) * ((x) - ((c)[numpy.uintp(1)])))
            * (((x) - ((c)[numpy.uintp(2)])) * ((x) - ((c)[numpy.uintp(3)])))
        )
        * (
            (((x) - ((c)[numpy.uintp(4)])) * ((x) - ((c)[numpy.uintp(5)])))
            * (((x) - ((c)[numpy.uintp(6)])) * ((x) - ((c)[numpy.uintp(7)])))
        )
    )


def as_sinpi(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    x = numpy.array((x) - (numpy.float64(0.5)))
    x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x2 = numpy.array((x) * (x))
    x4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x4 = numpy.array((x2) * (x2))
    x8: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x8 = numpy.array((x4) * (x4))
    return numpy.array(
        ((numpy.float64(0.25)) - (x2))
        * (
            (
                ((numpy.float64(4.0)) + ((x2) * (numpy.float64(-3.7392088021786822))))
                + (
                    (x4)
                    * (
                        (numpy.float64(1.2780132969493234))
                        + ((x2) * (numpy.float64(-0.22899788751887007)))
                    )
                )
            )
            + (
                (x8)
                * (
                    (
                        (numpy.float64(0.025330969591019943))
                        + ((x2) * (numpy.float64(-0.0019036696909283705)))
                    )
                    + (
                        (x4)
                        * (
                            (numpy.float64(0.00010351520901665411))
                            + ((x2) * (numpy.float64(-4.131827870010798e-6)))
                        )
                    )
                )
            )
        )
    )


def as_ln(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t = numpy.array(x)
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    e = numpy.array(
        (
            (((t).view(numpy.uint64)) >> (numpy.uint64(52))) - (numpy.uint64(1023))
        ).astype(numpy.int32, casting="unsafe")
    )
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(
        ((((t).view(numpy.uint64)) >> (numpy.uint64(48))) & (numpy.uint64(15))).astype(
            numpy.int32, casting="unsafe"
        )
    )
    t = numpy.array(
        (
            (((t).view(numpy.uint64)) & (numpy.uint64(4503599627370495)))
            | (numpy.uint64(4607182418800017408))
        ).view(numpy.float64)
    )
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array(
        (((lut_0_1_2)[(i).astype(numpy.uintp, casting="unsafe")]) * (t))
        - (numpy.float64(1.0))
    )
    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2 = numpy.array((z) * (z))
    z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z4 = numpy.array((z2) * (z2))
    return numpy.array(
        (
            (
                ((e).astype(numpy.float64, casting="safe"))
                * (numpy.float64(0.6931471805599453))
            )
            + ((lut_0_1)[(i).astype(numpy.uintp, casting="unsafe")])
        )
        + (
            (z)
            * (
                (
                    (
                        (numpy.float64(0.9999999999999756))
                        + ((z) * (numpy.float64(-0.4999999999895039)))
                    )
                    + (
                        (z2)
                        * (
                            (numpy.float64(0.33333333159684553))
                            + ((z) * (numpy.float64(-0.2499998558809608)))
                        )
                    )
                )
                + (
                    (z4)
                    * (
                        (
                            (numpy.float64(0.19999326364239384))
                            + ((z) * (numpy.float64(-0.16648082067582767)))
                        )
                        + (
                            (z2)
                            * (
                                (numpy.float64(0.13983949497072432))
                                + ((z) * (numpy.float64(-0.09792103500684109)))
                            )
                        )
                    )
                )
            )
        )
    )


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def lgamma(
    xf16: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
) -> tuple[
    numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float16]],
    numpy.ndarray[_utils.S_co, numpy.dtype[numpy.int32]],
]:
    """Correctly-rounded logarithm of the absolute value of the gamma function for binary16 value."""
    return lgamma_vectorised(xf16)  # type: ignore[return-value]


def lgamma_scalar(
    xf16: _utils.Scalar[numpy.float16],
) -> tuple[_utils.Scalar[numpy.float16], _utils.Scalar[numpy.int32]]:
    signgam = numpy.zeros(shape=(), dtype=numpy.int32)
    out = lgamma_scalar_impl(xf16, signgam)
    return out, signgam


def lgamma_scalar_impl(
    xf16: _utils.Scalar[numpy.float16], signgam: _utils.Scalar[numpy.int32]
) -> _utils.Scalar[numpy.float16]:
    xf16 = numpy.array(xf16, copy=True)
    x: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    x = numpy.array((xf16).astype(numpy.float32, casting="safe"))
    fx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    fx = numpy.array(
        (numpy.floor((x).astype(numpy.float64, casting="safe"))).astype(
            numpy.float32, casting="unsafe"
        )
    )
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ax = numpy.array(numpy.abs(x))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(ax)
    if ((t).view(numpy.uint32)) >= (numpy.uint32(2139095040)):
        if ((t).view(numpy.uint32)) == (numpy.uint32(2139095040)):
            signgam[()] = numpy.int32(1)
            return numpy.array(numpy.float16(numpy.inf))

        return numpy.array(((x) + (x)).astype(numpy.float16, casting="unsafe"))

    if (fx) == (x):
        if (x) <= (numpy.float32(0.0)):
            t = numpy.array(x)
            if (((t).view(numpy.uint32)) << (numpy.uint32(1))) == (numpy.uint32(0)):
                signgam[()] = (
                    (numpy.uint32(1))
                    - (
                        (numpy.uint32(2))
                        * (((t).view(numpy.uint32)) >> (numpy.uint32(31)))
                    )
                ).view(numpy.int32)

            return numpy.array(numpy.float16(numpy.inf))

        if ((x) == (numpy.float32(1.0))) or ((x) == (numpy.float32(2.0))):
            signgam[()] = numpy.int32(1)
            return numpy.array(numpy.float16(0.0))

    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s = numpy.array((x).astype(numpy.float64, casting="safe"))
    if (fx) >= (numpy.float32(0.0)):
        signgam[()] = numpy.int32(1)
    else:
        signgam[()] = (numpy.int32(1)) - (
            (((fx).astype(numpy.int32, casting="unsafe")) & (numpy.int32(1)))
            << (numpy.int32(1))
        )

    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((ax).astype(numpy.float64, casting="safe"))
    f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    if (ax) < (numpy.float32(0.66015625)):
        f = numpy.array(
            (
                (((numpy.float64(4.246153550603663)) * (s)) * (as_r8(s, lut_0_1_2_3)))
                / (as_r8(s, lut_0_1_2_3_4))
            )
            - (as_ln(z))
        )
    else:
        if (ax) > (numpy.float32(3.3730965)):
            if (x) >= (numpy.float32(8180.0)):
                r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.zeros(
                    (), dtype=numpy.float16
                )
                if (x) > (numpy.float32(8180.0)):
                    r = numpy.array(numpy.float16(numpy.inf))
                else:
                    r = numpy.array(numpy.float16(65500.0))

                return numpy.array(r)

            lz: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            lz = numpy.array(as_ln(z))
            f = numpy.array(
                (((z) - (numpy.float64(0.5))) * ((lz) - (numpy.float64(1.0))))
                + (numpy.float64(0.4189385332046727))
            )
            iz: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            iz = numpy.array((numpy.float64(1.0)) / (z))
            iz2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            iz2 = numpy.array((iz) * (iz))
            if (ax) > (numpy.float32(1198.0)):
                f = numpy.array((f) + ((iz) * (numpy.float64(0.08333333333333333))))
            else:
                if (ax) > (numpy.float32(73.90082)):
                    f = numpy.array(
                        (f)
                        + (
                            (iz)
                            * (
                                (numpy.float64(0.08333333332119137))
                                + ((iz2) * (numpy.float64(-0.002777571142708969)))
                            )
                        )
                    )
                else:
                    if (ax) > (numpy.float32(10.666667)):
                        iz4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                            numpy.zeros((), dtype=numpy.float64)
                        )
                        iz4 = numpy.array((iz2) * (iz2))
                        f = numpy.array(
                            (f)
                            + (
                                (iz)
                                * (
                                    (
                                        (numpy.float64(0.08333333333290953))
                                        + (
                                            (iz2)
                                            * (numpy.float64(-0.0027777773522524095))
                                        )
                                    )
                                    + (
                                        (iz4)
                                        * (
                                            (numpy.float64(0.0007935128869641844))
                                            + (
                                                (iz2)
                                                * (
                                                    numpy.float64(
                                                        -0.0005771890268644819
                                                    )
                                                )
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    else:
                        iz4_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                            numpy.zeros((), dtype=numpy.float64)
                        )
                        iz4_0 = numpy.array((iz2) * (iz2))
                        iz8: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                            numpy.zeros((), dtype=numpy.float64)
                        )
                        iz8 = numpy.array((iz4_0) * (iz4_0))
                        p: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                            numpy.zeros((), dtype=numpy.float64)
                        )
                        p = numpy.array(
                            (
                                (
                                    (numpy.float64(0.08333333333309598))
                                    + ((iz2) * (numpy.float64(-0.002777777717605562)))
                                )
                                + (
                                    (iz4_0)
                                    * (
                                        (numpy.float64(0.0007936447627791816))
                                        + (
                                            (iz2)
                                            * (numpy.float64(-0.0005949176485969618))
                                        )
                                    )
                                )
                            )
                            + (
                                (iz8)
                                * (
                                    (
                                        (numpy.float64(0.0008316045241367893))
                                        + (
                                            (iz2)
                                            * (numpy.float64(-0.0017144163881980096))
                                        )
                                    )
                                    + (
                                        (iz4_0)
                                        * (
                                            (numpy.float64(0.003738059988828462))
                                            + (
                                                (iz2)
                                                * (numpy.float64(-0.00511695529630956))
                                            )
                                        )
                                    )
                                )
                            )
                        )
                        f = numpy.array((f) + ((iz) * (p)))

            if (x) < (numpy.float32(0.0)):
                f = numpy.array(((numpy.float64(1.1447298858494002)) - (f)) - (lz))
                lp: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                lp = numpy.array(
                    as_ln(
                        numpy.array(
                            as_sinpi(
                                numpy.array(
                                    ((x) - (fx)).astype(numpy.float64, casting="safe")
                                )
                            )
                        )
                    )
                )
                f = numpy.array((f) - (lp))

        else:
            f = numpy.array(
                (
                    (
                        (((z) - (numpy.float64(1.0))) * ((z) - (numpy.float64(2.0))))
                        * (numpy.float64(4.949273735344536))
                    )
                    * (as_r7(z, lut_0_1_2_3_4_5_6_7_8))
                )
                / (as_r8(z, lut_0_1_2_3_4_5_6_7_8_9))
            )
            if (x) < (numpy.float32(0.0)):
                if (((t).view(numpy.uint32)) < (numpy.uint32(1076894611))) and (
                    ((t).view(numpy.uint32)) > (numpy.uint32(1076860354))
                ):
                    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    h = numpy.array(
                        ((s) + (numpy.float64(2.7476826467274127)))
                        - (numpy.float64(9.055340329338315e-17))
                    )
                    h2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    h2 = numpy.array((h) * (h))
                    h4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    h4 = numpy.array((h2) * (h2))
                    f = numpy.array(
                        (h)
                        * (
                            (
                                (
                                    (numpy.float64(-1.9143501856115988))
                                    + ((h) * (numpy.float64(9.57518947570967)))
                                )
                                + (
                                    (h2)
                                    * (
                                        (numpy.float64(-20.095134916873302))
                                        + ((h) * (numpy.float64(62.627282710722085)))
                                    )
                                )
                            )
                            + (
                                (h4)
                                * (
                                    (
                                        (numpy.float64(-194.766146075866))
                                        + ((h) * (numpy.float64(646.9063894581668)))
                                    )
                                    + (
                                        (h2)
                                        * (
                                            (numpy.float64(-2194.0017863504936))
                                            + (
                                                (h)
                                                * (numpy.float64(7596.5102418865035))
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    )
                else:
                    if (((t).view(numpy.uint32)) > (numpy.uint32(1075637451))) and (
                        ((t).view(numpy.uint32)) < (numpy.uint32(1075680714))
                    ):
                        h_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                            numpy.zeros((), dtype=numpy.float64)
                        )
                        h_0 = numpy.array(
                            ((s) + (numpy.float64(2.4570247382208006)))
                            + (numpy.float64(3.7075610815513266e-17))
                        )
                        h2_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                            numpy.zeros((), dtype=numpy.float64)
                        )
                        h2_0 = numpy.array((h_0) * (h_0))
                        h4_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                            numpy.zeros((), dtype=numpy.float64)
                        )
                        h4_0 = numpy.array((h2_0) * (h2_0))
                        f = numpy.array(
                            (h_0)
                            * (
                                (
                                    (
                                        (numpy.float64(1.5156034480216574))
                                        + ((h_0) * (numpy.float64(4.858320951634164)))
                                    )
                                    + (
                                        (h2_0)
                                        * (
                                            (numpy.float64(1.411291143065722))
                                            + (
                                                (h_0)
                                                * (numpy.float64(8.721782533183026))
                                            )
                                        )
                                    )
                                )
                                + (
                                    (h4_0)
                                    * (
                                        (
                                            (numpy.float64(5.8004160810161975))
                                            + (
                                                (h_0)
                                                * (numpy.float64(24.828757532203195))
                                            )
                                        )
                                        + ((h2_0) * (numpy.float64(23.995763760665245)))
                                    )
                                )
                            )
                        )
                    else:
                        if (((t).view(numpy.uint32)) > (numpy.uint32(1078534153))) and (
                            ((t).view(numpy.uint32)) < (numpy.uint32(1078542575))
                        ):
                            h_0_1: numpy.ndarray[
                                tuple[()], numpy.dtype[numpy.float64]
                            ] = numpy.zeros((), dtype=numpy.float64)
                            h_0_1 = numpy.array(
                                ((s) + (numpy.float64(3.14358088834998)))
                                + (numpy.float64(2.1818179852331714e-16))
                            )
                            h2_0_1: numpy.ndarray[
                                tuple[()], numpy.dtype[numpy.float64]
                            ] = numpy.zeros((), dtype=numpy.float64)
                            h2_0_1 = numpy.array((h_0_1) * (h_0_1))
                            h4_0_1: numpy.ndarray[
                                tuple[()], numpy.dtype[numpy.float64]
                            ] = numpy.zeros((), dtype=numpy.float64)
                            h4_0_1 = numpy.array((h2_0_1) * (h2_0_1))
                            f = numpy.array(
                                (h_0_1)
                                * (
                                    (
                                        (
                                            (numpy.float64(7.781884658131351))
                                            + (
                                                (h_0_1)
                                                * (numpy.float64(25.831338372388036))
                                            )
                                        )
                                        + (
                                            (h2_0_1)
                                            * (
                                                (numpy.float64(112.26898629717154))
                                                + (
                                                    (h_0_1)
                                                    * (numpy.float64(588.8907416229549))
                                                )
                                            )
                                        )
                                    )
                                    + (
                                        (h4_0_1)
                                        * (
                                            (
                                                (numpy.float64(3277.1937988413574))
                                                + (
                                                    (h_0_1)
                                                    * (
                                                        numpy.float64(
                                                            19024.282530470795
                                                        )
                                                    )
                                                )
                                            )
                                            + (
                                                (h2_0_1)
                                                * (numpy.float64(113553.17206745526))
                                            )
                                        )
                                    )
                                )
                            )
                        else:
                            f = numpy.array((numpy.float64(1.1447298858494002)) - (f))
                            lp_0: numpy.ndarray[
                                tuple[()], numpy.dtype[numpy.float64]
                            ] = numpy.zeros((), dtype=numpy.float64)
                            lp_0 = numpy.array(
                                as_ln(
                                    numpy.array(
                                        (
                                            as_sinpi(
                                                numpy.array(
                                                    ((x) - (fx)).astype(
                                                        numpy.float64, casting="safe"
                                                    )
                                                )
                                            )
                                        )
                                        * (z)
                                    )
                                )
                            )
                            f = numpy.array((f) - (lp_0))

    r_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.zeros(
        (), dtype=numpy.float16
    )
    r_0 = numpy.array((f).astype(numpy.float16, casting="unsafe"))
    return numpy.array(r_0)


lgamma_vectorised = numpy.vectorize(
    lgamma_scalar,
    otypes=[numpy.dtype(numpy.float16), numpy.dtype(numpy.int32)],
    signature="()->(),()",
)
