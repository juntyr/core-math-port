# Correctly-rounded base-10 biased logarithm function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/log10p1/log10p1f16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["log10p1"]

import typing

import numpy

from .. import utils

R: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[224], typing.Literal[2]], numpy.dtype[numpy.float32]
    ]
] = numpy.concat(
    [
        numpy.concat([numpy.float32(1928.375), numpy.float32(-3.2851915)]),
        numpy.concat([numpy.float32(1725.375), numpy.float32(-3.2368834)]),
        numpy.concat([numpy.float32(1561.0), numpy.float32(-3.193403)]),
        numpy.concat([numpy.float32(1425.125), numpy.float32(-3.153853)]),
        numpy.concat([numpy.float32(1311.125), numpy.float32(-3.117644)]),
        numpy.concat([numpy.float32(1214.0), numpy.float32(-3.0842187)]),
        numpy.concat([numpy.float32(1130.25), numpy.float32(-3.0531745)]),
        numpy.concat([numpy.float32(1057.25), numpy.float32(-3.0241778)]),
        numpy.concat([numpy.float32(964.1875), numpy.float32(-2.9841616)]),
        numpy.concat([numpy.float32(862.6875), numpy.float32(-2.9358535)]),
        numpy.concat([numpy.float32(780.5), numpy.float32(-2.8923728)]),
        numpy.concat([numpy.float32(712.5625), numpy.float32(-2.852823)]),
        numpy.concat([numpy.float32(655.5625), numpy.float32(-2.8166142)]),
        numpy.concat([numpy.float32(607.0), numpy.float32(-2.7831886)]),
        numpy.concat([numpy.float32(565.125), numpy.float32(-2.7521446)]),
        numpy.concat([numpy.float32(528.625), numpy.float32(-2.7231476)]),
        numpy.concat([numpy.float32(482.09375), numpy.float32(-2.6831315)]),
        numpy.concat([numpy.float32(431.34375), numpy.float32(-2.6348236)]),
        numpy.concat([numpy.float32(390.25), numpy.float32(-2.591343)]),
        numpy.concat([numpy.float32(356.28125), numpy.float32(-2.5517929)]),
        numpy.concat([numpy.float32(327.78125), numpy.float32(-2.515584)]),
        numpy.concat([numpy.float32(303.5), numpy.float32(-2.4821587)]),
        numpy.concat([numpy.float32(282.5625), numpy.float32(-2.4511144)]),
        numpy.concat([numpy.float32(264.3125), numpy.float32(-2.4221177)]),
        numpy.concat([numpy.float32(241.04688), numpy.float32(-2.3821015)]),
        numpy.concat([numpy.float32(215.67188), numpy.float32(-2.3337934)]),
        numpy.concat([numpy.float32(195.125), numpy.float32(-2.290313)]),
        numpy.concat([numpy.float32(178.14063), numpy.float32(-2.250763)]),
        numpy.concat([numpy.float32(163.89063), numpy.float32(-2.214554)]),
        numpy.concat([numpy.float32(151.75), numpy.float32(-2.1811287)]),
        numpy.concat([numpy.float32(141.28125), numpy.float32(-2.1500845)]),
        numpy.concat([numpy.float32(132.15625), numpy.float32(-2.1210878)]),
        numpy.concat([numpy.float32(120.52344), numpy.float32(-2.0810716)]),
        numpy.concat([numpy.float32(107.83594), numpy.float32(-2.0327635)]),
        numpy.concat([numpy.float32(97.5625), numpy.float32(-1.989283)]),
        numpy.concat([numpy.float32(89.07031), numpy.float32(-1.949733)]),
        numpy.concat([numpy.float32(81.94531), numpy.float32(-1.9135242)]),
        numpy.concat([numpy.float32(75.875), numpy.float32(-1.8800987)]),
        numpy.concat([numpy.float32(70.640625), numpy.float32(-1.8490546)]),
        numpy.concat([numpy.float32(66.078125), numpy.float32(-1.8200577)]),
        numpy.concat([numpy.float32(60.26172), numpy.float32(-1.7800415)]),
        numpy.concat([numpy.float32(53.91797), numpy.float32(-1.7317336)]),
        numpy.concat([numpy.float32(48.78125), numpy.float32(-1.6882529)]),
        numpy.concat([numpy.float32(44.535156), numpy.float32(-1.648703)]),
        numpy.concat([numpy.float32(40.972656), numpy.float32(-1.6124941)]),
        numpy.concat([numpy.float32(37.9375), numpy.float32(-1.5790687)]),
        numpy.concat([numpy.float32(35.320313), numpy.float32(-1.5480245)]),
        numpy.concat([numpy.float32(33.039063), numpy.float32(-1.5190277)]),
        numpy.concat([numpy.float32(30.13086), numpy.float32(-1.4790115)]),
        numpy.concat([numpy.float32(26.958984), numpy.float32(-1.4307035)]),
        numpy.concat([numpy.float32(24.390625), numpy.float32(-1.3872229)]),
        numpy.concat([numpy.float32(22.267578), numpy.float32(-1.3476729)]),
        numpy.concat([numpy.float32(20.486328), numpy.float32(-1.3114641)]),
        numpy.concat([numpy.float32(18.96875), numpy.float32(-1.2780387)]),
        numpy.concat([numpy.float32(17.660156), numpy.float32(-1.2469945)]),
        numpy.concat([numpy.float32(16.519531), numpy.float32(-1.2179977)]),
        numpy.concat([numpy.float32(15.06543), numpy.float32(-1.1779815)]),
        numpy.concat([numpy.float32(13.479492), numpy.float32(-1.1296735)]),
        numpy.concat([numpy.float32(12.1953125), numpy.float32(-1.086193)]),
        numpy.concat([numpy.float32(11.133789), numpy.float32(-1.046643)]),
        numpy.concat([numpy.float32(10.243164), numpy.float32(-1.0104342)]),
        numpy.concat([numpy.float32(9.484375), numpy.float32(-0.9770087)]),
        numpy.concat([numpy.float32(8.830078), numpy.float32(-0.9459646)]),
        numpy.concat([numpy.float32(8.259766), numpy.float32(-0.91696775)]),
        numpy.concat([numpy.float32(7.532715), numpy.float32(-0.8769515)]),
        numpy.concat([numpy.float32(6.739746), numpy.float32(-0.82864356)]),
        numpy.concat([numpy.float32(6.0976563), numpy.float32(-0.7851629)]),
        numpy.concat([numpy.float32(5.5668945), numpy.float32(-0.745613)]),
        numpy.concat([numpy.float32(5.121582), numpy.float32(-0.7094041)]),
        numpy.concat([numpy.float32(4.7421875), numpy.float32(-0.6759787)]),
        numpy.concat([numpy.float32(4.415039), numpy.float32(-0.64493454)]),
        numpy.concat([numpy.float32(4.129883), numpy.float32(-0.61593777)]),
        numpy.concat([numpy.float32(3.7663574), numpy.float32(-0.57592154)]),
        numpy.concat([numpy.float32(3.369873), numpy.float32(-0.5276135)]),
        numpy.concat([numpy.float32(3.0488281), numpy.float32(-0.48413295)]),
        numpy.concat([numpy.float32(2.7834473), numpy.float32(-0.444583)]),
        numpy.concat([numpy.float32(2.560791), numpy.float32(-0.40837413)]),
        numpy.concat([numpy.float32(2.3710938), numpy.float32(-0.37494874)]),
        numpy.concat([numpy.float32(2.2075195), numpy.float32(-0.34390455)]),
        numpy.concat([numpy.float32(2.0649414), numpy.float32(-0.31490773)]),
        numpy.concat([numpy.float32(1.8831787), numpy.float32(-0.27489153)]),
        numpy.concat([numpy.float32(1.6849365), numpy.float32(-0.22658354)]),
        numpy.concat([numpy.float32(1.5244141), numpy.float32(-0.18310295)]),
        numpy.concat([numpy.float32(1.3917236), numpy.float32(-0.143553)]),
        numpy.concat([numpy.float32(1.2803955), numpy.float32(-0.10734414)]),
        numpy.concat([numpy.float32(1.1855469), numpy.float32(-0.07391873)]),
        numpy.concat([numpy.float32(1.1037598), numpy.float32(-0.04287456)]),
        numpy.concat([numpy.float32(1.0324707), numpy.float32(-0.013877737)]),
        numpy.concat([numpy.float32(0.94158936), numpy.float32(0.026138462)]),
        numpy.concat([numpy.float32(0.84246826), numpy.float32(0.074446455)]),
        numpy.concat([numpy.float32(0.76220703), numpy.float32(0.117927045)]),
        numpy.concat([numpy.float32(0.6958618), numpy.float32(0.15747699)]),
        numpy.concat([numpy.float32(0.64019775), numpy.float32(0.19368586)]),
        numpy.concat([numpy.float32(0.59277344), numpy.float32(0.22711127)]),
        numpy.concat([numpy.float32(0.5518799), numpy.float32(0.25815544)]),
        numpy.concat([numpy.float32(0.51623535), numpy.float32(0.28715226)]),
        numpy.concat([numpy.float32(0.47079468), numpy.float32(0.32716846)]),
        numpy.concat([numpy.float32(0.42123413), numpy.float32(0.37547645)]),
        numpy.concat([numpy.float32(0.38110352), numpy.float32(0.41895705)]),
        numpy.concat([numpy.float32(0.3479309), numpy.float32(0.458507)]),
        numpy.concat([numpy.float32(0.32009888), numpy.float32(0.49471584)]),
        numpy.concat([numpy.float32(0.29638672), numpy.float32(0.52814126)]),
        numpy.concat([numpy.float32(0.27593994), numpy.float32(0.55918545)]),
        numpy.concat([numpy.float32(0.25811768), numpy.float32(0.5881823)]),
        numpy.concat([numpy.float32(0.23539734), numpy.float32(0.62819844)]),
        numpy.concat([numpy.float32(0.21061707), numpy.float32(0.67650646)]),
        numpy.concat([numpy.float32(0.19055176), numpy.float32(0.71998703)]),
        numpy.concat([numpy.float32(0.17396545), numpy.float32(0.759537)]),
        numpy.concat([numpy.float32(0.16004944), numpy.float32(0.79574585)]),
        numpy.concat([numpy.float32(0.14819336), numpy.float32(0.82917124)]),
        numpy.concat([numpy.float32(0.13796997), numpy.float32(0.8602154)]),
        numpy.concat([numpy.float32(0.12905884), numpy.float32(0.88921225)]),
        numpy.concat([numpy.float32(0.11769867), numpy.float32(0.9292284)]),
        numpy.concat([numpy.float32(0.10530853), numpy.float32(0.97753644)]),
        numpy.concat([numpy.float32(0.09527588), numpy.float32(1.0210171)]),
        numpy.concat([numpy.float32(0.08698273), numpy.float32(1.060567)]),
        numpy.concat([numpy.float32(0.08002472), numpy.float32(1.0967759)]),
        numpy.concat([numpy.float32(0.07409668), numpy.float32(1.1302012)]),
        numpy.concat([numpy.float32(0.068984985), numpy.float32(1.1612455)]),
        numpy.concat([numpy.float32(0.06452942), numpy.float32(1.1902423)]),
        numpy.concat([numpy.float32(0.058849335), numpy.float32(1.2302585)]),
        numpy.concat([numpy.float32(0.052654266), numpy.float32(1.2785665)]),
        numpy.concat([numpy.float32(0.04763794), numpy.float32(1.322047)]),
        numpy.concat([numpy.float32(0.043491364), numpy.float32(1.361597)]),
        numpy.concat([numpy.float32(0.04001236), numpy.float32(1.3978058)]),
        numpy.concat([numpy.float32(0.03704834), numpy.float32(1.4312313)]),
        numpy.concat([numpy.float32(0.034492493), numpy.float32(1.4622754)]),
        numpy.concat([numpy.float32(0.03226471), numpy.float32(1.4912722)]),
        numpy.concat([numpy.float32(0.029424667), numpy.float32(1.5312884)]),
        numpy.concat([numpy.float32(0.026327133), numpy.float32(1.5795964)]),
        numpy.concat([numpy.float32(0.02381897), numpy.float32(1.623077)]),
        numpy.concat([numpy.float32(0.021745682), numpy.float32(1.662627)]),
        numpy.concat([numpy.float32(0.02000618), numpy.float32(1.6988358)]),
        numpy.concat([numpy.float32(0.01852417), numpy.float32(1.7322613)]),
        numpy.concat([numpy.float32(0.017246246), numpy.float32(1.7633054)]),
        numpy.concat([numpy.float32(0.016132355), numpy.float32(1.7923023)]),
        numpy.concat([numpy.float32(0.014712334), numpy.float32(1.8323184)]),
        numpy.concat([numpy.float32(0.013163567), numpy.float32(1.8806264)]),
        numpy.concat([numpy.float32(0.011909485), numpy.float32(1.9241071)]),
        numpy.concat([numpy.float32(0.010872841), numpy.float32(1.963657)]),
        numpy.concat([numpy.float32(0.01000309), numpy.float32(1.9998658)]),
        numpy.concat([numpy.float32(0.009262085), numpy.float32(2.0332913)]),
        numpy.concat([numpy.float32(0.008623123), numpy.float32(2.0643353)]),
        numpy.concat([numpy.float32(0.008066177), numpy.float32(2.093332)]),
        numpy.concat([numpy.float32(0.007356167), numpy.float32(2.1333485)]),
        numpy.concat([numpy.float32(0.0065817833), numpy.float32(2.1816564)]),
        numpy.concat([numpy.float32(0.0059547424), numpy.float32(2.225137)]),
        numpy.concat([numpy.float32(0.0054364204), numpy.float32(2.264687)]),
        numpy.concat([numpy.float32(0.005001545), numpy.float32(2.300896)]),
        numpy.concat([numpy.float32(0.0046310425), numpy.float32(2.3343213)]),
        numpy.concat([numpy.float32(0.0043115616), numpy.float32(2.3653655)]),
        numpy.concat([numpy.float32(0.0040330887), numpy.float32(2.3943622)]),
        numpy.concat([numpy.float32(0.0036780834), numpy.float32(2.4343784)]),
        numpy.concat([numpy.float32(0.0032908916), numpy.float32(2.4826865)]),
        numpy.concat([numpy.float32(0.0029773712), numpy.float32(2.526167)]),
        numpy.concat([numpy.float32(0.0027182102), numpy.float32(2.565717)]),
        numpy.concat([numpy.float32(0.0025007725), numpy.float32(2.6019258)]),
        numpy.concat([numpy.float32(0.0023155212), numpy.float32(2.6353512)]),
        numpy.concat([numpy.float32(0.0021557808), numpy.float32(2.6663954)]),
        numpy.concat([numpy.float32(0.0020165443), numpy.float32(2.6953921)]),
        numpy.concat([numpy.float32(0.0018390417), numpy.float32(2.7354083)]),
        numpy.concat([numpy.float32(0.0016454458), numpy.float32(2.7837164)]),
        numpy.concat([numpy.float32(0.0014886856), numpy.float32(2.827197)]),
        numpy.concat([numpy.float32(0.0013591051), numpy.float32(2.866747)]),
        numpy.concat([numpy.float32(0.0012503862), numpy.float32(2.9029558)]),
        numpy.concat([numpy.float32(0.0011577606), numpy.float32(2.9363813)]),
        numpy.concat([numpy.float32(0.0010778904), numpy.float32(2.9674253)]),
        numpy.concat([numpy.float32(0.0010082722), numpy.float32(2.9964223)]),
        numpy.concat([numpy.float32(0.00091952085), numpy.float32(3.0364385)]),
        numpy.concat([numpy.float32(0.0008227229), numpy.float32(3.0847464)]),
        numpy.concat([numpy.float32(0.0007443428), numpy.float32(3.128227)]),
        numpy.concat([numpy.float32(0.00067955256), numpy.float32(3.167777)]),
        numpy.concat([numpy.float32(0.0006251931), numpy.float32(3.203986)]),
        numpy.concat([numpy.float32(0.0005788803), numpy.float32(3.2374113)]),
        numpy.concat([numpy.float32(0.0005389452), numpy.float32(3.2684555)]),
        numpy.concat([numpy.float32(0.0005041361), numpy.float32(3.2974522)]),
        numpy.concat([numpy.float32(0.00045976043), numpy.float32(3.3374684)]),
        numpy.concat([numpy.float32(0.00041136146), numpy.float32(3.3857765)]),
        numpy.concat([numpy.float32(0.0003721714), numpy.float32(3.429257)]),
        numpy.concat([numpy.float32(0.00033977628), numpy.float32(3.468807)]),
        numpy.concat([numpy.float32(0.00031259656), numpy.float32(3.5050159)]),
        numpy.concat([numpy.float32(0.00028944016), numpy.float32(3.5384412)]),
        numpy.concat([numpy.float32(0.0002694726), numpy.float32(3.5694854)]),
        numpy.concat([numpy.float32(0.00025206804), numpy.float32(3.5984821)]),
        numpy.concat([numpy.float32(0.00022988021), numpy.float32(3.6384983)]),
        numpy.concat([numpy.float32(0.00020568073), numpy.float32(3.6868064)]),
        numpy.concat([numpy.float32(0.0001860857), numpy.float32(3.730287)]),
        numpy.concat([numpy.float32(0.00016988814), numpy.float32(3.769837)]),
        numpy.concat([numpy.float32(0.00015629828), numpy.float32(3.8060458)]),
        numpy.concat([numpy.float32(0.00014472008), numpy.float32(3.8394713)]),
        numpy.concat([numpy.float32(0.0001347363), numpy.float32(3.8705153)]),
        numpy.concat([numpy.float32(0.00012603402), numpy.float32(3.8995123)]),
        numpy.concat([numpy.float32(0.00011494011), numpy.float32(3.9395285)]),
        numpy.concat([numpy.float32(0.000102840364), numpy.float32(3.9878364)]),
        numpy.concat([numpy.float32(9.304285e-5), numpy.float32(4.0313168)]),
        numpy.concat([numpy.float32(8.494407e-5), numpy.float32(4.070867)]),
        numpy.concat([numpy.float32(7.814914e-5), numpy.float32(4.1070757)]),
        numpy.concat([numpy.float32(7.236004e-5), numpy.float32(4.140501)]),
        numpy.concat([numpy.float32(6.736815e-5), numpy.float32(4.1715455)]),
        numpy.concat([numpy.float32(6.301701e-5), numpy.float32(4.200542)]),
        numpy.concat([numpy.float32(5.7470053e-5), numpy.float32(4.2405586)]),
        numpy.concat([numpy.float32(5.1420182e-5), numpy.float32(4.2888665)]),
        numpy.concat([numpy.float32(4.6521425e-5), numpy.float32(4.332347)]),
        numpy.concat([numpy.float32(4.2472035e-5), numpy.float32(4.3718967)]),
        numpy.concat([numpy.float32(3.907457e-5), numpy.float32(4.408106)]),
        numpy.concat([numpy.float32(3.618002e-5), numpy.float32(4.441531)]),
        numpy.concat([numpy.float32(3.3684075e-5), numpy.float32(4.472575)]),
        numpy.concat([numpy.float32(3.1508505e-5), numpy.float32(4.501572)]),
        numpy.concat([numpy.float32(2.8735027e-5), numpy.float32(4.5415883)]),
        numpy.concat([numpy.float32(2.5710091e-5), numpy.float32(4.589896)]),
        numpy.concat([numpy.float32(2.3260713e-5), numpy.float32(4.633377)]),
        numpy.concat([numpy.float32(2.1236017e-5), numpy.float32(4.672927)]),
        numpy.concat([numpy.float32(1.9537285e-5), numpy.float32(4.709136)]),
        numpy.concat([numpy.float32(1.809001e-5), numpy.float32(4.7425613)]),
        numpy.concat([numpy.float32(1.6842037e-5), numpy.float32(4.7736053)]),
        numpy.concat([numpy.float32(1.5754253e-5), numpy.float32(4.8026023)]),
        numpy.concat([numpy.float32(1.4367513e-5), numpy.float32(4.8426185)]),
        numpy.concat([numpy.float32(1.28550455e-5), numpy.float32(4.8909264)]),
        numpy.concat([numpy.float32(1.1630356e-5), numpy.float32(4.9344068)]),
        numpy.concat([numpy.float32(1.0618009e-5), numpy.float32(4.973957)]),
        numpy.concat([numpy.float32(9.7686425e-6), numpy.float32(5.0101657)]),
        numpy.concat([numpy.float32(9.045005e-6), numpy.float32(5.043591)]),
        numpy.concat([numpy.float32(8.421019e-6), numpy.float32(5.0746355)]),
        numpy.concat([numpy.float32(7.877126e-6), numpy.float32(5.103632)]),
    ]
)


