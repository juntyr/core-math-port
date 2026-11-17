# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/1851882b0f85ed581af9185cfa020992cec9e7a1/src/binary64/exp10/exp10.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils

t0: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[64], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = numpy.array(
    [
        numpy.array([numpy.float64(0.0), numpy.float64(1.0)]),
        numpy.array(
            [numpy.float64(-1.523477860336858e-17), numpy.float64(1.0108892860517005)]
        ),
        numpy.array(
            [numpy.float64(5.1092250289734445e-17), numpy.float64(1.0218971486541166)]
        ),
        numpy.array(
            [numpy.float64(7.60083887402709e-18), numpy.float64(1.0330248790212284)]
        ),
        numpy.array(
            [numpy.float64(8.551889705537964e-17), numpy.float64(1.0442737824274138)]
        ),
        numpy.array(
            [numpy.float64(1.7593257387720916e-18), numpy.float64(1.0556451783605572)]
        ),
        numpy.array(
            [numpy.float64(-7.899853966841582e-17), numpy.float64(1.0671404006768237)]
        ),
        numpy.array(
            [numpy.float64(-6.656660436056593e-17), numpy.float64(1.0787607977571199)]
        ),
        numpy.array(
            [numpy.float64(-3.046782079812471e-17), numpy.float64(1.0905077326652577)]
        ),
        numpy.array(
            [numpy.float64(5.2660368715706944e-17), numpy.float64(1.102382583307841)]
        ),
        numpy.array(
            [numpy.float64(1.0410278456845571e-16), numpy.float64(1.1143867425958924)]
        ),
        numpy.array(
            [numpy.float64(5.165856758795456e-17), numpy.float64(1.1265216186082418)]
        ),
        numpy.array(
            [numpy.float64(8.912812676025407e-17), numpy.float64(1.1387886347566916)]
        ),
        numpy.array(
            [numpy.float64(3.250710218863828e-17), numpy.float64(1.1511892299529827)]
        ),
        numpy.array(
            [numpy.float64(3.829204836924094e-17), numpy.float64(1.1637248587775775)]
        ),
        numpy.array(
            [numpy.float64(5.554203254218078e-17), numpy.float64(1.1763969916502812)]
        ),
        numpy.array(
            [numpy.float64(3.982015231465646e-17), numpy.float64(1.189207115002721)]
        ),
        numpy.array(
            [numpy.float64(6.644981499252301e-17), numpy.float64(1.202156731452703)]
        ),
        numpy.array(
            [numpy.float64(-7.712630692681488e-17), numpy.float64(1.215247359980469)]
        ),
        numpy.array(
            [numpy.float64(-1.8987816313025296e-17), numpy.float64(1.22848053610687)]
        ),
        numpy.array(
            [numpy.float64(4.658027591836937e-17), numpy.float64(1.241857812073484)]
        ),
        numpy.array(
            [numpy.float64(-6.7113898212968784e-18), numpy.float64(1.255380757024691)]
        ),
        numpy.array(
            [numpy.float64(2.667932131342186e-18), numpy.float64(1.2690509571917332)]
        ),
        numpy.array(
            [numpy.float64(1.713594918243561e-17), numpy.float64(1.2828700160787783)]
        ),
        numpy.array(
            [numpy.float64(2.5382502794888315e-17), numpy.float64(1.2968395546510096)]
        ),
        numpy.array(
            [numpy.float64(-7.181536135519455e-17), numpy.float64(1.3109612115247644)]
        ),
        numpy.array(
            [numpy.float64(-2.858731210038861e-17), numpy.float64(1.3252366431597413)]
        ),
        numpy.array(
            [numpy.float64(8.927282594831731e-17), numpy.float64(1.339667524053303)]
        ),
        numpy.array(
            [numpy.float64(7.700948379802988e-17), numpy.float64(1.3542555469368927)]
        ),
        numpy.array(
            [numpy.float64(9.593797919118849e-17), numpy.float64(1.3690024229745905)]
        ),
        numpy.array(
            [numpy.float64(-6.770511658794785e-17), numpy.float64(1.383909881963832)]
        ),
        numpy.array(
            [numpy.float64(-9.614213209051323e-17), numpy.float64(1.3989796725383112)]
        ),
        numpy.array(
            [numpy.float64(-9.667293313452913e-17), numpy.float64(1.4142135623730951)]
        ),
        numpy.array(
            [numpy.float64(-1.2031642489053654e-17), numpy.float64(1.42961333839197)]
        ),
        numpy.array(
            [numpy.float64(-3.023758134993988e-17), numpy.float64(1.4451808069770467)]
        ),
        numpy.array(
            [numpy.float64(-5.600377186075217e-17), numpy.float64(1.460917794180647)]
        ),
        numpy.array(
            [numpy.float64(-3.4839945568927964e-17), numpy.float64(1.4768261459394993)]
        ),
        numpy.array(
            [numpy.float64(1.4192920154284036e-17), numpy.float64(1.4929077282912648)]
        ),
        numpy.array(
            [numpy.float64(-1.016455327754295e-16), numpy.float64(1.5091644275934228)]
        ),
        numpy.array(
            [numpy.float64(-1.1024941712342561e-16), numpy.float64(1.5255981507445384)]
        ),
        numpy.array(
            [numpy.float64(7.94983480969762e-17), numpy.float64(1.5422108254079407)]
        ),
        numpy.array(
            [numpy.float64(3.7812070533575275e-17), numpy.float64(1.559004400237837)]
        ),
        numpy.array(
            [numpy.float64(-1.0136916471278304e-17), numpy.float64(1.5759808451078865)]
        ),
        numpy.array(
            [numpy.float64(-1.0094406542311962e-16), numpy.float64(1.593142151342267)]
        ),
        numpy.array(
            [numpy.float64(2.4707192569797888e-17), numpy.float64(1.6104903319492543)]
        ),
        numpy.array(
            [numpy.float64(-6.712955084707083e-17), numpy.float64(1.6280274218573478)]
        ),
        numpy.array(
            [numpy.float64(-1.0125679913674774e-16), numpy.float64(1.645755478153965)]
        ),
        numpy.array(
            [numpy.float64(5.890992696713101e-17), numpy.float64(1.6636765803267364)]
        ),
        numpy.array(
            [numpy.float64(8.199010020581498e-17), numpy.float64(1.681792830507429)]
        ),
        numpy.array(
            [numpy.float64(-8.0237193703977e-18), numpy.float64(1.7001063537185235)]
        ),
        numpy.array(
            [numpy.float64(-1.8513804182631107e-17), numpy.float64(1.718619298122478)]
        ),
        numpy.array(
            [numpy.float64(3.164389299292957e-17), numpy.float64(1.7373338352737062)]
        ),
        numpy.array(
            [numpy.float64(2.960140695448874e-17), numpy.float64(1.7562521603732995)]
        ),
        numpy.array(
            [numpy.float64(6.429731796556571e-17), numpy.float64(1.7753764925265212)]
        ),
        numpy.array(
            [numpy.float64(1.822745842791209e-17), numpy.float64(1.7947090750031072)]
        ),
        numpy.array(
            [numpy.float64(-9.969531538920349e-17), numpy.float64(1.8142521755003989)]
        ),
        numpy.array(
            [numpy.float64(3.2831072242456266e-17), numpy.float64(1.8340080864093424)]
        ),
        numpy.array(
            [numpy.float64(9.761887490727594e-17), numpy.float64(1.8539791250833855)]
        ),
        numpy.array(
            [numpy.float64(-6.122763413004143e-17), numpy.float64(1.8741676341103)]
        ),
        numpy.array(
            [numpy.float64(3.40340353521653e-17), numpy.float64(1.8945759815869656)]
        ),
        numpy.array(
            [numpy.float64(-1.0619946056195964e-16), numpy.float64(1.9152065613971474)]
        ),
        numpy.array(
            [numpy.float64(1.0332385960676326e-16), numpy.float64(1.9360617934922943)]
        ),
        numpy.array(
            [numpy.float64(8.960767791036667e-17), numpy.float64(1.9571441241754002)]
        ),
        numpy.array(
            [numpy.float64(4.0388753109278167e-17), numpy.float64(1.978456026387951)]
        ),
    ]
)
t1: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[64], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = numpy.array(
    [
        numpy.array([numpy.float64(0.0), numpy.float64(1.0)]),
        numpy.array(
            [numpy.float64(9.336185335478462e-17), numpy.float64(1.0001692397053021)]
        ),
        numpy.array(
            [numpy.float64(-5.141333931318957e-18), numpy.float64(1.0003385080526823)]
        ),
        numpy.array(
            [numpy.float64(6.962424022020573e-17), numpy.float64(1.0005078050469876)]
        ),
        numpy.array(
            [numpy.float64(-5.115123297685667e-17), numpy.float64(1.0006771306930664)]
        ),
        numpy.array(
            [numpy.float64(8.422990024586488e-17), numpy.float64(1.0008464849957674)]
        ),
        numpy.array(
            [numpy.float64(-2.8245220747761684e-17), numpy.float64(1.001015867959941)]
        ),
        numpy.array(
            [numpy.float64(-7.180424565592133e-17), numpy.float64(1.0011852795904375)]
        ),
        numpy.array(
            [numpy.float64(-1.8973728416792996e-17), numpy.float64(1.0013547198921082)]
        ),
        numpy.array(
            [numpy.float64(9.06044106726912e-17), numpy.float64(1.0015241888698057)]
        ),
        numpy.array(
            [numpy.float64(-7.17327634990032e-17), numpy.float64(1.0016936865283832)]
        ),
        numpy.array(
            [numpy.float64(-1.3307196246722662e-17), numpy.float64(1.0018632128726943)]
        ),
        numpy.array(
            [numpy.float64(2.572692594322112e-17), numpy.float64(1.002032767907594)]
        ),
        numpy.array(
            [numpy.float64(-3.929937785484517e-17), numpy.float64(1.002202351637938)]
        ),
        numpy.array(
            [numpy.float64(8.461377247994717e-17), numpy.float64(1.0023719640685822)]
        ),
        numpy.array(
            [numpy.float64(-4.19488324163994e-17), numpy.float64(1.0025416052043845)]
        ),
        numpy.array(
            [numpy.float64(-3.6366159286922646e-17), numpy.float64(1.0027112750502025)]
        ),
        numpy.array(
            [numpy.float64(-2.610944063243938e-17), numpy.float64(1.0028809736108952)]
        ),
        numpy.array(
            [numpy.float64(1.7530784779823324e-17), numpy.float64(1.0030507008913223)]
        ),
        numpy.array(
            [numpy.float64(5.753923525628267e-17), numpy.float64(1.0032204568963443)]
        ),
        numpy.array(
            [numpy.float64(-8.684922005117958e-18), numpy.float64(1.0033902416308227)]
        ),
        numpy.array(
            [numpy.float64(9.490035430981776e-17), numpy.float64(1.0035600550996193)]
        ),
        numpy.array(
            [numpy.float64(-8.710380605818421e-17), numpy.float64(1.0037298973075977)]
        ),
        numpy.array(
            [numpy.float64(3.4958916958571545e-17), numpy.float64(1.003899768259621)]
        ),
        numpy.array(
            [numpy.float64(9.753787549840241e-17), numpy.float64(1.004069667960554)]
        ),
        numpy.array(
            [numpy.float64(-1.0576221196292857e-16), numpy.float64(1.0042395964152628)]
        ),
        numpy.array(
            [numpy.float64(4.209188738127126e-17), numpy.float64(1.0044095536286128)]
        ),
        numpy.array(
            [numpy.float64(-1.6700166857554785e-17), numpy.float64(1.0045795396054717)]
        ),
        numpy.array(
            [numpy.float64(-1.6231463554124514e-17), numpy.float64(1.0047495543507072)]
        ),
        numpy.array(
            [numpy.float64(2.3028539278028114e-17), numpy.float64(1.004919597869188)]
        ),
        numpy.array(
            [numpy.float64(1.6418046976773032e-17), numpy.float64(1.0050896701657839)]
        ),
        numpy.array(
            [numpy.float64(3.726698431828413e-17), numpy.float64(1.005259771245365)]
        ),
        numpy.array(
            [numpy.float64(9.499186535455033e-17), numpy.float64(1.0054299011128027)]
        ),
        numpy.array(
            [numpy.float64(-8.680931314444582e-17), numpy.float64(1.0056000597729693)]
        ),
        numpy.array(
            [numpy.float64(4.0005474910301175e-17), numpy.float64(1.005770247230737)]
        ),
        numpy.array(
            [numpy.float64(7.190499111509974e-17), numpy.float64(1.00594046349098)]
        ),
        numpy.array(
            [numpy.float64(-1.3908068671065786e-17), numpy.float64(1.006110708558573)]
        ),
        numpy.array(
            [numpy.float64(-8.14020864257305e-17), numpy.float64(1.006280982438391)]
        ),
        numpy.array(
            [numpy.float64(-5.762151043749534e-17), numpy.float64(1.00645128513531)]
        ),
        numpy.array(
            [numpy.float64(6.745278477310458e-17), numpy.float64(1.0066216166542072)]
        ),
        numpy.array(
            [numpy.float64(1.8998557240346293e-17), numpy.float64(1.0067919769999607)]
        ),
        numpy.array(
            [numpy.float64(-9.637430032316406e-17), numpy.float64(1.006962366177449)]
        ),
        numpy.array(
            [numpy.float64(-1.2528654462453979e-17), numpy.float64(1.0071327841915512)]
        ),
        numpy.array(
            [numpy.float64(3.020578887843694e-17), numpy.float64(1.007303231047148)]
        ),
        numpy.array(
            [numpy.float64(-4.8693942586085655e-17), numpy.float64(1.0074737067491204)]
        ),
        numpy.array(
            [numpy.float64(5.224029937687454e-17), numpy.float64(1.0076442113023503)]
        ),
        numpy.array(
            [numpy.float64(-9.361543551478456e-17), numpy.float64(1.0078147447117207)]
        ),
        numpy.array(
            [numpy.float64(-8.65251323306195e-17), numpy.float64(1.007985306982115)]
        ),
        numpy.array(
            [numpy.float64(-3.252058756084308e-17), numpy.float64(1.0081558981184175)]
        ),
        numpy.array(
            [numpy.float64(-9.917232268060916e-17), numpy.float64(1.0083265181255139)]
        ),
        numpy.array(
            [numpy.float64(-7.136047404162522e-17), numpy.float64(1.0084971670082898)]
        ),
        numpy.array(
            [numpy.float64(-1.7268683712243217e-17), numpy.float64(1.0086678447716324)]
        ),
        numpy.array(
            [numpy.float64(-6.619954693673941e-17), numpy.float64(1.0088385514204294)]
        ),
        numpy.array(
            [numpy.float64(3.56545690151302e-17), numpy.float64(1.0090092869595693)]
        ),
        numpy.array(
            [numpy.float64(3.717310013708818e-17), numpy.float64(1.0091800513939415)]
        ),
        numpy.array(
            [numpy.float64(7.062572406825526e-17), numpy.float64(1.0093508447284363)]
        ),
        numpy.array(
            [numpy.float64(-1.432141230342882e-17), numpy.float64(1.0095216669679448)]
        ),
        numpy.array(
            [numpy.float64(1.566818801313411e-17), numpy.float64(1.0096925181173586)]
        ),
        numpy.array(
            [numpy.float64(-1.1043695780393687e-16), numpy.float64(1.0098633981815708)]
        ),
        numpy.array(
            [numpy.float64(-5.767317427160398e-17), numpy.float64(1.0100343071654745)]
        ),
        numpy.array(
            [numpy.float64(4.8354849784403835e-18), numpy.float64(1.0102052450739643)]
        ),
        numpy.array(
            [numpy.float64(7.015121289715441e-17), numpy.float64(1.0103762119119353)]
        ),
        numpy.array(
            [numpy.float64(7.161802873619573e-17), numpy.float64(1.0105472076842836)]
        ),
        numpy.array(
            [numpy.float64(1.0504659134084051e-16), numpy.float64(1.010718232395906)]
        ),
    ]
)


