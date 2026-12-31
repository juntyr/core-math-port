# Correctly-rounded exp10m1 function for binary64 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary64/exp10m1/exp10m1.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["exp10m1"]

import typing

import numpy

from .. import _utils

T1: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[64], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(1.0), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(1.0108892860517005), numpy.float64(-1.5234778603368577e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0218971486541166), numpy.float64(5.109225028973444e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0330248790212284), numpy.float64(7.600838874027088e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0442737824274138), numpy.float64(8.551889705537965e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0556451783605572), numpy.float64(1.759325738772092e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0671404006768237), numpy.float64(-7.899853966841582e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0787607977571199), numpy.float64(-6.656660436056593e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0905077326652577), numpy.float64(-3.046782079812471e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.102382583307841), numpy.float64(5.2660368715706944e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1143867425958924), numpy.float64(1.0410278456845571e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1265216186082418), numpy.float64(5.165856758795457e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1387886347566916), numpy.float64(8.912812676025408e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1511892299529827), numpy.float64(3.250710218863827e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1637248587775775), numpy.float64(3.8292048369240935e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1763969916502812), numpy.float64(5.554203254218079e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.189207115002721), numpy.float64(3.982015231465646e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.202156731452703), numpy.float64(6.644981499252301e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.215247359980469), numpy.float64(-7.712630692681488e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.22848053610687), numpy.float64(-1.89878163130253e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.241857812073484), numpy.float64(4.658027591836937e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.255380757024691), numpy.float64(-6.7113898212968784e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.2690509571917332), numpy.float64(2.667932131342186e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.2828700160787783), numpy.float64(1.713594918243561e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.2968395546510096), numpy.float64(2.5382502794888315e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.3109612115247644), numpy.float64(-7.181536135519454e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.3252366431597413), numpy.float64(-2.8587312100388614e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.339667524053303), numpy.float64(8.927282594831732e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.3542555469368927), numpy.float64(7.70094837980299e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.3690024229745905), numpy.float64(9.593797919118849e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.383909881963832), numpy.float64(-6.770511658794786e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.3989796725383112), numpy.float64(-9.614213209051323e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4142135623730951), numpy.float64(-9.667293313452913e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.42961333839197), numpy.float64(-1.2031642489053655e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4451808069770467), numpy.float64(-3.0237581349939873e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.460917794180647), numpy.float64(-5.600377186075216e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4768261459394993), numpy.float64(-3.483994556892796e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4929077282912648), numpy.float64(1.4192920154284036e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.5091644275934228), numpy.float64(-1.016455327754295e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.5255981507445384), numpy.float64(-1.1024941712342561e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.5422108254079407), numpy.float64(7.949834809697621e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.559004400237837), numpy.float64(3.7812070533575275e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.5759808451078865), numpy.float64(-1.0136916471278304e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.593142151342267), numpy.float64(-1.0094406542311964e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.6104903319492543), numpy.float64(2.4707192569797888e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.6280274218573478), numpy.float64(-6.712955084707084e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.645755478153965), numpy.float64(-1.0125679913674773e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.6636765803267364), numpy.float64(5.8909926967131e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.681792830507429), numpy.float64(8.199010020581497e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7001063537185235), numpy.float64(-8.0237193703977e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.718619298122478), numpy.float64(-1.851380418263111e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7373338352737062), numpy.float64(3.164389299292957e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7562521603732995), numpy.float64(2.960140695448873e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7753764925265212), numpy.float64(6.429731796556572e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7947090750031072), numpy.float64(1.8227458427912087e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8142521755003989), numpy.float64(-9.969531538920349e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8340080864093424), numpy.float64(3.283107224245627e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8539791250833855), numpy.float64(9.761887490727594e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8741676341103), numpy.float64(-6.122763413004143e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8945759815869656), numpy.float64(3.4034035352165297e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.9152065613971474), numpy.float64(-1.0619946056195963e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.9360617934922943), numpy.float64(1.0332385960676326e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.9571441241754002), numpy.float64(8.960767791036668e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.978456026387951), numpy.float64(4.0388753109278167e-17)],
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
T2: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[64], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(1.0), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(1.0001692397053021), numpy.float64(9.336185335478462e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0003385080526823), numpy.float64(-5.141333931318957e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0005078050469876), numpy.float64(6.962424022020573e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0006771306930664), numpy.float64(-5.1151232976856676e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0008464849957674), numpy.float64(8.422990024586487e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.001015867959941), numpy.float64(-2.824522074776168e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0011852795904375), numpy.float64(-7.180424565592132e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0013547198921082), numpy.float64(-1.8973728416792993e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0015241888698057), numpy.float64(9.060441067269122e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0016936865283832), numpy.float64(-7.17327634990032e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0018632128726943), numpy.float64(-1.330719624672266e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.002032767907594), numpy.float64(2.5726925943221118e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.002202351637938), numpy.float64(-3.929937785484517e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0023719640685822), numpy.float64(8.461377247994717e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0025416052043845), numpy.float64(-4.19488324163994e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0027112750502025), numpy.float64(-3.636615928692264e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0028809736108952), numpy.float64(-2.6109440632439383e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0030507008913223), numpy.float64(1.753078477982332e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0032204568963443), numpy.float64(5.753923525628267e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0033902416308227), numpy.float64(-8.684922005117956e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0035600550996193), numpy.float64(9.490035430981778e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0037298973075977), numpy.float64(-8.710380605818422e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.003899768259621), numpy.float64(3.4958916958571545e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.004069667960554), numpy.float64(9.753787549840241e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0042395964152628), numpy.float64(-1.0576221196292857e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0044095536286128), numpy.float64(4.209188738127126e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0045795396054717), numpy.float64(-1.6700166857554788e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0047495543507072), numpy.float64(-1.6231463554124514e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.004919597869188), numpy.float64(2.3028539278028117e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0050896701657839), numpy.float64(1.6418046976773032e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.005259771245365), numpy.float64(3.7266984318284137e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0054299011128027), numpy.float64(9.499186535455032e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0056000597729693), numpy.float64(-8.680931314444582e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.005770247230737), numpy.float64(4.000547491030117e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.00594046349098), numpy.float64(7.190499111509974e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.006110708558573), numpy.float64(-1.3908068671065783e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.006280982438391), numpy.float64(-8.14020864257305e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.00645128513531), numpy.float64(-5.762151043749534e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0066216166542072), numpy.float64(6.745278477310457e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0067919769999607), numpy.float64(1.8998557240346296e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.006962366177449), numpy.float64(-9.637430032316407e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0071327841915512), numpy.float64(-1.2528654462453979e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.007303231047148), numpy.float64(3.020578887843694e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0074737067491204), numpy.float64(-4.869394258608565e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0076442113023503), numpy.float64(5.224029937687453e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0078147447117207), numpy.float64(-9.361543551478456e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.007985306982115), numpy.float64(-8.65251323306195e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0081558981184175), numpy.float64(-3.252058756084308e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0083265181255139), numpy.float64(-9.917232268060914e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0084971670082898), numpy.float64(-7.136047404162523e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0086678447716324), numpy.float64(-1.726868371224322e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0088385514204294), numpy.float64(-6.61995469367394e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0090092869595693), numpy.float64(3.5654569015130204e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0091800513939415), numpy.float64(3.717310013708818e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0093508447284363), numpy.float64(7.062572406825528e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0095216669679448), numpy.float64(-1.432141230342882e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0096925181173586), numpy.float64(1.566818801313411e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0098633981815708), numpy.float64(-1.1043695780393688e-16)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0100343071654745), numpy.float64(-5.767317427160398e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0102052450739643), numpy.float64(4.835484978440383e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0103762119119353), numpy.float64(7.015121289715442e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0105472076842836), numpy.float64(7.161802873619574e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.010718232395906), numpy.float64(1.050465913408405e-16)],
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
lut: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[145], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(-0.046605936666163944),
                numpy.float64(-0.10175654105426417),
                numpy.float64(6.9388939039072276e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.024936403812347477),
                numpy.float64(-0.05580086943901499),
                numpy.float64(2.9531998087586773e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.014281879434668382),
                numpy.float64(-0.03235040191375912),
                numpy.float64(-3.1735543882563945e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.010860335665592144),
                numpy.float64(-0.024696765904067105),
                numpy.float64(-1.7347234759768069e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.010675179397871978),
                numpy.float64(-0.024280868363275494),
                numpy.float64(1.7022841577632732e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0030765961610263863),
                numpy.float64(-0.007059091195671761),
                numpy.float64(-4.3368086899420173e-19),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0023401053226875606),
                numpy.float64(-0.0053738008272769065),
                numpy.float64(3.145969159551139e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0018701585033350995),
                numpy.float64(-0.004296940710253363),
                numpy.float64(1.5402042072747096e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0014813462840435126),
                numpy.float64(-0.00340511527193652),
                numpy.float64(5.137018575779635e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0009396988277611991),
                numpy.float64(-0.00216139732229344),
                numpy.float64(8.451300055222057e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0009103958370665062),
                numpy.float64(-0.0020940682564915282),
                numpy.float64(2.4480346245675927e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0008761480707535742),
                numpy.float64(-0.0020153718922814754),
                numpy.float64(9.897756723509906e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0008504692393308297),
                numpy.float64(-0.0019563616175818322),
                numpy.float64(4.5937264779949676e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0003194320805477129),
                numpy.float64(-0.000735249118697111),
                numpy.float64(4.667282471901783e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.00020174570892537495),
                numpy.float64(-0.0004644287814973923),
                numpy.float64(1.1106048322393391e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0001796579608849553),
                numpy.float64(-0.00041359218973156445),
                numpy.float64(-2.71050543121376e-20),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0001143117061632809),
                numpy.float64(-0.00026317779321354445),
                numpy.float64(1.4069290264001567e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.2157458222665074e-5),
                numpy.float64(-2.7993190255543993e-5),
                numpy.float64(5.7157271490001665e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.0963910825982728e-5),
                numpy.float64(-2.5245018967969437e-5),
                numpy.float64(-1.6940658945086003e-21),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-6.518039069196915e-6),
                numpy.float64(-1.500822697172032e-5),
                numpy.float64(8.348388494934624e-38),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.4851683572336964e-6),
                numpy.float64(-8.024864506543417e-6),
                numpy.float64(-8.470329472543002e-22),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.186967668155905e-6),
                numpy.float64(-7.338237319554581e-6),
                numpy.float64(4.812622530934032e-38),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-9.60102678270208e-7),
                numpy.float64(-2.2107156710931487e-6),
                numpy.float64(4.200978278849494e-38),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-8.016827597857094e-7),
                numpy.float64(-1.8459410682415904e-6),
                numpy.float64(4.688587121865412e-38),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-6.148101477753907e-7),
                numpy.float64(-1.4156516792532967e-6),
                numpy.float64(4.4706670582867685e-38),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.10353674144654e-7),
                numpy.float64(-7.146154883036422e-7),
                numpy.float64(2.5583820055007465e-39),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.5427508477294704e-7),
                numpy.float64(-3.55231447323875e-7),
                numpy.float64(9.06879539748006e-39),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.0931077609319775e-7),
                numpy.float64(-2.516973318600283e-7),
                numpy.float64(4.52486842323062e-39),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-8.568014045236814e-8),
                numpy.float64(-1.9728579471041403e-7),
                numpy.float64(1.5854055652405096e-39),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-8.397180187661736e-8),
                numpy.float64(-1.933522005404094e-7),
                numpy.float64(-1.3234889800848441e-23),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.440060210518468e-8),
                numpy.float64(-1.252620076120128e-7),
                numpy.float64(-1.323488980084844e-23),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.488272207896648e-8),
                numpy.float64(-1.0334628145179563e-7),
                numpy.float64(-6.61744490042422e-24),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.946966043951171e-8),
                numpy.float64(-6.785639852137051e-8),
                numpy.float64(7.182353897223793e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.0197498192444888e-8),
                numpy.float64(-2.3480607048087868e-8),
                numpy.float64(4.104059765212358e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-8.20432164679529e-9),
                numpy.float64(-1.8891148543601444e-8),
                numpy.float64(-1.654361225106055e-24),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.804104954806215e-9),
                numpy.float64(-6.456690247283108e-9),
                numpy.float64(2.2142943255728123e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.083618036438233e-9),
                numpy.float64(-4.797707818687199e-9),
                numpy.float64(1.1956784595855188e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.793935538933514e-9),
                numpy.float64(-4.130689221209252e-9),
                numpy.float64(-4.135903062765138e-25),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.5114094641351693e-9),
                numpy.float64(-3.4801488954720413e-9),
                numpy.float64(1.090859516230878e-41),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-6.855065605550552e-10),
                numpy.float64(-1.578437186237958e-9),
                numpy.float64(-1.0339757656912846e-25),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.4781032056432956e-10),
                numpy.float64(-1.0311213680887044e-9),
                numpy.float64(-1.0339757656912845e-25),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.021848003458429e-10),
                numpy.float64(-9.260647254763264e-10),
                numpy.float64(1.5579182459341072e-42),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.6260933459794626e-10),
                numpy.float64(-8.349388480771597e-10),
                numpy.float64(2.2196976465898652e-42),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.1385337160951534e-10),
                numpy.float64(-7.226740945928617e-10),
                numpy.float64(-5.1698788284564207e-26),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-7.200453668541016e-11),
                numpy.float64(-1.6579657278602406e-10),
                numpy.float64(-1.2924697071141053e-26),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.824933762909812e-11),
                numpy.float64(-8.807235463777918e-11),
                numpy.float64(5.262577876692827e-43),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.7470162596759448e-11),
                numpy.float64(-4.0226535966671365e-11),
                numpy.float64(3.241887794257078e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-8.978499082127086e-12),
                numpy.float64(-2.067375814375285e-11),
                numpy.float64(3.50503241170365e-43),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-6.5085634850484066e-12),
                numpy.float64(-1.4986521257365537e-11),
                numpy.float64(1.833816154029176e-43),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.898762490853673e-12),
                numpy.float64(-1.3582402578459852e-11),
                numpy.float64(-8.077935669463161e-28),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.569377680161814e-12),
                numpy.float64(-1.0521380930544958e-11),
                numpy.float64(2.5447709311923684e-43),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.3421606335798238e-12),
                numpy.float64(-7.695609253242826e-12),
                numpy.float64(1.0045928768338862e-43),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.1975678160659048e-12),
                numpy.float64(-5.060086894104031e-12),
                numpy.float64(9.430758241528125e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.1120198577083197e-12),
                numpy.float64(-4.8631054404547575e-12),
                numpy.float64(9.012978181463068e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.5534552872445309e-12),
                numpy.float64(-3.5769629870356425e-12),
                numpy.float64(-2.0194839173657898e-28),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.3766635939193838e-12),
                numpy.float64(-3.1698850694213574e-12),
                numpy.float64(2.9587540388196564e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.1746282301964445e-12),
                numpy.float64(-2.704681452656654e-12),
                numpy.float64(1.0591287395312915e-43),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-8.947416756909026e-13),
                numpy.float64(-2.060218844524263e-12),
                numpy.float64(-1.0725427945064345e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-6.687246518281381e-13),
                numpy.float64(-1.5397954146159187e-12),
                numpy.float64(5.454823587219177e-45),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.3075360726693404e-13),
                numpy.float64(-7.615883255465593e-13),
                numpy.float64(-5.048709793414473e-29),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.5549854908849633e-13),
                numpy.float64(-5.88307150412606e-13),
                numpy.float64(1.552581792767721e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.8961892896979217e-13),
                numpy.float64(-4.3661371919524493e-13),
                numpy.float64(1.1538868787934506e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.7660447798721118e-14),
                numpy.float64(-6.369053476687318e-14),
                numpy.float64(-6.310887241768094e-30),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.359398059456574e-14),
                numpy.float64(-5.4327148001436386e-14),
                numpy.float64(9.203718466869079e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.915974845557672e-14),
                numpy.float64(-4.411695117932567e-14),
                numpy.float64(3.5937657423462865e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.4031144998836243e-14),
                numpy.float64(-3.2307905311957767e-14),
                numpy.float64(5.401439755734739e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.0924727381887433e-14),
                numpy.float64(-2.5155114414557557e-14),
                numpy.float64(2.7405248726300867e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-9.230157255226674e-15),
                numpy.float64(-2.125322250187555e-14),
                numpy.float64(-1.5777218104420234e-30),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-6.631784493686474e-15),
                numpy.float64(-1.5270248115111423e-14),
                numpy.float64(4.605333482882084e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.9354876350892804e-15),
                numpy.float64(-6.759210069224899e-15),
                numpy.float64(-3.944304526105058e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.7297270182741814e-15),
                numpy.float64(-6.285428740221195e-15),
                numpy.float64(1.2588901641129791e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.849944132889522e-15),
                numpy.float64(-4.2596537832632e-15),
                numpy.float64(1.3369158446739729e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-9.756383639946511e-16),
                numpy.float64(-2.24649035308718e-15),
                numpy.float64(1.0619383832406536e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-6.630162344072662e-16),
                numpy.float64(-1.526651297759216e-15),
                numpy.float64(4.804671050957231e-48),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.008239601300039e-16),
                numpy.float64(-6.926727662107818e-16),
                numpy.float64(1.9575930556016523e-47),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.5588999956383353e-16),
                numpy.float64(-3.589499891425313e-16),
                numpy.float64(1.2347908568248454e-48),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.2339383998602466e-16),
                numpy.float64(-2.8412481651911294e-16),
                numpy.float64(5.670724442355873e-48),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-9.461463741145608e-17),
                numpy.float64(-2.1785825368265548e-16),
                numpy.float64(-1.2325951644078308e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-7.197661085091504e-17),
                numpy.float64(-1.6573227118955042e-16),
                numpy.float64(-1.2325951644078305e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.815721664887898e-17),
                numpy.float64(-1.3391194010573385e-16),
                numpy.float64(1.301215772058103e-49),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.11184111572522e-16),
                numpy.float64(2.560108778846759e-16),
                numpy.float64(2.465190328815662e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0516417695717492e-15),
                numpy.float64(2.421494661785792e-15),
                numpy.float64(-5.406188408465018e-47),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.1143266824502173e-15),
                numpy.float64(4.868417100729438e-15),
                numpy.float64(-1.1667971821581261e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.192433811885359e-15),
                numpy.float64(9.653435598611477e-15),
                numpy.float64(-6.914238570018745e-48),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.5593684370899797e-14),
                numpy.float64(3.590578517728875e-14),
                numpy.float64(3.155443620884047e-30),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.7183524437334927e-14),
                numpy.float64(3.956652721450708e-14),
                numpy.float64(3.155443620884047e-30),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.6756680769151508e-14),
                numpy.float64(6.160953427705061e-14),
                numpy.float64(6.310887241768093e-30),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.924828813139505e-14),
                numpy.float64(6.734667224694718e-14),
                numpy.float64(6.310887241768092e-30),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.060586381469234e-14),
                numpy.float64(7.047260577791894e-14),
                numpy.float64(-4.203720026926239e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.4425906339484636e-14),
                numpy.float64(1.0229442968005223e-13),
                numpy.float64(-1.1856018897807106e-45),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.0445817811523855e-14),
                numpy.float64(1.1615578809671509e-13),
                numpy.float64(-2.15854103222445e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.466888024069043e-14),
                numpy.float64(1.2587974869289845e-13),
                numpy.float64(-3.929951152149365e-45),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(6.055169003642362e-14),
                numpy.float64(1.394254188334748e-13),
                numpy.float64(1.2621774483536187e-29),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(9.075053240793197e-14),
                numpy.float64(2.0896082310379903e-13),
                numpy.float64(-3.808895173286805e-45),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(9.24795500308886e-14),
                numpy.float64(2.1294203330794381e-13),
                numpy.float64(-3.458517824468992e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.6920040080346769e-13),
                numpy.float64(3.8959832061875834e-13),
                numpy.float64(-1.5218978425291018e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.759741745688481e-13),
                numpy.float64(4.0519551111424363e-13),
                numpy.float64(-9.116709144954769e-45),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.6236700406702635e-13),
                numpy.float64(6.041223524584255e-13),
                numpy.float64(-1.1951824933312907e-45),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.4398054441759143e-13),
                numpy.float64(7.920444738562359e-13),
                numpy.float64(-4.9653474589167815e-45),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(8.465621702483955e-13),
                numpy.float64(1.9492814335085425e-12),
                numpy.float64(2.0194839173657895e-28),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.663660406320714e-12),
                numpy.float64(3.8307196514058305e-12),
                numpy.float64(-4.169446827839077e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.3512049354586323e-11),
                numpy.float64(3.111264342015428e-11),
                numpy.float64(3.2311742677852636e-27),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.7200594172338043e-11),
                numpy.float64(3.9605831732650144e-11),
                numpy.float64(-1.0184155091328135e-43),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.169239078140794e-11),
                numpy.float64(9.600027750916031e-11),
                numpy.float64(-1.3158636885972825e-42),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.245396049420972e-11),
                numpy.float64(1.2077970750975976e-10),
                numpy.float64(-2.250495875709201e-42),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.7275368011013034e-11),
                numpy.float64(1.31881408586603e-10),
                numpy.float64(-1.3191056861425226e-42),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.578930032475433e-10),
                numpy.float64(5.938205850415696e-10),
                numpy.float64(5.169878828456422e-26),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.879202638205841e-10),
                numpy.float64(6.629609076639483e-10),
                numpy.float64(-5.045097236203953e-42),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.3155911704578384e-10),
                numpy.float64(7.634430806473125e-10),
                numpy.float64(-3.0212016291848485e-41),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.5075188108070721e-9),
                numpy.float64(3.4711903471970563e-9),
                numpy.float64(2.0679515313825687e-25),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.525828956128044e-9),
                numpy.float64(3.5133510150109177e-9),
                numpy.float64(-1.0659169387596852e-41),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.6250887234835765e-9),
                numpy.float64(3.741905076486933e-9),
                numpy.float64(-3.958454965319547e-41),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.125601563265592e-9),
                numpy.float64(4.894378485197662e-9),
                numpy.float64(4.135903062765138e-25),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.2625773598753446e-8),
                numpy.float64(2.9071918498595685e-8),
                numpy.float64(1.4603963642339768e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.5236817422360463e-8),
                numpy.float64(3.5084069276845106e-8),
                numpy.float64(-5.4693494373803186e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.9558110695229497e-8),
                numpy.float64(4.503421514800308e-8),
                numpy.float64(3.3087224502121103e-24),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.1162397064967377e-7),
                numpy.float64(2.5702372386933534e-7),
                numpy.float64(2.6469779601696883e-23),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.9058025811081373e-7),
                numpy.float64(4.38827357629614e-7),
                numpy.float64(-5.719582576399121e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.433522642527725e-7),
                numpy.float64(7.905981178367135e-7),
                numpy.float64(5.2939559203393765e-23),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.558676111018288e-7),
                numpy.float64(8.194157921234101e-7),
                numpy.float64(5.293955920339376e-23),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.1064543607203936e-6),
                numpy.float64(2.547708562476982e-6),
                numpy.float64(2.1175823681357506e-22),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.004114474757146e-6),
                numpy.float64(4.614654761715925e-6),
                numpy.float64(-2.111067715068136e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.5522637514078114e-6),
                numpy.float64(8.179423011672727e-6),
                numpy.float64(-1.4569572665850856e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(6.258458794025084e-6),
                numpy.float64(1.4410737757923469e-5),
                numpy.float64(-6.738481027127807e-38),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0155477682268844e-5),
                numpy.float64(2.3384124927813074e-5),
                numpy.float64(-1.2495206831875177e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0250197721912116e-5),
                numpy.float64(2.360223100298794e-5),
                numpy.float64(-2.4309989096798088e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.1964678555347335e-5),
                numpy.float64(2.7550069980216184e-5),
                numpy.float64(-3.271499813580522e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.3908515082479666e-5),
                numpy.float64(3.202605231766495e-5),
                numpy.float64(-3.3324001455409275e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.4391432666645936e-5),
                numpy.float64(3.313804737800883e-5),
                numpy.float64(-1.4032438030420488e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.0257902638489356e-5),
                numpy.float64(6.967382266869682e-5),
                numpy.float64(-1.62700067282253e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.361735471532642e-5),
                numpy.float64(7.74098158185848e-5),
                numpy.float64(-2.0371468755679468e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(9.234825519025527e-5),
                numpy.float64(0.00021266232519197775),
                numpy.float64(1.3552527156068805e-20),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0002100454336993349),
                numpy.float64(0.0004837644607898546),
                numpy.float64(2.7105054312137608e-20),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.00022306272721604387),
                numpy.float64(0.0005137528362957568),
                numpy.float64(5.4210108624275216e-20),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0003827408686657376),
                numpy.float64(0.000881681871819568),
                numpy.float64(3.2312231214617763e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0007525541784635281),
                numpy.float64(0.0017343222331894358),
                numpy.float64(-1.9101454365316475e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.001545621273283327),
                numpy.float64(0.0035652649946320432),
                numpy.float64(2.168404344971008e-19),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0018447379839232),
                numpy.float64(0.004256700303040137),
                numpy.float64(-7.912682959556847e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0026220092392108944),
                numpy.float64(0.006055661216403944),
                numpy.float64(4.336808689942018e-19),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.003599170889165146),
                numpy.float64(0.008321832774268706),
                numpy.float64(-2.4910037509109023e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.005402778944793803),
                numpy.float64(0.012518061399814494),
                numpy.float64(-1.3411451608773426e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.005930453128252843),
                numpy.float64(0.013749033410444615),
                numpy.float64(8.673617379884034e-19),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.006643780469192701),
                numpy.float64(0.015415481249957385),
                numpy.float64(8.6736173798840345e-19),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.026660350555483797),
                numpy.float64(0.06331110738354319),
                numpy.float64(-6.9388939039072276e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.05953461944860893),
                numpy.float64(0.14692394393340158),
                numpy.float64(-1.7285750482220414e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        145,
        3,
    ),
    dtype=numpy.float64,
)
lut_0: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[81], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(-10.198223373337672),
                numpy.float64(-0.9999999999366457),
                numpy.float64(5.551115123125782e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-7.308678442861864),
                numpy.float64(-0.9999999508728515),
                numpy.float64(5.551115123125782e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.5392362822715497),
                numpy.float64(-0.7110892393291035),
                numpy.float64(-6.386472229799444e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.4376987510539897),
                numpy.float64(-0.6349929532417526),
                numpy.float64(2.0937753969168172e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.33261695918795026),
                numpy.float64(-0.5350748489817068),
                numpy.float64(3.55558615313158e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.24611464978912448),
                numpy.float64(-0.4326052014252973),
                numpy.float64(-1.1029608768227501e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.22039948306237964),
                numpy.float64(-0.3979944197530243),
                numpy.float64(2.8125335772671595e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.1882409792285576),
                numpy.float64(-0.3517253777650251),
                numpy.float64(8.730859630346629e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.18564875989665647),
                numpy.float64(-0.3478443816416121),
                numpy.float64(4.23561201663941e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.15344918309539277),
                numpy.float64(-0.2976544794492409),
                numpy.float64(7.977566077567309e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.11781235516726395),
                numpy.float64(-0.23759164872874153),
                numpy.float64(2.8904890293651966e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.11720854305544463),
                numpy.float64(-0.23653091325061976),
                numpy.float64(-3.233846275576754e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.11203348053484125),
                numpy.float64(-0.22737897993029066),
                numpy.float64(8.51064677384757e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.11152114864288024),
                numpy.float64(-0.22646699053097943),
                numpy.float64(5.431459352422928e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.10395724288069548),
                numpy.float64(-0.21287672033271143),
                numpy.float64(-2.904617696547826e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.09945511999965387),
                numpy.float64(-0.20467454976541014),
                numpy.float64(1.1472058674127519e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.09803692951267862),
                numpy.float64(-0.2020731660049452),
                numpy.float64(1.1139680144881891e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0920488201239397),
                numpy.float64(-0.19099504819408097),
                numpy.float64(2.3508912753474506e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0770529916470598),
                numpy.float64(-0.16257290509948155),
                numpy.float64(3.925923631809804e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.07385598011856892),
                numpy.float64(-0.15638553084686505),
                numpy.float64(6.990586906306632e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.07271131516472992),
                numpy.float64(-0.154159093117299),
                numpy.float64(2.283294275100854e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.07017830560098677),
                numpy.float64(-0.14921133655571386),
                numpy.float64(-7.573132413539989e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.06778046402407699),
                numpy.float64(0.1689083581633845),
                numpy.float64(-4.86346872310464e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.06982040731802401),
                numpy.float64(0.17441180301318168),
                numpy.float64(4.4045830097958243e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.07558043473650357),
                numpy.float64(0.19009172304992675),
                numpy.float64(-1.1665521256606049e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0781067892399873),
                numpy.float64(0.19703483558866433),
                numpy.float64(4.528428187001591e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.08352242304937484),
                numpy.float64(0.2120552667597312),
                numpy.float64(-1.3073039185498202e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.08485610605738732),
                numpy.float64(0.21578311086173133),
                numpy.float64(4.7110772655109254e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.08898127220697925),
                numpy.float64(0.2273863022514095),
                numpy.float64(-4.924743483108072e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.08956800744315549),
                numpy.float64(0.22904563136052208),
                numpy.float64(5.455631077620209e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.09080915277687673),
                numpy.float64(0.23256307425507555),
                numpy.float64(1.6724367078903856e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.09448314362392263),
                numpy.float64(0.24303438871591204),
                numpy.float64(-3.466419205130425e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.09564733752983344),
                numpy.float64(0.24637100589045477),
                numpy.float64(-4.804521403548177e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.10798398868175792),
                numpy.float64(0.2822833073038508),
                numpy.float64(-2.775557561562891e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.11480709484331975),
                numpy.float64(0.3025880656673615),
                numpy.float64(2.0676866084387734e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.1378284754956274),
                numpy.float64(0.37349940460592035),
                numpy.float64(4.133052750729516e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.1647326128852041),
                numpy.float64(0.46127721596936294),
                numpy.float64(5.261725078604153e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.23480125221491333),
                numpy.float64(0.7171223942702198),
                numpy.float64(-6.405120735028172e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.2684332529078538),
                numpy.float64(0.8553816323220359),
                numpy.float64(-1.572599438491908e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.3842592262306184),
                numpy.float64(1.4224745672296175),
                numpy.float64(4.3937970863966044e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.40087646018736),
                numpy.float64(1.5169608488891477),
                numpy.float64(-4.953138227870099e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4164353618779751),
                numpy.float64(1.6087674188032957),
                numpy.float64(-6.980631678283157e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4414850852827455),
                numpy.float64(1.76366300670465),
                numpy.float64(4.535805580978577e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.46076371772845026),
                numpy.float64(1.889107606708965),
                numpy.float64(-6.386472229799444e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5623012489460103),
                numpy.float64(2.6500704675824736),
                numpy.float64(2.0937753969168173e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6604966849318432),
                numpy.float64(3.5761124182273485),
                numpy.float64(1.561814710572663e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9395095500761126),
                numpy.float64(7.69980563608242),
                numpy.float64(-1.8252536628569079e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0), numpy.float64(9.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.083178781897253),
                numpy.float64(11.11096591612303),
                numpy.float64(1.3143890950198264e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.1159604077800511),
                numpy.float64(12.060518172016973),
                numpy.float64(2.0137067724953803e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.4607637177284503),
                numpy.float64(27.89107606708965),
                numpy.float64(-6.386472229799444e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.6397630472104643),
                numpy.float64(42.62777324330933),
                numpy.float64(6.9131192671439945e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.797618453838866),
                numpy.float64(61.75068251591416),
                numpy.float64(2.144476202137901e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.865867168724591),
                numpy.float64(72.4289247539318),
                numpy.float64(1.9292794635314664e-30),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.0), numpy.float64(99.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.0), numpy.float64(999.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.863966482921384),
                numpy.float64(7309.826593252415),
                numpy.float64(-1.1602081555055959e-29),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.0), numpy.float64(9999.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.708287458043986),
                numpy.float64(51083.3013355332),
                numpy.float64(-3.6379788070917125e-12),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(5.0), numpy.float64(99999.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.502345267820843),
                numpy.float64(317939.07168776484),
                numpy.float64(-1.1742058855885023e-26),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.0), numpy.float64(999999.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(7.0), numpy.float64(9999999.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.0), numpy.float64(99999999.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.0), numpy.float64(999999999.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(10.0), numpy.float64(9999999999.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(11.0), numpy.float64(99999999999.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(12.0), numpy.float64(999999999999.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(13.0), numpy.float64(9999999999999.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(14.0), numpy.float64(99999999999999.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(15.0), numpy.float64(999999999999999.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(18.833700480884875),
                numpy.float64(6.818682690461511e18),
                numpy.float64(-3.497083537467931e-13),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(28.76092590541167),
                numpy.float64(5.766680701817873e28),
                numpy.float64(0.0005567486706843126),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(29.659649213623798),
                numpy.float64(4.567191414711057e29),
                numpy.float64(0.001836498850214031),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(102.94369860480049),
                numpy.float64(8.784126972985115e102),
                numpy.float64(2.0716749979567583e71),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(125.42365441037042),
                numpy.float64(2.6524940010971458e125),
                numpy.float64(1.1373989664950355e94),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(126.42365441037042),
                numpy.float64(2.6524940010971458e126),
                numpy.float64(1.1373989664950356e95),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(163.14943911689107),
                numpy.float64(1.4107144565965284e163),
                numpy.float64(3.7995144550787474e131),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(172.3777112815648),
                numpy.float64(2.3862243964599272e172),
                numpy.float64(1.7161994150326522e156),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(229.94426408279878),
                numpy.float64(8.795571893350569e229),
                numpy.float64(9.389490375511714e197),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(230.94426408279878),
                numpy.float64(8.79557189335057e230),
                numpy.float64(-8.618206661096854e214),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        81,
        3,
    ),
    dtype=numpy.float64,
)
lut_0_1: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[74], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(-2.749489348601285e-17),
                numpy.float64(-6.330933187435228e-17),
                numpy.float64(7.634382978440934e-50),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.883786564574005e-18),
                numpy.float64(-1.1245334140952705e-17),
                numpy.float64(-7.7037197775489426e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.668511918987101e-18),
                numpy.float64(-8.447060858130678e-18),
                numpy.float64(-7.7037197775489426e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.241509357160206e-18),
                numpy.float64(-7.463851124597802e-18),
                numpy.float64(1.1425876157886775e-49),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.4660775207085065e-18),
                numpy.float64(-3.3757682443570764e-18),
                numpy.float64(2.563984234563279e-50),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.3136513527872175e-18),
                numpy.float64(-3.024794022319309e-18),
                numpy.float64(5.1519619972764127e-51),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.998159254894914e-19),
                numpy.float64(-1.3811272085725302e-18),
                numpy.float64(2.1049297391299074e-50),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.1008375229389392e-19),
                numpy.float64(-2.534772070127692e-19),
                numpy.float64(1.8230852281246e-51),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-7.128426391201714e-20),
                numpy.float64(-1.6413808344886409e-19),
                numpy.float64(1.738163654148842e-51),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-9.458763156549282e-21),
                numpy.float64(-2.177960704243168e-20),
                numpy.float64(-1.5046327690525278e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-6.48288612816432e-21),
                numpy.float64(-1.492739695828905e-20),
                numpy.float64(1.5046327690525278e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.937360516251494e-21),
                numpy.float64(-1.1368692723458075e-20),
                numpy.float64(-7.523163845262639e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.470069776058238e-21),
                numpy.float64(-3.3849607520127938e-21),
                numpy.float64(1.1872678643810297e-53),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.0850970069927764e-21),
                numpy.float64(-2.4985281927540227e-21),
                numpy.float64(2.2182130871409653e-54),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.726604022617692e-22),
                numpy.float64(-1.3185993055959234e-21),
                numpy.float64(1.6272004445608675e-53),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.303837161307113e-22),
                numpy.float64(-7.607366197305522e-22),
                numpy.float64(1.3792243004751428e-54),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.7629864209868415e-22),
                numpy.float64(-4.059426252115226e-22),
                numpy.float64(-2.3509887016445745e-38),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.052750060326786e-23),
                numpy.float64(-7.029216781545131e-23),
                numpy.float64(1.1879673935284141e-55),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.548498343607875e-23),
                numpy.float64(-5.86813429551151e-23),
                numpy.float64(8.375101982358027e-55),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.1637888831643216e-23),
                numpy.float64(-2.679722933766356e-23),
                numpy.float64(1.4018835437048908e-55),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-6.252307246474239e-25),
                numpy.float64(-1.439646946255023e-24),
                numpy.float64(-9.18354961579912e-41),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.5510404580741313e-25),
                numpy.float64(-5.873987730386196e-25),
                numpy.float64(1.0062615704301466e-56),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.4177490922610086e-25),
                numpy.float64(-3.2644879254460384e-25),
                numpy.float64(2.0809763089167658e-57),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.472126566898724e-26),
                numpy.float64(-3.3896966879415036e-26),
                numpy.float64(1.3068332083508398e-58),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.0931872721904775e-27),
                numpy.float64(-2.5171567167966177e-27),
                numpy.float64(2.675896569480291e-59),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.420216272388604e-28),
                numpy.float64(-1.2480509189605754e-27),
                numpy.float64(1.4312935139080626e-59),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.112774127762528e-28),
                numpy.float64(-7.167427304443539e-28),
                numpy.float64(-4.484155085839414e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.0544974430291835e-28),
                numpy.float64(-7.033240278907427e-28),
                numpy.float64(-4.484155085839414e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.613473434302854e-28),
                numpy.float64(-6.017744970761705e-28),
                numpy.float64(1.2446030555722283e-60),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-6.7650901109582e-29),
                numpy.float64(-1.5577195642253785e-28),
                numpy.float64(1.2446030555722283e-60),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.0835761861884726e-29),
                numpy.float64(-9.402781652423055e-29),
                numpy.float64(1.2446030555722283e-60),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.981416651192178e-30),
                numpy.float64(-9.167550630033384e-30),
                numpy.float64(1.2446030555722283e-60),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.0377612627580707e-30),
                numpy.float64(-6.994703799701501e-30),
                numpy.float64(-7.0064923216240846e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.609569340749276e-30),
                numpy.float64(-3.706170370149536e-30),
                numpy.float64(1.2446030555722283e-60),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.975151907240091e-32),
                numpy.float64(1.1455710616991928e-31),
                numpy.float64(-5.479648829487155e-64),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.08330738348444e-32),
                numpy.float64(1.1704747804317838e-31),
                numpy.float64(1.0947644252537632e-47),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.19146285972879e-32),
                numpy.float64(1.195378499164375e-31),
                numpy.float64(-2.7409574385515515e-64),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(6.03480575664303e-31),
                numpy.float64(1.3895653774360893e-30),
                numpy.float64(-1.2446030555722283e-60),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(8.435587511475907e-31),
                numpy.float64(1.942365805457116e-30),
                numpy.float64(1.7516230804060213e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.440469052899726e-30),
                numpy.float64(3.3168025681261606e-30),
                numpy.float64(-1.2446030555722283e-60),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.643747384680766e-30),
                numpy.float64(3.784868224613881e-30),
                numpy.float64(-1.2446030555722283e-60),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.8546570101507816e-30),
                numpy.float64(6.573090677184142e-30),
                numpy.float64(-1.2446030555722283e-60),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0616128108444183e-29),
                numpy.float64(2.444453832781865e-29),
                numpy.float64(-6.1614949797034685e-61),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.6139835679200557e-28),
                numpy.float64(6.018919596824109e-28),
                numpy.float64(-3.733809166716685e-60),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.835150090642412e-28),
                numpy.float64(8.83075942810798e-28),
                numpy.float64(-3.609348861159462e-59),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.468321417686318e-28),
                numpy.float64(1.0288690287070536e-27),
                numpy.float64(-1.6179839722438968e-59),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(6.623394214134559e-28),
                numpy.float64(1.5250928782489247e-27),
                numpy.float64(8.968310171678828e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.754718607743205e-28),
                numpy.float64(1.7855899466553044e-27),
                numpy.float64(-1.493523666686674e-59),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.5811975327040583e-27),
                numpy.float64(5.9434269608773754e-27),
                numpy.float64(-6.3474755834183645e-59),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.9966887166828962e-27),
                numpy.float64(6.900130767377494e-27),
                numpy.float64(-2.675896569480291e-58),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.8211748400630845e-26),
                numpy.float64(6.495995131459119e-26),
                numpy.float64(-1.0106176811246494e-57),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(9.224746110032317e-26),
                numpy.float64(2.1240762879615222e-25),
                numpy.float64(2.29588740394978e-41),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.8387401255109585e-25),
                numpy.float64(4.233855602891533e-25),
                numpy.float64(4.59177480789956e-41),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(8.664610080900342e-25),
                numpy.float64(1.9951002008887058e-24),
                numpy.float64(1.836709923159824e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.801416170275569e-24),
                numpy.float64(1.1055669298937085e-23),
                numpy.float64(7.346839692639296e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.72175208882681e-23),
                numpy.float64(1.087223597254611e-22),
                numpy.float64(-1.6513542693698994e-54),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.132105438573753e-22),
                numpy.float64(4.909354199551456e-22),
                numpy.float64(-3.504532125628336e-54),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(8.56326938258118e-22),
                numpy.float64(1.971765642762375e-21),
                numpy.float64(-1.697145704990513e-54),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.3139867763063113e-21),
                numpy.float64(7.630736549502305e-21),
                numpy.float64(-6.201260612132184e-53),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(9.621624747371146e-21),
                numpy.float64(2.2154609713679402e-20),
                numpy.float64(-1.7933250446683346e-52),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.6643634019896708e-20),
                numpy.float64(3.8323383587462724e-20),
                numpy.float64(-8.139461036925926e-53),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.6814926688312207e-20),
                numpy.float64(3.8717799532295424e-20),
                numpy.float64(-7.34166873585985e-52),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.7111965915519498e-20),
                numpy.float64(3.94017576288974e-20),
                numpy.float64(3.0092655381050557e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.4351419713799805e-20),
                numpy.float64(5.607121602623676e-20),
                numpy.float64(-6.585473645239322e-52),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.932777379665636e-20),
                numpy.float64(6.752969475488231e-20),
                numpy.float64(6.018531076210112e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.977136886442021e-20),
                numpy.float64(9.15769610751815e-20),
                numpy.float64(6.0185310762101114e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.0744698221096326e-20),
                numpy.float64(9.381813474243741e-20),
                numpy.float64(-6.894332074332565e-52),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.6445095484664396e-19),
                numpy.float64(8.391793357573284e-19),
                numpy.float64(4.814824860968089e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.1037346659536477e-19),
                numpy.float64(9.449198267427769e-19),
                numpy.float64(-7.612478360135484e-51),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0887138930867879e-18),
                numpy.float64(2.506856380757151e-18),
                numpy.float64(1.9259299443872356e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.4664216094378341e-18),
                numpy.float64(3.3765605379358932e-18),
                numpy.float64(1.9259299443872356e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.6508499439192276e-18),
                numpy.float64(3.80122247163847e-18),
                numpy.float64(-2.088859596418271e-50),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.5164122188375045e-18),
                numpy.float64(5.794253262923308e-18),
                numpy.float64(-2.309707815718257e-50),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.250916880404462e-17),
                numpy.float64(5.1829276543879755e-17),
                numpy.float64(1.4287463222384002e-50),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        74,
        3,
    ),
    dtype=numpy.float64,
)
lut_0_1_2: typing.Final[
    numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(0.0),
        numpy.float64(9.0),
        numpy.float64(99.0),
        numpy.float64(999.0),
        numpy.float64(9999.0),
        numpy.float64(99999.0),
        numpy.float64(999999.0),
        numpy.float64(9999999.0),
        numpy.float64(99999999.0),
        numpy.float64(999999999.0),
        numpy.float64(9999999999.0),
        numpy.float64(99999999999.0),
        numpy.float64(999999999999.0),
        numpy.float64(9999999999999.0),
        numpy.float64(99999999999999.0),
        numpy.float64(999999999999999.0),
    ],
    shape=(16,),
    dtype=numpy.float64,
)


