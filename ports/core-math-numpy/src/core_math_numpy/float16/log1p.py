# Correctly-rounded biased logarithm function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/log1p/log1pf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["log1p"]

import typing

import numpy

from .. import utils

R: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[224], typing.Literal[2]], numpy.dtype[numpy.float32]
    ]
] = numpy.concat(
    [
        numpy.concat([numpy.float32(1928.375), numpy.float32(-7.5644326)]),
        numpy.concat([numpy.float32(1725.375), numpy.float32(-7.4531994)]),
        numpy.concat([numpy.float32(1561.0), numpy.float32(-7.3530817)]),
        numpy.concat([numpy.float32(1425.125), numpy.float32(-7.2620144)]),
        numpy.concat([numpy.float32(1311.125), numpy.float32(-7.1786404)]),
        numpy.concat([numpy.float32(1214.0), numpy.float32(-7.1016755)]),
        numpy.concat([numpy.float32(1130.25), numpy.float32(-7.030194)]),
        numpy.concat([numpy.float32(1057.25), numpy.float32(-6.963426)]),
        numpy.concat([numpy.float32(964.1875), numpy.float32(-6.8712854)]),
        numpy.concat([numpy.float32(862.6875), numpy.float32(-6.760052)]),
        numpy.concat([numpy.float32(780.5), numpy.float32(-6.6599345)]),
        numpy.concat([numpy.float32(712.5625), numpy.float32(-6.568867)]),
        numpy.concat([numpy.float32(655.5625), numpy.float32(-6.485493)]),
        numpy.concat([numpy.float32(607.0), numpy.float32(-6.4085283)]),
        numpy.concat([numpy.float32(565.125), numpy.float32(-6.3370466)]),
        numpy.concat([numpy.float32(528.625), numpy.float32(-6.270279)]),
        numpy.concat([numpy.float32(482.09375), numpy.float32(-6.1781383)]),
        numpy.concat([numpy.float32(431.34375), numpy.float32(-6.066905)]),
        numpy.concat([numpy.float32(390.25), numpy.float32(-5.9667873)]),
        numpy.concat([numpy.float32(356.28125), numpy.float32(-5.87572)]),
        numpy.concat([numpy.float32(327.78125), numpy.float32(-5.792346)]),
        numpy.concat([numpy.float32(303.5), numpy.float32(-5.715381)]),
        numpy.concat([numpy.float32(282.5625), numpy.float32(-5.6438994)]),
        numpy.concat([numpy.float32(264.3125), numpy.float32(-5.5771317)]),
        numpy.concat([numpy.float32(241.04688), numpy.float32(-5.484991)]),
        numpy.concat([numpy.float32(215.67188), numpy.float32(-5.373758)]),
        numpy.concat([numpy.float32(195.125), numpy.float32(-5.27364)]),
        numpy.concat([numpy.float32(178.14063), numpy.float32(-5.182573)]),
        numpy.concat([numpy.float32(163.89063), numpy.float32(-5.099199)]),
        numpy.concat([numpy.float32(151.75), numpy.float32(-5.022234)]),
        numpy.concat([numpy.float32(141.28125), numpy.float32(-4.9507523)]),
        numpy.concat([numpy.float32(132.15625), numpy.float32(-4.8839846)]),
        numpy.concat([numpy.float32(120.52344), numpy.float32(-4.791844)]),
        numpy.concat([numpy.float32(107.83594), numpy.float32(-4.6806107)]),
        numpy.concat([numpy.float32(97.5625), numpy.float32(-4.580493)]),
        numpy.concat([numpy.float32(89.07031), numpy.float32(-4.4894257)]),
        numpy.concat([numpy.float32(81.94531), numpy.float32(-4.4060516)]),
        numpy.concat([numpy.float32(75.875), numpy.float32(-4.329087)]),
        numpy.concat([numpy.float32(70.640625), numpy.float32(-4.257605)]),
        numpy.concat([numpy.float32(66.078125), numpy.float32(-4.1908374)]),
        numpy.concat([numpy.float32(60.26172), numpy.float32(-4.0986967)]),
        numpy.concat([numpy.float32(53.91797), numpy.float32(-3.9874637)]),
        numpy.concat([numpy.float32(48.78125), numpy.float32(-3.8873458)]),
        numpy.concat([numpy.float32(44.535156), numpy.float32(-3.7962787)]),
        numpy.concat([numpy.float32(40.972656), numpy.float32(-3.7129047)]),
        numpy.concat([numpy.float32(37.9375), numpy.float32(-3.6359398)]),
        numpy.concat([numpy.float32(35.320313), numpy.float32(-3.5644581)]),
        numpy.concat([numpy.float32(33.039063), numpy.float32(-3.4976904)]),
        numpy.concat([numpy.float32(30.13086), numpy.float32(-3.4055498)]),
        numpy.concat([numpy.float32(26.958984), numpy.float32(-3.2943165)]),
        numpy.concat([numpy.float32(24.390625), numpy.float32(-3.1941986)]),
        numpy.concat([numpy.float32(22.267578), numpy.float32(-3.1031315)]),
        numpy.concat([numpy.float32(20.486328), numpy.float32(-3.0197575)]),
        numpy.concat([numpy.float32(18.96875), numpy.float32(-2.9427927)]),
        numpy.concat([numpy.float32(17.660156), numpy.float32(-2.871311)]),
        numpy.concat([numpy.float32(16.519531), numpy.float32(-2.8045433)]),
        numpy.concat([numpy.float32(15.06543), numpy.float32(-2.7124026)]),
        numpy.concat([numpy.float32(13.479492), numpy.float32(-2.6011693)]),
        numpy.concat([numpy.float32(12.1953125), numpy.float32(-2.5010514)]),
        numpy.concat([numpy.float32(11.133789), numpy.float32(-2.4099844)]),
        numpy.concat([numpy.float32(10.243164), numpy.float32(-2.3266103)]),
        numpy.concat([numpy.float32(9.484375), numpy.float32(-2.2496455)]),
        numpy.concat([numpy.float32(8.830078), numpy.float32(-2.1781638)]),
        numpy.concat([numpy.float32(8.259766), numpy.float32(-2.111396)]),
        numpy.concat([numpy.float32(7.532715), numpy.float32(-2.0192554)]),
        numpy.concat([numpy.float32(6.739746), numpy.float32(-1.9080222)]),
        numpy.concat([numpy.float32(6.0976563), numpy.float32(-1.8079044)]),
        numpy.concat([numpy.float32(5.5668945), numpy.float32(-1.7168373)]),
        numpy.concat([numpy.float32(5.121582), numpy.float32(-1.6334633)]),
        numpy.concat([numpy.float32(4.7421875), numpy.float32(-1.5564984)]),
        numpy.concat([numpy.float32(4.415039), numpy.float32(-1.4850166)]),
        numpy.concat([numpy.float32(4.129883), numpy.float32(-1.418249)]),
        numpy.concat([numpy.float32(3.7663574), numpy.float32(-1.3261082)]),
        numpy.concat([numpy.float32(3.369873), numpy.float32(-1.214875)]),
        numpy.concat([numpy.float32(3.0488281), numpy.float32(-1.1147572)]),
        numpy.concat([numpy.float32(2.7834473), numpy.float32(-1.0236901)]),
        numpy.concat([numpy.float32(2.560791), numpy.float32(-0.9403162)]),
        numpy.concat([numpy.float32(2.3710938), numpy.float32(-0.86335135)]),
        numpy.concat([numpy.float32(2.2075195), numpy.float32(-0.79186946)]),
        numpy.concat([numpy.float32(2.0649414), numpy.float32(-0.7251018)]),
        numpy.concat([numpy.float32(1.8831787), numpy.float32(-0.6329611)]),
        numpy.concat([numpy.float32(1.6849365), numpy.float32(-0.52172786)]),
        numpy.concat([numpy.float32(1.5244141), numpy.float32(-0.4216101)]),
        numpy.concat([numpy.float32(1.3917236), numpy.float32(-0.33054298)]),
        numpy.concat([numpy.float32(1.2803955), numpy.float32(-0.24716902)]),
        numpy.concat([numpy.float32(1.1855469), numpy.float32(-0.17020416)]),
        numpy.concat([numpy.float32(1.1037598), numpy.float32(-0.09872232)]),
        numpy.concat([numpy.float32(1.0324707), numpy.float32(-0.03195467)]),
        numpy.concat([numpy.float32(0.94158936), numpy.float32(0.060186043)]),
        numpy.concat([numpy.float32(0.84246826), numpy.float32(0.1714193)]),
        numpy.concat([numpy.float32(0.76220703), numpy.float32(0.2715371)]),
        numpy.concat([numpy.float32(0.6958618), numpy.float32(0.3626042)]),
        numpy.concat([numpy.float32(0.64019775), numpy.float32(0.44597816)]),
        numpy.concat([numpy.float32(0.59277344), numpy.float32(0.522943)]),
        numpy.concat([numpy.float32(0.5518799), numpy.float32(0.5944249)]),
        numpy.concat([numpy.float32(0.51623535), numpy.float32(0.66119254)]),
        numpy.concat([numpy.float32(0.47079468), numpy.float32(0.7533332)]),
        numpy.concat([numpy.float32(0.42123413), numpy.float32(0.8645665)]),
        numpy.concat([numpy.float32(0.38110352), numpy.float32(0.96468425)]),
        numpy.concat([numpy.float32(0.3479309), numpy.float32(1.0557514)]),
        numpy.concat([numpy.float32(0.32009888), numpy.float32(1.1391253)]),
        numpy.concat([numpy.float32(0.29638672), numpy.float32(1.2160902)]),
        numpy.concat([numpy.float32(0.27593994), numpy.float32(1.2875721)]),
        numpy.concat([numpy.float32(0.25811768), numpy.float32(1.3543397)]),
        numpy.concat([numpy.float32(0.23539734), numpy.float32(1.4464804)]),
        numpy.concat([numpy.float32(0.21061707), numpy.float32(1.5577137)]),
        numpy.concat([numpy.float32(0.19055176), numpy.float32(1.6578314)]),
        numpy.concat([numpy.float32(0.17396545), numpy.float32(1.7488986)]),
        numpy.concat([numpy.float32(0.16004944), numpy.float32(1.8322725)]),
        numpy.concat([numpy.float32(0.14819336), numpy.float32(1.9092374)]),
        numpy.concat([numpy.float32(0.13796997), numpy.float32(1.9807193)]),
        numpy.concat([numpy.float32(0.12905884), numpy.float32(2.047487)]),
        numpy.concat([numpy.float32(0.11769867), numpy.float32(2.1396277)]),
        numpy.concat([numpy.float32(0.10530853), numpy.float32(2.250861)]),
        numpy.concat([numpy.float32(0.09527588), numpy.float32(2.3509786)]),
        numpy.concat([numpy.float32(0.08698273), numpy.float32(2.442046)]),
        numpy.concat([numpy.float32(0.08002472), numpy.float32(2.5254197)]),
        numpy.concat([numpy.float32(0.07409668), numpy.float32(2.6023846)]),
        numpy.concat([numpy.float32(0.068984985), numpy.float32(2.6738665)]),
        numpy.concat([numpy.float32(0.06452942), numpy.float32(2.7406342)]),
        numpy.concat([numpy.float32(0.058849335), numpy.float32(2.8327749)]),
        numpy.concat([numpy.float32(0.052654266), numpy.float32(2.944008)]),
        numpy.concat([numpy.float32(0.04763794), numpy.float32(3.0441258)]),
        numpy.concat([numpy.float32(0.043491364), numpy.float32(3.135193)]),
        numpy.concat([numpy.float32(0.04001236), numpy.float32(3.218567)]),
        numpy.concat([numpy.float32(0.03704834), numpy.float32(3.2955317)]),
        numpy.concat([numpy.float32(0.034492493), numpy.float32(3.3670137)]),
        numpy.concat([numpy.float32(0.03226471), numpy.float32(3.4337814)]),
        numpy.concat([numpy.float32(0.029424667), numpy.float32(3.525922)]),
        numpy.concat([numpy.float32(0.026327133), numpy.float32(3.6371553)]),
        numpy.concat([numpy.float32(0.02381897), numpy.float32(3.737273)]),
        numpy.concat([numpy.float32(0.021745682), numpy.float32(3.8283403)]),
        numpy.concat([numpy.float32(0.02000618), numpy.float32(3.911714)]),
        numpy.concat([numpy.float32(0.01852417), numpy.float32(3.988679)]),
        numpy.concat([numpy.float32(0.017246246), numpy.float32(4.060161)]),
        numpy.concat([numpy.float32(0.016132355), numpy.float32(4.126929)]),
        numpy.concat([numpy.float32(0.014712334), numpy.float32(4.2190695)]),
        numpy.concat([numpy.float32(0.013163567), numpy.float32(4.3303027)]),
        numpy.concat([numpy.float32(0.011909485), numpy.float32(4.4304204)]),
        numpy.concat([numpy.float32(0.010872841), numpy.float32(4.5214877)]),
        numpy.concat([numpy.float32(0.01000309), numpy.float32(4.6048613)]),
        numpy.concat([numpy.float32(0.009262085), numpy.float32(4.681826)]),
        numpy.concat([numpy.float32(0.008623123), numpy.float32(4.7533083)]),
        numpy.concat([numpy.float32(0.008066177), numpy.float32(4.820076)]),
        numpy.concat([numpy.float32(0.007356167), numpy.float32(4.9122167)]),
        numpy.concat([numpy.float32(0.0065817833), numpy.float32(5.02345)]),
        numpy.concat([numpy.float32(0.0059547424), numpy.float32(5.1235676)]),
        numpy.concat([numpy.float32(0.0054364204), numpy.float32(5.214635)]),
        numpy.concat([numpy.float32(0.005001545), numpy.float32(5.2980084)]),
        numpy.concat([numpy.float32(0.0046310425), numpy.float32(5.3749733)]),
        numpy.concat([numpy.float32(0.0043115616), numpy.float32(5.4464555)]),
        numpy.concat([numpy.float32(0.0040330887), numpy.float32(5.513223)]),
        numpy.concat([numpy.float32(0.0036780834), numpy.float32(5.605364)]),
        numpy.concat([numpy.float32(0.0032908916), numpy.float32(5.716597)]),
        numpy.concat([numpy.float32(0.0029773712), numpy.float32(5.816715)]),
        numpy.concat([numpy.float32(0.0027182102), numpy.float32(5.907782)]),
        numpy.concat([numpy.float32(0.0025007725), numpy.float32(5.9911556)]),
        numpy.concat([numpy.float32(0.0023155212), numpy.float32(6.0681205)]),
        numpy.concat([numpy.float32(0.0021557808), numpy.float32(6.1396027)]),
        numpy.concat([numpy.float32(0.0020165443), numpy.float32(6.2063704)]),
        numpy.concat([numpy.float32(0.0018390417), numpy.float32(6.298511)]),
        numpy.concat([numpy.float32(0.0016454458), numpy.float32(6.4097443)]),
        numpy.concat([numpy.float32(0.0014886856), numpy.float32(6.509862)]),
        numpy.concat([numpy.float32(0.0013591051), numpy.float32(6.6009293)]),
        numpy.concat([numpy.float32(0.0012503862), numpy.float32(6.684303)]),
        numpy.concat([numpy.float32(0.0011577606), numpy.float32(6.7612677)]),
        numpy.concat([numpy.float32(0.0010778904), numpy.float32(6.8327494)]),
        numpy.concat([numpy.float32(0.0010082722), numpy.float32(6.8995175)]),
        numpy.concat([numpy.float32(0.00091952085), numpy.float32(6.991658)]),
        numpy.concat([numpy.float32(0.0008227229), numpy.float32(7.1028914)]),
        numpy.concat([numpy.float32(0.0007443428), numpy.float32(7.203009)]),
        numpy.concat([numpy.float32(0.00067955256), numpy.float32(7.2940764)]),
        numpy.concat([numpy.float32(0.0006251931), numpy.float32(7.37745)]),
        numpy.concat([numpy.float32(0.0005788803), numpy.float32(7.454415)]),
        numpy.concat([numpy.float32(0.0005389452), numpy.float32(7.525897)]),
        numpy.concat([numpy.float32(0.0005041361), numpy.float32(7.5926647)]),
        numpy.concat([numpy.float32(0.00045976043), numpy.float32(7.6848054)]),
        numpy.concat([numpy.float32(0.00041136146), numpy.float32(7.7960386)]),
        numpy.concat([numpy.float32(0.0003721714), numpy.float32(7.8961563)]),
        numpy.concat([numpy.float32(0.00033977628), numpy.float32(7.9872236)]),
        numpy.concat([numpy.float32(0.00031259656), numpy.float32(8.070598)]),
        numpy.concat([numpy.float32(0.00028944016), numpy.float32(8.147562)]),
        numpy.concat([numpy.float32(0.0002694726), numpy.float32(8.219045)]),
        numpy.concat([numpy.float32(0.00025206804), numpy.float32(8.285812)]),
        numpy.concat([numpy.float32(0.00022988021), numpy.float32(8.377953)]),
        numpy.concat([numpy.float32(0.00020568073), numpy.float32(8.489186)]),
        numpy.concat([numpy.float32(0.0001860857), numpy.float32(8.589304)]),
        numpy.concat([numpy.float32(0.00016988814), numpy.float32(8.680371)]),
        numpy.concat([numpy.float32(0.00015629828), numpy.float32(8.763744)]),
        numpy.concat([numpy.float32(0.00014472008), numpy.float32(8.84071)]),
        numpy.concat([numpy.float32(0.0001347363), numpy.float32(8.912191)]),
        numpy.concat([numpy.float32(0.00012603402), numpy.float32(8.978959)]),
        numpy.concat([numpy.float32(0.00011494011), numpy.float32(9.0711)]),
        numpy.concat([numpy.float32(0.000102840364), numpy.float32(9.182333)]),
        numpy.concat([numpy.float32(9.304285e-5), numpy.float32(9.282451)]),
        numpy.concat([numpy.float32(8.494407e-5), numpy.float32(9.373518)]),
        numpy.concat([numpy.float32(7.814914e-5), numpy.float32(9.456892)]),
        numpy.concat([numpy.float32(7.236004e-5), numpy.float32(9.533856)]),
        numpy.concat([numpy.float32(6.736815e-5), numpy.float32(9.605339)]),
        numpy.concat([numpy.float32(6.301701e-5), numpy.float32(9.672107)]),
        numpy.concat([numpy.float32(5.7470053e-5), numpy.float32(9.764247)]),
        numpy.concat([numpy.float32(5.1420182e-5), numpy.float32(9.875481)]),
        numpy.concat([numpy.float32(4.6521425e-5), numpy.float32(9.975598)]),
        numpy.concat([numpy.float32(4.2472035e-5), numpy.float32(10.066665)]),
        numpy.concat([numpy.float32(3.907457e-5), numpy.float32(10.150039)]),
        numpy.concat([numpy.float32(3.618002e-5), numpy.float32(10.227004)]),
        numpy.concat([numpy.float32(3.3684075e-5), numpy.float32(10.298486)]),
        numpy.concat([numpy.float32(3.1508505e-5), numpy.float32(10.365253)]),
        numpy.concat([numpy.float32(2.8735027e-5), numpy.float32(10.457395)]),
        numpy.concat([numpy.float32(2.5710091e-5), numpy.float32(10.568627)]),
        numpy.concat([numpy.float32(2.3260713e-5), numpy.float32(10.668745)]),
        numpy.concat([numpy.float32(2.1236017e-5), numpy.float32(10.759812)]),
        numpy.concat([numpy.float32(1.9537285e-5), numpy.float32(10.843186)]),
        numpy.concat([numpy.float32(1.809001e-5), numpy.float32(10.920151)]),
        numpy.concat([numpy.float32(1.6842037e-5), numpy.float32(10.991633)]),
        numpy.concat([numpy.float32(1.5754253e-5), numpy.float32(11.058401)]),
        numpy.concat([numpy.float32(1.4367513e-5), numpy.float32(11.150541)]),
        numpy.concat([numpy.float32(1.28550455e-5), numpy.float32(11.261775)]),
        numpy.concat([numpy.float32(1.1630356e-5), numpy.float32(11.361893)]),
        numpy.concat([numpy.float32(1.0618009e-5), numpy.float32(11.45296)]),
        numpy.concat([numpy.float32(9.7686425e-6), numpy.float32(11.536333)]),
        numpy.concat([numpy.float32(9.045005e-6), numpy.float32(11.613298)]),
        numpy.concat([numpy.float32(8.421019e-6), numpy.float32(11.68478)]),
        numpy.concat([numpy.float32(7.877126e-6), numpy.float32(11.751548)]),
    ]
)