def fasttwosum(
    x: utils.Scalar[numpy.float64],
    y: utils.Scalar[numpy.float64],
    e: utils.Scalar[numpy.float64],
) -> utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    s = numpy.array((x) + (y))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    z = numpy.array((s) - (x))
    e[()] = (y) - (z)
    return numpy.array(s)


def fastsum(
    xh: utils.Scalar[numpy.float64],
    xl: utils.Scalar[numpy.float64],
    yh: utils.Scalar[numpy.float64],
    yl: utils.Scalar[numpy.float64],
    e: utils.Scalar[numpy.float64],
) -> utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    yh = numpy.array(yh, copy=True)
    yl = numpy.array(yl, copy=True)
    sl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    sh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    sh = numpy.array(fasttwosum(numpy.array(xh), numpy.array(yh), sl))
    e[()] = ((xl) + (yl)) + (sl)
    return numpy.array(sh)


def muldd(
    xh: utils.Scalar[numpy.float64],
    xl: utils.Scalar[numpy.float64],
    ch: utils.Scalar[numpy.float64],
    cl: utils.Scalar[numpy.float64],
    l: utils.Scalar[numpy.float64],
) -> utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    ch = numpy.array(ch, copy=True)
    cl = numpy.array(cl, copy=True)
    ahhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ahhh = numpy.array((ch) * (xh))
    l[()] = (((cl) * (xh)) + ((ch) * (xl))) + (
        utils.mul_add_float64(numpy.array(ch), numpy.array(xh), numpy.array(-(ahhh)))
    )
    return numpy.array(ahhh)


