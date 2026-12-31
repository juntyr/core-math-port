# Correctly rounded exp2 function for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/9282073a8afa58d4c56bd950b05df4721af47afe/src/binary64/exp2/exp2.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["exp2"]

import typing

import numpy

from .. import _utils

lut: typing.Final[
    numpy.ndarray[tuple[typing.Literal[43]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(0.0018476455676928627),
        numpy.float64(0.00185919233062784),
        numpy.float64(0.00284846580791962),
        numpy.float64(0.0028763223538210525),
        numpy.float64(0.007714926958388578),
        numpy.float64(0.024231918711723883),
        numpy.float64(0.08770224256779562),
        numpy.float64(0.09578891800370937),
        numpy.float64(0.12355887769708004),
        numpy.float64(0.1778592311907721),
        numpy.float64(0.19649005786728485),
        numpy.float64(0.6214979415205624),
        numpy.float64(0.8499330453128527),
        numpy.float64(1.6214979415205624),
        numpy.float64(-0.00015437939628496522),
        numpy.float64(-0.0001790952260489193),
        numpy.float64(-0.00018180307074928715),
        numpy.float64(-0.00038686796803203853),
        numpy.float64(-0.00039076062694585036),
        numpy.float64(-0.0005263730620179473),
        numpy.float64(-0.0006883713813297973),
        numpy.float64(-0.0007454354460954939),
        numpy.float64(-0.001045424250995566),
        numpy.float64(-0.0012160551746951969),
        numpy.float64(-0.0025002480913021924),
        numpy.float64(-0.0030030613364612027),
        numpy.float64(-0.003376149446912915),
        numpy.float64(-0.00416730405122838),
        numpy.float64(-0.004390090261576362),
        numpy.float64(-0.005659344016099413),
        numpy.float64(-0.007506895627101766),
        numpy.float64(-0.00805569542034636),
        numpy.float64(-0.01777907660294222),
        numpy.float64(-0.018912661424181635),
        numpy.float64(-0.041311682156002484),
        numpy.float64(-0.07779822632567704),
        numpy.float64(-0.15006695468714726),
        numpy.float64(-0.22876988070583898),
        numpy.float64(-0.24928514095356566),
        numpy.float64(-0.37850205847943763),
        numpy.float64(-0.47095680395564515),
        numpy.float64(-0.9042110819962906),
        numpy.float64(-1.3785020584794376),
    ],
    shape=(43,),
    dtype=numpy.float64,
)
lut_0: typing.Final[
    numpy.ndarray[tuple[typing.Literal[2]], numpy.dtype[numpy.uint64]]
] = _utils.stack_into(
    [numpy.uint64(4260809581616653919), numpy.uint64(3458967)],
    shape=(2,),
    dtype=numpy.uint64,
)
t0: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[64], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(1.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(-1.523477860336858e-17), numpy.float64(1.0108892860517005)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.1092250289734445e-17), numpy.float64(1.0218971486541166)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.60083887402709e-18), numpy.float64(1.0330248790212284)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.551889705537964e-17), numpy.float64(1.0442737824274138)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7593257387720916e-18), numpy.float64(1.0556451783605572)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-7.899853966841582e-17), numpy.float64(1.0671404006768237)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-6.656660436056593e-17), numpy.float64(1.0787607977571199)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.046782079812471e-17), numpy.float64(1.0905077326652577)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.2660368715706944e-17), numpy.float64(1.102382583307841)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0410278456845571e-16), numpy.float64(1.1143867425958924)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.165856758795456e-17), numpy.float64(1.1265216186082418)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.912812676025407e-17), numpy.float64(1.1387886347566916)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.250710218863828e-17), numpy.float64(1.1511892299529827)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.829204836924094e-17), numpy.float64(1.1637248587775775)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.554203254218078e-17), numpy.float64(1.1763969916502812)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.982015231465646e-17), numpy.float64(1.189207115002721)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.644981499252301e-17), numpy.float64(1.202156731452703)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-7.712630692681488e-17), numpy.float64(1.215247359980469)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.8987816313025296e-17), numpy.float64(1.22848053610687)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.658027591836937e-17), numpy.float64(1.241857812073484)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-6.7113898212968784e-18), numpy.float64(1.255380757024691)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.667932131342186e-18), numpy.float64(1.2690509571917332)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.713594918243561e-17), numpy.float64(1.2828700160787783)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.5382502794888315e-17), numpy.float64(1.2968395546510096)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-7.181536135519455e-17), numpy.float64(1.3109612115247644)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.858731210038861e-17), numpy.float64(1.3252366431597413)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.927282594831731e-17), numpy.float64(1.339667524053303)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.700948379802988e-17), numpy.float64(1.3542555469368927)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.593797919118849e-17), numpy.float64(1.3690024229745905)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-6.770511658794785e-17), numpy.float64(1.383909881963832)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.614213209051323e-17), numpy.float64(1.3989796725383112)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.667293313452913e-17), numpy.float64(1.4142135623730951)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.2031642489053654e-17), numpy.float64(1.42961333839197)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.023758134993988e-17), numpy.float64(1.4451808069770467)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-5.600377186075217e-17), numpy.float64(1.460917794180647)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.4839945568927964e-17), numpy.float64(1.4768261459394993)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4192920154284036e-17), numpy.float64(1.4929077282912648)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.016455327754295e-16), numpy.float64(1.5091644275934228)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.1024941712342561e-16), numpy.float64(1.5255981507445384)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.94983480969762e-17), numpy.float64(1.5422108254079407)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.7812070533575275e-17), numpy.float64(1.559004400237837)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.0136916471278304e-17), numpy.float64(1.5759808451078865)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.0094406542311962e-16), numpy.float64(1.593142151342267)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.4707192569797888e-17), numpy.float64(1.6104903319492543)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-6.712955084707083e-17), numpy.float64(1.6280274218573478)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.0125679913674774e-16), numpy.float64(1.645755478153965)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.890992696713101e-17), numpy.float64(1.6636765803267364)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.199010020581498e-17), numpy.float64(1.681792830507429)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-8.0237193703977e-18), numpy.float64(1.7001063537185235)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.8513804182631107e-17), numpy.float64(1.718619298122478)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.164389299292957e-17), numpy.float64(1.7373338352737062)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.960140695448874e-17), numpy.float64(1.7562521603732995)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.429731796556571e-17), numpy.float64(1.7753764925265212)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.822745842791209e-17), numpy.float64(1.7947090750031072)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.969531538920349e-17), numpy.float64(1.8142521755003989)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.2831072242456266e-17), numpy.float64(1.8340080864093424)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.761887490727594e-17), numpy.float64(1.8539791250833855)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-6.122763413004143e-17), numpy.float64(1.8741676341103)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.40340353521653e-17), numpy.float64(1.8945759815869656)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.0619946056195964e-16), numpy.float64(1.9152065613971474)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0332385960676326e-16), numpy.float64(1.9360617934922943)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.960767791036667e-17), numpy.float64(1.9571441241754002)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.0388753109278167e-17), numpy.float64(1.978456026387951)],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        64,
        2,
    ),
    dtype=numpy.float64,
)
t1: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[64], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(1.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(9.336185335478462e-17), numpy.float64(1.0001692397053021)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-5.141333931318957e-18), numpy.float64(1.0003385080526823)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.962424022020573e-17), numpy.float64(1.0005078050469876)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-5.115123297685667e-17), numpy.float64(1.0006771306930664)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.422990024586488e-17), numpy.float64(1.0008464849957674)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.8245220747761684e-17), numpy.float64(1.001015867959941)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-7.180424565592133e-17), numpy.float64(1.0011852795904375)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.8973728416792996e-17), numpy.float64(1.0013547198921082)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.06044106726912e-17), numpy.float64(1.0015241888698057)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-7.17327634990032e-17), numpy.float64(1.0016936865283832)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.3307196246722662e-17), numpy.float64(1.0018632128726943)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.572692594322112e-17), numpy.float64(1.002032767907594)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.929937785484517e-17), numpy.float64(1.002202351637938)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.461377247994717e-17), numpy.float64(1.0023719640685822)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.19488324163994e-17), numpy.float64(1.0025416052043845)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.6366159286922646e-17), numpy.float64(1.0027112750502025)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.610944063243938e-17), numpy.float64(1.0028809736108952)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7530784779823324e-17), numpy.float64(1.0030507008913223)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.753923525628267e-17), numpy.float64(1.0032204568963443)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-8.684922005117958e-18), numpy.float64(1.0033902416308227)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.490035430981776e-17), numpy.float64(1.0035600550996193)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-8.710380605818421e-17), numpy.float64(1.0037298973075977)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.4958916958571545e-17), numpy.float64(1.003899768259621)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.753787549840241e-17), numpy.float64(1.004069667960554)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.0576221196292857e-16), numpy.float64(1.0042395964152628)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.209188738127126e-17), numpy.float64(1.0044095536286128)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.6700166857554785e-17), numpy.float64(1.0045795396054717)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.6231463554124514e-17), numpy.float64(1.0047495543507072)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.3028539278028114e-17), numpy.float64(1.004919597869188)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.6418046976773032e-17), numpy.float64(1.0050896701657839)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.726698431828413e-17), numpy.float64(1.005259771245365)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.499186535455033e-17), numpy.float64(1.0054299011128027)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-8.680931314444582e-17), numpy.float64(1.0056000597729693)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.0005474910301175e-17), numpy.float64(1.005770247230737)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.190499111509974e-17), numpy.float64(1.00594046349098)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.3908068671065786e-17), numpy.float64(1.006110708558573)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-8.14020864257305e-17), numpy.float64(1.006280982438391)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-5.762151043749534e-17), numpy.float64(1.00645128513531)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.745278477310458e-17), numpy.float64(1.0066216166542072)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8998557240346293e-17), numpy.float64(1.0067919769999607)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.637430032316406e-17), numpy.float64(1.006962366177449)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.2528654462453979e-17), numpy.float64(1.0071327841915512)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.020578887843694e-17), numpy.float64(1.007303231047148)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.8693942586085655e-17), numpy.float64(1.0074737067491204)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.224029937687454e-17), numpy.float64(1.0076442113023503)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.361543551478456e-17), numpy.float64(1.0078147447117207)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-8.65251323306195e-17), numpy.float64(1.007985306982115)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.252058756084308e-17), numpy.float64(1.0081558981184175)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.917232268060916e-17), numpy.float64(1.0083265181255139)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-7.136047404162522e-17), numpy.float64(1.0084971670082898)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.7268683712243217e-17), numpy.float64(1.0086678447716324)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-6.619954693673941e-17), numpy.float64(1.0088385514204294)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.56545690151302e-17), numpy.float64(1.0090092869595693)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.717310013708818e-17), numpy.float64(1.0091800513939415)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.062572406825526e-17), numpy.float64(1.0093508447284363)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.432141230342882e-17), numpy.float64(1.0095216669679448)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.566818801313411e-17), numpy.float64(1.0096925181173586)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.1043695780393687e-16), numpy.float64(1.0098633981815708)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-5.767317427160398e-17), numpy.float64(1.0100343071654745)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.8354849784403835e-18), numpy.float64(1.0102052450739643)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.015121289715441e-17), numpy.float64(1.0103762119119353)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.161802873619573e-17), numpy.float64(1.0105472076842836)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0504659134084051e-16), numpy.float64(1.010718232395906)],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        64,
        2,
    ),
    dtype=numpy.float64,
)
lut_0_1: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[6], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(0.0001692253858788929), numpy.float64(5.66173538536829e-21)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.4318615612930102e-8),
                numpy.float64(-5.658823998678428e-25),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.076910841165457e-13), numpy.float64(-4.611190128844e-29)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.4170458845140945e-17),
                numpy.float64(1.0045988996358037e-33),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.1565018170905508e-21),
                numpy.float64(-8.74789726929187e-38),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.261824437744861e-26),
                numpy.float64(-1.8822354885763482e-42),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        6,
        2,
    ),
    dtype=numpy.float64,
)