def a_mul(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    a: _utils.Scalar[numpy.float64],
    b: _utils.Scalar[numpy.float64],
) -> None:
    a = numpy.array(a, copy=True)
    b = numpy.array(b, copy=True)
    hi[()] = (a) * (b)
    lo[()] = _utils.mul_add_float64(numpy.array(a), numpy.array(b), numpy.array(-(hi)))


def s_mul(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    a: _utils.Scalar[numpy.float64],
    bh: _utils.Scalar[numpy.float64],
    bl: _utils.Scalar[numpy.float64],
) -> None:
    a = numpy.array(a, copy=True)
    bh = numpy.array(bh, copy=True)
    bl = numpy.array(bl, copy=True)
    a_mul(hi, lo, a, bh)
    lo[()] = _utils.mul_add_float64(numpy.array(a), numpy.array(bl), numpy.array(lo))


def d_mul(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    ah: _utils.Scalar[numpy.float64],
    al: _utils.Scalar[numpy.float64],
    bh: _utils.Scalar[numpy.float64],
    bl: _utils.Scalar[numpy.float64],
) -> None:
    ah = numpy.array(ah, copy=True)
    al = numpy.array(al, copy=True)
    bh = numpy.array(bh, copy=True)
    bl = numpy.array(bl, copy=True)
    a_mul(hi, lo, ah, bh)
    lo[()] = _utils.mul_add_float64(numpy.array(ah), numpy.array(bl), numpy.array(lo))
    lo[()] = _utils.mul_add_float64(numpy.array(al), numpy.array(bh), numpy.array(lo))