def opolydd(
    xh: utils.Scalar[numpy.float64],
    xl: utils.Scalar[numpy.float64],
    n: utils.Scalar[numpy.int32],
    c: numpy.ndarray[tuple[int, typing.Literal[2]], numpy.dtype[numpy.float64]],
    l: utils.Scalar[numpy.float64],
) -> utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    n = numpy.array(n, copy=True)
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    i = numpy.array((n) - (numpy.int32(1)))
    ch: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ch = numpy.array(((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)])
    cl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    cl = numpy.array(((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)])
    while (i := i - 1) >= (numpy.int32(0)):
        ch = numpy.array(
            muldd(
                numpy.array(xh), numpy.array(xl), numpy.array(ch), numpy.array(cl), cl
            )
        )
        th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0.0)
        )
        th = numpy.array(
            (ch) + (((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)])
        )
        tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0.0)
        )
        tl = numpy.array(
            ((((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)]) - (th))
            + (ch)
        )
        ch = numpy.array(th)
        cl = numpy.array(
            (cl)
            + (
                (tl)
                + (((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)])
            )
        )

    l[()] = cl
    return numpy.array(ch)


def as_ldexp(
    x: utils.Scalar[numpy.float64], i: utils.Scalar[numpy.int64]
) -> utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    i = numpy.array(i, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ix = numpy.array(x)
    ix = numpy.array(
        (
            ((ix).view(numpy.uint64))
            + (
                ((i).view(numpy.uint64))
                << ((numpy.int32(52)).astype(numpy.uint64, casting="unsafe"))
            )
        ).view(numpy.float64)
    )
    return numpy.array(ix)


def as_todenormal(x: utils.Scalar[numpy.float64]) -> utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ix = numpy.array(x)
    ix = numpy.array(
        (
            ((ix).view(numpy.uint64))
            & (
                (~((numpy.int32(0)).astype(numpy.uint64, casting="unsafe")))
                >> ((numpy.int32(12)).astype(numpy.uint64, casting="unsafe"))
            )
        ).view(numpy.float64)
    )
    return numpy.array(ix)


def as_exp10_database(
    x: utils.Scalar[numpy.float64], f: utils.Scalar[numpy.float64]
) -> utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    f = numpy.array(f, copy=True)
    db: numpy.ndarray[tuple[typing.Literal[49]], numpy.dtype[numpy.float64]]
    db = numpy.array(
        [
            numpy.float64(0.0007364605311275651),
            numpy.float64(0.0014505068037747198),
            numpy.float64(0.0015977584647815055),
            numpy.float64(0.007513367657211573),
            numpy.float64(0.012232686966359051),
            numpy.float64(0.02332985862011024),
            numpy.float64(0.03582303488601718),
            numpy.float64(0.05012845490368938),
            numpy.float64(0.05953461944860893),
            numpy.float64(0.2684332529078538),
            numpy.float64(0.4414850852827455),
            numpy.float64(0.46076371772845026),
            numpy.float64(0.5623012489460103),
            numpy.float64(0.6604966849318432),
            numpy.float64(1.1159604077800511),
            numpy.float64(1.4607637177284503),
            numpy.float64(1.6397630472104643),
            numpy.float64(1.797618453838866),
            numpy.float64(3.863966482921384),
            numpy.float64(4.708287458043986),
            numpy.float64(24.56401351820388),
            numpy.float64(74.58761661405285),
            numpy.float64(230.94426408279878),
            numpy.float64(-3.8846252234572564e-5),
            numpy.float64(-3.913983282567077e-5),
            numpy.float64(-4.256052144087184e-5),
            numpy.float64(-4.691376711863881e-5),
            numpy.float64(-6.656924445567075e-5),
            numpy.float64(-0.00011539663640418542),
            numpy.float64(-0.00018048137861368554),
            numpy.float64(-0.0003393854240296026),
            numpy.float64(-0.0003983436214502109),
            numpy.float64(-0.00045885361041403806),
            numpy.float64(-0.0006341499939259991),
            numpy.float64(-0.0009124905646964254),
            numpy.float64(-0.001875655562522814),
            numpy.float64(-0.007674779510465974),
            numpy.float64(-0.013314973137858817),
            numpy.float64(-0.019261606163466862),
            numpy.float64(-0.02118803680797971),
            numpy.float64(-0.10395724288069548),
            numpy.float64(-0.22039948306237964),
            numpy.float64(-0.3349578431886918),
            numpy.float64(-0.4376987510539897),
            numpy.float64(-0.5392362822715497),
            numpy.float64(-0.9091908472231233),
            numpy.float64(-6.661465901292746),
            numpy.float64(-20.80192488353596),
            numpy.float64(-118.588931447397),
        ]
    )
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ix = numpy.array(x)
    idb: numpy.ndarray[tuple[typing.Literal[49]], numpy.dtype[numpy.float64]]
    idb = db
    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    a = numpy.array(numpy.int32(0))
    b: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    b = numpy.array(numpy.int32(48))
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    m = numpy.array(((a) + (b)) // (numpy.int32(2)))
    while (a) <= (b):
        t: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.array(
            numpy.uint64(0)
        )
        t = numpy.array(
            ((idb)[(m).astype(numpy.uintp, casting="unsafe")]).view(numpy.uint64)
        )
        if (t) < ((ix).view(numpy.uint64)):
            a = numpy.array((m) + (numpy.int32(1)))
        else:
            if (t) == ((ix).view(numpy.uint64)):
                s2: numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.uint64]]
                s2 = numpy.array(
                    [numpy.uint64(9129780463232083910), numpy.uint64(14899943905)]
                )
                s: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.array(
                    numpy.uint64(0)
                )
                s = numpy.array(numpy.uint64(371470981966157))
                d: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
                    numpy.float64(0.0)
                )
                d = numpy.array(
                    (
                        (
                            (
                                ((s) >> ((m).astype(numpy.uint64, casting="unsafe")))
                                & (numpy.uint64(1))
                            )
                            << (numpy.uint64(63))
                        )
                        | (numpy.uint64(4363988038922010624))
                    ).view(numpy.float64)
                )
                jf: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
                    numpy.float64(0.0)
                )
                jf = numpy.array(f)
                p: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.array(
                    numpy.uint64(0)
                )
                p = numpy.array(
                    (
                        (
                            (s2)[
                                ((m) >> (numpy.int32(5))).astype(
                                    numpy.uintp, casting="unsafe"
                                )
                            ]
                        )
                        >> (
                            ((numpy.int32(2)) * ((m) & (numpy.int32(31)))).astype(
                                numpy.uint64, casting="unsafe"
                            )
                        )
                    )
                    & (numpy.uint64(3))
                )
                if True:  # scope
                    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(
                        numpy.int64(0)
                    )
                    k = numpy.array(numpy.int64(-1))
                    while (k) <= (numpy.int64(1)):
                        if True:  # scope
                            r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                                numpy.array(numpy.float64(0.0))
                            )
                            r = numpy.array(
                                (
                                    ((jf).view(numpy.uint64)) + ((k).view(numpy.uint64))
                                ).view(numpy.float64)
                            )
                            if (((r).view(numpy.uint64)) & (numpy.uint64(3))) == (p):
                                return numpy.array((r) + (d))

                        k = numpy.array((k) + (numpy.int64(1)))

            else:
                b = numpy.array((m) - (numpy.int32(1)))

        m = numpy.array(((a) + (b)) // (numpy.int32(2)))

    return numpy.array(f)


def as_exp10_accurate(x: utils.Scalar[numpy.float64]) -> utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    c: numpy.ndarray[
        tuple[typing.Literal[6], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
    c = numpy.array(
        [
            numpy.array(
                [
                    numpy.float64(2.302585092994046),
                    numpy.float64(-2.1707562233820662e-16),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(2.650949055239199),
                    numpy.float64(-2.0935887830501475e-16),
                ]
            ),
            numpy.array(
                [numpy.float64(2.034678592293476), numpy.float64(1.673822301795714e-16)]
            ),
            numpy.array(
                [numpy.float64(1.171255148912267), numpy.float64(6.627676914237881e-17)]
            ),
            numpy.array(
                [
                    numpy.float64(0.5393829293564817),
                    numpy.float64(4.348239792565992e-17),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.20699584875639732),
                    numpy.float64(-7.098878836043966e-18),
                ]
            ),
        ]
    )
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ix = numpy.array(x)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    t = numpy.array(numpy.rint((numpy.float64(13606.617476658635)) * (x)))
    jt: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    jt = numpy.array((t).astype(numpy.int64, casting="unsafe"))
    i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    i1 = numpy.array((jt) & (numpy.int64(63)))
    i0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    i0 = numpy.array(((jt) >> (numpy.int64(6))) & (numpy.int64(63)))
    ie: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    ie = numpy.array((jt) >> (numpy.int64(12)))
    t0h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    t0h = numpy.array(
        ((t0)[(i0).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)]
    )
    t0l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    t0l = numpy.array(
        ((t0)[(i0).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)]
    )
    t1h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    t1h = numpy.array(
        ((t1)[(i1).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)]
    )
    t1l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    t1l = numpy.array(
        ((t1)[(i1).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)]
    )
    tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    th = numpy.array(
        muldd(
            numpy.array(t0h), numpy.array(t0l), numpy.array(t1h), numpy.array(t1l), tl
        )
    )
    l0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    l0 = numpy.array(numpy.float64(7.349365125719487e-5))
    l1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    l1 = numpy.array(numpy.float64(-2.795678930181113e-14))
    l2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    l2 = numpy.array(numpy.float64(-6.5950754538526695e-31))
    dx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dx = numpy.array((x) - ((l0) * (t)))
    dxl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dxl = numpy.array((l1) * (t))
    dxll: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dxll = numpy.array(
        ((l2) * (t))
        + (utils.mul_add_float64(numpy.array(l1), numpy.array(t), numpy.array(-(dxl))))
    )
    dxh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dxh = numpy.array((dx) + (dxl))
    dxl = numpy.array((((dx) - (dxh)) + (dxl)) + (dxll))
    fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    fh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    fh = numpy.array(
        opolydd(numpy.array(dxh), numpy.array(dxl), numpy.array(numpy.int32(6)), c, fl)
    )
    fh = numpy.array(
        muldd(numpy.array(dxh), numpy.array(dxl), numpy.array(fh), numpy.array(fl), fl)
    )
    if ((ix).view(numpy.uint64)) < (numpy.uint64(13867491935800207938)):
        if ((jt) & (numpy.int64(4095))) == (numpy.int64(0)):
            fh = numpy.array(fasttwosum(numpy.array(fh), numpy.array(fl), fl))
            th = numpy.array(fasttwosum(numpy.array(th), numpy.array(fh), fh))
            fh = numpy.array(fasttwosum(numpy.array(fh), numpy.array(fl), fl))
            ix = numpy.array(fh)
            if (((ix).view(numpy.uint64)) << (numpy.uint64(12))) == (numpy.uint64(0)):
                l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
                    numpy.float64(0.0)
                )
                l = numpy.array(fl)
                sfh: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(
                    numpy.int64(0)
                )
                sfh = numpy.array(
                    ((((ix).view(numpy.uint64)).view(numpy.int64)) >> (numpy.int64(63)))
                    ^ (
                        (((l).view(numpy.uint64)).view(numpy.int64))
                        >> (numpy.int64(63))
                    )
                )
                ix = numpy.array(
                    (
                        ((ix).view(numpy.uint64))
                        + (
                            (
                                (
                                    (
                                        (numpy.int32(1)).astype(
                                            numpy.int64, casting="safe"
                                        )
                                    )
                                    << (
                                        (numpy.int32(51)).astype(
                                            numpy.int64, casting="safe"
                                        )
                                    )
                                )
                                ^ (sfh)
                            ).view(numpy.uint64)
                        )
                    ).view(numpy.float64)
                )

            fh = numpy.array((th) + (ix))
        else:
            fh = numpy.array(
                muldd(
                    numpy.array(fh),
                    numpy.array(fl),
                    numpy.array(th),
                    numpy.array(tl),
                    fl,
                )
            )
            fh = numpy.array(
                fastsum(
                    numpy.array(th),
                    numpy.array(tl),
                    numpy.array(fh),
                    numpy.array(fl),
                    fl,
                )
            )
            fh = numpy.array(fasttwosum(numpy.array(fh), numpy.array(fl), ix))
            if (
                (
                    (((ix).view(numpy.uint64)) + (numpy.uint64(4)))
                    & (numpy.uint64(4503599627370495))
                )
                <= (numpy.uint64(4))
            ) or (
                (
                    (((ix).view(numpy.uint64)) >> (numpy.uint64(52)))
                    & (numpy.uint64(2047))
                )
                < (numpy.uint64(918))
            ):
                fh = numpy.array(as_exp10_database(numpy.array(x), numpy.array(fh)))

        fh = numpy.array(as_ldexp(numpy.array(fh), numpy.array(ie)))
    else:
        ix = numpy.array(
            (
                (
                    (((numpy.int32(1)).astype(numpy.int64, casting="safe")) - (ie))
                    << ((numpy.int32(52)).astype(numpy.int64, casting="safe"))
                ).view(numpy.uint64)
            ).view(numpy.float64)
        )
        fh = numpy.array(
            muldd(
                numpy.array(fh), numpy.array(fl), numpy.array(th), numpy.array(tl), fl
            )
        )
        fh = numpy.array(
            fastsum(
                numpy.array(th), numpy.array(tl), numpy.array(fh), numpy.array(fl), fl
            )
        )
        fh = numpy.array(fasttwosum(numpy.array(ix), numpy.array(fh), tl))
        fl = numpy.array((fl) + (tl))
        fh = numpy.array(as_todenormal(numpy.array((fh) + (fl))))

    return numpy.array(fh)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cr_exp10(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float64]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float64]]:
    return cr_exp10_vectorised(x)


