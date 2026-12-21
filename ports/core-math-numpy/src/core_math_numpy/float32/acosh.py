# Correctly-rounded inverse hyperbolic cosine function for binary32 format.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary32/acosh/acoshf.c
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
    if ((t).view(numpy.uint32)) == (numpy.uint32(1065353216)):
        return numpy.array(numpy.float32(0.0))

    if (((t).view(numpy.uint32)) << (numpy.uint32(1))) > (numpy.uint32(4278190080)):
        return numpy.array((x) + (x))

    if ((t).view(numpy.uint32)) == (numpy.uint32(2139095040)):
        return numpy.array(x)

    return numpy.array(numpy.uint32(2143289344).view(numpy.float32))


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def acosh(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float32]]:
    """Correctly-rounded inverse hyperbolic cosine function for binary32 format."""
    return acosh_vectorised(x)


def acosh_scalar(x: utils.Scalar[numpy.float32]) -> utils.Scalar[numpy.float32]:
    x = numpy.array(x, copy=True)
    ix: numpy.ndarray[tuple[typing.Literal[129]], numpy.dtype[numpy.float64]]
    ix = numpy.array(
        [
            numpy.float64(1.0),
            numpy.float64(0.9922480620152783),
            numpy.float64(0.9846153846156085),
            numpy.float64(0.977099236639333),
            numpy.float64(0.9696969696960878),
            numpy.float64(0.962406015038141),
            numpy.float64(0.9552238805918023),
            numpy.float64(0.9481481481489027),
            numpy.float64(0.9411764705873793),
            numpy.float64(0.9343065693392418),
            numpy.float64(0.9275362318876432),
            numpy.float64(0.9208633093512617),
            numpy.float64(0.9142857142869616),
            numpy.float64(0.9078014184342464),
            numpy.float64(0.9014084507070947),
            numpy.float64(0.8951048950984841),
            numpy.float64(0.8888888888905058),
            numpy.float64(0.8827586206898559),
            numpy.float64(0.8767123287689174),
            numpy.float64(0.8707482993195299),
            numpy.float64(0.8648648648668313),
            numpy.float64(0.8590604026830988),
            numpy.float64(0.8533333333325572),
            numpy.float64(0.8476821192016359),
            numpy.float64(0.8421052631601924),
            numpy.float64(0.8366013071936322),
            numpy.float64(0.8311688311659964),
            numpy.float64(0.8258064516121522),
            numpy.float64(0.8205128205154324),
            numpy.float64(0.8152866242016898),
            numpy.float64(0.8101265822770074),
            numpy.float64(0.8050314465363044),
            numpy.float64(0.8000000000029104),
            numpy.float64(0.7950310558953788),
            numpy.float64(0.7901234567834763),
            numpy.float64(0.7852760736132041),
            numpy.float64(0.7804878048773389),
            numpy.float64(0.7757575757568702),
            numpy.float64(0.7710843373497482),
            numpy.float64(0.766467065870529),
            numpy.float64(0.7619047619082266),
            numpy.float64(0.7573964496987173),
            numpy.float64(0.7529411764699034),
            numpy.float64(0.7485380116995657),
            numpy.float64(0.7441860465187347),
            numpy.float64(0.7398843930568546),
            numpy.float64(0.7356321839033626),
            numpy.float64(0.7314285714237485),
            numpy.float64(0.7272727272793418),
            numpy.float64(0.7231638418015791),
            numpy.float64(0.7191011235991027),
            numpy.float64(0.7150837988883723),
            numpy.float64(0.711111111115315),
            numpy.float64(0.7071823204460088),
            numpy.float64(0.7032967033010209),
            numpy.float64(0.6994535519188503),
            numpy.float64(0.6956521739193704),
            numpy.float64(0.6918918918963755),
            numpy.float64(0.6881720430101268),
            numpy.float64(0.6844919786090031),
            numpy.float64(0.6808510638365988),
            numpy.float64(0.6772486772533739),
            numpy.float64(0.6736842105310643),
            numpy.float64(0.6701570680597797),
            numpy.float64(0.6666666666715173),
            numpy.float64(0.6632124352327082),
            numpy.float64(0.6597938144259388),
            numpy.float64(0.6564102564152563),
            numpy.float64(0.6530612244969234),
            numpy.float64(0.6497461928956909),
            numpy.float64(0.6464646464592079),
            numpy.float64(0.6432160803960869),
            numpy.float64(0.6399999999994179),
            numpy.float64(0.6368159203993855),
            numpy.float64(0.6336633663304383),
            numpy.float64(0.6305418719275622),
            numpy.float64(0.6274509803915862),
            numpy.float64(0.6243902439018711),
            numpy.float64(0.6213592232961673),
            numpy.float64(0.6183574879250955),
            numpy.float64(0.6153846153902123),
            numpy.float64(0.6124401913839392),
            numpy.float64(0.6095238095294917),
            numpy.float64(0.6066350710898405),
            numpy.float64(0.6037735849095043),
            numpy.float64(0.6009389671380632),
            numpy.float64(0.5981308411282953),
            numpy.float64(0.5953488372033462),
            numpy.float64(0.5925925925985212),
            numpy.float64(0.589861751155695),
            numpy.float64(0.58715596330876),
            numpy.float64(0.5844748858507955),
            numpy.float64(0.5818181818176527),
            numpy.float64(0.5791855203569867),
            numpy.float64(0.5765765765827382),
            numpy.float64(0.5739910313859582),
            numpy.float64(0.571428571434808),
            numpy.float64(0.5688888888835208),
            numpy.float64(0.566371681416058),
            numpy.float64(0.5638766519841738),
            numpy.float64(0.5614035087783122),
            numpy.float64(0.5589519650675356),
            numpy.float64(0.5565217391267652),
            numpy.float64(0.5541125541058136),
            numpy.float64(0.551724137927522),
            numpy.float64(0.549356223171344),
            numpy.float64(0.5470085470151389),
            numpy.float64(0.5446808510605479),
            numpy.float64(0.5423728813620983),
            numpy.float64(0.540084388179821),
            numpy.float64(0.5378151260520099),
            numpy.float64(0.5355648535623914),
            numpy.float64(0.5333333333401242),
            numpy.float64(0.5311203319433844),
            numpy.float64(0.528925619830261),
            numpy.float64(0.5267489711986855),
            numpy.float64(0.5245901639282238),
            numpy.float64(0.5224489795946283),
            numpy.float64(0.5203252032515593),
            numpy.float64(0.5182186234887922),
            numpy.float64(0.5161290322575951),
            numpy.float64(0.5140562248998322),
            numpy.float64(0.5120000000024447),
            numpy.float64(0.5099601593683474),
            numpy.float64(0.5079365079436684),
            numpy.float64(0.5059288537595421),
            numpy.float64(0.5039370078739012),
            numpy.float64(0.501960784313269),
            numpy.float64(0.5),
        ]
    )
    lix: numpy.ndarray[tuple[typing.Literal[129]], numpy.dtype[numpy.float64]]
    lix = numpy.array(
        [
            numpy.float64(0.0),
            numpy.float64(0.007782140442282323),
            numpy.float64(0.01550418653573788),
            numpy.float64(0.023167059283467056),
            numpy.float64(0.030771658667663182),
            numpy.float64(0.03831886430156817),
            numpy.float64(0.04580953603675117),
            numpy.float64(0.05324451451801648),
            numpy.float64(0.060624621817344335),
            numpy.float64(0.06795066191260048),
            numpy.float64(0.07522342123372218),
            numpy.float64(0.08244366921243883),
            numpy.float64(0.0896121586883229),
            numpy.float64(0.09672962646457652),
            numpy.float64(0.10379679367846033),
            numpy.float64(0.11081436634745238),
            numpy.float64(0.11778303565456447),
            numpy.float64(0.12470347850072987),
            numpy.float64(0.1315763577866729),
            numpy.float64(0.1384023228593465),
            numpy.float64(0.14518200984222415),
            numpy.float64(0.15191604202754727),
            numpy.float64(0.15860503017754807),
            numpy.float64(0.16524957289962727),
            numpy.float64(0.17185025692393074),
            numpy.float64(0.17840765746792978),
            numpy.float64(0.1849223384974226),
            numpy.float64(0.19139485300053896),
            numpy.float64(0.19782574332673664),
            numpy.float64(0.20421554143130569),
            numpy.float64(0.21056476910916863),
            numpy.float64(0.2168739383062987),
            numpy.float64(0.22314355131057179),
            numpy.float64(0.22937410107143966),
            numpy.float64(0.23556607132117974),
            numpy.float64(0.2417199368953306),
            numpy.float64(0.24783616390549076),
            numpy.float64(0.25391520998187295),
            numpy.float64(0.2599575244364713),
            numpy.float64(0.2659635484941821),
            numpy.float64(0.2719337154790943),
            numpy.float64(0.2778684510106186),
            numpy.float64(0.2837681731315541),
            numpy.float64(0.2896332925781541),
            numpy.float64(0.2954642128842862),
            numpy.float64(0.30126133058725674),
            numpy.float64(0.30702503530127834),
            numpy.float64(0.31275571001049074),
            numpy.float64(0.31845373110943964),
            numpy.float64(0.32411946866296587),
            numpy.float64(0.32975328636746576),
            numpy.float64(0.33535554191317973),
            numpy.float64(0.3409265869646815),
            numpy.float64(0.34646676734052423),
            numpy.float64(0.3519764231510391),
            numpy.float64(0.35745588891282254),
            numpy.float64(0.3629054936802735),
            numpy.float64(0.3683255611522275),
            numpy.float64(0.37371640979449355),
            numpy.float64(0.37907835293587894),
            numpy.float64(0.3844116989003276),
            numpy.float64(0.3897167511330903),
            numpy.float64(0.3949938082338204),
            numpy.float64(0.4002431641315602),
            numpy.float64(0.4054651081008884),
            numpy.float64(0.4106599249859505),
            numpy.float64(0.41582789515439755),
            numpy.float64(0.4209692946365126),
            numpy.float64(0.42608439529998615),
            numpy.float64(0.43117346481484703),
            numpy.float64(0.4362367667833309),
            numpy.float64(0.44127456081408384),
            numpy.float64(0.446287102629329),
            numpy.float64(0.4512746441372985),
            numpy.float64(0.45623743349136464),
            numpy.float64(0.461175715112052),
            numpy.float64(0.46608972992550873),
            numpy.float64(0.4709797152197005),
            numpy.float64(0.4758459048776946),
            numpy.float64(0.48068852934188655),
            numpy.float64(0.4855078157726059),
            numpy.float64(0.49030398805110553),
            numpy.float64(0.4950772667885292),
            numpy.float64(0.49982786955679037),
            numpy.float64(0.5045560107460288),
            numpy.float64(0.5092619017866247),
            numpy.float64(0.5139457510908656),
            numpy.float64(0.5186077642180501),
            numpy.float64(0.5232481437545434),
            numpy.float64(0.5278670896147033),
            numpy.float64(0.53246479885924),
            numpy.float64(0.5370414658865381),
            numpy.float64(0.5415972824336539),
            numpy.float64(0.5461324376067759),
            numpy.float64(0.5506471179419757),
            numpy.float64(0.5551415075477776),
            numpy.float64(0.5596157879245087),
            numpy.float64(0.564070138294239),
            numpy.float64(0.5685047353524414),
            numpy.float64(0.5729197535586023),
            numpy.float64(0.5773153650234549),
            numpy.float64(0.5816917396309845),
            numpy.float64(0.5860490450101721),
            numpy.float64(0.5903874466143408),
            numpy.float64(0.5947071077530592),
            numpy.float64(0.5990081896544962),
            numpy.float64(0.6032908514260334),
            numpy.float64(0.6075552502305672),
            numpy.float64(0.6118015410946243),
            numpy.float64(0.6160298772263143),
            numpy.float64(0.6202404097489017),
            numpy.float64(0.6244332880008658),
            numpy.float64(0.6286086594096412),
            numpy.float64(0.6327666695838844),
            numpy.float64(0.636907462245482),
            numpy.float64(0.6410311794109268),
            numpy.float64(0.6451379613854081),
            numpy.float64(0.6492279466197666),
            numpy.float64(0.6533012720136552),
            numpy.float64(0.6573580726948313),
            numpy.float64(0.6613984822462745),
            numpy.float64(0.6654226325446357),
            numpy.float64(0.6694306539378544),
            numpy.float64(0.673422675200798),
            numpy.float64(0.677398823577709),
            numpy.float64(0.6813592247988082),
            numpy.float64(0.6853040030991467),
            numpy.float64(0.6892332812397185),
            numpy.float64(0.6931471805599453),
        ]
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
        (), dtype=numpy.float32
    )
    t = numpy.array(x)
    if ((t).view(numpy.uint32)) <= (numpy.uint32(1065353216)):
        return numpy.array(as_special(x))
    else:
        if ((t).view(numpy.uint32)) <= (numpy.uint32(1067047715)):
            zf: numpy.ndarray[tuple[()], numpy.dtype[numpy.float32]] = numpy.zeros(
                (), dtype=numpy.float32
            )
            zf = numpy.array((x) - (numpy.float32(1.0)))
            z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            z = numpy.array((zf).astype(numpy.float64, casting="safe"))
            a: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            a = numpy.array(numpy.sqrt((numpy.float64(2.0)) * (z)))
            c: numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
            c = numpy.array(
                [
                    numpy.float64(-0.08333333333328993),
                    numpy.float64(0.018749999994215116),
                    numpy.float64(-0.0055803568456194285),
                    numpy.float64(0.0018988638601201038),
                    numpy.float64(-0.0006990184157670764),
                    numpy.float64(0.00027017646829586764),
                    numpy.float64(-0.00010420707647055027),
                    numpy.float64(3.116411306139845e-5),
                ]
            )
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
                    (((c)[numpy.uintp(0)]) + ((z) * ((c)[numpy.uintp(1)])))
                    + ((z2) * (((c)[numpy.uintp(2)]) + ((z) * ((c)[numpy.uintp(3)]))))
                )
                + (
                    (z4)
                    * (
                        (((c)[numpy.uintp(4)]) + ((z) * ((c)[numpy.uintp(5)])))
                        + (
                            (z2)
                            * (((c)[numpy.uintp(6)]) + ((z) * ((c)[numpy.uintp(7)])))
                        )
                    )
                )
            )
            r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            r = numpy.array((a) + (((a) * (z)) * (f)))
            return numpy.array((r).astype(numpy.float32, casting="unsafe"))
        else:
            if ((t).view(numpy.uint32)) < (numpy.uint32(2139095040)):
                xd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                xd = numpy.array((x).astype(numpy.float64, casting="safe"))
                x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                x2 = numpy.array((xd) * (xd))
                tp: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                tp = numpy.array((xd) + (numpy.sqrt((x2) - (numpy.float64(1.0)))))
                m: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
                    (), dtype=numpy.uint64
                )
                m = numpy.array(
                    ((tp).view(numpy.uint64)) & (numpy.uint64(4503599627370495))
                )
                j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                    (), dtype=numpy.int32
                )
                j = numpy.array(
                    (
                        ((m) + (numpy.uint64(17592186044416))) >> (numpy.uint64(45))
                    ).astype(numpy.int32, casting="unsafe")
                )
                e: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                    (), dtype=numpy.int32
                )
                e = numpy.array(
                    (
                        (((tp).view(numpy.uint64)) >> (numpy.uint64(52)))
                        - (numpy.uint64(1023))
                    ).astype(numpy.int32, casting="unsafe")
                )
                w: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                w = numpy.array(
                    ((m) | (numpy.uint64(4607182418800017408))).view(numpy.float64)
                )
                z_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                z_0 = numpy.array(
                    ((w) * ((ix)[(j).astype(numpy.uintp, casting="unsafe")]))
                    - (numpy.float64(1.0))
                )
                c_0: numpy.ndarray[tuple[typing.Literal[3]], numpy.dtype[numpy.float64]]
                c_0 = numpy.array(
                    [
                        numpy.float64(1.0000000000932958),
                        numpy.float64(-0.5000037855050093),
                        numpy.float64(0.33332252602066714),
                    ]
                )
                z2_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                    numpy.zeros((), dtype=numpy.float64)
                )
                z2_0 = numpy.array((z_0) * (z_0))
                r_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                r_0 = numpy.array(
                    (
                        (
                            (
                                ((lix)[numpy.uintp(128)])
                                * ((e).astype(numpy.float64, casting="safe"))
                            )
                            + ((lix)[(j).astype(numpy.uintp, casting="unsafe")])
                        )
                        + ((z_0) * ((c_0)[numpy.uintp(0)]))
                    )
                    + (
                        (z2_0)
                        * (((c_0)[numpy.uintp(1)]) + ((z_0) * ((c_0)[numpy.uintp(2)])))
                    )
                )
                if (
                    (((r_0).view(numpy.uint64)) + (numpy.uint64(259000)))
                    & (numpy.uint64(268435455))
                ) < (numpy.uint64(260000)):
                    cp: numpy.ndarray[
                        tuple[typing.Literal[6]], numpy.dtype[numpy.float64]
                    ]
                    cp = numpy.array(
                        [
                            numpy.float64(1.0),
                            numpy.float64(-0.5),
                            numpy.float64(0.33333333331462334),
                            numpy.float64(-0.24999999997581948),
                            numpy.float64(0.20000326978745125),
                            numpy.float64(-0.16666993701509006),
                        ]
                    )
                    z2_0 = numpy.array((z_0) * (z_0))
                    c0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    c0 = numpy.array(
                        ((cp)[numpy.uintp(0)]) + ((z_0) * ((cp)[numpy.uintp(1)]))
                    )
                    c2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    c2 = numpy.array(
                        ((cp)[numpy.uintp(2)]) + ((z_0) * ((cp)[numpy.uintp(3)]))
                    )
                    c4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    c4 = numpy.array(
                        ((cp)[numpy.uintp(4)]) + ((z_0) * ((cp)[numpy.uintp(5)]))
                    )
                    c0 = numpy.array((c0) + ((z2_0) * ((c2) + ((z2_0) * (c4)))))
                    ln2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    ln2l = numpy.array(numpy.float64(1.4286068203094173e-6))
                    ln2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    ln2h = numpy.array(numpy.float64(0.693145751953125))
                    Lh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    Lh = numpy.array(
                        (ln2h) * ((e).astype(numpy.float64, casting="safe"))
                    )
                    Ll: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    Ll = numpy.array(
                        (ln2l) * ((e).astype(numpy.float64, casting="safe"))
                    )
                    r_0 = numpy.array(
                        (
                            ((z_0) * (c0))
                            + (
                                (Ll)
                                + ((lix)[(j).astype(numpy.uintp, casting="unsafe")])
                            )
                        )
                        + (Lh)
                    )
                    if (((r_0).view(numpy.uint64)) & (numpy.uint64(268435455))) == (
                        numpy.uint64(0)
                    ):
                        h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                            numpy.zeros((), dtype=numpy.float64)
                        )
                        h = numpy.array(
                            (
                                ((z_0) * (c0))
                                + (
                                    (Ll)
                                    + ((lix)[(j).astype(numpy.uintp, casting="unsafe")])
                                )
                            )
                            + ((Lh) - (r_0))
                        )
                        r_0 = numpy.array((r_0) + ((numpy.float64(64.0)) * (h)))

                return numpy.array((r_0).astype(numpy.float32, casting="unsafe"))
            else:
                return numpy.array(as_special(x))


acosh_vectorised = numpy.vectorize(
    acosh_scalar, otypes=[numpy.dtype(numpy.float32)], signature="()->()"
)
