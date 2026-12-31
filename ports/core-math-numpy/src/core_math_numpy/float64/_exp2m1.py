# Correctly-rounded exp2m1 function for binary64 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary64/exp2m1/exp2m1.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["exp2m1"]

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
        tuple[typing.Literal[59], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(-0.12278409237595427),
                numpy.float64(-0.08158640209756125),
                numpy.float64(-1.9316624209121148e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.10038038917415064),
                numpy.float64(-0.06721298481552045),
                numpy.float64(-8.5099522220368e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.044870511267564674),
                numpy.float64(-0.030623180795555503),
                numpy.float64(-2.88322087026596e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.004777485592554721),
                numpy.float64(-0.003306023697638213),
                numpy.float64(-2.1684043449710086e-19),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.002963679682293283),
                numpy.float64(-0.0020521576551170684),
                numpy.float64(-2.1684043449710086e-19),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0020172549508062966),
                numpy.float64(-0.0013972774791501917),
                numpy.float64(-1.0842021724855043e-19),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0017078509440462278),
                numpy.float64(-0.001183091661259104),
                numpy.float64(1.0845443442462133e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.0005116368358408819),
                numpy.float64(-0.00035457675303318805),
                numpy.float64(9.234219519312202e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-7.545337463355651e-5),
                numpy.float64(-5.2298926254455155e-5),
                numpy.float64(6.9219315866129096e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.7878404784198557e-5),
                numpy.float64(-2.625496481265408e-5),
                numpy.float64(9.754132400515731e-38),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-9.399783560693283e-6),
                numpy.float64(-6.5154122475777e-6),
                numpy.float64(-5.439963814805675e-38),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.650832172979455e-6),
                numpy.float64(-3.916850717638336e-6),
                numpy.float64(4.235164736271501e-22),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.044811089940802e-6),
                numpy.float64(-2.1104999952218727e-6),
                numpy.float64(2.1175823681357506e-22),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.3982937350444826e-6),
                numpy.float64(-1.662369158863522e-6),
                numpy.float64(-1.0587911840678753e-22),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.0099616299378509e-6),
                numpy.float64(-7.000518112287646e-7),
                numpy.float64(7.72686093667396e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.0027057201916185e-6),
                numpy.float64(-6.950224013539687e-7),
                numpy.float64(8.169896224786663e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.799943925980855e-7),
                numpy.float64(-1.2476259796310927e-7),
                numpy.float64(-1.3234889800848441e-23),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.26150797255502e-7),
                numpy.float64(-8.744106562007029e-8),
                numpy.float64(-1.8231073397823436e-39),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-9.362744406199928e-8),
                numpy.float64(-6.489759676875967e-8),
                numpy.float64(1.6970126136299796e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.2947124197232864e-9),
                numpy.float64(-1.5905734426621239e-9),
                numpy.float64(5.913065932532891e-42),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.7479662015776751e-9),
                numpy.float64(-1.2115978436036578e-9),
                numpy.float64(-1.0339757656912845e-25),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.005320249507885e-10),
                numpy.float64(-6.968348964819323e-11),
                numpy.float64(3.532779497252999e-43),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.281545939454397e-11),
                numpy.float64(-3.660888676863632e-11),
                numpy.float64(-1.4622604822287468e-43),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.090413106879984e-11),
                numpy.float64(-3.528405492857004e-11),
                numpy.float64(-3.231174267785264e-27),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-6.491833564702144e-13),
                numpy.float64(-4.499796132036698e-13),
                numpy.float64(-2.5243548967072375e-29),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.712109138435508e-13),
                numpy.float64(-2.573037983237049e-13),
                numpy.float64(8.9947960050721e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-7.971326932106605e-14),
                numpy.float64(-5.525302788311099e-14),
                numpy.float64(-3.155443620884047e-30),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-7.09097883252254e-14),
                numpy.float64(-4.9150919851731304e-14),
                numpy.float64(-4.826489467987332e-47),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.270032560375819e-14),
                numpy.float64(-3.652908210683542e-14),
                numpy.float64(-4.185674174915627e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-7.50338065435211e-15),
                numpy.float64(-5.2009471452321885e-15),
                numpy.float64(-3.1451450496577893e-47),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.4670155695310487e-15),
                numpy.float64(-1.0168577058579883e-15),
                numpy.float64(-8.331716821305256e-48),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.0237965477254078e-15),
                numpy.float64(-7.096416905228716e-16),
                numpy.float64(1.3698447562149587e-48),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.209619764979153e-16),
                numpy.float64(-3.6110332518846645e-16),
                numpy.float64(-1.724227188272615e-48),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.431177824170555e-16),
                numpy.float64(3.764605595943519e-16),
                numpy.float64(-2.599514657450709e-49),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.754661934429896e-16),
                numpy.float64(3.988827694925724e-16),
                numpy.float64(-3.137048468313579e-48),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0332934283789047e-15),
                numpy.float64(7.162244265719578e-16),
                numpy.float64(-5.911256329814553e-49),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.628694478899465e-15),
                numpy.float64(1.128924986042714e-15),
                numpy.float64(-9.160131595271457e-48),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.4879997433782045e-15),
                numpy.float64(2.417697187916418e-15),
                numpy.float64(1.9721522630525293e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.2517717913690074e-14),
                numpy.float64(8.676620878919033e-15),
                numpy.float64(-4.417297514296508e-47),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.521976864389819e-12),
                numpy.float64(1.0549539724298258e-12),
                numpy.float64(-1.4774042685348398e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.054327681144706e-12),
                numpy.float64(4.8896873429433844e-12),
                numpy.float64(-2.690753644081643e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.35564417154007e-12),
                numpy.float64(5.098544018718192e-12),
                numpy.float64(-4.03896783473158e-28),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.6449718530381023e-11),
                numpy.float64(1.1402076020403297e-11),
                numpy.float64(-3.604636283115757e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.7132578624936076e-11),
                numpy.float64(1.1875398569666537e-11),
                numpy.float64(8.07793566946316e-28),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.9499228111234884e-11),
                numpy.float64(3.4310250405784647e-11),
                numpy.float64(-3.231174267785264e-27),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.225006444518273e-11),
                numpy.float64(5.007992846670676e-11),
                numpy.float64(4.669061481826341e-43),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.0078648793383584e-10),
                numpy.float64(1.3917458801555659e-10),
                numpy.float64(-1.2924697071141056e-26),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.418333740990071e-8),
                numpy.float64(9.831140384928735e-9),
                numpy.float64(-4.99759669826509e-41),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.8217479246444796e-8),
                numpy.float64(1.9558866373456605e-8),
                numpy.float64(-1.1519305354074444e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.3238547648287946e-7),
                numpy.float64(9.176262398138216e-8),
                numpy.float64(6.617444900424221e-24),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.9283501565567025e-7),
                numpy.float64(2.029777860709433e-7),
                numpy.float64(1.3234889800848443e-23),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.0484671563110977e-7),
                numpy.float64(2.1130366376727915e-7),
                numpy.float64(1.3234889800848441e-23),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.6115998741058626e-5),
                numpy.float64(1.8102394741242213e-5),
                numpy.float64(1.3166393149136769e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0001234400030369351),
                numpy.float64(8.556575061339192e-5),
                numpy.float64(-4.676430733617873e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0002027927077448631),
                numpy.float64(0.00014057507336120726),
                numpy.float64(-1.3552527156068804e-20),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.00022734989526060226),
                numpy.float64(0.00015759935637441),
                numpy.float64(9.231549821628936e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0030514476928963957),
                numpy.float64(0.0021173407718394384),
                numpy.float64(1.7054967754271135e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.022128796799082185),
                numpy.float64(0.015456751864736393),
                numpy.float64(1.343601697767561e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.11441890823353033),
                numpy.float64(0.08253893037722897),
                numpy.float64(-5.258700447901321e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        59,
        3,
    ),
    dtype=numpy.float64,
)
lut_0: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[93], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(-1.8520870847455853),
                numpy.float64(-0.7230086334424767),
                numpy.float64(-2.763207800340289e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.61858796079535),
                numpy.float64(-0.6743459578520525),
                numpy.float64(1.1941720287229393e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.9474027387296536),
                numpy.float64(-0.4814348131379837),
                numpy.float64(2.2198146036763223e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.9042110819962906),
                numpy.float64(-0.46567518765304955),
                numpy.float64(2.3650526540710913e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.8520870847455853),
                numpy.float64(-0.44601726688495336),
                numpy.float64(-5.526415600680578e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.808367782247107),
                numpy.float64(-0.4289724655984942),
                numpy.float64(2.3226473648247815e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.7285352295947867),
                numpy.float64(-0.39648364606762826),
                numpy.float64(1.1504412166628595e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.61858796079535),
                numpy.float64(-0.34869191570410507),
                numpy.float64(2.3883440574458786e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.5942709405182012),
                numpy.float64(-0.3376208990512553),
                numpy.float64(2.2070625490270187e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.47095680395564515),
                numpy.float64(-0.278514054725795),
                numpy.float64(1.564001278124733e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.4557538400279928),
                numpy.float64(-0.2708709134882273),
                numpy.float64(1.2745097218201565e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.41105730737700524),
                numpy.float64(-0.24792799903904633),
                numpy.float64(4.299807490032733e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.382964523377998),
                numpy.float64(-0.2331398129041458),
                numpy.float64(1.3877787807814444e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.36504995353993586),
                numpy.float64(-0.22355800988894428),
                numpy.float64(-3.6798521217039216e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.35688257177933275),
                numpy.float64(-0.21914995265826914),
                numpy.float64(3.6887354133403357e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.3547058369349735),
                numpy.float64(-0.2179709187269862),
                numpy.float64(1.711291915993198e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.35169525198408874),
                numpy.float64(-0.21633729336254967),
                numpy.float64(1.6053630964954237e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.34154895264687657),
                numpy.float64(-0.21080646250876608),
                numpy.float64(3.040426026215861e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.3379506223107506),
                numpy.float64(-0.20883562088108298),
                numpy.float64(5.134736273492817e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.3320554611234142),
                numpy.float64(-0.2055961395371323),
                numpy.float64(4.788941028761817e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.2985944140751486),
                numpy.float64(-0.18695585844053372),
                numpy.float64(-9.059659809176579e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.28636861270915265),
                numpy.float64(-0.18003661855896874),
                numpy.float64(5.973237530964472e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.2678571976328644),
                numpy.float64(-0.16944776937795356),
                numpy.float64(2.6657086124455654e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.2647725161934817),
                numpy.float64(-0.1676700340464701),
                numpy.float64(7.785729424020513e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.24972527598613406),
                numpy.float64(-0.15894344249261497),
                numpy.float64(5.316368098731497e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.24928514095356566),
                numpy.float64(-0.15868681519627215),
                numpy.float64(-2.5355337784844736e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.24045294541051004),
                numpy.float64(-0.15352048823462403),
                numpy.float64(1.4769477613824572e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.22876988070583898),
                numpy.float64(-0.1466377958906263),
                numpy.float64(-2.5337750868351288e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.20706585793531793),
                numpy.float64(-0.13370269031823692),
                numpy.float64(1.7705341265753075e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.19687139849015434),
                numpy.float64(-0.12755952854887723),
                numpy.float64(5.779443747360864e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.19376966383928576),
                numpy.float64(-0.1256817998335444),
                numpy.float64(6.034783190399815e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.18188424020216856),
                numpy.float64(-0.11844911054121303),
                numpy.float64(-2.2916716917839982e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.17416552564054666),
                numpy.float64(-0.11371999276212698),
                numpy.float64(6.957734905027512e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.1658083487741203),
                numpy.float64(-0.10857109231746977),
                numpy.float64(-1.0224161085392742e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.16390986076595385),
                numpy.float64(-0.10739726066792046),
                numpy.float64(3.1531242052051983e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.16219315086590466),
                numpy.float64(-0.10633449135885097),
                numpy.float64(-5.25870290638843e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.15801179805422155),
                numpy.float64(-0.10374062987970402),
                numpy.float64(-2.891082980488416e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.15701201244795443),
                numpy.float64(-0.10311930815147323),
                numpy.float64(5.322457926713573e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.1524686626423359),
                numpy.float64(-0.10029039032065237),
                numpy.float64(3.6075463958728867e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.14856337056759403),
                numpy.float64(-0.09785162911505503),
                numpy.float64(9.591341377086037e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.14230054931343158),
                numpy.float64(-0.09392683900450187),
                numpy.float64(4.7398980921873797e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.12829765408101035),
                numpy.float64(-0.08508961390664284),
                numpy.float64(6.938893903907206e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.1280929859094549),
                numpy.float64(-0.08495981078573304),
                numpy.float64(3.7714089123867956e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.12501320266431476),
                numpy.float64(-0.0830043486181446),
                numpy.float64(-8.854544022105633e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.12833917203434814),
                numpy.float64(0.0930346771299503),
                numpy.float64(6.9388939039072245e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.12870625393996366),
                numpy.float64(0.09331282621232331),
                numpy.float64(-1.0473037500343054e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.13192655555247917),
                numpy.float64(0.09575598248852821),
                numpy.float64(-1.2891693602927795e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.13335424047101746),
                numpy.float64(0.09684087469417542),
                numpy.float64(3.707116206081038e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.13591787505035263),
                numpy.float64(0.09879166743548264),
                numpy.float64(6.938893903907223e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.13680944368136638),
                numpy.float64(0.09947091767399172),
                numpy.float64(-4.16862566600075e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.13795472197301234),
                numpy.float64(0.10034407525522866),
                numpy.float64(8.941642349613568e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.13852252895512573),
                numpy.float64(0.10077722709688569),
                numpy.float64(5.576541336266701e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.14631957712702348),
                numpy.float64(0.1067424848789264),
                numpy.float64(1.7372098729822643e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.1473361998443215),
                numpy.float64(0.1075226470331841),
                numpy.float64(8.328178421239903e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.14791291525441475),
                numpy.float64(0.10796546623009329),
                numpy.float64(-1.1052831201361156e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.15906578131639196),
                numpy.float64(0.1165638718178263),
                numpy.float64(-5.838779669065298e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.16415243398235257),
                numpy.float64(0.12050759985968686),
                numpy.float64(-1.6958964973411552e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.16813419521156844),
                numpy.float64(0.1236044125191935),
                numpy.float64(7.779593962881657e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.17149492916832731),
                numpy.float64(0.12622488118054445),
                numpy.float64(2.939012239892907e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.1763219145563831),
                numpy.float64(0.12999932790042631),
                numpy.float64(7.907818081884413e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.1778592311907721),
                numpy.float64(0.13120408191572352),
                numpy.float64(5.084171618346085e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.17939237457430027),
                numpy.float64(0.13240684469304312),
                numpy.float64(2.5317595767410884e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.18468229582695816),
                numpy.float64(0.1365666557945317),
                numpy.float64(4.2386142573374313e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.18613422030675938),
                numpy.float64(0.1377110692466338),
                numpy.float64(-1.6763434553287518e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.19163221775289296),
                numpy.float64(0.14205506880301155),
                numpy.float64(4.645294729649563e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.19525848271281604),
                numpy.float64(0.14492927526711916),
                numpy.float64(9.277933914417966e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.19649005786728485),
                numpy.float64(0.14590707614743637),
                numpy.float64(2.6306572220810313e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.20332096113952025),
                numpy.float64(0.15134560650410936),
                numpy.float64(-1.6644777578435404e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.21096706717947697),
                numpy.float64(0.15746379492488025),
                numpy.float64(1.1875083421952802e-31),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.21529875541619667),
                numpy.float64(0.16094429955046682),
                numpy.float64(-4.6783636664734545e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.2205523818433618),
                numpy.float64(0.1651796272822403),
                numpy.float64(2.7212826381880124e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.2293328410314304),
                numpy.float64(0.17229270957700035),
                numpy.float64(-2.0473300519756756e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.23892817296061505),
                numpy.float64(0.18011558780124676),
                numpy.float64(-1.2842322230658052e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.27169886789535),
                numpy.float64(0.20722858172968722),
                numpy.float64(-1.9007883997805824e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.2912296911110705),
                numpy.float64(0.223682847859329),
                numpy.float64(-3.691542481817897e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.38141203920465006),
                numpy.float64(0.30261616859178986),
                numpy.float64(4.776688114891757e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.40847378373504),
                numpy.float64(0.3272809505659345),
                numpy.float64(2.7755575615628883e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4297210029004063),
                numpy.float64(0.3469730658722428),
                numpy.float64(2.7755575615628877e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.43275556944523513),
                numpy.float64(0.3498092724902501),
                numpy.float64(-2.0030894781073616e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.43877072478005513),
                numpy.float64(0.355448899747718),
                numpy.float64(5.488614037509684e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4924437140826445),
                numpy.float64(0.406825815555895),
                numpy.float64(1.6502994399494628e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5442461599720072),
                numpy.float64(0.45825817302354543),
                numpy.float64(2.549019443640313e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.5593207134779832),
                numpy.float64(0.4735752276028194),
                numpy.float64(2.7755575615628907e-17),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.6452941630650265),
                numpy.float64(0.5640581625460276),
                numpy.float64(3.422583831986396e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.9238795075428708),
                numpy.float64(0.8972101705544034),
                numpy.float64(8.767180286164308e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.1479129152544147),
                numpy.float64(1.2159309324601866),
                numpy.float64(-2.2105662402722312e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.38141203920465),
                numpy.float64(1.6052323371835797),
                numpy.float64(9.553376229783514e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.5442461599720072),
                numpy.float64(1.9165163460470909),
                numpy.float64(5.098038887280626e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.1479129152544147),
                numpy.float64(3.431861864920373),
                numpy.float64(-4.4211324805444623e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.1479129152544147),
                numpy.float64(7.863723729840746),
                numpy.float64(-8.842264961088925e-32),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(63.99181975023878),
                numpy.float64(1.8342444849310329e19),
                numpy.float64(-3.114343049443412e-13),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(86.10486930786558),
                numpy.float64(8.320481022601906e25),
                numpy.float64(-1.0229032938995225e-6),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(91.80058931319718),
                numpy.float64(4.312518815424032e27),
                numpy.float64(4.080046394684792e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        93,
        3,
    ),
    dtype=numpy.float64,
)
lut_0_1: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[56], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(-2.262767013158205e-17),
                numpy.float64(-1.5684305754346584e-17),
                numpy.float64(-4.1785069391435774e-49),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.6855803487720835e-18),
                numpy.float64(-1.8615024469185643e-18),
                numpy.float64(-1.9807932847017678e-51),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.8354753228597977e-18),
                numpy.float64(-1.2722545450276241e-18),
                numpy.float64(-1.518080430225718e-50),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.5002771839238629e-18),
                numpy.float64(-1.03991290009524e-18),
                numpy.float64(-1.717242092349922e-50),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.413164030043231e-19),
                numpy.float64(-3.0589722047730316e-19),
                numpy.float64(-1.802353761422662e-51),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.3060394972896027e-19),
                numpy.float64(-1.5984247758061618e-19),
                numpy.float64(-1.2941724738834814e-51),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.269977853139467e-20),
                numpy.float64(-3.6528702905169746e-20),
                numpy.float64(-3.0092655381050557e-36),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.0053881509886925e-20),
                numpy.float64(-3.46947068446597e-20),
                numpy.float64(-3.23355254956086e-52),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.324387025820057e-20),
                numpy.float64(-2.99743667459718e-20),
                numpy.float64(-7.378248317147908e-52),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.1986887214201721e-21),
                numpy.float64(-8.30867707621398e-22),
                numpy.float64(-5.584849032202481e-54),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-8.600306688299149e-22),
                numpy.float64(-5.9612783329453955e-22),
                numpy.float64(-5.103127752488689e-54),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.017986952877573e-22),
                numpy.float64(-7.056147862338997e-23),
                numpy.float64(-6.468488338511652e-55),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-8.923428779427285e-23),
                numpy.float64(-6.185249499387497e-23),
                numpy.float64(-9.457913368411745e-55),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.594956899589215e-23),
                numpy.float64(-3.8781286003046776e-23),
                numpy.float64(-4.524483703842581e-55),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.7749818510074446e-23),
                numpy.float64(-1.2303236655708832e-23),
                numpy.float64(-7.265967512085205e-56),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.559715723592268e-24),
                numpy.float64(-1.0811125562829957e-24),
                numpy.float64(9.18354961579912e-41),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.14009818242425e-25),
                numpy.float64(-2.869697382388723e-25),
                numpy.float64(-4.0024174153269516e-57),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.780333498260417e-26),
                numpy.float64(-4.006621867015414e-26),
                numpy.float64(2.8698592549372254e-42),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.69444879439728e-26),
                numpy.float64(-3.9470911266794545e-26),
                numpy.float64(-5.875051171002315e-58),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.0756824067283217e-26),
                numpy.float64(-1.4387534079616178e-26),
                numpy.float64(-4.644553903915923e-59),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.0930736886723495e-26),
                numpy.float64(-7.576609454474985e-27),
                numpy.float64(-4.278609918927945e-59),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-8.019753788883795e-27),
                numpy.float64(-5.5588697275497414e-27),
                numpy.float64(-5.554488194671163e-59),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.1649061977687595e-27),
                numpy.float64(-8.074514466002217e-28),
                numpy.float64(-1.564217772767659e-59),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-6.247218232472215e-28),
                numpy.float64(-4.330241704180801e-28),
                numpy.float64(-4.143962336162295e-60),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.4114946202706385e-28),
                numpy.float64(-3.750962238655905e-28),
                numpy.float64(-1.6837415951476209e-60),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.218034404760911e-28),
                numpy.float64(-3.616865835724818e-28),
                numpy.float64(-4.011811853979363e-60),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-9.13383534910497e-29),
                numpy.float64(-6.331092219930874e-29),
                numpy.float64(-1.0157799844682674e-60),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.287329241767113e-29),
                numpy.float64(-3.6648973566230273e-29),
                numpy.float64(-2.977759236690236e-45),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.8175943447633545e-29),
                numpy.float64(-2.646154756594311e-29),
                numpy.float64(-2.1238032858714834e-61),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.1944887028402765e-29),
                numpy.float64(-8.27956476584444e-30),
                numpy.float64(-2.385958409742666e-61),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-7.201291326819999e-30),
                numpy.float64(-4.99155477957607e-30),
                numpy.float64(-1.3041193351259068e-61),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.5781610553483565e-30),
                numpy.float64(-3.8664866082240024e-30),
                numpy.float64(-9.46202546689493e-62),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.517799437800763e-30),
                numpy.float64(-2.4383527620869597e-30),
                numpy.float64(-4.070639680114791e-62),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.595222272244775e-32),
                numpy.float64(5.264606903732568e-32),
                numpy.float64(-5.815936009160618e-48),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0409180305795279e-30),
                numpy.float64(7.215093980902107e-31),
                numpy.float64(6.91638918065852e-64),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.3037145705505905e-29),
                numpy.float64(9.036660788320616e-30),
                numpy.float64(7.006492321624087e-46),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.964696114550766e-28),
                numpy.float64(5.5207066558176145e-28),
                numpy.float64(1.325369162348312e-60),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.247474104799572e-27),
                numpy.float64(8.646831585633652e-28),
                numpy.float64(-8.968310171678828e-44),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.1052008435101166e-27),
                numpy.float64(2.8455083903113464e-27),
                numpy.float64(1.7936620343357657e-43),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.7476239573459837e-26),
                numpy.float64(1.904507799273328e-26),
                numpy.float64(6.304227832951461e-59),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.6556670651656494e-25),
                numpy.float64(1.1476209581655292e-25),
                numpy.float64(3.137500384243271e-58),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.1910021879469015e-24),
                numpy.float64(1.5186869891760661e-24),
                numpy.float64(1.3280903945053413e-56),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.5625693571160565e-24),
                numpy.float64(3.1625320859941966e-24),
                numpy.float64(1.836709923159824e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(6.090917798936215e-24),
                numpy.float64(4.221902499355025e-24),
                numpy.float64(3.673419846319648e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.58687456030994e-19),
                numpy.float64(1.7930848079410832e-19),
                numpy.float64(-1.2037062152420223e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.16825821377888e-19),
                numpy.float64(2.1960692481667193e-19),
                numpy.float64(-2.4074124304840445e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.1900133436050536e-18),
                numpy.float64(8.248543939485563e-19),
                numpy.float64(3.412564550372343e-51),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.3908811405004106e-18),
                numpy.float64(9.640853410318608e-19),
                numpy.float64(-9.629649721936178e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.517454441530675e-18),
                numpy.float64(1.744966448335099e-18),
                numpy.float64(1.4408231896947874e-50),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.1568281609151345e-17),
                numpy.float64(1.4949993586906175e-17),
                numpy.float64(5.183869721948792e-50),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.200724667528236e-17),
                numpy.float64(2.218573279045865e-17),
                numpy.float64(-1.5407439555097885e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.914598812628011e-17),
                numpy.float64(2.7133931299964158e-17),
                numpy.float64(-1.5407439555097885e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(5.2802421014864327e-17),
                numpy.float64(3.6599849253192415e-17),
                numpy.float64(4.067098334452397e-49),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.421326764989463e-16),
                numpy.float64(9.851886398068343e-17),
                numpy.float64(1.6756415370850406e-48),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.077773574780353e-16),
                numpy.float64(2.826497256320851e-16),
                numpy.float64(-2.4685886693084047e-48),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.492082870260096e-16),
                numpy.float64(3.113674576362413e-16),
                numpy.float64(8.490719269883319e-48),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        56,
        3,
    ),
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
    k: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    k = numpy.array(numpy.rint((x) * (numpy.float64(4096.0))))
    yh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    yl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    yh = numpy.array(
        _utils.mul_add_float64(
            numpy.array(-(k)),
            numpy.array(numpy.float64(0.000244140625)),
            numpy.array(x),
        )
    )
    s_mul(
        yh,
        yl,
        yh,
        numpy.array(numpy.float64(0.6931471805599453)),
        numpy.array(numpy.float64(2.3190468138462996e-17)),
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


def exp2m1_fast_tiny(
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
    c8: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c8 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(1.0179912590809149e-7)),
            numpy.array(x),
            numpy.array(numpy.float64(1.321548690146947e-6)),
        )
    )
    c6: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c6 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(1.525273353654919e-5)),
            numpy.array(x),
            numpy.array(numpy.float64(0.00015403530393357304)),
        )
    )
    c4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c4 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(0.0013333558146444934)),
            numpy.array(x),
            numpy.array(numpy.float64(0.009618129107628479)),
        )
    )
    c8 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(7.055252991927373e-9)),
            numpy.array(x2),
            numpy.array(c8),
        )
    )
    c4 = numpy.array(
        _utils.mul_add_float64(numpy.array(c6), numpy.array(x2), numpy.array(c4))
    )
    c4 = numpy.array(
        _utils.mul_add_float64(numpy.array(c8), numpy.array(x4), numpy.array(c4))
    )
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    a_mul(h, l, c4, x)
    fast_two_sum(h, t, numpy.array(numpy.float64(0.055504108664821576)), numpy.array(h))
    l[()] = (l) + (t)
    s_mul(h, l, x, numpy.array(h), numpy.array(l))
    fast_two_sum(h, t, numpy.array(numpy.float64(0.24022650695910072)), numpy.array(h))
    l[()] = (l) + ((t) + (numpy.float64(-9.496310139986098e-18)))
    s_mul(h, l, x, numpy.array(h), numpy.array(l))
    fast_two_sum(h, t, numpy.array(numpy.float64(0.6931471805599453)), numpy.array(h))
    l[()] = (l) + ((t) + (numpy.float64(2.3192061105416476e-17)))
    s_mul(h, l, x, numpy.array(h), numpy.array(l))
    return numpy.array((numpy.float64(1.768181277393352e-20)) * (h))


