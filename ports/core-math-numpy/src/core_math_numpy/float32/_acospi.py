# Correctly-rounded half-revolution arc-cosine function for binary32 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/acospi/acospif.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["acospi"]

import typing

import numpy

from .. import _utils

lut: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[16], typing.Literal[8]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(0.31830988618379064),
                numpy.float64(0.05305164769736625),
                numpy.float64(0.023873241441162645),
                numpy.float64(0.014210265648377423),
                numpy.float64(0.00967069454939692),
                numpy.float64(0.007127294943345352),
                numpy.float64(0.0054123088854984595),
                numpy.float64(0.0054941925043860435),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.49999999998995076),
                numpy.float64(-0.06830988526542055),
                numpy.float64(0.028345020403629382),
                numpy.float64(-0.016167029449478044),
                numpy.float64(0.01070943653063092),
                numpy.float64(-0.007652978565306432),
                numpy.float64(0.005335533266464206),
                numpy.float64(-0.0026333050557125395),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.49999999952078344),
                numpy.float64(-0.06830986073948833),
                numpy.float64(0.028344464767354173),
                numpy.float64(-0.016159946510885016),
                numpy.float64(0.010654488243861775),
                numpy.float64(-0.007393236218625197),
                numpy.float64(0.004642228742710111),
                numpy.float64(-0.001826894552556536),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.49999999483623414),
                numpy.float64(-0.06830969111395047),
                numpy.float64(0.02834181593211837),
                numpy.float64(-0.01613681384471718),
                numpy.float64(0.010532431562201716),
                numpy.float64(-0.007004045811776552),
                numpy.float64(0.00394774332469213),
                numpy.float64(-0.00129186689983247),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.499999972035478),
                numpy.float64(-0.0683090629285235),
                numpy.float64(0.028334370301561714),
                numpy.float64(-0.016087593321521987),
                numpy.float64(0.010336417923139498),
                numpy.float64(-0.0065337733449434485),
                numpy.float64(0.003318343434143512),
                numpy.float64(-0.0009293620753800756),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4999998982483317),
                numpy.float64(-0.06830742580615927),
                numpy.float64(0.02831876408813582),
                numpy.float64(-0.01600473147816068),
                numpy.float64(0.010071756089994829),
                numpy.float64(-0.006025242185043103),
                numpy.float64(0.002774074164502572),
                numpy.float64(-0.0006790543452815604),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.49999971401979315),
                numpy.float64(-0.06830400771647019),
                numpy.float64(0.028291536785706447),
                numpy.float64(-0.01588402406007313),
                numpy.float64(0.00975009246422934),
                numpy.float64(-0.005509998564443676),
                numpy.float64(0.002314724387438669),
                numpy.float64(-0.0005032260093581129),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4999993288811753),
                numpy.float64(-0.06829787058456117),
                numpy.float64(0.02824956969145477),
                numpy.float64(-0.015724378671429857),
                numpy.float64(0.009385225179622859),
                numpy.float64(-0.005008988611530038),
                numpy.float64(0.001932016650266531),
                numpy.float64(-0.0003777698015384437),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.49999862054189037),
                numpy.float64(-0.06828798201035122),
                numpy.float64(0.028190346834476125),
                numpy.float64(-0.015527129485538686),
                numpy.float64(0.008990643644453681),
                numpy.float64(-0.004534905112928049),
                numpy.float64(0.0016152454388246105),
                numpy.float64(-0.00028696596361868227),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.49999743715562245),
                numpy.float64(-0.0682732854890257),
                numpy.float64(0.028112062536902023),
                numpy.float64(-0.01529527652877646),
                numpy.float64(0.008578305783998557),
                numpy.float64(-0.00409455631822447),
                numpy.float64(0.001353776823971926),
                numpy.float64(-0.00022037480993851409),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.49999560172579033),
                numpy.float64(-0.06825275950876084),
                numpy.float64(0.02801362144639405),
                numpy.float64(-0.01503281810632914),
                numpy.float64(0.008158178849581539),
                numpy.float64(-0.0036907838870853128),
                numpy.float64(0.0011380495632999778),
                numpy.float64(-0.00017094592147442263),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.49999291770384074),
                numpy.float64(-0.06822546192844604),
                numpy.float64(0.027894574076084967),
                numpy.float64(-0.014744230356412454),
                numpy.float64(0.007738204747834519),
                numpy.float64(-0.003323878775111286),
                numpy.float64(0.0009598741584255129),
                numpy.float64(-0.00013384370789719762),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.49998917500047757),
                numpy.float64(-0.06819055970415733),
                numpy.float64(0.027755020451573003),
                numpy.float64(-0.014434092971678629),
                numpy.float64(0.0073244756411289),
                numpy.float64(-0.0029925745075133816),
                numpy.float64(0.00081241793688122),
                numpy.float64(-0.00010570399192569352),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4999841558466798),
                numpy.float64(-0.06814734587118984),
                numpy.float64(0.027595503682921574),
                numpy.float64(-0.014106838410046394),
                numpy.float64(0.006921494448252957),
                numpy.float64(-0.0026947204203676355),
                numpy.float64(0.0006900639292580665),
                numpy.float64(-8.415513850335474e-5),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4999776401448277),
                numpy.float64(-0.06809524636661032),
                numpy.float64(0.0274169066792878),
                numpy.float64(-0.013766596827913393),
                numpy.float64(0.006532451900726738),
                numpy.float64(-0.0024277253159630096),
                numpy.float64(0.0005882324316513122),
                numpy.float64(-6.750456758710982e-5),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4999694101123286),
                numpy.float64(-0.06803381928269747),
                numpy.float64(0.027220359059896233),
                numpy.float64(-0.013417110954495652),
                numpy.float64(0.006159485915362247),
                numpy.float64(-0.002188841583759408),
                numpy.float64(0.0005032052395692806),
                numpy.float64(-5.453042765077486e-5),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        16,
        8,
    ),
    dtype=numpy.float64,
)
lut_0: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [numpy.float64(0.0), numpy.float64(1.0)], shape=(2,), dtype=numpy.float64
)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def acospi(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded half-revolution arc-cosine function for binary32 value."""
    return acospi_vectorised(x)  # type: ignore[return-value]


def acospi_scalar(x: _utils.Scalar[numpy.float32]) -> _utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    ax = numpy.array(numpy.abs(x))
    az: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    az = numpy.array((ax).astype(numpy.float64, casting="safe"))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((x).astype(numpy.float64, casting="safe"))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    e = numpy.array(
        ((((t).view(numpy.uint32)) >> (numpy.uint32(23))) & (numpy.uint32(255))).view(
            numpy.int32
        )
    )
    if (e) >= (numpy.int32(127)):
        if (x) == (numpy.float32(1.0)):
            return numpy.array(numpy.float32(0.0))

        if (x) == (numpy.float32(-1.0)):
            return numpy.array(numpy.float32(1.0))

        if ((e) == (numpy.int32(255))) and (
            (((t).view(numpy.uint32)) << (numpy.uint32(9))) != (numpy.uint32(0))
        ):
            return numpy.array((x) + (x))

        return numpy.array(numpy.uint32(2143289344).view(numpy.float32))

    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    s = numpy.array((numpy.int32(146)) - (e))
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array(numpy.int32(0))
    if (s) < (numpy.int32(32)):
        i = numpy.array(
            (
                (
                    (((t).view(numpy.uint32)) & (numpy.uint32(8388607)))
                    | (numpy.uint32(8388608))
                )
                >> ((s).view(numpy.uint32))
            ).view(numpy.int32)
        )

    c: numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
    c = (lut)[(i).astype(numpy.uintp, casting="unsafe"), :]
    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2 = numpy.array((z) * (z))
    z4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z4 = numpy.array((z2) * (z2))
    if (i) == (numpy.int32(0)):
        c0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        c0 = numpy.array(((c)[numpy.uintp(0)]) + ((z2) * ((c)[numpy.uintp(1)])))
        c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        c2 = numpy.array(((c)[numpy.uintp(2)]) + ((z2) * ((c)[numpy.uintp(3)])))
        c4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        c4 = numpy.array(((c)[numpy.uintp(4)]) + ((z2) * ((c)[numpy.uintp(5)])))
        c6: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        c6 = numpy.array(((c)[numpy.uintp(6)]) + ((z2) * ((c)[numpy.uintp(7)])))
        c0 = numpy.array((c0) + ((c2) * (z4)))
        c4 = numpy.array((c4) + ((c6) * (z4)))
        c0 = numpy.array(
            _utils.mul_add_float64(
                numpy.array((c4) * (z4)), numpy.array(z4), numpy.array(c0)
            )
        )
        return numpy.array(
            ((numpy.float64(0.5)) - ((z) * (c0))).astype(
                numpy.float32, casting="unsafe"
            )
        )
    else:
        f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        f = numpy.array(numpy.sqrt((numpy.float64(1.0)) - (az)))
        c0_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        c0_0 = numpy.array(((c)[numpy.uintp(0)]) + ((az) * ((c)[numpy.uintp(1)])))
        c2_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        c2_0 = numpy.array(((c)[numpy.uintp(2)]) + ((az) * ((c)[numpy.uintp(3)])))
        c4_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        c4_0 = numpy.array(((c)[numpy.uintp(4)]) + ((az) * ((c)[numpy.uintp(5)])))
        c6_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        c6_0 = numpy.array(((c)[numpy.uintp(6)]) + ((az) * ((c)[numpy.uintp(7)])))
        c0_0 = numpy.array((c0_0) + ((c2_0) * (z2)))
        c4_0 = numpy.array((c4_0) + ((c6_0) * (z2)))
        c0_0 = numpy.array((c0_0) + ((c4_0) * (z4)))
        r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        r = numpy.array(
            (
                (lut_0)[
                    (((t).view(numpy.uint32)) >> (numpy.uint32(31))).astype(
                        numpy.uintp, casting="safe"
                    )
                ]
            )
            + ((c0_0) * (numpy.copysign(f, (x).astype(numpy.float64, casting="safe"))))
        )
        return numpy.array((r).astype(numpy.float32, casting="unsafe"))


acospi_vectorised = numpy.vectorize(
    acospi_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