def cr_exp10_scalar(x: utils.Scalar[numpy.float64]) -> utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ix = numpy.array(x)
    aix: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.array(
        numpy.uint64(0)
    )
    aix = numpy.array(((ix).view(numpy.uint64)) & (numpy.uint64(9223372036854775807)))
    if (aix) > (numpy.uint64(4644130490496809470)):
        if (aix) > (numpy.uint64(9218868437227405312)):
            return numpy.array((x) + (x))

        if (aix) == (numpy.uint64(9218868437227405312)):
            if (((ix).view(numpy.uint64)) >> (numpy.uint64(63))) != (numpy.uint64(0)):
                return numpy.array(numpy.float64(0.0))
            else:
                return numpy.array(x)

        if (((ix).view(numpy.uint64)) >> (numpy.uint64(63))) == (numpy.uint64(0)):
            return numpy.array(numpy.float64(numpy.inf))

        if (aix) > (numpy.uint64(4644400575056931666)):
            return numpy.array(numpy.float64(0.0))

    if (((ix).view(numpy.uint64)) << (numpy.uint64(16))) == (numpy.uint64(0)):
        if ((aix) >> (numpy.uint64(48))) <= (numpy.uint64(16438)):
            kx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
                numpy.float64(0.0)
            )
            kx = numpy.array(numpy.rint(x))
            if (kx) == (x):
                k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(
                    numpy.int64(0)
                )
                k = numpy.array((kx).astype(numpy.int64, casting="unsafe"))
                if (k) >= (numpy.int64(0)):
                    r: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.array(numpy.float64(0.0))
                    )
                    r = numpy.array(numpy.float64(1.0))
                    if True:  # scope
                        i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = (
                            numpy.array(numpy.int64(0))
                        )
                        i = numpy.array(numpy.int64(0))
                        while (i) < (k):
                            r = numpy.array((r) * (numpy.float64(10.0)))
                            i = numpy.array((i) + (numpy.int64(1)))

                    return numpy.array(r)

    if (aix) <= (numpy.uint64(4358300793907373326)):
        return numpy.array((numpy.float64(1.0)) + (x))

    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    t = numpy.array(numpy.rint((numpy.float64(13606.617476658635)) * (x)))
    jt: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    jt = numpy.array((t).astype(numpy.int64, casting="unsafe"))
    i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    i1 = numpy.array((jt) & (numpy.int64(63)))
    i0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    i0 = numpy.array(((jt) >> (numpy.int64(6))) & (numpy.int64(63)))
    ie: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    ie = numpy.array((jt) >> (numpy.int64(12)))
    t0h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    t0h = numpy.array(
        ((t0)[(i0).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)]
    )
    t0l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    t0l = numpy.array(
        ((t0)[(i0).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)]
    )
    t1h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    t1h = numpy.array(
        ((t1)[(i1).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)]
    )
    t1l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    t1l = numpy.array(
        ((t1)[(i1).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)]
    )
    tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    th = numpy.array(
        muldd(
            numpy.array(t0h), numpy.array(t0l), numpy.array(t1h), numpy.array(t1l), tl
        )
    )
    l0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    l0 = numpy.array(numpy.float64(7.349365125719487e-5))
    l1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    l1 = numpy.array(numpy.float64(2.795678930181113e-14))
    dx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dx = numpy.array(((x) - ((l0) * (t))) - ((l1) * (t)))
    dx2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dx2 = numpy.array((dx) * (dx))
    ch: numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float64]]
    ch = numpy.array(
        [
            numpy.float64(2.302585092994046),
            numpy.float64(2.650949055239199),
            numpy.float64(2.0346785932039073),
            numpy.float64(1.171255149401227),
        ]
    )
    p: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    p = numpy.array(
        (((ch)[numpy.uintp(0)]) + ((dx) * ((ch)[numpy.uintp(1)])))
        + ((dx2) * (((ch)[numpy.uintp(2)]) + ((dx) * ((ch)[numpy.uintp(3)]))))
    )
    fh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    fh = numpy.array(th)
    fx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    fx = numpy.array((th) * (dx))
    fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    fl = numpy.array((tl) + ((fx) * (p)))
    eps: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    eps = numpy.array(numpy.float64(2.17e-19))
    if ((ix).view(numpy.uint64)) < (numpy.uint64(13867491935800207938)):
        ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0.0)
        )
        ub = numpy.array((fh) + ((fl) + (eps)))
        lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0.0)
        )
        lb = numpy.array((fh) + ((fl) - (eps)))
        if (lb) != (ub):
            return numpy.array(as_exp10_accurate(numpy.array(x)))

        fh = numpy.array(as_ldexp(numpy.array((fh) + (fl)), numpy.array(ie)))
    else:
        ix = numpy.array(
            (
                (
                    (((numpy.int32(1)).astype(numpy.int64, casting="safe")) - (ie))
                    << ((numpy.int32(52)).astype(numpy.int64, casting="safe"))
                ).view(numpy.uint64)
            ).view(numpy.float64)
        )
        fh = numpy.array(fasttwosum(numpy.array(ix), numpy.array(fh), tl))
        fl = numpy.array((fl) + (tl))
        lb_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0.0)
        )
        lb_0 = numpy.array((fh) + ((fl) - (eps)))
        ub_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0.0)
        )
        ub_0 = numpy.array((fh) + ((fl) + (eps)))
        if (lb_0) != (ub_0):
            return numpy.array(as_exp10_accurate(numpy.array(x)))

        fh = numpy.array(as_todenormal(numpy.array((fh) + (fl))))

    return numpy.array(fh)


cr_exp10_vectorised = numpy.vectorize(
    cr_exp10_scalar, otypes=[numpy.dtype(numpy.float64)], signature="()->()"
)