def exp2m1_fast(
    h: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
    x: _utils.Scalar[numpy.float64],
    tiny: _utils.Scalar[numpy.int32],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    tiny = numpy.array(tiny, copy=True)
    if (tiny) != (numpy.int32(0)):
        return numpy.array(exp2m1_fast_tiny(h, l, x))

    s_mul(
        h,
        l,
        x,
        numpy.array(numpy.float64(0.6931471805599453)),
        numpy.array(numpy.float64(2.3190468138462996e-17)),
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
    return numpy.array((numpy.float64(5.327043144841498e-22)) * (h))


def exp2m1_accurate_tiny(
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
    b = numpy.array(numpy.int32(59))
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
    c13: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c13 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(6.779360276982027e-14)),
            numpy.array(x),
            numpy.array(numpy.float64(1.3691496662690397e-12)),
        )
    )
    c11: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c11 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(2.56784358907723e-11)),
            numpy.array(x),
            numpy.array(numpy.float64(4.4455382716893877e-10)),
        )
    )
    c13 = numpy.array(
        _utils.mul_add_float64(
            numpy.array(numpy.float64(3.1191452583847997e-15)),
            numpy.array(x2),
            numpy.array(c13),
        )
    )
    fast_two_sum(
        h,
        l,
        numpy.array(numpy.float64(1.0178086009239721e-7)),
        numpy.array(
            (((numpy.float64(7.054911620801671e-9)) * (x)) + ((c11) * (x2)))
            + ((c13) * (x4))
        ),
    )
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(1.321548679014431e-6)), h)
    l = numpy.array((l) + (t))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(1.5252733804059841e-5)), h)
    l = numpy.array((l) + ((t) + (numpy.float64(-8.040883904075278e-22))))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(0.0001540353039338161)), h)
    l = numpy.array((l) + ((t) + (numpy.float64(1.1783588001919348e-20))))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(0.0013333558146428443)), h)
    l = numpy.array((l) + ((t) + (numpy.float64(1.3928063887458134e-20))))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(0.009618129107628477)), h)
    l = numpy.array((l) + ((t) + (numpy.float64(2.8324606793531896e-19))))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(0.05550410866482158)), h)
    l = numpy.array((l) + ((t) + (numpy.float64(-3.165822290397403e-18))))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(0.24022650695910072)), h)
    l = numpy.array((l) + ((t) + (numpy.float64(-9.493931253182943e-18))))
    s_mul(h, l, x, h, l)
    fast_two_sum(h, t, numpy.array(numpy.float64(0.6931471805599453)), h)
    l = numpy.array((l) + ((t) + (numpy.float64(2.3190468138463e-17))))
    s_mul(h, l, x, h, l)
    return numpy.array((h) + (l))


