# Correctly-rounded biased argument natural logarithm function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/aa7673af82c86099079846d8b76e3fe9d2f8a58c/src/binary32/log1p/log1pf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils


def as_special(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    if ((t).view(numpy.uint32)) == (numpy.uint32(3212836864)):
        return numpy.array(numpy.float32(-numpy.inf))

    if ((t).view(numpy.uint32)) == (numpy.uint32(2139095040)):
        return numpy.array(x)

    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ax = numpy.array(((t).view(numpy.uint32)) << (numpy.uint32(1)))
    if (ax) > (numpy.uint32(4278190080)):
        return numpy.array((x) + (x))

    return numpy.array(numpy.uint32(2143289344).view(numpy.float32))


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def log1p(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded biased argument natural logarithm function for binary32 value."""
    return log1p_vectorised(x)


def log1p_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    x0: numpy.ndarray[tuple[typing.Literal[32]], numpy.dtype[numpy.float64]]
    x0 = numpy.array(
        [
            numpy.float64(0.9846153259277344),
            numpy.float64(0.9552239179611206),
            numpy.float64(0.9275362491607666),
            numpy.float64(0.9014084339141846),
            numpy.float64(0.8767123222351074),
            numpy.float64(0.8533333539962769),
            numpy.float64(0.8311688899993896),
            numpy.float64(0.810126543045044),
            numpy.float64(0.790123462677002),
            numpy.float64(0.7710843086242676),
            numpy.float64(0.7529411315917969),
            numpy.float64(0.7356321811676025),
            numpy.float64(0.719101071357727),
            numpy.float64(0.7032966613769531),
            numpy.float64(0.6881721019744873),
            numpy.float64(0.6736842393875122),
            numpy.float64(0.6597938537597656),
            numpy.float64(0.6464647054672241),
            numpy.float64(0.6336634159088135),
            numpy.float64(0.6213592290878296),
            numpy.float64(0.6095237731933594),
            numpy.float64(0.5981308221817017),
            numpy.float64(0.5871559381484985),
            numpy.float64(0.5765765905380249),
            numpy.float64(0.5663716793060303),
            numpy.float64(0.5565217733383179),
            numpy.float64(0.5470085144042969),
            numpy.float64(0.5378150939941406),
            numpy.float64(0.5289256572723389),
            numpy.float64(0.5203251838684082),
            numpy.float64(0.5119999647140503),
            numpy.float64(0.5039370059967041),
        ]
    )
    lix: numpy.ndarray[tuple[typing.Literal[32]], numpy.dtype[numpy.float64]]
    lix = numpy.array(
        [
            numpy.float64(0.015504246151250851),
            numpy.float64(0.04580949692638588),
            numpy.float64(0.07522340262177525),
            numpy.float64(0.10379681231873428),
            numpy.float64(0.13157636524993893),
            numpy.float64(0.15860500597289098),
            numpy.float64(0.18492226772413786),
            numpy.float64(0.21056481754676373),
            numpy.float64(0.2355660638728254),
            numpy.float64(0.2599575617004688),
            numpy.float64(0.2837682327459302),
            numpy.float64(0.3070250390308412),
            numpy.float64(0.3297533590262705),
            numpy.float64(0.3519764827724638),
            numpy.float64(0.37371632412254996),
            numpy.float64(0.3949937654106705),
            numpy.float64(0.41582783554970704),
            numpy.float64(0.43623667551594897),
            numpy.float64(0.45623735526113346),
            numpy.float64(0.4758458955673773),
            numpy.float64(0.4950773264131371),
            numpy.float64(0.5139457827778414),
            numpy.float64(0.5324648417209502),
            numpy.float64(0.5506470937489146),
            numpy.float64(0.5685047390885981),
            numpy.float64(0.5860489835469292),
            numpy.float64(0.6032909110533698),
            numpy.float64(0.6202404693671432),
            numpy.float64(0.6369073914671951),
            numpy.float64(0.6533013092762884),
            numpy.float64(0.6694307228711411),
            numpy.float64(0.6853040068348488),
        ]
    )
    b: numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
    b = numpy.array(
        [
            numpy.float64(1.0),
            numpy.float64(-0.5),
            numpy.float64(0.333333333333704),
            numpy.float64(-0.2500000000005929),
            numpy.float64(0.1999999921853749),
            numpy.float64(-0.16666665744658113),
            numpy.float64(0.1429098594542405),
            numpy.float64(-0.125052714602758),
        ]
    )
    c: numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float64]]
    c = numpy.array(
        [
            numpy.float64(0.9999999964978914),
            numpy.float64(-0.49999999241150506),
            numpy.float64(0.33339251544971726),
            numpy.float64(-0.2500690494115668),
        ]
    )
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((x).astype(numpy.float64, casting="safe"))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    ux: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ux = numpy.array((t).view(numpy.uint32))
    if (ux) >= (numpy.uint32(3212836864)):
        return numpy.array(as_special(x))

    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    ax = numpy.array((ux) & (numpy.uint32(2147483647)))
    if (ax) >= (numpy.uint32(2139095040)):
        return numpy.array(as_special(x))

    if (ax) < (numpy.uint32(1015545856)):
        if (ax) < (numpy.uint32(855638016)):
            if (ax) == (numpy.uint32(0)):
                return numpy.array(x)

            res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
                (), dtype=numpy.float32
            )
            res = numpy.array(
                utils.mul_add_float32(numpy.array(x), numpy.array(-(x)), numpy.array(x))
            )
            return numpy.array(res)

        z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z2 = numpy.array((z) * (z))
        z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z4 = numpy.array((z2) * (z2))
        f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        f = numpy.array(
            (z2)
            * (
                (
                    (((b)[numpy.uintp(1)]) + ((z) * ((b)[numpy.uintp(2)])))
                    + ((z2) * (((b)[numpy.uintp(3)]) + ((z) * ((b)[numpy.uintp(4)]))))
                )
                + (
                    (z4)
                    * (
                        ((b)[numpy.uintp(5)])
                        + (
                            (z)
                            * (((b)[numpy.uintp(6)]) + ((z) * ((b)[numpy.uintp(7)])))
                        )
                    )
                )
            )
        )
        r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        r = numpy.array((z) + (f))
        if (((r).view(numpy.uint64)) & (numpy.uint64(268435455))) == (numpy.uint64(0)):
            r = numpy.array((r) + ((numpy.float64(16384.0)) * ((f) + ((z) - (r)))))

        return numpy.array((r).astype(numpy.float32, casting="unsafe"))
    else:
        tp: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        tp = numpy.array((z) + (numpy.float64(1.0)))
        e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        e = numpy.array(
            (
                (((tp).view(numpy.uint64)) >> (numpy.uint64(52))) - (numpy.uint64(1023))
            ).astype(numpy.int32, casting="unsafe")
        )
        m52: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        m52 = numpy.array(((tp).view(numpy.uint64)) & (numpy.uint64(4503599627370495)))
        j: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
            (), dtype=numpy.uint32
        )
        j = numpy.array(
            (
                (((tp).view(numpy.uint64)) >> (numpy.uint64(47))) & (numpy.uint64(31))
            ).astype(numpy.uint32, casting="unsafe")
        )
        xd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        xd = numpy.array(
            ((m52) | (numpy.uint64(4607182418800017408))).view(numpy.float64)
        )
        z = numpy.array(
            ((xd) * ((x0)[(j).astype(numpy.uintp, casting="safe")]))
            - (numpy.float64(1.0))
        )
        ln2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        ln2 = numpy.array(numpy.float64(0.6931471805599453))
        z2_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        z2_0 = numpy.array((z) * (z))
        r_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        r_0 = numpy.array(
            (
                ((ln2) * ((e).astype(numpy.float64, casting="safe")))
                + ((lix)[(j).astype(numpy.uintp, casting="safe")])
            )
            + (
                (z)
                * (
                    (((c)[numpy.uintp(0)]) + ((z) * ((c)[numpy.uintp(1)])))
                    + ((z2_0) * (((c)[numpy.uintp(2)]) + ((z) * ((c)[numpy.uintp(3)]))))
                )
            )
        )
        eps: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        eps = numpy.array(numpy.float64(2.1555e-11))
        ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        ub = numpy.array((r_0).astype(numpy.float32, casting="unsafe"))
        lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        lb = numpy.array(((r_0) - (eps)).astype(numpy.float32, casting="unsafe"))
        if (ub) != (lb):
            z4_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            z4_0 = numpy.array((z2_0) * (z2_0))
            f_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            f_0 = numpy.array(
                (z2_0)
                * (
                    (
                        (((b)[numpy.uintp(1)]) + ((z) * ((b)[numpy.uintp(2)])))
                        + (
                            (z2_0)
                            * (((b)[numpy.uintp(3)]) + ((z) * ((b)[numpy.uintp(4)])))
                        )
                    )
                    + (
                        (z4_0)
                        * (
                            ((b)[numpy.uintp(5)])
                            + (
                                (z)
                                * (
                                    ((b)[numpy.uintp(6)])
                                    + ((z) * ((b)[numpy.uintp(7)]))
                                )
                            )
                        )
                    )
                )
            )
            lj: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            lj = numpy.array(
                ((lix)[(j).astype(numpy.uintp, casting="safe")])
                - (numpy.float64(1.063904520037795e-11))
            )
            ln2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            ln2l = numpy.array(numpy.float64(1.4286068203094173e-6))
            ln2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            ln2h = numpy.array(numpy.float64(0.693145751953125))
            Lh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            Lh = numpy.array((ln2h) * ((e).astype(numpy.float64, casting="safe")))
            Ll: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            Ll = numpy.array((ln2l) * ((e).astype(numpy.float64, casting="safe")))
            Ll = numpy.array((Ll) + (z))
            rh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            rh = numpy.array((Lh) + (lj))
            rl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            rl = numpy.array((((Lh) - (rh)) + (lj)) + ((Ll) + (f_0)))
            fh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
                (), dtype=numpy.float32
            )
            fh = numpy.array(((rh) + (rl)).astype(numpy.float32, casting="unsafe"))
            Fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            Fl = numpy.array(
                ((rh) - ((fh).astype(numpy.float64, casting="safe"))) + (rl)
            )
            fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
                (), dtype=numpy.float32
            )
            fl = numpy.array((Fl).astype(numpy.float32, casting="unsafe"))
            tfl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
                (), dtype=numpy.float32
            )
            tfl = numpy.array((fl) * (numpy.float32(2.0)))
            if (((fh) + (tfl)) - (fh)) == (tfl):
                fl = numpy.array(
                    (fl)
                    + (
                        (
                            numpy.copysign(
                                numpy.float32(0.5),
                                (
                                    (Fl) - ((fl).astype(numpy.float64, casting="safe"))
                                ).astype(numpy.float32, casting="unsafe"),
                            )
                        )
                        * (numpy.abs(fl))
                    )
                )

            ub = numpy.array((fh) + (fl))

        return numpy.array(ub)


log1p_vectorised = numpy.vectorize(
    log1p_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