def log10p1_small(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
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
    return numpy.array((res) * (numpy.float32(0.4342945)))


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def log10p1(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    """Correctly-rounded base-10 biased logarithm function for binary16 value."""
    return log10p1_vectorised(x)  # type: ignore[return-value]


def log10p1_scalar(x: utils.Scalar[numpy.float16]) -> utils.Scalar[numpy.float16]:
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
        res = numpy.array(log10p1_small(v))
        if (u) == (numpy.uint32(3147890688)):
            return numpy.array(numpy.float16(-0.002138))

        if (u) == (numpy.uint32(3107684352)):
            return numpy.array(numpy.float16(-7.766e-5))

        if (u) == (numpy.uint32(1009221632)):
            return numpy.array(numpy.float16(0.004417))

        if (u) == (numpy.uint32(963641344)):
            return numpy.array(numpy.float16(9.936e-5))

        return numpy.array(
            (
                ((x).astype(numpy.float32, casting="safe"))
                if ((au) == (numpy.uint32(0)))
                else (res)
            ).astype(numpy.float16, casting="unsafe")
        )

    if (u) == (numpy.uint32(1091567616)):
        return numpy.array(numpy.float16(1.0))

    if (u) == (numpy.uint32(1120272384)):
        return numpy.array(numpy.float16(2.0))

    if (u) == (numpy.uint32(1148829696)):
        return numpy.array(numpy.float16(3.0))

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
            + (log10p1_small(z))
        ).astype(numpy.float16, casting="unsafe")
    )


log10p1_vectorised = numpy.vectorize(
    log10p1_scalar, otypes=[numpy.dtype(numpy.float16)], signature="()->()"
)