def exp2m1_accurate(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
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
    if (ax) <= (numpy.uint64(4593671619917905920)):
        return numpy.array(exp2m1_accurate_tiny(x))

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
    b = numpy.array(numpy.int32(93))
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
def exp2m1(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]]:
    """Correctly-rounded exp2m1 function for binary64 value."""
    return exp2m1_vectorised(x)  # type: ignore[return-value]


def exp2m1_scalar(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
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
    if (ux) >= (numpy.uint64(13856168678535462912)):
        if ((ux) >> (numpy.uint64(52))) == (numpy.uint64(4095)):
            return numpy.array(
                ((x) + (x))
                if ((ux) > (numpy.uint64(18442240474082181120)))
                else (numpy.float64(-1.0))
            )

        return numpy.array(numpy.float64(-1.0))
    else:
        if (ax) >= (numpy.uint64(4652218415073722368)):
            if ((ux) >> (numpy.uint64(52))) == (numpy.uint64(2047)):
                return numpy.array((x) + (x))

            return numpy.array(
                (numpy.float64(1.7976931348623157e308))
                + ((x) * (numpy.float64(1.9490628022799996e289)))
            )
        else:
            if (ax) <= (numpy.uint64(4377589537808310861)):
                h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                    (), dtype=numpy.float64
                )
                if (ax) <= (numpy.uint64(4138808057553485824)):
                    if (x) == (numpy.float64(0.0)):
                        return numpy.array(x)

                    x = numpy.array((x) * (numpy.float64(8.112963841460668e31)))
                    a_mul(h, l, numpy.array(numpy.float64(0.6931471805599453)), x)
                    l = numpy.array(
                        _utils.mul_add_float64(
                            numpy.array(numpy.float64(2.3190468138462996e-17)),
                            numpy.array(x),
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
                    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = (
                        numpy.zeros((), dtype=numpy.float64)
                    )
                    res = numpy.array(
                        _utils.mul_add_float64(
                            numpy.array(h),
                            numpy.array(numpy.float64(1.232595164407831e-32)),
                            numpy.array(h2),
                        )
                    )
                    return numpy.array(res)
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
                    b = numpy.array(numpy.int32(56))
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

                    a_mul(h, l, numpy.array(numpy.float64(0.6931471805599453)), x)
                    l = numpy.array(
                        _utils.mul_add_float64(
                            numpy.array(numpy.float64(2.3190468138462996e-17)),
                            numpy.array(x),
                            numpy.array(l),
                        )
                    )
                    l = numpy.array(
                        (l) + (((numpy.float64(0.24022650695910072)) * (x)) * (x))
                    )
                    return numpy.array((h) + (l))

    if ((ux) << (numpy.uint64(17))) == (numpy.uint64(0)):
        i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        i = numpy.array((numpy.floor(x)).astype(numpy.int32, casting="unsafe"))
        if (
            ((x) == ((i).astype(numpy.float64, casting="safe")))
            and ((numpy.int32(-53)) <= (i))
        ) and ((i) <= (numpy.int32(53))):
            return numpy.array(
                (
                    (
                        (
                            (numpy.uint64(1))
                            << ((i).astype(numpy.uint64, casting="unsafe"))
                        )
                        - (numpy.uint64(1))
                    ).astype(numpy.float64, casting="unsafe")
                )
                if ((i) >= (numpy.int32(0)))
                else ((numpy.float64(-1.0)) + (numpy.ldexp(numpy.float64(1.0), i)))
            )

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
        exp2m1_fast(
            h_0,
            l_0,
            x,
            numpy.array(
                ((ax) <= (numpy.uint64(4593671619917905920))).astype(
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

    return numpy.array(exp2m1_accurate(x))


exp2m1_vectorised = numpy.vectorize(
    exp2m1_scalar, otypes=[numpy.dtype(numpy.float64)], signature="()->()"
)