def fast_two_sum(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    a: _utils.Scalar[numpy.float64],
    b: _utils.Scalar[numpy.float64],
) -> None:
    a = numpy.array(a, copy=True)
    b = numpy.array(b, copy=True)
    e: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    hi[()] = (a) + (b)
    e = numpy.array((hi) - (a))
    lo[()] = (b) - (e)


def fast_sum(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    a: _utils.Scalar[numpy.float64],
    bh: _utils.Scalar[numpy.float64],
    bl: _utils.Scalar[numpy.float64],
) -> None:
    a = numpy.array(a, copy=True)
    bh = numpy.array(bh, copy=True)
    bl = numpy.array(bl, copy=True)
    fast_two_sum(hi, lo, a, bh)
    lo[()] = (lo) + (bl)


def q_1(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    zh: _utils.Scalar[numpy.float64],
    zl: _utils.Scalar[numpy.float64],
) -> None:
    zh = numpy.array(zh, copy=True)
    zl = numpy.array(zl, copy=True)
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((zh) + (zl))
    q: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    q = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(0.0416666666881331)),
            numpy.array(zh),
            numpy.array(numpy.float64(0.16666666679041395)),
        )
    )
    q = numpy.array(
        _utils.mul_add_float64(
            numpy.array(q), numpy.array(z), numpy.array(numpy.float64(0.5))
        )
    )
    fast_two_sum(hi, lo, numpy.array(numpy.float64(1.0)), numpy.array((q) * (z)))
    d_mul(hi, lo, zh, zl, numpy.array(hi), numpy.array(lo))
    fast_sum(hi, lo, numpy.array(numpy.float64(1.0)), numpy.array(hi), numpy.array(lo))