def log1p_small(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    c3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c3 = numpy.array(
        utils.mul_add_float32(
            numpy.array(x),
            numpy.array(numpy.float32(-0.25)),
            numpy.array(numpy.float32(0.33333334)),
        )
    )
    c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    c2 = numpy.array(
        utils.mul_add_float32(
            numpy.array(x), numpy.array(c3), numpy.array(numpy.float32(-0.5))
        )
    )
    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    res = numpy.array(
        utils.mul_add_float32(numpy.array(x), numpy.array((x) * (c2)), numpy.array(x))
    )
    return numpy.array(res)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def log1p(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded biased logarithm function for binary16 value."""
    return log1p_vectorised(x)  # type: ignore[return-value]


def log1p_scalar(x: utils.Scalar[numpy.float16]) -> utils.Scalar[numpy.float16]:
    x = numpy.array(x, copy=True)
    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    v = numpy.array((x).astype(numpy.float32, casting="safe"))
    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    u = numpy.array((v).view(numpy.uint32))
    au: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.zeros(
        (), dtype=numpy.uint32
    )
    au = numpy.array((u) & (numpy.uint32(2147483647)))
    if (u) >= (numpy.uint32(3212836864)):
        if (u) == (numpy.uint32(3212836864)):
            return numpy.array(numpy.float16(-numpy.inf))

        return numpy.array(numpy.uint16(32256).view(numpy.float16))

    if ((au) >> (numpy.uint32(23))) == (numpy.uint32(255)):
        return numpy.array((x) + (x))

    if (au) < (numpy.uint32(1023410176)):
        res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
            (), dtype=numpy.float32
        )
        res = numpy.array(log1p_small(v))
        if (u) == (numpy.uint32(3149897728)):
            return numpy.array(numpy.float16(-0.005863))

        if (u) == (numpy.uint32(3170590720)):
            return numpy.array(numpy.float16(-0.03117))

        if (u) == (numpy.uint32(1002463232)):
            return numpy.array(numpy.float16(0.005856))

        if (au) <= (numpy.uint32(872415232)):
            return numpy.array(
                (
                    ((x).astype(numpy.float32, casting="safe"))
                    if ((au) == (numpy.uint32(0)))
                    else (
                        ((x).astype(numpy.float32, casting="safe"))
                        - (numpy.float32(2.842171e-14))
                    )
                ).astype(numpy.float16, casting="unsafe")
            )

        return numpy.array((res).astype(numpy.float16, casting="unsafe"))

    if (u) == (numpy.uint32(1038909440)):
        return numpy.array(numpy.float16(0.1093))

    v = numpy.array((v) + (numpy.float32(1.0)))
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array((((v).view(numpy.uint32)) >> (numpy.uint32(20))).view(numpy.int32))
    i = numpy.array((i) - (numpy.int32(928)))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    z = numpy.array(
        utils.mul_add_float32(
            numpy.array(
                ((R)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
            ),
            numpy.array(v),
            numpy.array(numpy.float32(-1.0)),
        )
    )
    return numpy.array(
        (
            (((R)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
            + (log1p_small(z))
        ).astype(numpy.float16, casting="unsafe")
    )


log1p_vectorised = numpy.vectorize(
    log1p_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
