# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/log1p/log1pf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils

R: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[224], typing.Literal[2]], numpy.dtype[numpy.float32]
    ]
] = numpy.array(
    [
        numpy.array([numpy.float32(1928.375), numpy.float32(-7.5644326)]),
        numpy.array([numpy.float32(1725.375), numpy.float32(-7.4531994)]),
        numpy.array([numpy.float32(1561), numpy.float32(-7.3530817)]),
        numpy.array([numpy.float32(1425.125), numpy.float32(-7.2620144)]),
        numpy.array([numpy.float32(1311.125), numpy.float32(-7.1786404)]),
        numpy.array([numpy.float32(1214), numpy.float32(-7.1016755)]),
        numpy.array([numpy.float32(1130.25), numpy.float32(-7.030194)]),
        numpy.array([numpy.float32(1057.25), numpy.float32(-6.963426)]),
        numpy.array([numpy.float32(964.1875), numpy.float32(-6.8712854)]),
        numpy.array([numpy.float32(862.6875), numpy.float32(-6.760052)]),
        numpy.array([numpy.float32(780.5), numpy.float32(-6.6599345)]),
        numpy.array([numpy.float32(712.5625), numpy.float32(-6.568867)]),
        numpy.array([numpy.float32(655.5625), numpy.float32(-6.485493)]),
        numpy.array([numpy.float32(607), numpy.float32(-6.4085283)]),
        numpy.array([numpy.float32(565.125), numpy.float32(-6.3370466)]),
        numpy.array([numpy.float32(528.625), numpy.float32(-6.270279)]),
        numpy.array([numpy.float32(482.09375), numpy.float32(-6.1781383)]),
        numpy.array([numpy.float32(431.34375), numpy.float32(-6.066905)]),
        numpy.array([numpy.float32(390.25), numpy.float32(-5.9667873)]),
        numpy.array([numpy.float32(356.28125), numpy.float32(-5.87572)]),
        numpy.array([numpy.float32(327.78125), numpy.float32(-5.792346)]),
        numpy.array([numpy.float32(303.5), numpy.float32(-5.715381)]),
        numpy.array([numpy.float32(282.5625), numpy.float32(-5.6438994)]),
        numpy.array([numpy.float32(264.3125), numpy.float32(-5.5771317)]),
        numpy.array([numpy.float32(241.04688), numpy.float32(-5.484991)]),
        numpy.array([numpy.float32(215.67188), numpy.float32(-5.373758)]),
        numpy.array([numpy.float32(195.125), numpy.float32(-5.27364)]),
        numpy.array([numpy.float32(178.14063), numpy.float32(-5.182573)]),
        numpy.array([numpy.float32(163.89063), numpy.float32(-5.099199)]),
        numpy.array([numpy.float32(151.75), numpy.float32(-5.022234)]),
        numpy.array([numpy.float32(141.28125), numpy.float32(-4.9507523)]),
        numpy.array([numpy.float32(132.15625), numpy.float32(-4.8839846)]),
        numpy.array([numpy.float32(120.52344), numpy.float32(-4.791844)]),
        numpy.array([numpy.float32(107.83594), numpy.float32(-4.6806107)]),
        numpy.array([numpy.float32(97.5625), numpy.float32(-4.580493)]),
        numpy.array([numpy.float32(89.07031), numpy.float32(-4.4894257)]),
        numpy.array([numpy.float32(81.94531), numpy.float32(-4.4060516)]),
        numpy.array([numpy.float32(75.875), numpy.float32(-4.329087)]),
        numpy.array([numpy.float32(70.640625), numpy.float32(-4.257605)]),
        numpy.array([numpy.float32(66.078125), numpy.float32(-4.1908374)]),
        numpy.array([numpy.float32(60.26172), numpy.float32(-4.0986967)]),
        numpy.array([numpy.float32(53.91797), numpy.float32(-3.9874637)]),
        numpy.array([numpy.float32(48.78125), numpy.float32(-3.8873458)]),
        numpy.array([numpy.float32(44.535156), numpy.float32(-3.7962787)]),
        numpy.array([numpy.float32(40.972656), numpy.float32(-3.7129047)]),
        numpy.array([numpy.float32(37.9375), numpy.float32(-3.6359398)]),
        numpy.array([numpy.float32(35.320313), numpy.float32(-3.5644581)]),
        numpy.array([numpy.float32(33.039063), numpy.float32(-3.4976904)]),
        numpy.array([numpy.float32(30.13086), numpy.float32(-3.4055498)]),
        numpy.array([numpy.float32(26.958984), numpy.float32(-3.2943165)]),
        numpy.array([numpy.float32(24.390625), numpy.float32(-3.1941986)]),
        numpy.array([numpy.float32(22.267578), numpy.float32(-3.1031315)]),
        numpy.array([numpy.float32(20.486328), numpy.float32(-3.0197575)]),
        numpy.array([numpy.float32(18.96875), numpy.float32(-2.9427927)]),
        numpy.array([numpy.float32(17.660156), numpy.float32(-2.871311)]),
        numpy.array([numpy.float32(16.519531), numpy.float32(-2.8045433)]),
        numpy.array([numpy.float32(15.06543), numpy.float32(-2.7124026)]),
        numpy.array([numpy.float32(13.479492), numpy.float32(-2.6011693)]),
        numpy.array([numpy.float32(12.1953125), numpy.float32(-2.5010514)]),
        numpy.array([numpy.float32(11.133789), numpy.float32(-2.4099844)]),
        numpy.array([numpy.float32(10.243164), numpy.float32(-2.3266103)]),
        numpy.array([numpy.float32(9.484375), numpy.float32(-2.2496455)]),
        numpy.array([numpy.float32(8.830078), numpy.float32(-2.1781638)]),
        numpy.array([numpy.float32(8.259766), numpy.float32(-2.111396)]),
        numpy.array([numpy.float32(7.532715), numpy.float32(-2.0192554)]),
        numpy.array([numpy.float32(6.739746), numpy.float32(-1.9080222)]),
        numpy.array([numpy.float32(6.0976563), numpy.float32(-1.8079044)]),
        numpy.array([numpy.float32(5.5668945), numpy.float32(-1.7168373)]),
        numpy.array([numpy.float32(5.121582), numpy.float32(-1.6334633)]),
        numpy.array([numpy.float32(4.7421875), numpy.float32(-1.5564984)]),
        numpy.array([numpy.float32(4.415039), numpy.float32(-1.4850166)]),
        numpy.array([numpy.float32(4.129883), numpy.float32(-1.418249)]),
        numpy.array([numpy.float32(3.7663574), numpy.float32(-1.3261082)]),
        numpy.array([numpy.float32(3.369873), numpy.float32(-1.214875)]),
        numpy.array([numpy.float32(3.0488281), numpy.float32(-1.1147572)]),
        numpy.array([numpy.float32(2.7834473), numpy.float32(-1.0236901)]),
        numpy.array([numpy.float32(2.560791), numpy.float32(-0.9403162)]),
        numpy.array([numpy.float32(2.3710938), numpy.float32(-0.86335135)]),
        numpy.array([numpy.float32(2.2075195), numpy.float32(-0.79186946)]),
        numpy.array([numpy.float32(2.0649414), numpy.float32(-0.7251018)]),
        numpy.array([numpy.float32(1.8831787), numpy.float32(-0.6329611)]),
        numpy.array([numpy.float32(1.6849365), numpy.float32(-0.52172786)]),
        numpy.array([numpy.float32(1.5244141), numpy.float32(-0.4216101)]),
        numpy.array([numpy.float32(1.3917236), numpy.float32(-0.33054298)]),
        numpy.array([numpy.float32(1.2803955), numpy.float32(-0.24716902)]),
        numpy.array([numpy.float32(1.1855469), numpy.float32(-0.17020416)]),
        numpy.array([numpy.float32(1.1037598), numpy.float32(-0.09872232)]),
        numpy.array([numpy.float32(1.0324707), numpy.float32(-0.03195467)]),
        numpy.array([numpy.float32(0.94158936), numpy.float32(0.060186043)]),
        numpy.array([numpy.float32(0.84246826), numpy.float32(0.1714193)]),
        numpy.array([numpy.float32(0.76220703), numpy.float32(0.2715371)]),
        numpy.array([numpy.float32(0.6958618), numpy.float32(0.3626042)]),
        numpy.array([numpy.float32(0.64019775), numpy.float32(0.44597816)]),
        numpy.array([numpy.float32(0.59277344), numpy.float32(0.522943)]),
        numpy.array([numpy.float32(0.5518799), numpy.float32(0.5944249)]),
        numpy.array([numpy.float32(0.51623535), numpy.float32(0.66119254)]),
        numpy.array([numpy.float32(0.47079468), numpy.float32(0.7533332)]),
        numpy.array([numpy.float32(0.42123413), numpy.float32(0.8645665)]),
        numpy.array([numpy.float32(0.38110352), numpy.float32(0.96468425)]),
        numpy.array([numpy.float32(0.3479309), numpy.float32(1.0557514)]),
        numpy.array([numpy.float32(0.32009888), numpy.float32(1.1391253)]),
        numpy.array([numpy.float32(0.29638672), numpy.float32(1.2160902)]),
        numpy.array([numpy.float32(0.27593994), numpy.float32(1.2875721)]),
        numpy.array([numpy.float32(0.25811768), numpy.float32(1.3543397)]),
        numpy.array([numpy.float32(0.23539734), numpy.float32(1.4464804)]),
        numpy.array([numpy.float32(0.21061707), numpy.float32(1.5577137)]),
        numpy.array([numpy.float32(0.19055176), numpy.float32(1.6578314)]),
        numpy.array([numpy.float32(0.17396545), numpy.float32(1.7488986)]),
        numpy.array([numpy.float32(0.16004944), numpy.float32(1.8322725)]),
        numpy.array([numpy.float32(0.14819336), numpy.float32(1.9092374)]),
        numpy.array([numpy.float32(0.13796997), numpy.float32(1.9807193)]),
        numpy.array([numpy.float32(0.12905884), numpy.float32(2.047487)]),
        numpy.array([numpy.float32(0.11769867), numpy.float32(2.1396277)]),
        numpy.array([numpy.float32(0.10530853), numpy.float32(2.250861)]),
        numpy.array([numpy.float32(0.09527588), numpy.float32(2.3509786)]),
        numpy.array([numpy.float32(0.08698273), numpy.float32(2.442046)]),
        numpy.array([numpy.float32(0.08002472), numpy.float32(2.5254197)]),
        numpy.array([numpy.float32(0.07409668), numpy.float32(2.6023846)]),
        numpy.array([numpy.float32(0.068984985), numpy.float32(2.6738665)]),
        numpy.array([numpy.float32(0.06452942), numpy.float32(2.7406342)]),
        numpy.array([numpy.float32(0.058849335), numpy.float32(2.8327749)]),
        numpy.array([numpy.float32(0.052654266), numpy.float32(2.944008)]),
        numpy.array([numpy.float32(0.04763794), numpy.float32(3.0441258)]),
        numpy.array([numpy.float32(0.043491364), numpy.float32(3.135193)]),
        numpy.array([numpy.float32(0.04001236), numpy.float32(3.218567)]),
        numpy.array([numpy.float32(0.03704834), numpy.float32(3.2955317)]),
        numpy.array([numpy.float32(0.034492493), numpy.float32(3.3670137)]),
        numpy.array([numpy.float32(0.03226471), numpy.float32(3.4337814)]),
        numpy.array([numpy.float32(0.029424667), numpy.float32(3.525922)]),
        numpy.array([numpy.float32(0.026327133), numpy.float32(3.6371553)]),
        numpy.array([numpy.float32(0.02381897), numpy.float32(3.737273)]),
        numpy.array([numpy.float32(0.021745682), numpy.float32(3.8283403)]),
        numpy.array([numpy.float32(0.02000618), numpy.float32(3.911714)]),
        numpy.array([numpy.float32(0.01852417), numpy.float32(3.988679)]),
        numpy.array([numpy.float32(0.017246246), numpy.float32(4.060161)]),
        numpy.array([numpy.float32(0.016132355), numpy.float32(4.126929)]),
        numpy.array([numpy.float32(0.014712334), numpy.float32(4.2190695)]),
        numpy.array([numpy.float32(0.013163567), numpy.float32(4.3303027)]),
        numpy.array([numpy.float32(0.011909485), numpy.float32(4.4304204)]),
        numpy.array([numpy.float32(0.010872841), numpy.float32(4.5214877)]),
        numpy.array([numpy.float32(0.01000309), numpy.float32(4.6048613)]),
        numpy.array([numpy.float32(0.009262085), numpy.float32(4.681826)]),
        numpy.array([numpy.float32(0.008623123), numpy.float32(4.7533083)]),
        numpy.array([numpy.float32(0.008066177), numpy.float32(4.820076)]),
        numpy.array([numpy.float32(0.007356167), numpy.float32(4.9122167)]),
        numpy.array([numpy.float32(0.0065817833), numpy.float32(5.02345)]),
        numpy.array([numpy.float32(0.0059547424), numpy.float32(5.1235676)]),
        numpy.array([numpy.float32(0.0054364204), numpy.float32(5.214635)]),
        numpy.array([numpy.float32(0.005001545), numpy.float32(5.2980084)]),
        numpy.array([numpy.float32(0.0046310425), numpy.float32(5.3749733)]),
        numpy.array([numpy.float32(0.0043115616), numpy.float32(5.4464555)]),
        numpy.array([numpy.float32(0.0040330887), numpy.float32(5.513223)]),
        numpy.array([numpy.float32(0.0036780834), numpy.float32(5.605364)]),
        numpy.array([numpy.float32(0.0032908916), numpy.float32(5.716597)]),
        numpy.array([numpy.float32(0.0029773712), numpy.float32(5.816715)]),
        numpy.array([numpy.float32(0.0027182102), numpy.float32(5.907782)]),
        numpy.array([numpy.float32(0.0025007725), numpy.float32(5.9911556)]),
        numpy.array([numpy.float32(0.0023155212), numpy.float32(6.0681205)]),
        numpy.array([numpy.float32(0.0021557808), numpy.float32(6.1396027)]),
        numpy.array([numpy.float32(0.0020165443), numpy.float32(6.2063704)]),
        numpy.array([numpy.float32(0.0018390417), numpy.float32(6.298511)]),
        numpy.array([numpy.float32(0.0016454458), numpy.float32(6.4097443)]),
        numpy.array([numpy.float32(0.0014886856), numpy.float32(6.509862)]),
        numpy.array([numpy.float32(0.0013591051), numpy.float32(6.6009293)]),
        numpy.array([numpy.float32(0.0012503862), numpy.float32(6.684303)]),
        numpy.array([numpy.float32(0.0011577606), numpy.float32(6.7612677)]),
        numpy.array([numpy.float32(0.0010778904), numpy.float32(6.8327494)]),
        numpy.array([numpy.float32(0.0010082722), numpy.float32(6.8995175)]),
        numpy.array([numpy.float32(0.00091952085), numpy.float32(6.991658)]),
        numpy.array([numpy.float32(0.0008227229), numpy.float32(7.1028914)]),
        numpy.array([numpy.float32(0.0007443428), numpy.float32(7.203009)]),
        numpy.array([numpy.float32(0.00067955256), numpy.float32(7.2940764)]),
        numpy.array([numpy.float32(0.0006251931), numpy.float32(7.37745)]),
        numpy.array([numpy.float32(0.0005788803), numpy.float32(7.454415)]),
        numpy.array([numpy.float32(0.0005389452), numpy.float32(7.525897)]),
        numpy.array([numpy.float32(0.0005041361), numpy.float32(7.5926647)]),
        numpy.array([numpy.float32(0.00045976043), numpy.float32(7.6848054)]),
        numpy.array([numpy.float32(0.00041136146), numpy.float32(7.7960386)]),
        numpy.array([numpy.float32(0.0003721714), numpy.float32(7.8961563)]),
        numpy.array([numpy.float32(0.00033977628), numpy.float32(7.9872236)]),
        numpy.array([numpy.float32(0.00031259656), numpy.float32(8.070598)]),
        numpy.array([numpy.float32(0.00028944016), numpy.float32(8.147562)]),
        numpy.array([numpy.float32(0.0002694726), numpy.float32(8.219045)]),
        numpy.array([numpy.float32(0.00025206804), numpy.float32(8.285812)]),
        numpy.array([numpy.float32(0.00022988021), numpy.float32(8.377953)]),
        numpy.array([numpy.float32(0.00020568073), numpy.float32(8.489186)]),
        numpy.array([numpy.float32(0.0001860857), numpy.float32(8.589304)]),
        numpy.array([numpy.float32(0.00016988814), numpy.float32(8.680371)]),
        numpy.array([numpy.float32(0.00015629828), numpy.float32(8.763744)]),
        numpy.array([numpy.float32(0.00014472008), numpy.float32(8.84071)]),
        numpy.array([numpy.float32(0.0001347363), numpy.float32(8.912191)]),
        numpy.array([numpy.float32(0.00012603402), numpy.float32(8.978959)]),
        numpy.array([numpy.float32(0.00011494011), numpy.float32(9.0711)]),
        numpy.array([numpy.float32(0.000102840364), numpy.float32(9.182333)]),
        numpy.array([numpy.float32(0.00009304285), numpy.float32(9.282451)]),
        numpy.array([numpy.float32(0.00008494407), numpy.float32(9.373518)]),
        numpy.array([numpy.float32(0.00007814914), numpy.float32(9.456892)]),
        numpy.array([numpy.float32(0.00007236004), numpy.float32(9.533856)]),
        numpy.array([numpy.float32(0.00006736815), numpy.float32(9.605339)]),
        numpy.array([numpy.float32(0.00006301701), numpy.float32(9.672107)]),
        numpy.array([numpy.float32(0.000057470053), numpy.float32(9.764247)]),
        numpy.array([numpy.float32(0.000051420182), numpy.float32(9.875481)]),
        numpy.array([numpy.float32(0.000046521425), numpy.float32(9.975598)]),
        numpy.array([numpy.float32(0.000042472035), numpy.float32(10.066665)]),
        numpy.array([numpy.float32(0.00003907457), numpy.float32(10.150039)]),
        numpy.array([numpy.float32(0.00003618002), numpy.float32(10.227004)]),
        numpy.array([numpy.float32(0.000033684075), numpy.float32(10.298486)]),
        numpy.array([numpy.float32(0.000031508505), numpy.float32(10.365253)]),
        numpy.array([numpy.float32(0.000028735027), numpy.float32(10.457395)]),
        numpy.array([numpy.float32(0.000025710091), numpy.float32(10.568627)]),
        numpy.array([numpy.float32(0.000023260713), numpy.float32(10.668745)]),
        numpy.array([numpy.float32(0.000021236017), numpy.float32(10.759812)]),
        numpy.array([numpy.float32(0.000019537285), numpy.float32(10.843186)]),
        numpy.array([numpy.float32(0.00001809001), numpy.float32(10.920151)]),
        numpy.array([numpy.float32(0.000016842037), numpy.float32(10.991633)]),
        numpy.array([numpy.float32(0.000015754253), numpy.float32(11.058401)]),
        numpy.array([numpy.float32(0.000014367513), numpy.float32(11.150541)]),
        numpy.array([numpy.float32(0.0000128550455), numpy.float32(11.261775)]),
        numpy.array([numpy.float32(0.000011630356), numpy.float32(11.361893)]),
        numpy.array([numpy.float32(0.000010618009), numpy.float32(11.45296)]),
        numpy.array([numpy.float32(0.0000097686425), numpy.float32(11.536333)]),
        numpy.array([numpy.float32(0.000009045005), numpy.float32(11.613298)]),
        numpy.array([numpy.float32(0.000008421019), numpy.float32(11.68478)]),
        numpy.array([numpy.float32(0.000007877126), numpy.float32(11.751548)]),
    ]
)