def exp_1(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
) -> None:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    k = numpy.array(numpy.rint((xh) * (numpy.float64(5909.278887481194))))
    kh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    kl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s_mul(
        kh,
        kl,
        k,
        numpy.array(numpy.float64(0.0001692253858788929)),
        numpy.array(numpy.float64(5.661735385366942e-21)),
    )
    yh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    yl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fast_two_sum(yh, yl, numpy.array((xh) - (kh)), xl)
    yl = numpy.array((yl) - (kl))
    K: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    K = numpy.array((k).astype(numpy.int64, casting="unsafe"))
    M: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    M = numpy.array(((K) >> (numpy.int64(12))) + (numpy.int64(1023)))
    i2: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i2 = numpy.array(((K) >> (numpy.int64(6))) & (numpy.int64(63)))
    i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i1 = numpy.array((K) & (numpy.int64(63)))
    t1h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t1h = numpy.array(
        ((T1)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    t1l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t1l = numpy.array(
        ((T1)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    t2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t2h = numpy.array(
        ((T2)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    t2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t2l = numpy.array(
        ((T2)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    d_mul(hi, lo, t2h, t2l, t1h, t1l)
    qh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ql: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    q_1(qh, ql, yh, yl)
    d_mul(hi, lo, numpy.array(hi), numpy.array(lo), qh, ql)
    _d: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    _d = numpy.array(
        (((M) << (numpy.int64(52))).view(numpy.uint64)).view(numpy.float64)
    )
    if (M) == (numpy.int64(2047)):
        hi[()] = (hi) * (numpy.float64(2.0))
        lo[()] = (lo) * (numpy.float64(2.0))
        _d = numpy.array(
            ((((M) - (numpy.int64(1))) << (numpy.int64(52))).view(numpy.uint64)).view(
                numpy.float64
            )
        )

    hi[()] = (hi) * (_d)
    lo[()] = (lo) * (_d)


def q_2(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    zh: _utils.Scalar[numpy.float64],
    zl: _utils.Scalar[numpy.float64],
) -> None:
    zh = numpy.array(zh, copy=True)
    zl = numpy.array(zl, copy=True)
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z = numpy.array((zh) + (zl))
    q: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    q = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(0.000198412702925094)),
            numpy.array(zh),
            numpy.array(numpy.float64(0.0013888890379584226)),
        )
    )
    q = numpy.array(
        _utils.mul_add_float64(
            numpy.array(q),
            numpy.array(z),
            numpy.array(numpy.float64(0.008333333333333333)),
        )
    )
    q = numpy.array(
        _utils.mul_add_float64(
            numpy.array(q),
            numpy.array(z),
            numpy.array(numpy.float64(0.041666666666666664)),
        )
    )
    a_mul(hi, lo, q, z)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fast_two_sum(
        hi, t, numpy.array(numpy.float64(0.16666666666666666)), numpy.array(hi)
    )
    lo[()] = (lo) + ((t) + (numpy.float64(9.251858539246562e-18)))
    d_mul(hi, lo, numpy.array(hi), numpy.array(lo), zh, zl)
    fast_two_sum(hi, t, numpy.array(numpy.float64(0.5)), numpy.array(hi))
    lo[()] = (lo) + (t)
    d_mul(hi, lo, numpy.array(hi), numpy.array(lo), zh, zl)
    fast_two_sum(hi, t, numpy.array(numpy.float64(1.0)), numpy.array(hi))
    lo[()] = (lo) + (t)
    d_mul(hi, lo, numpy.array(hi), numpy.array(lo), zh, zl)
    fast_two_sum(hi, t, numpy.array(numpy.float64(1.0)), numpy.array(hi))
    lo[()] = (lo) + (t)


def exp_2(
    hi: _utils.Scalar[numpy.float64],
    lo: _utils.Scalar[numpy.float64],
    x: _utils.Scalar[numpy.float64],
) -> None:
    x = numpy.array(x, copy=True)
    eh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    el: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    k = numpy.array(numpy.rint((x) * (numpy.float64(13606.617476658635))))
    if (k) == (numpy.float64(4194304.0)):
        k = numpy.array(numpy.float64(4194303.0))

    yh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    yl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    yh = numpy.array(
        _utils.mul_add_float64(
            numpy.array(-(k)),
            numpy.array(numpy.float64(7.349365128515166e-5)),
            numpy.array(x),
        )
    )
    fast_two_sum(
        yh, yl, yh, numpy.array((-(k)) * (numpy.float64(-6.84503937318198e-22)))
    )
    yl = numpy.array(
        _utils.mul_add_float64(
            numpy.array(-(k)),
            numpy.array(numpy.float64(-1.2935335983574488e-31)),
            numpy.array(yl),
        )
    )
    s_mul(
        eh,
        el,
        yh,
        numpy.array(numpy.float64(2.302585092994046)),
        numpy.array(numpy.float64(-2.1707562233822494e-16)),
    )
    yh = numpy.array(eh)
    yl = numpy.array(
        _utils.mul_add_float64(
            numpy.array(yl),
            numpy.array(numpy.float64(2.302585092994046)),
            numpy.array(el),
        )
    )
    K: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    K = numpy.array((k).astype(numpy.int64, casting="unsafe"))
    M: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    M = numpy.array(((K) >> (numpy.int64(12))) + (numpy.int64(1023)))
    i2: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i2 = numpy.array(((K) >> (numpy.int64(6))) & (numpy.int64(63)))
    i1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    i1 = numpy.array((K) & (numpy.int64(63)))
    t1h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t1h = numpy.array(
        ((T1)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    t1l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t1l = numpy.array(
        ((T1)[(i2).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    t2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t2h = numpy.array(
        ((T2)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    t2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t2l = numpy.array(
        ((T2)[(i1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    d_mul(hi, lo, t2h, t2l, t1h, t1l)
    qh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ql: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    q_2(qh, ql, yh, yl)
    d_mul(hi, lo, numpy.array(hi), numpy.array(lo), qh, ql)
    _d: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    _d = numpy.array(
        (((M) << (numpy.int64(52))).view(numpy.uint64)).view(numpy.float64)
    )
    if (M) == (numpy.int64(2047)):
        hi[()] = (hi) * (numpy.float64(2.0))
        lo[()] = (lo) * (numpy.float64(2.0))
        _d = numpy.array(
            ((((M) - (numpy.int64(1))) << (numpy.int64(52))).view(numpy.uint64)).view(
                numpy.float64
            )
        )

    hi[()] = (hi) * (_d)
    lo[()] = (lo) * (_d)


def exp10m1_fast_tiny(
    h: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
    x: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x2 = numpy.array((x) * (x))
    x4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x4 = numpy.array((x2) * (x2))
    c9: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c9 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(0.0011549970229609366)),
            numpy.array(x),
            numpy.array(numpy.float64(0.005013929368087779)),
        )
    )
    c7: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c7 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(0.019597692689207545)),
            numpy.array(x),
            numpy.array(numpy.float64(0.0680893650720275)),
        )
    )
    c5: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c5 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(0.2069958487001662)),
            numpy.array(x),
            numpy.array(numpy.float64(0.5393829291955852)),
        )
    )
    c9 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(0.00024166483528382377)),
            numpy.array(x2),
            numpy.array(c9),
        )
    )
    c5 = numpy.array(
        _utils.mul_add_float64(numpy.array(c7), numpy.array(x2), numpy.array(c5))
    )
    c5 = numpy.array(
        _utils.mul_add_float64(numpy.array(c9), numpy.array(x4), numpy.array(c5))
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    a_mul(h, l, c5, x)
    fast_two_sum(h, t, numpy.array(numpy.float64(1.1712551489122647)), numpy.array(h))
    l[()] = (l) + (t)
    s_mul(h, l, x, numpy.array(h), numpy.array(l))
    fast_two_sum(h, t, numpy.array(numpy.float64(2.034678592293476)), numpy.array(h))
    l[()] = (l) + ((t) + (numpy.float64(1.6554546039940104e-16)))
    s_mul(h, l, x, numpy.array(h), numpy.array(l))
    fast_two_sum(h, t, numpy.array(numpy.float64(2.650949055239199)), numpy.array(h))
    l[()] = (l) + ((t) + (numpy.float64(-2.089170730716296e-16)))
    s_mul(h, l, x, numpy.array(h), numpy.array(l))
    fast_two_sum(h, t, numpy.array(numpy.float64(2.302585092994046)), numpy.array(h))
    l[()] = (l) + ((t) + (numpy.float64(-2.1707546607094228e-16)))
    s_mul(h, l, x, numpy.array(h), numpy.array(l))
    return numpy.array((numpy.float64(3.520480687025686e-21)) * (h))


def exp10m1_fast(
    h: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
    x: _utils.Scalar[numpy.float64],
    tiny: _utils.Scalar[numpy.int32],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    tiny = numpy.array(tiny, copy=True)
    if (tiny) != (numpy.int32(0)):
        return numpy.array(exp10m1_fast_tiny(h, l, x))

    s_mul(
        h,
        l,
        x,
        numpy.array(numpy.float64(2.302585092994046)),
        numpy.array(numpy.float64(-2.1707562233822494e-16)),
    )
    exp_1(h, l, numpy.array(h), numpy.array(l))
    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    if (x) >= (numpy.float64(0.0)):
        fast_two_sum(h, u, numpy.array(h), numpy.array(numpy.float64(-1.0)))
    else:
        fast_two_sum(h, u, numpy.array(numpy.float64(-1.0)), numpy.array(h))

    l[()] = (l) + (u)
    return numpy.array((numpy.float64(3.1267427154504446e-22)) * (h))


def exp10m1_accurate_tiny(
    x: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    b: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    c: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    a = numpy.array(numpy.int32(0))
    b = numpy.array(numpy.int32(145))
    while True:
        if ((a) + (numpy.int32(1))) == (b):
            break

        c = numpy.array(((a) + (b)) // (numpy.int32(2)))
        if (((lut)[(c).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]) <= (
            x
        ):
            a = numpy.array(c)
        else:
            b = numpy.array(c)

    if (x) == (((lut)[(a).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]):
        return numpy.array(
            (((lut)[(a).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
            + (((lut)[(a).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(2)])
        )

    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x2 = numpy.array((x) * (x))
    x4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    x4 = numpy.array((x2) * (x2))
    c15: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c15 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(2.985187602354753e-8)),
            numpy.array(x),
            numpy.array(numpy.float64(2.073455374341197e-7)),
        )
    )
    c13: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c13 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(1.350862873109336e-6)),
            numpy.array(x),
            numpy.array(numpy.float64(8.213412666103406e-6)),
        )
    )
    c15 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(5.246316064884447e-9)),
            numpy.array(x2),
            numpy.array(c15),
        )
    )
    fast_two_sum(
        h,
        l,
        numpy.array(numpy.float64(0.0002416667255437872)),
        numpy.array(
            (((numpy.float64(4.637151664288097e-5)) * (x)) + ((c13) * (x2)))
            + ((c15) * (x4))
        ),
    )
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(0.0011544997789984341)), h)
    l = numpy.array((l) + (t))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(0.005013928833775441)), h)
    l = numpy.array((l) + (t))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(0.019597694626478524)), h)
    l = numpy.array((l) + ((t) + (numpy.float64(-4.457634514542615e-19))))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(0.06808936507443707)), h)
    l = numpy.array((l) + ((t) + (numpy.float64(-4.174027869756555e-18))))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(0.2069958486968681)), h)
    l = numpy.array((l) + ((t) + (numpy.float64(-4.369036863336832e-18))))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(0.5393829291955814)), h)
    l = numpy.array((l) + ((t) + (numpy.float64(1.4823412200626148e-17))))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(1.171255148912267)), h)
    l = numpy.array((l) + ((t) + (numpy.float64(6.633480942232184e-17))))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(2.034678592293476)), h)
    l = numpy.array((l) + ((t) + (numpy.float64(1.674908643488406e-16))))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(2.650949055239199)), h)
    l = numpy.array((l) + ((t) + (numpy.float64(-2.093588783050336e-16))))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(2.302585092994046)), h)
    l = numpy.array((l) + ((t) + (numpy.float64(-2.1707562233822494e-16))))
    s_mul(h, l, x, h, l)
    return numpy.array((h) + (l))


