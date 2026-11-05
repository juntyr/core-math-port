# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/660067dfd3e751c8f07acc31c899ff410aa7206e/src/binary16/pow/powf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils

poszero: typing.Final[numpy.float16] = numpy.float16(0)
negzero: typing.Final[numpy.float16] = numpy.float16(-0)
one: typing.Final[numpy.float16] = numpy.float16(1)
neginf: typing.Final[numpy.float16] = numpy.float16(-numpy.inf)
posinf: typing.Final[numpy.float16] = numpy.float16(numpy.inf)


def isint(v: utils.Scalar[numpy.float16]) -> utils.Scalar[numpy.int32]:
    v = numpy.array(v, copy=True)
    if ((v).astype(numpy.float32, casting="safe")) == (numpy.float32(0)):
        return numpy.array(numpy.int32(1))

    return numpy.array(
        numpy.uint32(
            (
                (
                    (((v).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
                    & (numpy.int32(32767))
                )
                >> (numpy.int32(10))
            )
            >= (
                (numpy.int32(25))
                - (
                    (
                        utils.count_trailing_zeros_uint32(
                            numpy.array(
                                (
                                    (numpy.int32(1024))
                                    | (
                                        ((v).view(numpy.uint16)).astype(
                                            numpy.int32, casting="safe"
                                        )
                                    )
                                ).view(numpy.uint32)
                            )
                        )
                    ).view(numpy.int32)
                )
            )
        )
    )


def isodd(v: utils.Scalar[numpy.float16]) -> utils.Scalar[numpy.int32]:
    v = numpy.array(v, copy=True)
    if ((v).astype(numpy.float32, casting="safe")) == (numpy.float32(0)):
        return numpy.array(numpy.int32(0))

    return numpy.array(
        numpy.uint32(
            (
                (
                    (((v).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
                    & (numpy.int32(32767))
                )
                >> (numpy.int32(10))
            )
            == (
                (numpy.int32(25))
                - (
                    (
                        utils.count_trailing_zeros_uint32(
                            numpy.array(
                                (
                                    (numpy.int32(1024))
                                    | (
                                        ((v).view(numpy.uint16)).astype(
                                            numpy.int32, casting="safe"
                                        )
                                    )
                                ).view(numpy.uint32)
                            )
                        )
                    ).view(numpy.int32)
                )
            )
        )
    )


def is_exact(
    x: utils.Scalar[numpy.float16], y: utils.Scalar[numpy.float16]
) -> utils.Scalar[numpy.uint64]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    if (
        (((x).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        & (numpy.int32(1023))
    ) == (numpy.int32(0)):
        E: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
            numpy.int32(0)
        )
        E = numpy.array(
            (
                (((x).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
                >> (numpy.int32(10))
            )
            - (numpy.int32(15))
        )
        yE: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
            numpy.int32(0)
        )
        yE = numpy.array(
            (
                ((E).astype(numpy.float32, casting="unsafe"))
                * ((y).astype(numpy.float32, casting="safe"))
            ).astype(numpy.int32, casting="unsafe")
        )
        if (
            (
                (
                    (
                        (
                            (
                                (
                                    ((y).view(numpy.uint16)).astype(
                                        numpy.int32, casting="safe"
                                    )
                                )
                                >> (numpy.int32(10))
                            )
                            & (numpy.int32(31))
                        )
                        + (
                            (
                                utils.count_trailing_zeros_uint32(
                                    numpy.array(
                                        (
                                            (
                                                ((y).view(numpy.uint16)).astype(
                                                    numpy.int32, casting="safe"
                                                )
                                            )
                                            | (numpy.int32(1024))
                                        ).view(numpy.uint32)
                                    )
                                )
                            ).view(numpy.int32)
                        )
                    )
                    + (
                        (
                            utils.count_trailing_zeros_uint32(
                                numpy.array((E).view(numpy.uint32))
                            )
                        ).view(numpy.int32)
                    )
                )
                >= (numpy.int32(25))
            )
            and ((numpy.int32(-25)) <= (yE))
        ) and ((yE) <= (numpy.int32(15))):
            return numpy.array(
                ((numpy.uint64(1023)) + ((yE).astype(numpy.uint64, casting="unsafe")))
                << (numpy.uint64(52))
            )

    else:
        if (
            (
                (
                    utils.count_trailing_zeros_uint32(
                        numpy.array(
                            ((x).view(numpy.uint16)).astype(
                                numpy.uint32, casting="safe"
                            )
                        )
                    )
                ).view(numpy.int32)
            )
            + (
                (
                    utils.count_leading_zeros_uint32(
                        numpy.array(
                            ((x).view(numpy.uint16)).astype(
                                numpy.uint32, casting="safe"
                            )
                        )
                    )
                ).view(numpy.int32)
            )
        ) == (numpy.int32(31)):
            E: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
                numpy.int32(0)
            )
            E = numpy.array(
                (numpy.int32(-24))
                + (
                    (
                        utils.count_trailing_zeros_uint32(
                            numpy.array(
                                ((x).view(numpy.uint16)).astype(
                                    numpy.uint32, casting="safe"
                                )
                            )
                        )
                    ).view(numpy.int32)
                )
            )
            yE: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
                numpy.int32(0)
            )
            yE = numpy.array(
                (
                    ((E).astype(numpy.float32, casting="unsafe"))
                    * ((y).astype(numpy.float32, casting="safe"))
                ).astype(numpy.int32, casting="unsafe")
            )
            if (
                (
                    (
                        (
                            (
                                (
                                    (
                                        ((y).view(numpy.uint16)).astype(
                                            numpy.int32, casting="safe"
                                        )
                                    )
                                    >> (numpy.int32(10))
                                )
                                & (numpy.int32(31))
                            )
                            + (
                                (
                                    utils.count_trailing_zeros_uint32(
                                        numpy.array(
                                            (
                                                (
                                                    ((y).view(numpy.uint16)).astype(
                                                        numpy.int32, casting="safe"
                                                    )
                                                )
                                                | (numpy.int32(1024))
                                            ).view(numpy.uint32)
                                        )
                                    )
                                ).view(numpy.int32)
                            )
                        )
                        + (
                            (
                                utils.count_trailing_zeros_uint32(
                                    numpy.array((E).view(numpy.uint32))
                                )
                            ).view(numpy.int32)
                        )
                    )
                    >= (numpy.int32(25))
                )
                and ((numpy.int32(-25)) <= (yE))
            ) and ((yE) <= (numpy.int32(15))):
                return numpy.array(
                    (
                        (numpy.uint64(1023))
                        + ((yE).astype(numpy.uint64, casting="unsafe"))
                    )
                    << (numpy.uint64(52))
                )

    if (
        (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        & (numpy.int32(255))
    ) == (numpy.int32(0)):
        if (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe")) == (
            numpy.int32(13312)
        ):
            return numpy.array(numpy.uint64(20))

        if (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe")) == (
            numpy.int32(14336)
        ):
            return numpy.array(numpy.uint64(18))

        if (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe")) == (
            numpy.int32(14848)
        ):
            return numpy.array(numpy.uint64(52))

        if (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe")) == (
            numpy.int32(15360)
        ):
            return numpy.array(numpy.uint64(17))

        if (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe")) == (
            numpy.int32(15616)
        ):
            return numpy.array(numpy.uint64(84))

        if (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe")) == (
            numpy.int32(15872)
        ):
            return numpy.array(numpy.uint64(50))

        if (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe")) == (
            numpy.int32(16128)
        ):
            return numpy.array(numpy.uint64(116))

        if (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe")) == (
            numpy.int32(16384)
        ):
            return numpy.array(numpy.uint64(33))

        if (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe")) == (
            numpy.int32(16640)
        ):
            return numpy.array(numpy.uint64(82))

        if (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe")) == (
            numpy.int32(16896)
        ):
            return numpy.array(numpy.uint64(49))

        if (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe")) == (
            numpy.int32(17152)
        ):
            return numpy.array(numpy.uint64(114))

        if (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe")) == (
            numpy.int32(17408)
        ):
            return numpy.array(numpy.uint64(65))

        if (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe")) == (
            numpy.int32(17664)
        ):
            return numpy.array(numpy.uint64(81))

        if (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe")) == (
            numpy.int32(17920)
        ):
            return numpy.array(numpy.uint64(97))

        if (((y).view(numpy.uint16)).astype(numpy.int32, casting="safe")) == (
            numpy.int32(18176)
        ):
            return numpy.array(numpy.uint64(113))

    return numpy.array(numpy.uint64(0))


def get_flag() -> None:
    flag: None = None
    return flag


def set_flag(flag: None) -> None:
    pass


def fast_pow(
    x: utils.Scalar[numpy.float64], y: utils.Scalar[numpy.uint64]
) -> utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    ret: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    ret = numpy.array(numpy.float64(1))
    if ((y) & (numpy.uint64(4))) != (numpy.uint64(0)):
        ret = numpy.array((ret) * (x))

    ret = numpy.array((ret) * (ret))
    if ((y) & (numpy.uint64(2))) != (numpy.uint64(0)):
        ret = numpy.array((ret) * (x))

    ret = numpy.array((ret) * (ret))
    if ((y) & (numpy.uint64(1))) != (numpy.uint64(0)):
        ret = numpy.array((ret) * (x))

    return numpy.array(ret)


def log_in_pow(x: utils.Scalar[numpy.float64]) -> utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    xd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    xd = numpy.array(x)
    log2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    log2 = numpy.array(numpy.float64(0.6931471805599453))
    tb: numpy.ndarray[tuple[typing.Literal[64]], numpy.dtype[numpy.float64]]
    tb = numpy.array(
        [
            numpy.float64(0),
            numpy.float64(0.015504186535965254),
            numpy.float64(0.030771658666753687),
            numpy.float64(0.0458095360312942),
            numpy.float64(0.06062462181643484),
            numpy.float64(0.07522342123758753),
            numpy.float64(0.08961215868968714),
            numpy.float64(0.10379679368164356),
            numpy.float64(0.11778303565638346),
            numpy.float64(0.13157635778871926),
            numpy.float64(0.1451820098444979),
            numpy.float64(0.15860503017663857),
            numpy.float64(0.17185025692665923),
            numpy.float64(0.184922338494012),
            numpy.float64(0.19782574332991987),
            numpy.float64(0.21056476910734964),
            numpy.float64(0.22314355131420976),
            numpy.float64(0.2355660713127669),
            numpy.float64(0.24783616390458127),
            numpy.float64(0.25995752443692605),
            numpy.float64(0.27193371548364176),
            numpy.float64(0.2837681731306446),
            numpy.float64(0.2954642128938359),
            numpy.float64(0.3070250352949119),
            numpy.float64(0.3184537311185346),
            numpy.float64(0.329753286372468),
            numpy.float64(0.3409265869705932),
            numpy.float64(0.3519764231571782),
            numpy.float64(0.3629054936893685),
            numpy.float64(0.37371640979358406),
            numpy.float64(0.38441169891033206),
            numpy.float64(0.394993808240869),
            numpy.float64(0.4054651081081644),
            numpy.float64(0.415827895143711),
            numpy.float64(0.4260843953109001),
            numpy.float64(0.43623676677491807),
            numpy.float64(0.44628710262841953),
            numpy.float64(0.4562374334815876),
            numpy.float64(0.46608972992459924),
            numpy.float64(0.4758459048699639),
            numpy.float64(0.4855078157817008),
            numpy.float64(0.4950772667978515),
            numpy.float64(0.5045560107523953),
            numpy.float64(0.5139457511022343),
            numpy.float64(0.5232481437645479),
            numpy.float64(0.5324647988694718),
            numpy.float64(0.5415972824327444),
            numpy.float64(0.5506471179526623),
            numpy.float64(0.5596157879354227),
            numpy.float64(0.5685047353526688),
            numpy.float64(0.5773153650348236),
            numpy.float64(0.5860490450035782),
            numpy.float64(0.5947071077466928),
            numpy.float64(0.6032908514380843),
            numpy.float64(0.6118015411059929),
            numpy.float64(0.6202404097518576),
            numpy.float64(0.6286086594223741),
            numpy.float64(0.6369074622370692),
            numpy.float64(0.6451379613735847),
            numpy.float64(0.6533012720127457),
            numpy.float64(0.661398482245365),
            numpy.float64(0.6694306539426292),
            numpy.float64(0.6773988235918061),
            numpy.float64(0.6853040030989194),
        ]
    )
    tl: numpy.ndarray[tuple[typing.Literal[64]], numpy.dtype[numpy.float64]]
    tl = numpy.array(
        [
            numpy.float64(0.0000000000000002220446049250313),
            numpy.float64(0.00000000000000021862853408003084),
            numpy.float64(0.0000000000000002153159805333637),
            numpy.float64(0.00000000000000021210230918211945),
            numpy.float64(0.00000000000000020898315757650005),
            numpy.float64(0.00000000000000020595441616234788),
            numpy.float64(0.00000000000000020301221021717148),
            numpy.float64(0.00000000000000020015288331270428),
            numpy.float64(0.00000000000000019737298215558337),
            numpy.float64(0.00000000000000019466924267400004),
            numpy.float64(0.00000000000000019203857723245952),
            numpy.float64(0.00000000000000018947806286936006),
            numpy.float64(0.00000000000000018698493046318425),
            numpy.float64(0.00000000000000018455655474288318),
            numpy.float64(0.00000000000000018219044506669235),
            numpy.float64(0.00000000000000017988423690129118),
            numpy.float64(0.00000000000000017763568394002506),
            numpy.float64(0.000000000000000175442650804963),
            numpy.float64(0.00000000000000017330310628295127),
            numpy.float64(0.00000000000000017121511705062656),
            numpy.float64(0.0000000000000001691768418476429),
            numpy.float64(0.00000000000000016718652606120004),
            numpy.float64(0.0000000000000001652424966883954),
            numpy.float64(0.00000000000000016334315764600004),
            numpy.float64(0.00000000000000016148698540002277),
            numpy.float64(0.00000000000000015967252488991015),
            numpy.float64(0.00000000000000015789838572446671),
            numpy.float64(0.00000000000000015616323862859346),
            numpy.float64(0.0000000000000001544658121217609),
            numpy.float64(0.00000000000000015280488941077425),
            numpy.float64(0.00000000000000015117930548087238),
            numpy.float64(0.0000000000000001495879443705474),
            numpy.float64(0.00000000000000014802973661668753),
            numpy.float64(0.00000000000000014650365685775261),
            numpy.float64(0.0000000000000001450087215836939),
            numpy.float64(0.00000000000000014354398702224247),
            numpy.float64(0.00000000000000014210854715202004),
            numpy.float64(0.0000000000000001407015318336832),
            numpy.float64(0.00000000000000013932210505100003),
            numpy.float64(0.00000000000000013796946325438837),
            numpy.float64(0.00000000000000013664283380001927),
            numpy.float64(0.00000000000000013534147347811433),
            numpy.float64(0.0000000000000001340646671245472),
            numpy.float64(0.0000000000000001328117263102991),
            numpy.float64(0.00000000000000013158198810372225),
            numpy.float64(0.00000000000000013037481390093582),
            numpy.float64(0.0000000000000001291895883200182),
            numpy.float64(0.000000000000000128025718154973),
            numpy.float64(0.00000000000000012688263138573217),
            numpy.float64(0.0000000000000001257597762407257),
            numpy.float64(0.0000000000000001246566203087895),
            numpy.float64(0.00000000000000012357264969740873),
            numpy.float64(0.00000000000000012250736823450003),
            numpy.float64(0.00000000000000012146029671112825),
            numpy.float64(0.00000000000000012043097216272884),
            numpy.float64(0.00000000000000011941894718657145),
            numpy.float64(0.00000000000000011842378929335003),
            numpy.float64(0.00000000000000011744508029092565),
            numpy.float64(0.00000000000000011648241569837709),
            numpy.float64(0.0000000000000001155354041886342),
            numpy.float64(0.00000000000000011460366705808067),
            numpy.float64(0.00000000000000011368683772161603),
            numpy.float64(0.00000000000000011278456123176193),
            numpy.float64(0.00000000000000011189649382048822),
        ]
    )
    expo: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
        numpy.int32(0)
    )
    expo = numpy.array(
        (
            (((xd).view(numpy.uint64)) >> (numpy.uint64(52))) - (numpy.uint64(1023))
        ).astype(numpy.int32, casting="unsafe")
    )
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    i = numpy.array(
        (
            (((xd).view(numpy.uint64)) & (numpy.uint64(4433230883192832)))
            >> (numpy.uint64(46))
        ).astype(numpy.int32, casting="unsafe")
    )
    xd = numpy.array(
        (
            (
                ((xd).view(numpy.uint64))
                & ((numpy.int64(70368744177663)).view(numpy.uint64))
            ).astype(numpy.float64, casting="unsafe")
        )
        * ((tl)[(i).astype(numpy.uintp, casting="unsafe")])
    )
    xd = numpy.array(
        (xd)
        * (
            utils.mul_add_float64(
                numpy.array(
                    utils.mul_add_float64(
                        numpy.array(
                            utils.mul_add_float64(
                                numpy.array(
                                    utils.mul_add_float64(
                                        numpy.array(numpy.float64(0.2)),
                                        numpy.array(xd),
                                        numpy.array(-(numpy.float64(0.25))),
                                    )
                                ),
                                numpy.array(xd),
                                numpy.array(numpy.float64(0.3333333333333333)),
                            )
                        ),
                        numpy.array(xd),
                        numpy.array(-(numpy.float64(0.5))),
                    )
                ),
                numpy.array(xd),
                numpy.array(numpy.float64(1)),
            )
        )
    )
    return numpy.array(
        utils.mul_add_float64(
            numpy.array(log2),
            numpy.array((expo).astype(numpy.float64, casting="safe")),
            numpy.array(((tb)[(i).astype(numpy.uintp, casting="unsafe")]) + (xd)),
        )
    )


def exp_in_pow(x: utils.Scalar[numpy.float64]) -> utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    xd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    xd = numpy.array(x)
    x0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    x0 = numpy.array(numpy.float64(-17.328679513998637))
    x1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    x1 = numpy.array(numpy.float64(11.090354888959125))
    tb: numpy.ndarray[tuple[typing.Literal[64]], numpy.dtype[numpy.float64]]
    tb = numpy.array(
        [
            numpy.float64(1),
            numpy.float64(1.0108892860517005),
            numpy.float64(1.0218971486541166),
            numpy.float64(1.0330248790212284),
            numpy.float64(1.0442737824274138),
            numpy.float64(1.0556451783605572),
            numpy.float64(1.0671404006768237),
            numpy.float64(1.0787607977571199),
            numpy.float64(1.0905077326652577),
            numpy.float64(1.102382583307841),
            numpy.float64(1.1143867425958924),
            numpy.float64(1.1265216186082418),
            numpy.float64(1.1387886347566916),
            numpy.float64(1.1511892299529827),
            numpy.float64(1.1637248587775775),
            numpy.float64(1.1763969916502812),
            numpy.float64(1.189207115002721),
            numpy.float64(1.202156731452703),
            numpy.float64(1.215247359980469),
            numpy.float64(1.22848053610687),
            numpy.float64(1.241857812073484),
            numpy.float64(1.255380757024691),
            numpy.float64(1.2690509571917332),
            numpy.float64(1.2828700160787783),
            numpy.float64(1.2968395546510096),
            numpy.float64(1.3109612115247644),
            numpy.float64(1.3252366431597413),
            numpy.float64(1.339667524053303),
            numpy.float64(1.3542555469368927),
            numpy.float64(1.3690024229745907),
            numpy.float64(1.383909881963832),
            numpy.float64(1.3989796725383112),
            numpy.float64(1.414213562373095),
            numpy.float64(1.42961333839197),
            numpy.float64(1.4451808069770467),
            numpy.float64(1.460917794180647),
            numpy.float64(1.4768261459394993),
            numpy.float64(1.4929077282912648),
            numpy.float64(1.5091644275934228),
            numpy.float64(1.5255981507445382),
            numpy.float64(1.5422108254079407),
            numpy.float64(1.559004400237837),
            numpy.float64(1.5759808451078865),
            numpy.float64(1.5931421513422668),
            numpy.float64(1.6104903319492543),
            numpy.float64(1.6280274218573478),
            numpy.float64(1.645755478153965),
            numpy.float64(1.6636765803267366),
            numpy.float64(1.681792830507429),
            numpy.float64(1.7001063537185235),
            numpy.float64(1.718619298122478),
            numpy.float64(1.7373338352737062),
            numpy.float64(1.7562521603732995),
            numpy.float64(1.7753764925265212),
            numpy.float64(1.7947090750031072),
            numpy.float64(1.8142521755003986),
            numpy.float64(1.8340080864093424),
            numpy.float64(1.8539791250833855),
            numpy.float64(1.8741676341103),
            numpy.float64(1.8945759815869656),
            numpy.float64(1.9152065613971472),
            numpy.float64(1.9360617934922943),
            numpy.float64(1.9571441241754004),
            numpy.float64(1.978456026387951),
        ]
    )
    if (((xd).view(numpy.uint64)) & (numpy.uint64(9218868437227405312))) == (
        numpy.uint64(9218868437227405312)
    ):
        if ((xd).view(numpy.uint64)) == (numpy.uint64(8556380160)):
            return numpy.array(numpy.float64(0))
        else:
            return numpy.array((xd) + (xd))

    else:
        if ((xd).view(numpy.uint64)) > ((x0).view(numpy.uint64)):
            return numpy.array(numpy.float64(0.000000029802322387695313))
        else:
            if (xd) > (x1):
                return numpy.array(numpy.float64(65536))

    sixtyfour_over_log2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
        numpy.array(numpy.float64(0))
    )
    sixtyfour_over_log2 = numpy.array(numpy.float64(92.33248261689366))
    minus_log2_over_sixtyfour: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
        numpy.array(numpy.float64(0))
    )
    minus_log2_over_sixtyfour = numpy.array(numpy.float64(-0.010830424696249145))
    j: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    j = numpy.array(numpy.rint((sixtyfour_over_log2) * (xd)))
    jint: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(
        numpy.int64(0)
    )
    jint = numpy.array((j).astype(numpy.int64, casting="unsafe"))
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    i = numpy.array(((jint) & (numpy.int64(63))).astype(numpy.int32, casting="unsafe"))
    xp: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    xp = numpy.array(
        utils.mul_add_float64(
            numpy.array(minus_log2_over_sixtyfour), numpy.array(j), numpy.array(xd)
        )
    )
    xp = numpy.array(
        utils.mul_add_float64(
            numpy.array(
                utils.mul_add_float64(
                    numpy.array(
                        utils.mul_add_float64(
                            numpy.array(numpy.float64(0.1666666666666643)),
                            numpy.array(xp),
                            numpy.array(numpy.float64(0.5)),
                        )
                    ),
                    numpy.array(xp),
                    numpy.array(numpy.float64(1)),
                )
            ),
            numpy.array(xp),
            numpy.array(numpy.float64(1)),
        )
    )
    ret: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    ret = numpy.array((xp) * ((tb)[(i).astype(numpy.uintp, casting="unsafe")]))
    ret = numpy.array(
        (
            ((ret).view(numpy.uint64))
            + (
                ((jint) >> ((numpy.int32(6)).astype(numpy.int64, casting="safe"))).view(
                    numpy.uint64
                )
                * (numpy.uint64(1))
                << ((numpy.int32(52)).astype(numpy.uint64, casting="unsafe"))
            )
        ).view(numpy.float64)
    )
    return numpy.array(ret)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cr_powf16(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
    y: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float16]]:
    return cr_powf16_vectorised(x, y)


def cr_powf16_scalar(
    x: utils.Scalar[numpy.float16], y: utils.Scalar[numpy.float16]
) -> utils.Scalar[numpy.float16]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    flag: None = None
    flag = get_flag()
    vx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.array(
        numpy.float16(0)
    )
    vx = numpy.array(x)
    vy: numpy.ndarray[tuple[()], numpy.dtype[numpy.float16]] = numpy.array(
        numpy.float16(0)
    )
    vy = numpy.array(y)
    sign: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.array(
        numpy.uint64(0)
    )
    sign = numpy.array(numpy.uint64(0))
    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        & (numpy.int32(32767))
    ) == (numpy.int32(15360)):
        if (
            (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
            >> (numpy.int32(15))
        ) != (numpy.int32(0)):
            if (
                (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
                & (numpy.int32(32767))
            ) > (numpy.int32(31744)):
                return numpy.array((y) + (y))

            if (isint(numpy.array(vy))) != (numpy.int32(0)):
                return numpy.array(
                    (vx) if ((isodd(numpy.array(vy))) != (numpy.int32(0))) else (-(vx))
                )

            return numpy.array(
                ((numpy.float32(0)) / (numpy.float32(0))).astype(
                    numpy.float16, casting="unsafe"
                )
            )

        return numpy.array(
            ((y) + (y))
            if (
                (
                    (
                        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
                        & (numpy.int32(32767))
                    )
                    > (numpy.int32(31744))
                )
                and (
                    (
                        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
                        & (numpy.int32(512))
                    )
                    == (numpy.int32(0))
                )
            )
            else (x)
        )

    if (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        & (numpy.int32(32767))
    ) == (numpy.int32(0)):
        return numpy.array(
            ((x) + (x))
            if (
                (
                    (
                        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
                        & (numpy.int32(32767))
                    )
                    > (numpy.int32(31744))
                )
                and (
                    (
                        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
                        & (numpy.int32(512))
                    )
                    == (numpy.int32(0))
                )
            )
            else (one)
        )

    if (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        & (numpy.int32(32767))
    ) >= (numpy.int32(31744)):
        if (
            (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
            & (numpy.int32(32767))
        ) > (numpy.int32(31744)):
            return numpy.array((x) + (x))

        if (
            (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
            & (numpy.int32(32767))
        ) == (numpy.int32(31744)):
            if (
                (
                    numpy.uint32(
                        (
                            (
                                ((vx).view(numpy.uint16)).astype(
                                    numpy.int32, casting="safe"
                                )
                            )
                            & (numpy.int32(32767))
                        )
                        < (numpy.int32(15360))
                    )
                )
                ^ (
                    (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
                    >> (numpy.int32(15))
                )
            ) != (numpy.int32(0)):
                return numpy.array(poszero)
            else:
                return numpy.array(posinf)

        return numpy.array((y) + (y))

    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        & (numpy.int32(32767))
    ) == (numpy.int32(0)):
        if (
            (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
            >> (numpy.int32(15))
        ) != (numpy.int32(0)):
            if ((isodd(numpy.array(vy))) != (numpy.int32(0))) and (
                (
                    (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
                    >> (numpy.int32(1))
                )
                != (numpy.int32(0))
            ):
                return numpy.array(neginf)
            else:
                return numpy.array(posinf)

        else:
            if ((isodd(numpy.array(vy))) != (numpy.int32(0))) and (
                (
                    (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
                    >> (numpy.int32(1))
                )
                != (numpy.int32(0))
            ):
                return numpy.array(negzero)
            else:
                return numpy.array(poszero)

    if (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe")) >= (
        numpy.int32(31744)
    ):
        if (
            (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
            & (numpy.int32(32767))
        ) == (numpy.int32(31744)):
            if (isodd(numpy.array(vy))) == (numpy.int32(0)):
                vx = numpy.array(
                    (
                        ((vx).view(numpy.uint16))
                        & ((numpy.int32(32767)).astype(numpy.uint16, casting="unsafe"))
                    ).view(numpy.float16)
                )

            if (
                (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
                >> (numpy.int32(15))
            ) != (numpy.int32(0)):
                vx = numpy.array(
                    (
                        ((vx).view(numpy.uint16))
                        & ((numpy.int32(32768)).astype(numpy.uint16, casting="unsafe"))
                    ).view(numpy.float16)
                )

            return numpy.array(vx)

        if (
            (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
            & (numpy.int32(32767))
        ) > (numpy.int32(31744)):
            return numpy.array((x) + (x))

        if (isint(numpy.array(vy))) == (numpy.int32(0)):
            return numpy.array(
                ((numpy.float32(0)) / (numpy.float32(0))).astype(
                    numpy.float16, casting="unsafe"
                )
            )
        else:
            if (isodd(numpy.array(vy))) != (numpy.int32(0)):
                sign = numpy.array(numpy.uint64(9223372036854775808))

        vx = numpy.array(
            (
                ((vx).view(numpy.uint16))
                & ((numpy.int32(32767)).astype(numpy.uint16, casting="unsafe"))
            ).view(numpy.float16)
        )

    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(7316))
    ) and (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(12732))
    ):
        return numpy.array(numpy.float16(0.3794))

    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(21371))
    ) and (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(9663))
    ):
        return numpy.array(numpy.float16(1.097))

    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(30059))
    ) and (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(4398))
    ):
        return numpy.array(numpy.float16(1.007))

    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(3382))
    ) and (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(8982))
    ):
        return numpy.array(numpy.float16(0.8945))

    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(10043))
    ) and (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(14515))
    ):
        return numpy.array(numpy.float16(0.12305))

    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(12987))
    ) and (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(16962))
    ):
        return numpy.array(numpy.float16(0.00761))

    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(19783))
    ) and (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(40287))
    ):
        return numpy.array(numpy.float16(0.9844))

    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(11815))
    ) and (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(49415))
    ):
        return numpy.array(numpy.float16(360.5))

    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(5323))
    ) and (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(48710))
    ):
        return numpy.array(numpy.float16(39650))

    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(31423))
    ) and (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(36037))
    ):
        return numpy.array(numpy.float16(0.997))

    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(25868))
    ) and (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(39917))
    ):
        return numpy.array(numpy.float16(0.9727))

    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(10656))
    ) and (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(46543))
    ):
        return numpy.array(numpy.float16(3.11))

    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(6121))
    ) and (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(45519))
    ):
        return numpy.array(numpy.float16(3.11))

    if (
        (((vx).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(22920))
    ) and (
        (((vy).view(numpy.uint16)).astype(numpy.int32, casting="safe"))
        == (numpy.int32(37955))
    ):
        return numpy.array(numpy.float16(0.9946))

    isex: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.array(
        numpy.uint64(0)
    )
    isex = numpy.array(is_exact(numpy.array(vx), numpy.array(vy)))
    ret: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0)
    )
    if (isex) > (numpy.uint64(255)):
        ret = numpy.array((isex).view(numpy.float64))
    else:
        if (isex) != (numpy.uint64(0)):
            ret = numpy.array(
                exp_in_pow(
                    numpy.array(
                        (
                            log_in_pow(
                                numpy.array((vx).astype(numpy.float64, casting="safe"))
                            )
                        )
                        * ((vy).astype(numpy.float64, casting="safe"))
                    )
                )
            )
            test_exact1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                numpy.array(numpy.float64(0))
            )
            test_exact1 = numpy.array(
                fast_pow(
                    numpy.array((vx).astype(numpy.float64, casting="safe")),
                    numpy.array((isex) >> (numpy.uint64(4))),
                )
            )
            test_exact2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                numpy.array(numpy.float64(0))
            )
            test_exact2 = numpy.array(
                (
                    (((ret).view(numpy.uint64)) + (numpy.uint64(1099511627776)))
                    & (numpy.uint64(18446741874686296064))
                ).view(numpy.float64)
            )
            test_exact2 = numpy.array(
                fast_pow(
                    numpy.array(test_exact2),
                    numpy.array(
                        (isex)
                        & ((numpy.int32(15)).astype(numpy.uint64, casting="unsafe"))
                    ),
                )
            )
            if ((test_exact1).view(numpy.uint64)) == ((test_exact2).view(numpy.uint64)):
                ret = numpy.array(
                    (
                        (
                            ((ret).view(numpy.uint64))
                            + (
                                (numpy.uint64(1))
                                << (
                                    (numpy.int32(40)).astype(
                                        numpy.uint64, casting="unsafe"
                                    )
                                )
                            )
                        )
                        & (
                            (numpy.uint64(16777214))
                            << (
                                (numpy.int32(40)).astype(numpy.uint64, casting="unsafe")
                            )
                        )
                    ).view(numpy.float64)
                )
                _: None = set_flag(flag)

        else:
            ret = numpy.array(
                exp_in_pow(
                    numpy.array(
                        (
                            log_in_pow(
                                numpy.array((vx).astype(numpy.float64, casting="safe"))
                            )
                        )
                        * ((vy).astype(numpy.float64, casting="safe"))
                    )
                )
            )

    ret = numpy.array((((ret).view(numpy.uint64)) + (sign)).view(numpy.float64))
    return numpy.array((ret).astype(numpy.float16, casting="unsafe"))


cr_powf16_vectorised = numpy.vectorize(
    cr_powf16_scalar, otypes=[numpy.dtype(numpy.float16)], signature="(),()->()"
)