def log1p_small(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    c3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    c3 = numpy.array(
        utils.mul_add_float32(
            numpy.array(x),
            numpy.array(numpy.float32(-0.25)),
            numpy.array(numpy.float32(0.33333334)),
        )
    )
    c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    c2 = numpy.array(
        utils.mul_add_float32(
            numpy.array(x), numpy.array(c3), numpy.array(numpy.float32(-0.5))
        )
    )
    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    res = numpy.array(
        utils.mul_add_float32(numpy.array(x), numpy.array((x) * (c2)), numpy.array(x))
    )
    return numpy.array(res)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cr_log1pf16(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    return cr_log1pf16_vectorised(x)


def cr_log1pf16_scalar(x: utils.Scalar[numpy.float16]) -> utils.Scalar[numpy.float16]:
    x = numpy.array(x, copy=True)
    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    v = numpy.array((x).astype(numpy.float32, casting="safe"))
    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    u = numpy.array((v).view(numpy.uint32))
    au: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint32]] = numpy.array(
        numpy.uint32(0)
    )
    au = numpy.array((u) & (numpy.uint32(2147483647)))
    if (u) >= (numpy.uint32(3212836864)):
        if (u) == (numpy.uint32(3212836864)):
            return numpy.array(
                ((numpy.float32(-1)) / (numpy.float32(0))).astype(
                    numpy.float16, casting="unsafe"
                )
            )

        return numpy.array(
            ((numpy.float32(0)) / (numpy.float32(0))).astype(
                numpy.float16, casting="unsafe"
            )
        )

    if ((au) >> (numpy.uint32(23))) == (numpy.uint32(255)):
        return numpy.array((x) + (x))

    if (au) < (numpy.uint32(1023410176)):
        res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
            numpy.float32(0)
        )
        res = numpy.array(log1p_small(numpy.array(v)))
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
                        - (numpy.float32(0.00000000000002842171))
                    )
                ).astype(numpy.float16, casting="unsafe")
            )

        return numpy.array((res).astype(numpy.float16, casting="unsafe"))

    if (u) == (numpy.uint32(1038909440)):
        return numpy.array(numpy.float16(0.1093))

    v = numpy.array((v) + (numpy.float32(1)))
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    i = numpy.array((((v).view(numpy.uint32)) >> (numpy.uint32(20))).view(numpy.int32))
    i = numpy.array((i) - (numpy.int32(928)))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.array(
        numpy.float32(0)
    )
    z = numpy.array(
        utils.mul_add_float32(
            numpy.array(
                ((R)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)]
            ),
            numpy.array(v),
            numpy.array(numpy.float32(-1)),
        )
    )
    return numpy.array(
        (
            (((R)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)])
            + (log1p_small(numpy.array(z)))
        ).astype(numpy.float16, casting="unsafe")
    )


cr_log1pf16_vectorised = numpy.vectorize(
    cr_log1pf16_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