def fasttwosum(
    x: _utils.Scalar[numpy.float64],
    y: _utils.Scalar[numpy.float64],
    e: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    y = numpy.array(y, copy=True)
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s = numpy.array((x) + (y))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((s) - (x))
    e[()] = (y) - (z)
    return numpy.array(s)


def fastsum(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    yh: _utils.Scalar[numpy.float64],
    yl: _utils.Scalar[numpy.float64],
    e: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    yh = numpy.array(yh, copy=True)
    yl = numpy.array(yl, copy=True)
    sl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sh = numpy.array(fasttwosum(xh, yh, sl))
    e[()] = ((xl) + (yl)) + (sl)
    return numpy.array(sh)


def muldd(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    ch: _utils.Scalar[numpy.float64],
    cl: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    ch = numpy.array(ch, copy=True)
    cl = numpy.array(cl, copy=True)
    ahhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahhh = numpy.array((ch) * (xh))
    l[()] = (((cl) * (xh)) + ((ch) * (xl))) + (
        _utils.mul_add_float64(numpy.array(ch), numpy.array(xh), numpy.array(-(ahhh)))
    )
    return numpy.array(ahhh)


def mulddd(
    xh: _utils.Scalar[numpy.float64],
    ch: _utils.Scalar[numpy.float64],
    cl: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    ch = numpy.array(ch, copy=True)
    cl = numpy.array(cl, copy=True)
    ahhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahhh = numpy.array((ch) * (xh))
    l[()] = ((cl) * (xh)) + (
        _utils.mul_add_float64(numpy.array(ch), numpy.array(xh), numpy.array(-(ahhh)))
    )
    return numpy.array(ahhh)


def polydd(
    xh: _utils.Scalar[numpy.float64],
    n: _utils.Scalar[numpy.int32],
    c: numpy.ndarray[tuple[int, typing.Literal[2]], numpy.dtype[numpy.float64]],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    n = numpy.array(n, copy=True)
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array((n) - (numpy.int32(1)))
    ch: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ch = numpy.array(
        ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    cl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cl = numpy.array(
        ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    while True:
        if (i := i - 1) < (numpy.int32(0)):
            break

        ch = numpy.array(mulddd(xh, ch, cl, cl))
        th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        th = numpy.array(
            (ch) + (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
        )
        tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        tl = numpy.array(
            (
                (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
                - (th)
            )
            + (ch)
        )
        ch = numpy.array(th)
        cl = numpy.array(
            (cl)
            + (
                (tl)
                + (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
            )
        )

    l[()] = cl
    return numpy.array(ch)


def as_ldexp(
    x: _utils.Scalar[numpy.float64], i: _utils.Scalar[numpy.int64]
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    i = numpy.array(i, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(x)
    ix = numpy.array(
        (
            ((ix).view(numpy.uint64)) + (((i).view(numpy.uint64)) << (numpy.uint64(52)))
        ).view(numpy.float64)
    )
    return numpy.array(ix)


def as_todenormal(
    x: _utils.Scalar[numpy.float64], exact: _utils.Scalar[numpy.int32]
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    exact = numpy.array(exact, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(x)
    ix = numpy.array(
        (((ix).view(numpy.uint64)) & (numpy.uint64(4503599627370495))).view(
            numpy.float64
        )
    )
    return numpy.array(ix)


def as_exp2_database(
    x: _utils.Scalar[numpy.float64], f: _utils.Scalar[numpy.float64]
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    f = numpy.array(f, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(x)
    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    a = numpy.array(numpy.int32(0))
    b: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    b = numpy.array(numpy.int32(42))
    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    m = numpy.array(numpy.int32(21))
    while True:
        if (a) > (b):
            break

        t: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        t = numpy.array(
            ((lut)[(m).astype(numpy.uintp, casting="unsafe")]).view(numpy.uint64)
        )
        if (t) < ((ix).view(numpy.uint64)):
            a = numpy.array((m) + (numpy.int32(1)))
        else:
            if (t) == ((ix).view(numpy.uint64)):
                p: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
                    (), dtype=numpy.uint64
                )
                p = numpy.array(
                    (
                        (
                            (lut_0)[
                                ((m) >> (numpy.int32(5))).astype(
                                    numpy.uintp, casting="unsafe"
                                )
                            ]
                        )
                        >> (
                            (((m) * (numpy.int32(2))) & (numpy.int32(63))).astype(
                                numpy.uint64, casting="unsafe"
                            )
                        )
                    )
                    & (numpy.uint64(3))
                )
                jf: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                jf = numpy.array(f)
                dy: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                dy = numpy.array(
                    (
                        (
                            (
                                (numpy.int64(15504))
                                | (
                                    (
                                        (numpy.int64(8677191773140))
                                        >> ((m).astype(numpy.int64, casting="safe"))
                                    )
                                    << (numpy.int64(15))
                                )
                            ).view(numpy.uint64)
                        )
                        << (numpy.uint64(48))
                    ).view(numpy.float64)
                )
                i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
                    (), dtype=numpy.int64
                )
                i = numpy.array(numpy.int64(-1))
                while True:
                    if (i) > (numpy.int64(1)):
                        break

                    y: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    y = numpy.array(
                        (((jf).view(numpy.uint64)) + ((i).view(numpy.uint64))).view(
                            numpy.float64
                        )
                    )
                    if (((y).view(numpy.uint64)) & (numpy.uint64(3))) == (p):
                        return numpy.array((y) + (dy))

                    i = numpy.array((i) + (numpy.int64(1)))

            else:
                b = numpy.array((m) - (numpy.int32(1)))

        m = numpy.array(((a) + (b)) // (numpy.int32(2)))

    return numpy.array(f)


def as_exp2_accurate(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(x)
    sx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sx = numpy.array((numpy.float64(4096.0)) * (x))
    fx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fx = numpy.array(numpy.rint(sx))
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((sx) - (fx))
    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    k = numpy.array((fx).astype(numpy.int64, casting="unsafe"))
    i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i1 = numpy.array((k) & (numpy.int64(63)))
    i0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i0 = numpy.array(((k) >> (numpy.int64(6))) & (numpy.int64(63)))
    ie: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    ie = numpy.array((k) >> (numpy.int64(12)))
    t0h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t0h = numpy.array(
        ((t0)[(i0).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    t0l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t0l = numpy.array(
        ((t0)[(i0).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    t1h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t1h = numpy.array(
        ((t1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    t1l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t1l = numpy.array(
        ((t1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    th = numpy.array(muldd(t0h, t0l, t1h, t1l, tl))
    fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fh = numpy.array(polydd(z, numpy.array(numpy.int32(6)), lut_0_1, fl))
    fh = numpy.array(mulddd(z, fh, fl, fl))
    if ((ix).view(numpy.uint64)) <= (numpy.uint64(13875572859742453760)):
        if (
            (numpy.float64(-8.008566259537294e-17))
            <= (x)
            <= (numpy.float64(1.6017132519074586e-16))
        ):
            return numpy.array(
                _utils.mul_add_float64(
                    numpy.array(x),
                    numpy.array(numpy.float64(0.5)),
                    numpy.array(numpy.float64(1.0)),
                )
            )
        else:
            if ((k) & (numpy.int64(4095))) == (numpy.int64(0)):
                e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                fh = numpy.array(fasttwosum(th, fh, e))
                fl = numpy.array(fasttwosum(e, fl, e))
                ix = numpy.array(fl)
                if (((ix).view(numpy.uint64)) & (numpy.uint64(4503599627370495))) == (
                    numpy.uint64(0)
                ):
                    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    v = numpy.array(e)
                    d: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
                        (), dtype=numpy.int64
                    )
                    d = numpy.array(
                        (
                            (
                                (
                                    (
                                        ((ix).view(numpy.uint64))
                                        ^ ((v).view(numpy.uint64))
                                    ).view(numpy.int64)
                                )
                                >> (numpy.int64(63))
                            )
                            * (numpy.int64(2))
                        )
                        + (numpy.int64(1))
                    )
                    ix = numpy.array(
                        (((ix).view(numpy.uint64)) + ((d).view(numpy.uint64))).view(
                            numpy.float64
                        )
                    )
                    fl = numpy.array(ix)

            else:
                fh = numpy.array(muldd(fh, fl, th, tl, fl))
                fh = numpy.array(fastsum(th, tl, fh, fl, fl))

        fh = numpy.array(fasttwosum(fh, fl, fl))
        ix = numpy.array(fl)
        d_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
            (), dtype=numpy.uint64
        )
        d_0 = numpy.array(
            (((ix).view(numpy.uint64)) + (numpy.uint64(2)))
            & (numpy.uint64(4503599627370495))
        )
        if (d_0) <= (numpy.uint64(2)):
            fh = numpy.array(as_exp2_database(x, fh))

        fh = numpy.array(as_ldexp(fh, ie))
    else:
        ix = numpy.array(
            (
                ((numpy.uint64(1)) - ((ie).view(numpy.uint64))) << (numpy.uint64(52))
            ).view(numpy.float64)
        )
        fh = numpy.array(muldd(fh, fl, th, tl, fl))
        fh = numpy.array(fastsum(th, tl, fh, fl, fl))
        e_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fh = numpy.array(fasttwosum(ix, fh, e_0))
        fl = numpy.array((fl) + (e_0))
        fh = numpy.array(
            as_todenormal(numpy.array((fh) + (fl)), numpy.array(numpy.int32(0)))
        )

    return numpy.array(fh)


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def exp2(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]]:
    """Correctly rounded exp2 function for binary64 values."""
    return exp2_vectorised(x)  # type: ignore[return-value]


def exp2_scalar(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(x)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    ax = numpy.array(((ix).view(numpy.uint64)) << (numpy.uint64(1)))
    if (ax) == (numpy.uint64(0)):
        return numpy.array(numpy.float64(1.0))

    if (ax) >= (numpy.uint64(9304436830147444736)):
        if (ax) > (numpy.uint64(18437736874454810624)):
            return numpy.array((x) + (x))

        if (ax) == (numpy.uint64(18437736874454810624)):
            return numpy.array(
                (numpy.float64(0.0))
                if (
                    (((ix).view(numpy.uint64)) >> (numpy.uint64(63)))
                    != (numpy.uint64(0))
                )
                else (x)
            )

        if (((ix).view(numpy.uint64)) >> (numpy.uint64(63))) != (numpy.uint64(0)):
            if ((ix).view(numpy.uint64)) >= (numpy.uint64(13875814752300564480)):
                return numpy.array(numpy.float64(0.0))

        else:
            return numpy.array((numpy.float64(8.98846567431158e307)) * (x))

    if (ax) <= (numpy.uint64(8731963520286393852)):
        return numpy.array(
            (numpy.float64(1.0))
            + (numpy.copysign(numpy.float64(5.551115123125783e-17), x))
        )

    m: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    m = numpy.array(((ix).view(numpy.uint64)) << (numpy.uint64(12)))
    ex: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    ex = numpy.array(((ax) >> (numpy.uint64(53))) - (numpy.uint64(1023)))
    frac: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    frac = numpy.array(
        ((ex) >> (numpy.uint64(63))) | ((m) << ((ex) & (numpy.uint64(63))))
    )
    sx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sx = numpy.array((numpy.float64(4096.0)) * (x))
    fx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fx = numpy.array(numpy.rint(sx))
    z_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z_0 = numpy.array((sx) - (fx))
    z2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z2 = numpy.array((z_0) * (z_0))
    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    k = numpy.array((fx).astype(numpy.int64, casting="unsafe"))
    i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i1 = numpy.array((k) & (numpy.int64(63)))
    i0: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i0 = numpy.array(((k) >> (numpy.int64(6))) & (numpy.int64(63)))
    ie: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    ie = numpy.array((k) >> (numpy.int64(12)))
    t0h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t0h = numpy.array(
        ((t0)[(i0).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    t0l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t0l = numpy.array(
        ((t0)[(i0).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    t1h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t1h = numpy.array(
        ((t1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    t1l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t1l = numpy.array(
        ((t1)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    th = numpy.array(muldd(t0h, t0l, t1h, t1l, tl))
    tz: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tz = numpy.array((th) * (z_0))
    fh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fh = numpy.array(th)
    fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fl = numpy.array(
        (
            (tz)
            * (
                (
                    (numpy.float64(0.0001692253858788929))
                    + ((z_0) * (numpy.float64(1.4318615612930102e-8)))
                )
                + (
                    (z2)
                    * (
                        (numpy.float64(8.076910844779527e-13))
                        + ((z_0) * (numpy.float64(3.417045885940598e-17)))
                    )
                )
            )
        )
        + (tl)
    )
    if ((ix).view(numpy.uint64)) <= (numpy.uint64(13875572859742453760)):
        if (frac) != (numpy.uint64(0)):
            ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            ub = numpy.array((fh) + ((fl) + (numpy.float64(2.1556988507621944e-19))))
            fh = numpy.array((fh) + ((fl) - (numpy.float64(2.1556988507621944e-19))))
            if (ub) != (fh):
                return numpy.array(as_exp2_accurate(x))

        fh = numpy.array(as_ldexp(fh, ie))
    else:
        ix = numpy.array(
            (
                ((numpy.uint64(1)) - ((ie).view(numpy.uint64))) << (numpy.uint64(52))
            ).view(numpy.float64)
        )
        e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        fh = numpy.array(fasttwosum(ix, fh, e))
        fl = numpy.array((fl) + (e))
        if (frac) != (numpy.uint64(0)):
            ub_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            ub_0 = numpy.array((fh) + ((fl) + (numpy.float64(2.1556988507621944e-19))))
            fh = numpy.array((fh) + ((fl) - (numpy.float64(2.1556988507621944e-19))))
            if (ub_0) != (fh):
                return numpy.array(as_exp2_accurate(x))

        fh = numpy.array(
            as_todenormal(
                fh,
                numpy.array(
                    ((frac) == (numpy.uint64(0))).astype(numpy.int32, casting="safe")
                ),
            )
        )

    return numpy.array(fh)


exp2_vectorised = numpy.vectorize(
    exp2_scalar, otypes=[numpy.dtype(numpy.float64)], signature="()->()"
)