def exp10m1_accurate(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t = numpy.array(x)
    ux: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    ux = numpy.array((t).view(numpy.uint64))
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    ax = numpy.array((ux) & (numpy.uint64(9223372036854775807)))
    if (ax) <= (numpy.uint64(4589168020290535424)):
        return numpy.array(exp10m1_accurate_tiny(x))

    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    b: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    c: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    a = numpy.array(numpy.int32(0))
    b = numpy.array(numpy.int32(81))
    while True:
        if ((a) + (numpy.int32(1))) == (b):
            break

        c = numpy.array(((a) + (b)) // (numpy.int32(2)))
        if (
            ((lut_0)[(c).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
        ) <= (x):
            a = numpy.array(c)
        else:
            b = numpy.array(c)

    if (x) == (((lut_0)[(a).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]):
        return numpy.array(
            (((lut_0)[(a).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
            + (((lut_0)[(a).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(2)])
        )

    h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    exp_2(h, l, x)
    u: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    if (x) >= (numpy.float64(0.0)):
        fast_two_sum(h, u, h, numpy.array(numpy.float64(-1.0)))
    else:
        fast_two_sum(h, u, numpy.array(numpy.float64(-1.0)), h)

    l = numpy.array((l) + (u))
    return numpy.array((h) + (l))


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def exp10m1(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]]:
    """Correctly-rounded exp10m1 function for binary64 value."""
    return exp10m1_vectorised(x)  # type: ignore[return-value]


def exp10m1_scalar(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t = numpy.array(x)
    ux: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    ux = numpy.array((t).view(numpy.uint64))
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    ax = numpy.array((ux) & (numpy.uint64(9223372036854775807)))
    if (ux) >= (numpy.uint64(13848640804731916016)):
        if ((ux) >> (numpy.uint64(52))) == (numpy.uint64(4095)):
            return numpy.array(
                ((x) + (x))
                if ((ux) > (numpy.uint64(18442240474082181120)))
                else (numpy.float64(-1.0))
            )

        return numpy.array(numpy.float64(-1.0))
    else:
        if (ax) > (numpy.uint64(4644130490496809470)):
            if ((ux) >> (numpy.uint64(52))) == (numpy.uint64(2047)):
                return numpy.array((x) + (x))

            return numpy.array((numpy.float64(1.7976931348623157e308)) * (x))
        else:
            if (ax) <= (numpy.uint64(4363988038922010624)):
                h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                if (ax) <= (numpy.uint64(4138808057553485824)):
                    if (x) == (numpy.float64(0.0)):
                        return numpy.array(x)

                    if (numpy.abs(x)) == (numpy.float64(7.3215621538231e-310)):
                        return numpy.array(
                            _utils.mul_add_float64(
                                numpy.array(
                                    -(
                                        numpy.copysign(
                                            numpy.float64(2.223301415195401e-162), x
                                        )
                                    )
                                ),
                                numpy.array(numpy.float64(1.1113793747425387e-162)),
                                numpy.array(
                                    numpy.copysign(
                                        numpy.float64(1.685851987282245e-309), x
                                    )
                                ),
                            )
                        )

                    if (numpy.abs(x)) == (numpy.float64(1.70836450255872e-309)):
                        return numpy.array(
                            _utils.mul_add_float64(
                                numpy.array(
                                    numpy.copysign(
                                        numpy.float64(2.222216083774754e-162), x
                                    )
                                ),
                                numpy.array(numpy.float64(1.1113793747425387e-162)),
                                numpy.array(
                                    numpy.copysign(
                                        numpy.float64(3.933654636991897e-309), x
                                    )
                                ),
                            )
                        )

                    sx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    sx = numpy.array((x) * (numpy.float64(8.112963841460668e31)))
                    a_mul(h, l, numpy.array(numpy.float64(2.302585092994046)), sx)
                    l = numpy.array(
                        _utils.mul_add_float64(
                            numpy.array(numpy.float64(-2.1707562233822494e-16)),
                            numpy.array(sx),
                            numpy.array(l),
                        )
                    )
                    h2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    h2 = numpy.array((h) + (l))
                    h2 = numpy.array((h2) * (numpy.float64(1.232595164407831e-32)))
                    h = numpy.array(
                        _utils.mul_add_float64(
                            numpy.array(-(h2)),
                            numpy.array(numpy.float64(8.112963841460668e31)),
                            numpy.array(h),
                        )
                    )
                    h = numpy.array((h) + (l))
                    return numpy.array(
                        _utils.mul_add_float64(
                            numpy.array(h),
                            numpy.array(numpy.float64(1.232595164407831e-32)),
                            numpy.array(h2),
                        )
                    )
                else:
                    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                        (), dtype=numpy.int32
                    )
                    b: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                        (), dtype=numpy.int32
                    )
                    c: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
                        (), dtype=numpy.int32
                    )
                    a = numpy.array(numpy.int32(0))
                    b = numpy.array(numpy.int32(74))
                    while True:
                        if ((a) + (numpy.int32(1))) == (b):
                            break

                        c = numpy.array(((a) + (b)) // (numpy.int32(2)))
                        if (
                            ((lut_0_1)[(c).astype(numpy.uintp, casting="unsafe"), :])[
                                numpy.uintp(0)
                            ]
                        ) <= (x):
                            a = numpy.array(c)
                        else:
                            b = numpy.array(c)

                    if (x) == (
                        ((lut_0_1)[(a).astype(numpy.uintp, casting="unsafe"), :])[
                            numpy.uintp(0)
                        ]
                    ):
                        return numpy.array(
                            (
                                (
                                    (lut_0_1)[
                                        (a).astype(numpy.uintp, casting="unsafe"), :
                                    ]
                                )[numpy.uintp(1)]
                            )
                            + (
                                (
                                    (lut_0_1)[
                                        (a).astype(numpy.uintp, casting="unsafe"), :
                                    ]
                                )[numpy.uintp(2)]
                            )
                        )

                    a_mul(h, l, numpy.array(numpy.float64(2.302585092994046)), x)
                    l = numpy.array(
                        _utils.mul_add_float64(
                            numpy.array(numpy.float64(-2.1707562233822494e-16)),
                            numpy.array(x),
                            numpy.array(l),
                        )
                    )
                    l = numpy.array(
                        _utils.mul_add_float64(
                            numpy.array((numpy.float64(2.650949055239199)) * (x)),
                            numpy.array(x),
                            numpy.array(l),
                        )
                    )
                    return numpy.array((h) + (l))

    if ((ux) << (numpy.uint64(15))) == (numpy.uint64(0)):
        i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        i = numpy.array((numpy.floor(x)).astype(numpy.int32, casting="unsafe"))
        if (
            ((x) == ((i).astype(numpy.float64, casting="safe")))
            and ((numpy.int32(1)) <= (i))
        ) and ((i) <= (numpy.int32(15))):
            return numpy.array((lut_0_1_2)[(i).astype(numpy.uintp, casting="unsafe")])

    err: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    h_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    l_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    err = numpy.array(
        exp10m1_fast(
            h_0,
            l_0,
            x,
            numpy.array(
                ((ax) <= (numpy.uint64(4589168020290535424))).astype(
                    numpy.int32, casting="safe"
                )
            ),
        )
    )
    left: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    left = numpy.array((h_0) + ((l_0) - (err)))
    right: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    right = numpy.array((h_0) + ((l_0) + (err)))
    if (left) == (right):
        return numpy.array(left)

    return numpy.array(exp10m1_accurate(x))


exp10m1_vectorised = numpy.vectorize(
    exp10m1_scalar, otypes=[numpy.dtype(numpy.float64)], signature="()->()"
)
