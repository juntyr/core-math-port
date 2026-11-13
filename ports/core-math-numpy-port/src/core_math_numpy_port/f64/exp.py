# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/6329007335102e37aba29b5b2ccfbe7b28f7379c/src/binary64/exp/exp.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

import numpy

from .. import utils

db: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[21], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = numpy.array(
    [
        numpy.array(
            [
                numpy.float64(-24.96896403739838),
                numpy.float64(1.9689130580912089),
                numpy.float64(-1.3533717516041823e-32),
            ]
        ),
        numpy.array(
            [
                numpy.float64(-7.421123488171717),
                numpy.float64(1.2256796396039498),
                numpy.float64(-2.8836527279112737e-32),
            ]
        ),
        numpy.array(
            [
                numpy.float64(-0.25769183680034063),
                numpy.float64(1.5456667084280928),
                numpy.float64(1.1102230246251563e-16),
            ]
        ),
        numpy.array(
            [
                numpy.float64(-0.11595781086814885),
                numpy.float64(1.7810255849331564),
                numpy.float64(-3.594938872459226e-33),
            ]
        ),
        numpy.array(
            [
                numpy.float64(-0.1037516737020303),
                numpy.float64(1.8028982463054148),
                numpy.float64(1.1102230246251564e-16),
            ]
        ),
        numpy.array(
            [
                numpy.float64(-0.019571676994419418),
                numpy.float64(1.9612372097506556),
                numpy.float64(1.1102230246251562e-16),
            ]
        ),
        numpy.array(
            [
                numpy.float64(-0.0001997928992905134),
                numpy.float64(1.9996004541159633),
                numpy.float64(5.80132046194103e-34),
            ]
        ),
        numpy.array(
            [
                numpy.float64(-8.542005785074093e-5),
                numpy.float64(1.9998291671806772),
                numpy.float64(-1.1102230246251564e-16),
            ]
        ),
        numpy.array(
            [
                numpy.float64(-3.78359350122444e-9),
                numpy.float64(0.9999999962164065),
                numpy.float64(5.551115123125782e-17),
            ]
        ),
        numpy.array(
            [
                numpy.float64(-1.8593351875450545e-9),
                numpy.float64(0.9999999981406648),
                numpy.float64(5.551115123125782e-17),
            ]
        ),
        numpy.array(
            [
                numpy.float64(-1.4184426421272212e-9),
                numpy.float64(0.9999999985815574),
                numpy.float64(-5.551115123125782e-17),
            ]
        ),
        numpy.array(
            [
                numpy.float64(-6.03594674424366e-10),
                numpy.float64(0.9999999993964054),
                numpy.float64(-5.551115123125782e-17),
            ]
        ),
        numpy.array(
            [
                numpy.float64(1.1102230246251565e-16),
                numpy.float64(1.0000000000000002),
                numpy.float64(-1.1102230246251564e-16),
            ]
        ),
        numpy.array(
            [
                numpy.float64(2.9103719434007728e-11),
                numpy.float64(1.0000000000291036),
                numpy.float64(1.1102230246251564e-16),
            ]
        ),
        numpy.array(
            [
                numpy.float64(9.023326530003611e-11),
                numpy.float64(1.0000000000902334),
                numpy.float64(-1.1102230246251564e-16),
            ]
        ),
        numpy.array(
            [
                numpy.float64(5.843446835809514e-10),
                numpy.float64(1.0000000005843448),
                numpy.float64(-1.1102230246251564e-16),
            ]
        ),
        numpy.array(
            [
                numpy.float64(1.8367444215357543e-9),
                numpy.float64(1.0000000018367443),
                numpy.float64(1.1102230246251564e-16),
            ]
        ),
        numpy.array(
            [
                numpy.float64(1.1033070105112662e-6),
                numpy.float64(1.0000011033076193),
                numpy.float64(-1.1102230246251564e-16),
            ]
        ),
        numpy.array(
            [
                numpy.float64(1.809480788007787e-6),
                numpy.float64(1.000001809482425),
                numpy.float64(1.1102230246251563e-16),
            ]
        ),
        numpy.array(
            [
                numpy.float64(0.005528277479060492),
                numpy.float64(1.0055435866030302),
                numpy.float64(1.1102230246251563e-16),
            ]
        ),
        numpy.array(
            [
                numpy.float64(1.6744336219614115),
                numpy.float64(1.3339430572217077),
                numpy.float64(-1.1102230246251564e-16),
            ]
        ),
    ]
)
t0: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[64], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = numpy.array(
    [
        numpy.array([numpy.float64(0.0), numpy.float64(1.0)]),
        numpy.array(
            [numpy.float64(-1.5234778603368574e-17), numpy.float64(1.0108892860517005)]
        ),
        numpy.array(
            [numpy.float64(5.1092250289734445e-17), numpy.float64(1.0218971486541166)]
        ),
        numpy.array(
            [numpy.float64(7.600838874027085e-18), numpy.float64(1.0330248790212284)]
        ),
        numpy.array(
            [numpy.float64(8.551889705537965e-17), numpy.float64(1.0442737824274138)]
        ),
        numpy.array(
            [numpy.float64(1.7593257387720928e-18), numpy.float64(1.0556451783605572)]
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
            [numpy.float64(5.1658567587954574e-17), numpy.float64(1.1265216186082418)]
        ),
        numpy.array(
            [numpy.float64(8.912812676025407e-17), numpy.float64(1.1387886347566916)]
        ),
        numpy.array(
            [numpy.float64(3.250710218863828e-17), numpy.float64(1.1511892299529827)]
        ),
        numpy.array(
            [numpy.float64(3.8292048369240935e-17), numpy.float64(1.1637248587775775)]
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
            [numpy.float64(-7.712630692681486e-17), numpy.float64(1.215247359980469)]
        ),
        numpy.array(
            [numpy.float64(-1.8987816313025275e-17), numpy.float64(1.22848053610687)]
        ),
        numpy.array(
            [numpy.float64(4.6580275918369356e-17), numpy.float64(1.241857812073484)]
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
            [numpy.float64(-7.181536135519454e-17), numpy.float64(1.3109612115247644)]
        ),
        numpy.array(
            [numpy.float64(-2.85873121003886e-17), numpy.float64(1.3252366431597413)]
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
            [numpy.float64(-6.770511658794786e-17), numpy.float64(1.383909881963832)]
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
            [numpy.float64(7.949834809697623e-17), numpy.float64(1.5422108254079407)]
        ),
        numpy.array(
            [numpy.float64(3.7812070533575294e-17), numpy.float64(1.559004400237837)]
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
            [numpy.float64(-1.0125679913674775e-16), numpy.float64(1.645755478153965)]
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
            [numpy.float64(-1.851380418263111e-17), numpy.float64(1.718619298122478)]
        ),
        numpy.array(
            [numpy.float64(3.164389299292957e-17), numpy.float64(1.7373338352737062)]
        ),
        numpy.array(
            [numpy.float64(2.960140695448874e-17), numpy.float64(1.7562521603732995)]
        ),
        numpy.array(
            [numpy.float64(6.429731796556572e-17), numpy.float64(1.7753764925265212)]
        ),
        numpy.array(
            [numpy.float64(1.822745842791208e-17), numpy.float64(1.7947090750031072)]
        ),
        numpy.array(
            [numpy.float64(-9.969531538920349e-17), numpy.float64(1.8142521755003989)]
        ),
        numpy.array(
            [numpy.float64(3.2831072242456266e-17), numpy.float64(1.8340080864093424)]
        ),
        numpy.array(
            [numpy.float64(9.761887490727595e-17), numpy.float64(1.8539791250833855)]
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
            [numpy.float64(1.0332385960676327e-16), numpy.float64(1.9360617934922943)]
        ),
        numpy.array(
            [numpy.float64(8.96076779103667e-17), numpy.float64(1.9571441241754002)]
        ),
        numpy.array(
            [numpy.float64(4.038875310927817e-17), numpy.float64(1.978456026387951)]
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
            [numpy.float64(9.336185335478464e-17), numpy.float64(1.0001692397053021)]
        ),
        numpy.array(
            [numpy.float64(-5.141333931318957e-18), numpy.float64(1.0003385080526823)]
        ),
        numpy.array(
            [numpy.float64(6.962424022020571e-17), numpy.float64(1.0005078050469876)]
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
            [numpy.float64(-7.173276349900319e-17), numpy.float64(1.0016936865283832)]
        ),
        numpy.array(
            [numpy.float64(-1.3307196246722662e-17), numpy.float64(1.0018632128726943)]
        ),
        numpy.array(
            [numpy.float64(2.5726925943221133e-17), numpy.float64(1.002032767907594)]
        ),
        numpy.array(
            [numpy.float64(-3.929937785484514e-17), numpy.float64(1.002202351637938)]
        ),
        numpy.array(
            [numpy.float64(8.461377247994717e-17), numpy.float64(1.0023719640685822)]
        ),
        numpy.array(
            [numpy.float64(-4.1948832416399384e-17), numpy.float64(1.0025416052043845)]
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
            [numpy.float64(2.3028539278028117e-17), numpy.float64(1.004919597869188)]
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
            [numpy.float64(-8.68093131444458e-17), numpy.float64(1.0056000597729693)]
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
            [numpy.float64(6.745278477310456e-17), numpy.float64(1.0066216166542072)]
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
            [numpy.float64(3.020578887843696e-17), numpy.float64(1.007303231047148)]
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
            [numpy.float64(-3.252058756084309e-17), numpy.float64(1.0081558981184175)]
        ),
        numpy.array(
            [numpy.float64(-9.917232268060917e-17), numpy.float64(1.0083265181255139)]
        ),
        numpy.array(
            [numpy.float64(-7.136047404162522e-17), numpy.float64(1.0084971670082898)]
        ),
        numpy.array(
            [numpy.float64(-1.7268683712243214e-17), numpy.float64(1.0086678447716324)]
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
            [numpy.float64(1.5668188013134103e-17), numpy.float64(1.0096925181173586)]
        ),
        numpy.array(
            [numpy.float64(-1.1043695780393691e-16), numpy.float64(1.0098633981815708)]
        ),
        numpy.array(
            [numpy.float64(-5.767317427160399e-17), numpy.float64(1.0100343071654745)]
        ),
        numpy.array(
            [numpy.float64(4.835484978440381e-18), numpy.float64(1.0102052450739643)]
        ),
        numpy.array(
            [numpy.float64(7.015121289715443e-17), numpy.float64(1.0103762119119353)]
        ),
        numpy.array(
            [numpy.float64(7.161802873619573e-17), numpy.float64(1.0105472076842836)]
        ),
        numpy.array(
            [numpy.float64(1.050465913408405e-16), numpy.float64(1.010718232395906)]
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
    l[()] = (((ch) * (xl)) + ((cl) * (xh))) + (
        utils.mul_add_float64(numpy.array(ch), numpy.array(xh), numpy.array(-(ahhh)))
    )
    return numpy.array(ahhh)


def FastFMA_DW(
    ah: utils.Scalar[numpy.float64],
    al: utils.Scalar[numpy.float64],
    bh: utils.Scalar[numpy.float64],
    bl: utils.Scalar[numpy.float64],
    ch: utils.Scalar[numpy.float64],
    cl: utils.Scalar[numpy.float64],
    l: utils.Scalar[numpy.float64],
) -> utils.Scalar[numpy.float64]:
    ah = numpy.array(ah, copy=True)
    al = numpy.array(al, copy=True)
    bh = numpy.array(bh, copy=True)
    bl = numpy.array(bl, copy=True)
    ch = numpy.array(ch, copy=True)
    cl = numpy.array(cl, copy=True)
    dh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dh = numpy.array(
        utils.mul_add_float64(numpy.array(ah), numpy.array(bh), numpy.array(ch))
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    t = numpy.array((ch) - (dh))
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    e = numpy.array(
        utils.mul_add_float64(numpy.array(ah), numpy.array(bh), numpy.array(t))
    )
    f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    f = numpy.array((e) + (cl))
    g: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    g = numpy.array(((ah) * (bl)) + (f))
    l[()] = ((al) * (bh)) + (g)
    return numpy.array(dh)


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
            FastFMA_DW(
                numpy.array(xh),
                numpy.array(xl),
                numpy.array(ch),
                numpy.array(cl),
                numpy.array(
                    ((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)]
                ),
                numpy.array(
                    ((c)[(i).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)]
                ),
                cl,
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


def as_exp_database(
    x: utils.Scalar[numpy.float64], f: utils.Scalar[numpy.float64]
) -> utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    f = numpy.array(f, copy=True)
    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    a = numpy.array(numpy.int32(0))
    b: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(numpy.int32(0))
    b = numpy.array(numpy.int32(21))
    while ((a) + (numpy.int32(1))) < (b):
        m: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.array(
            numpy.int32(0)
        )
        m = numpy.array(((a) + (b)) // (numpy.int32(2)))
        if (x) < (((db)[(m).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)]):
            b = numpy.array(m)
        else:
            a = numpy.array(m)

    if (x) == (((db)[(a).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(0)]):
        return numpy.array(
            (((db)[(a).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(1)])
            + (((db)[(a).astype(numpy.uintp, casting="unsafe")])[numpy.uintp(2)])
        )

    return numpy.array(f)


def as_exp_accurate(x: utils.Scalar[numpy.float64]) -> utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    ch: numpy.ndarray[
        tuple[typing.Literal[7], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
    ch = numpy.array(
        [
            numpy.array([numpy.float64(1.0), numpy.float64(0.0)]),
            numpy.array([numpy.float64(0.5), numpy.float64(2.2752803697148587e-30)]),
            numpy.array(
                [
                    numpy.float64(0.16666666666666666),
                    numpy.float64(9.251858538539695e-18),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.041666666666666664),
                    numpy.float64(2.311375602431149e-18),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.008333333333333333),
                    numpy.float64(1.1645814375470794e-19),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.0013888888892440137),
                    numpy.float64(-7.022792706270539e-20),
                ]
            ),
            numpy.array(
                [
                    numpy.float64(0.0001984126983733902),
                    numpy.float64(-1.0602991841308864e-20),
                ]
            ),
        ]
    )
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ix = numpy.array(x)
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    s = numpy.array(numpy.float64(5909.278887481194))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    t = numpy.array(numpy.rint((x) * (s)))
    jt: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    jt = numpy.array((t).astype(numpy.int64, casting="unsafe"))
    i0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    i0 = numpy.array(((jt) >> (numpy.int64(6))) & (numpy.int64(63)))
    i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    i1 = numpy.array((jt) & (numpy.int64(63)))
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
    l2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    l2h = numpy.array(numpy.float64(0.00016922538588914904))
    l2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    l2l = numpy.array(numpy.float64(1.0256140314162804e-14))
    l2ll: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    l2ll = numpy.array(numpy.float64(3.2042720746546034e-31))
    dx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dx = numpy.array((x) - ((l2h) * (t)))
    dxl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dxl = numpy.array((l2l) * (t))
    dxll: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dxll = numpy.array(
        ((l2ll) * (t))
        + (utils.mul_add_float64(numpy.array(l2l), numpy.array(t), numpy.array(-(dxl))))
    )
    dxh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dxh = numpy.array(fasttwosum(numpy.array(dx), numpy.array(dxl), dxl))
    dxl = numpy.array((dxl) + (dxll))
    fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    fh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    fh = numpy.array(
        opolydd(numpy.array(dxh), numpy.array(dxl), numpy.array(numpy.int32(7)), ch, fl)
    )
    fh = numpy.array(
        muldd(numpy.array(dxh), numpy.array(dxl), numpy.array(fh), numpy.array(fl), fl)
    )
    fh = numpy.array(
        muldd(numpy.array(fh), numpy.array(fl), numpy.array(th), numpy.array(tl), fl)
    )
    fh = numpy.array(
        fastsum(numpy.array(th), numpy.array(tl), numpy.array(fh), numpy.array(fl), fl)
    )
    if ((ix).view(numpy.uint64)) > (numpy.uint64(13872814373467765970)):
        ix = numpy.array(
            (
                (
                    (((numpy.int32(1)).astype(numpy.int64, casting="safe")) - (ie))
                    << ((numpy.int32(52)).astype(numpy.int64, casting="safe"))
                ).view(numpy.uint64)
            ).view(numpy.float64)
        )
        e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0.0)
        )
        fh = numpy.array(fasttwosum(numpy.array(ix), numpy.array(fh), e))
        fl = numpy.array((fl) + (e))
        fh = numpy.array(as_todenormal(numpy.array((fh) + (fl))))
    else:
        fh = numpy.array(fasttwosum(numpy.array(fh), numpy.array(fl), fl))
        ix = numpy.array(fl)
        d: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.array(
            numpy.uint64(0)
        )
        d = numpy.array(
            (((ix).view(numpy.uint64)) + (numpy.uint64(4)))
            & (numpy.uint64(4503599627370495))
        )
        if (d) <= (numpy.uint64(4)):
            fh = numpy.array(as_exp_database(numpy.array(x), numpy.array(fh)))

        fh = numpy.array(as_ldexp(numpy.array(fh), numpy.array(ie)))

    return numpy.array(fh)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def cr_exp(
    x: numpy.ndarray[utils.S_co, numpy.dtype[numpy.float64]],
) -> numpy.ndarray[utils.S_co, numpy.dtype[numpy.float64]]:
    return cr_exp_vectorised(x)


def cr_exp_scalar(x: utils.Scalar[numpy.float64]) -> utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    ix = numpy.array(x)
    aix: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.array(
        numpy.uint64(0)
    )
    aix = numpy.array(((ix).view(numpy.uint64)) & (numpy.uint64(9223372036854775807)))
    if (aix) <= (numpy.uint64(4363988038922010624)):
        return numpy.array((numpy.float64(1.0)) + (x))

    if (aix) >= (numpy.uint64(4649454530587146736)):
        if (aix) > (numpy.uint64(9218868437227405312)):
            return numpy.array((x) + (x))

        if (aix) == (numpy.uint64(9218868437227405312)):
            if (((ix).view(numpy.uint64)) >> (numpy.uint64(63))) != (numpy.uint64(0)):
                return numpy.array(numpy.float64(0.0))
            else:
                return numpy.array(x)

        if (((ix).view(numpy.uint64)) >> (numpy.uint64(63))) == (numpy.uint64(0)):
            z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
                numpy.float64(0.0)
            )
            z = numpy.array(numpy.float64(8.98846567431158e307))
            return numpy.array((z) * (z))

        if (aix) >= (numpy.uint64(4649765476928139346)):
            z_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
                numpy.float64(0.0)
            )
            z_0 = numpy.array(numpy.float64(2.2250738585072014e-308))
            return numpy.array((z_0) * (z_0))

    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    s = numpy.array(numpy.float64(5909.278887481194))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    t = numpy.array(numpy.rint((x) * (s)))
    jt: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    jt = numpy.array((t).astype(numpy.int64, casting="unsafe"))
    i0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    i0 = numpy.array(((jt) >> (numpy.int64(6))) & (numpy.int64(63)))
    i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.array(numpy.int64(0))
    i1 = numpy.array((jt) & (numpy.int64(63)))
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
    l2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    l2h = numpy.array(numpy.float64(0.00016922538588914904))
    l2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    l2l = numpy.array(numpy.float64(1.0256140314162804e-14))
    dx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dx = numpy.array(((x) - ((l2h) * (t))) + ((l2l) * (t)))
    dx2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    dx2 = numpy.array((dx) * (dx))
    ch: numpy.ndarray[tuple[typing.Literal[4]], numpy.dtype[numpy.float64]]
    ch = numpy.array(
        [
            numpy.float64(1.0),
            numpy.float64(0.5),
            numpy.float64(0.16666666674124284),
            numpy.float64(0.04166666665427057),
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
    tx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    tx = numpy.array((th) * (dx))
    fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    fl = numpy.array((tl) + ((tx) * (p)))
    eps: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
        numpy.float64(0.0)
    )
    eps = numpy.array(numpy.float64(2.498747194400186e-19))
    if ((ix).view(numpy.uint64)) > (numpy.uint64(13872814373467765970)):
        ix = numpy.array(
            (
                (
                    (((numpy.int32(1)).astype(numpy.int64, casting="safe")) - (ie))
                    << ((numpy.int32(52)).astype(numpy.int64, casting="safe"))
                ).view(numpy.uint64)
            ).view(numpy.float64)
        )
        e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0.0)
        )
        fh = numpy.array(fasttwosum(numpy.array(ix), numpy.array(fh), e))
        fl = numpy.array((fl) + (e))
        ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0.0)
        )
        ub = numpy.array((fh) + ((fl) + (eps)))
        lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0.0)
        )
        lb = numpy.array((fh) + ((fl) - (eps)))
        if (ub) != (lb):
            return numpy.array(as_exp_accurate(numpy.array(x)))

        fh = numpy.array(as_todenormal(numpy.array(lb)))
    else:
        ub_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0.0)
        )
        ub_0 = numpy.array((fh) + ((fl) + (eps)))
        lb_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.array(
            numpy.float64(0.0)
        )
        lb_0 = numpy.array((fh) + ((fl) - (eps)))
        if (ub_0) != (lb_0):
            return numpy.array(as_exp_accurate(numpy.array(x)))

        fh = numpy.array(as_ldexp(numpy.array(lb_0), numpy.array(ie)))

    return numpy.array(fh)


cr_exp_vectorised = numpy.vectorize(
    cr_exp_scalar, otypes=[numpy.dtype(numpy.float64)], signature="()->()"
)
