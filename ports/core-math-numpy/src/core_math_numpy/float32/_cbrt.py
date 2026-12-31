# Correctly-rounded cubic root of binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/d088505854ae58ecc4e5ef3448d397281bdd8765/src/binary32/cbrt/cbrtf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["cbrt"]

import typing

import numpy

from .. import _utils

lut: typing.Final[
    numpy.ndarray[tuple[typing.Literal[3]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(1.0),
        numpy.float64(1.2599210498948732),
        numpy.float64(1.5874010519681996),
    ],
    shape=(3,),
    dtype=numpy.float64,
)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cbrt(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded cubic root of binary32 value."""
    return cbrt_vectorised(x)  # type: ignore[return-value]


def cbrt_scalar(x: _utils.Scalar[numpy.float32]) -> _utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    u = numpy.array((t).view(numpy.uint32))
    au: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    au = numpy.array((u) << (numpy.uint32(1)))
    sgn: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    sgn = numpy.array((u) >> (numpy.uint32(31)))
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    e = numpy.array((au) >> (numpy.uint32(24)))
    if ((au) < (numpy.uint32(16777216))) or ((au) >= (numpy.uint32(4278190080))):
        if (au) >= (numpy.uint32(4278190080)):
            return numpy.array((x) + (x))

        if (au) == (numpy.uint32(0)):
            return numpy.array(x)

        nz: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        nz = numpy.array(
            ((_utils.count_leading_zeros_uint32(numpy.array(au))).view(numpy.int32))
            - (numpy.int32(7))
        )
        au = numpy.array((au) << ((nz).view(numpy.uint32)))
        e = numpy.array((e) - (((nz) - (numpy.int32(1))).view(numpy.uint32)))

    mant: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    mant = numpy.array((au) & (numpy.uint32(16777215)))
    cvt1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cvt1 = numpy.array(
        (
            (((mant).astype(numpy.uint64, casting="safe")) << (numpy.uint64(28)))
            | (numpy.uint64(4607182418800017408))
        ).view(numpy.float64)
    )
    e = numpy.array((e) + (numpy.uint32(899)))
    et: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    et = numpy.array((e) // (numpy.uint32(3)))
    it: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    it = numpy.array((e) % (numpy.uint32(3)))
    isc: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    isc = numpy.array(
        ((lut)[(it).astype(numpy.uintp, casting="safe")]).view(numpy.uint64)
    )
    isc = numpy.array(
        (isc)
        + (
            (((et) - (numpy.uint32(342))).astype(numpy.uint64, casting="safe"))
            << (numpy.uint64(52))
        )
    )
    isc = numpy.array(
        (isc) | (((sgn).astype(numpy.uint64, casting="safe")) << (numpy.uint64(63)))
    )
    cvt2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cvt2 = numpy.array((isc).view(numpy.float64))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array(cvt1)
    r0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r0 = numpy.array((numpy.float64(-0.024975246527242426)) / (z))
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
        (
            (
                (
                    (numpy.float64(0.5685564078059381))
                    + ((z) * (numpy.float64(0.7024960185339382)))
                )
                + (
                    (z2)
                    * (
                        (numpy.float64(-0.39381000363475277))
                        + ((z) * (numpy.float64(0.21397507019181075)))
                    )
                )
            )
            + (
                (z4)
                * (
                    (
                        (numpy.float64(-0.08593966563932363))
                        + ((z) * (numpy.float64(0.023134567971640832)))
                    )
                    + (
                        (z2)
                        * (
                            (numpy.float64(-0.003702862366439682))
                            + ((z) * (numpy.float64(0.00026571366637555694)))
                        )
                    )
                )
            )
        )
        + (r0)
    )
    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    r = numpy.array((f) * (cvt2))
    ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ub = numpy.array((r).astype(numpy.float32, casting="unsafe"))
    lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    lb = numpy.array(
        ((r) - ((cvt2) * (numpy.float64(1.4182e-9)))).astype(
            numpy.float32, casting="unsafe"
        )
    )
    if (ub) == (lb):
        cvt2 = numpy.array(r)
        return numpy.array(ub)

    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h = numpy.array((((f) * (f)) * (f)) - (z))
    f = numpy.array((f) - ((((f) * (r0)) * (numpy.float64(-13.34654827009379))) * (h)))
    r = numpy.array((f) * (cvt2))
    cvt1 = numpy.array(r)
    ub = numpy.array((r).astype(numpy.float32, casting="unsafe"))
    m0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    m0 = numpy.array(
        (((cvt1).view(numpy.uint64)) << (numpy.uint64(19))).view(numpy.int64)
    )
    m1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    m1 = numpy.array((m0) >> (numpy.int64(63)))
    if ((m0) ^ (m1)) < (numpy.int64(2147483648)):
        cvt1 = numpy.array(
            (
                (((cvt1).view(numpy.uint64)) + (numpy.uint64(2147483648)))
                & (numpy.uint64(18446744069414584320))
            ).view(numpy.float64)
        )
        ub = numpy.array((cvt1).astype(numpy.float32, casting="unsafe"))

    return numpy.array(ub)


cbrt_vectorised = numpy.vectorize(
    cbrt_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
