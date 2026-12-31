# Correctly-rounded binary64 arcsine function.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/7f0987882e2412620af1da1f9dc9b909fdc88aed/src/binary64/asin/asin.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["asin"]

import typing

import numpy

from .. import _utils

lut: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[33], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(-6.79610372051828e-19), numpy.float64(0.049067674327418015)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.634582362244256e-18), numpy.float64(0.0980171403295606)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.726947147046568e-18), numpy.float64(0.14673047445536175)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-7.991079068461731e-18), numpy.float64(0.19509032201612828)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-8.751431529719663e-18), numpy.float64(0.2429801799032639)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.892797870777425e-17), numpy.float64(0.2902846772544624)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.200094003347509e-19), numpy.float64(0.33688985339222005)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.0050772696461588e-17), numpy.float64(0.3826834323650898)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(9.411189816295473e-18), numpy.float64(0.4275550934302821)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(6.516678136069013e-18), numpy.float64(0.47139673682599764)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.5712707523615624e-17), numpy.float64(0.5141027441932218)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.709410940561677e-17), numpy.float64(0.5555702330196022)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.3438641936579467e-17), numpy.float64(0.5956993044924334)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0420901929280035e-17), numpy.float64(0.6343932841636455)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.048903774929669e-17), numpy.float64(0.6715589548470184)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.833646656726457e-17), numpy.float64(0.7071067811865476)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.4708616952297345e-17), numpy.float64(0.7409511253549591)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.256590703364977e-17), numpy.float64(0.773010453362737)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.306060980481491e-17), numpy.float64(0.8032075314806449)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4073856984728024e-18), numpy.float64(0.8314696123025452)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.818344793633662e-17), numpy.float64(0.8577286100002721)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.9843248405890562e-17), numpy.float64(0.881921264348355)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-6.609754468748431e-18), numpy.float64(0.9039892931234433)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.7645047084336677e-17), numpy.float64(0.9238795325112867)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.789637954769834e-17), numpy.float64(0.9415440651830208)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.05538698618757e-17), numpy.float64(0.9569403357322088)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8365300348428844e-17), numpy.float64(0.970031253194544)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8546939997825006e-17), numpy.float64(0.9807852804032304)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.098730993704711e-17), numpy.float64(0.989176509964781)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.248691367830441e-17), numpy.float64(0.9951847266721969)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.2291693337075465e-17), numpy.float64(0.9987954562051724)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(1.0)], shape=(2,), dtype=numpy.float64
        ),
    ],
    shape=(
        33,
        2,
    ),
    dtype=numpy.float64,
)
lut_0: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[5], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(1.0), numpy.float64(-6.116918166452386e-33)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.16666666666666666), numpy.float64(9.251858539842912e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.075), numpy.float64(2.7755122382264164e-18)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.044642857142857144),
                numpy.float64(-3.892844186564838e-19),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.030381944444440517),
                numpy.float64(1.4675605165000499e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        5,
        2,
    ),
    dtype=numpy.float64,
)
lut_0_1_2: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[29], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(2.149119332890821e-8),
                numpy.float64(2.1491193328908213e-8),
                numpy.float64(-1.6543612251060552e-24),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.7077206862451724e-8),
                numpy.float64(2.7077206862451727e-8),
                numpy.float64(-6.374746099410145e-41),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.5728569292736223e-7),
                numpy.float64(1.5728569292736287e-7),
                numpy.float64(1.3234889800848441e-23),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.952153011168167e-7),
                numpy.float64(2.95215301116821e-7),
                numpy.float64(-4.109769340539622e-40),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.280976477120543e-7),
                numpy.float64(4.2809764771206737e-7),
                numpy.float64(4.272035621321839e-39),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.5975474262748178e-6),
                numpy.float64(1.5975474262754973e-6),
                numpy.float64(1.9876285236124217e-38),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.7881393431759567e-5),
                numpy.float64(1.788139343271248e-5),
                numpy.float64(-2.087620150684472e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.046150971890029e-5),
                numpy.float64(3.046150972361118e-5),
                numpy.float64(-1.6940658945086003e-21),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.297794305487601e-5),
                numpy.float64(7.297794311965344e-5),
                numpy.float64(-6.776263578034402e-21),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.00010763481001671434),
                numpy.float64(0.00010763481022454375),
                numpy.float64(-6.776263578034402e-21),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0033260143335575236),
                numpy.float64(0.003326020465855661),
                numpy.float64(-1.3907958395387223e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.014693647353325203),
                numpy.float64(0.014694176139126642),
                numpy.float64(-2.088670860122526e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.019643316477075002),
                numpy.float64(0.019644579957771267),
                numpy.float64(-9.012863259990004e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.02454281786240139),
                numpy.float64(0.02454528242451394),
                numpy.float64(-3.7663990512802885e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.02515936880750056),
                numpy.float64(0.025162023851425852),
                numpy.float64(8.632495344096942e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.02869829488520104),
                numpy.float64(0.02870223562751182),
                numpy.float64(-2.596947303706955e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.02993389623219942),
                numpy.float64(0.029938368354472628),
                numpy.float64(-3.005337275887711e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.03604596164296301),
                numpy.float64(0.03605377203166768),
                numpy.float64(9.920636807864318e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.04412391368975044),
                numpy.float64(0.04413824386807564),
                numpy.float64(-1.0409160373485304e-34),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.05133124278218131),
                numpy.float64(0.051353811637605475),
                numpy.float64(3.4694469519536138e-18),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.05755380074796938),
                numpy.float64(0.05758562212214113),
                numpy.float64(8.030697779203957e-35),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.06206990721934187),
                numpy.float64(0.06210983232298361),
                numpy.float64(-2.864891108246544e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.07371552337036429),
                numpy.float64(0.07378244857821148),
                numpy.float64(-4.281228767365796e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.0824731502462773),
                numpy.float64(0.08256693217450291),
                numpy.float64(-5.800545266499361e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.22701926203464254),
                numpy.float64(0.22901593474400364),
                numpy.float64(-2.3395611233825316e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.32280770822479904),
                numpy.float64(0.32869451468275884),
                numpy.float64(-5.320031207286819e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.45208132390987693),
                numpy.float64(0.46909734667874736),
                numpy.float64(6.584030156802473e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.4631883863152047),
                numpy.float64(0.48158940553834506),
                numpy.float64(-2.37057545857783e-33),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(0.47810755953933304),
                numpy.float64(0.49849878588087543),
                numpy.float64(8.176045348519162e-37),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        29,
        3,
    ),
    dtype=numpy.float64,
)
lut_0_1_2_3_4: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[2], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(1.5707963267948966), numpy.float64(6.123233995736766e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-1.5707963267948966), numpy.float64(-6.123233995736766e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        2,
        2,
    ),
    dtype=numpy.float64,
)
lut_0_1_2_3: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[33], typing.Literal[8]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(1.0),
                numpy.float64(0.0),
                numpy.float64(0.16666666666666666),
                numpy.float64(0.07500000000000245),
                numpy.float64(0.04464285713908024),
                numpy.float64(0.030381947204790895),
                numpy.float64(0.022371123953315995),
                numpy.float64(0.017545030634765875),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.001306682371262),
                numpy.float64(-1.0272312753221834e-16),
                numpy.float64(0.16784677438667686),
                numpy.float64(0.07605755082168193),
                numpy.float64(0.04560611511468846),
                numpy.float64(0.03127197994665597),
                numpy.float64(0.023204175080719345),
                numpy.float64(0.01813702727720864),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0026226493445232),
                numpy.float64(1.0324808391048493e-17),
                numpy.float64(0.16904358442931514),
                numpy.float64(0.07713800795263458),
                numpy.float64(0.04659770185494099),
                numpy.float64(0.032195230967127425),
                numpy.float64(0.02407353478002872),
                numpy.float64(0.018962819849856524),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0039480328184027),
                numpy.float64(-4.880658832674078e-17),
                numpy.float64(0.17025745995687916),
                numpy.float64(0.07824204769439795),
                numpy.float64(0.04761867877111798),
                numpy.float64(0.033153209921377505),
                numpy.float64(0.02498263659298405),
                numpy.float64(0.019833136635432416),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0052829675705146),
                numpy.float64(-5.363981194877168e-17),
                numpy.float64(0.1714887748961512),
                numpy.float64(0.07937037178898688),
                numpy.float64(0.04867015579810387),
                numpy.float64(0.03414751078016791),
                numpy.float64(0.025933632038683794),
                numpy.float64(0.02075075895904277),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0066275913431422),
                numpy.float64(2.5043560802184795e-18),
                numpy.float64(0.1727379143449484),
                numpy.float64(0.08052370858666096),
                numpy.float64(0.049753294022480216),
                numpy.float64(0.03517981415984476),
                numpy.float64(0.026928807591782303),
                numpy.float64(0.02171866611847143),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0079820449321606),
                numpy.float64(-5.1752227787916015e-17),
                numpy.float64(0.17400527499741067),
                numpy.float64(0.08170281427717771),
                numpy.float64(0.050869308474490754),
                numpy.float64(0.03625189277972148),
                numpy.float64(0.02797059432865489),
                numpy.float64(0.02274005123199257),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.009346472279358),
                numpy.float64(-7.629540267778587e-17),
                numpy.float64(0.17529126558904862),
                numpy.float64(0.08290847418852791),
                numpy.float64(0.05201947109659118),
                numpy.float64(0.03736561731116814),
                numpy.float64(0.02906157834900464),
                numpy.float64(0.02381833849793686),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0107210205683146),
                numpy.float64(2.633607878967623e-17),
                numpy.float64(0.17659630736263912),
                numpy.float64(0.08414150415743897),
                numpy.float64(0.053205113901311565),
                numpy.float64(0.03852296265002882),
                numpy.float64(0.030204512042283655),
                numpy.float64(0.024957202004750934),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.012105840324008),
                numpy.float64(-7.582727232984953e-17),
                numpy.float64(0.1779208345561254),
                numpy.float64(0.08540275197624252),
                numpy.float64(0.054427632332191146),
                numpy.float64(0.03972601464683018),
                numpy.float64(0.031402326275148516),
                numpy.float64(0.02616058624522311),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0135010855163171),
                numpy.float64(-8.705804407322068e-17),
                numpy.float64(0.17926529491375298),
                numpy.float64(0.08669309892103778),
                numpy.float64(0.05568848884267018),
                numpy.float64(0.04097697733236641),
                numpy.float64(0.032658143583756905),
                numpy.float64(0.027432728505230583),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0149069136676179),
                numpy.float64(-5.584635415072094e-17),
                numpy.float64(0.18063015022175238),
                numpy.float64(0.08801346136644568),
                numpy.float64(0.05698921670905097),
                numpy.float64(0.04227818067968124),
                numpy.float64(0.03397529246312682),
                numpy.float64(0.028778183316017197),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.016323485964662),
                numpy.float64(-4.943036930497581e-17),
                numpy.float64(0.18201587686996573),
                numpy.float64(0.08936479249264101),
                numpy.float64(0.05833142409498014),
                numpy.float64(0.043632088947248356),
                numpy.float64(0.03535732285511971),
                numpy.float64(0.030201849179888156),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.01775096737495),
                numpy.float64(7.704611664224385e-17),
                numpy.float64(0.1834229664409061),
                numpy.float64(0.0907480840907769),
                numpy.float64(0.05971679838636836),
                numpy.float64(0.04504130965231789),
                numpy.float64(0.03680802294698516),
                numpy.float64(0.03170899780259637),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0191895267678206),
                numpy.float64(-1.0613869097246791e-16),
                numpy.float64(0.18485192632783798),
                numpy.float64(0.09216436847337668),
                numpy.float64(0.06114711081726455),
                numpy.float64(0.04650860322798978),
                numpy.float64(0.03833143740394233),
                numpy.float64(0.03330530609192075),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.020639337040483),
                numpy.float64(5.046596408196905e-17),
                numpy.float64(0.18630328038357294),
                numpy.float64(0.09361472049676994),
                numpy.float64(0.06262422140895323),
                numpy.float64(0.04803689342264397),
                numpy.float64(0.0399318871721141),
                numpy.float64(0.034996891211373504),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0221005752492498),
                numpy.float64(-2.632985627554085e-17),
                numpy.float64(0.18777756960179107),
                numpy.float64(0.09510025970319369),
                numpy.float64(0.06415008424646194),
                numpy.float64(0.04962927850595579),
                numpy.float64(0.041613991002434146),
                numpy.float64(0.03679034901104606),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.023573422746221),
                numpy.float64(4.986625487259925e-17),
                numpy.float64(0.1892753528328202),
                numpy.float64(0.09662215259076998),
                numpy.float64(0.06572675311876787),
                numpy.float64(0.05128904335191378),
                numpy.float64(0.04338268886209552),
                numpy.float64(0.03869279619479937),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0250580653217043),
                numpy.float64(-7.113659424223031e-17),
                numpy.float64(0.19079720753593998),
                numpy.float64(0.098181615020215),
                numpy.float64(0.06735638755129844),
                numpy.float64(0.05301967247610405),
                numpy.float64(0.045243267417909905),
                numpy.float64(0.040711916624879975),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0265546933526606),
                numpy.float64(-4.741503323356409e-17),
                numpy.float64(0.19234373057042067),
                numpy.float64(0.09977991476783336),
                numpy.float64(0.06904125926185173),
                numpy.float64(0.05482486411210767),
                numpy.float64(0.047201387795830774),
                numpy.float64(0.04285601221223663),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0280635019574904),
                numpy.float64(-6.544150189403774e-17),
                numpy.float64(0.19391553902766198),
                numpy.float64(0.10141837423511331),
                numpy.float64(0.07078375907384295),
                numpy.float64(0.05670854542026126),
                numpy.float64(0.04926311584312992),
                numpy.float64(0.04513405889405559),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0295846911574884),
                numpy.float64(-1.8862205210991434e-17),
                numpy.float64(0.19551327110696476),
                numpy.float64(0.10309837332606804),
                numpy.float64(0.07258640432384057),
                numpy.float64(0.058674888931353975),
                numpy.float64(0.051434955144605846),
                numpy.float64(0.047555768260165374),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.03111846604532),
                numpy.float64(1.0973504492523829e-16),
                numpy.float64(0.19713758703764944),
                numpy.float64(0.10482135250437417),
                numpy.float64(0.07445184680371966),
                numpy.float64(0.060728330338186684),
                numpy.float64(0.05372388307209112),
                numpy.float64(0.0501316554579512),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.032665036960893),
                numpy.float64(5.777325521136841e-17),
                numpy.float64(0.19878917005043129),
                numpy.float64(0.1065888160433455),
                numpy.float64(0.07638288128146625),
                numpy.float64(0.06287358775942568),
                numpy.float64(0.05613739017780643),
                numpy.float64(0.05287311408237694),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.034224619675018),
                numpy.float64(2.3661883234451118e-17),
                numpy.float64(0.20046872740117394),
                numpy.float64(0.10840233548285985),
                numpy.float64(0.07838245464875056),
                numpy.float64(0.06511568261298507),
                numpy.float64(0.05868352327723228),
                numpy.float64(0.05579249884492122),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0357974355812862),
                numpy.float64(-6.5788579651732e-17),
                numpy.float64(0.20217699145037338),
                numpy.float64(0.11026355330853643),
                numpy.float64(0.08045367574789515),
                numpy.float64(0.06745996225042895),
                numpy.float64(0.061370932606649074),
                numpy.float64(0.058903216914174855),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0373837118966067),
                numpy.float64(-6.207970775472474e-18),
                numpy.float64(0.20391472080197204),
                numpy.float64(0.11217418686975172),
                numpy.float64(0.08259982593584134),
                numpy.float64(0.06991212451977759),
                numpy.float64(0.06420892348492202),
                numpy.float64(0.06221982893322902),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.038983681870887),
                numpy.float64(2.310007649575221e-17),
                numpy.float64(0.20568270150537454),
                numpy.float64(0.11413603255449556),
                numpy.float64(0.08482437044822028),
                numpy.float64(0.07247824444183808),
                numpy.float64(0.06720751295915377),
                numpy.float64(0.06575816084678915),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0405975850063638),
                numpy.float64(4.0405187993459635e-17),
                numpy.float64(0.20748174832482794),
                numpy.float64(0.11615097024061834),
                numpy.float64(0.08713097063272394),
                numpy.float64(0.07516480320499243),
                numpy.float64(0.07037749197027102),
                numpy.float64(0.06953542781647264),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.042225667287128),
                numpy.float64(1.0289845986206202e-16),
                numpy.float64(0.20931270608064942),
                numpy.float64(0.11822096804471938),
                numpy.float64(0.08952349712771514),
                numpy.float64(0.07797871970553213),
                numpy.float64(0.07373049363834269),
                numpy.float64(0.07357037166865335),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0438681814194257),
                numpy.float64(2.7122202983822705e-17),
                numpy.float64(0.21117645106712987),
                numpy.float64(0.12034808739179302),
                numpy.float64(0.09200604406949214),
                numpy.float64(0.08092738488543313),
                numpy.float64(0.07727906833947219),
                numpy.float64(0.0778834135085991),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0455253870833516),
                numpy.float64(-7.452575137576243e-17),
                numpy.float64(0.21307389255231884),
                numpy.float64(0.1225344884307988),
                numpy.float64(0.09458294441992197),
                numpy.float64(0.08401869914726391),
                numpy.float64(0.08103676632764859),
                numpy.float64(0.08249682335111362),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.0471975511965979),
                numpy.float64(-1.072081766451091e-16),
                numpy.float64(0.2150059743653076),
                numpy.float64(0.12478243582357847),
                numpy.float64(0.09725878651537391),
                numpy.float64(0.08726111315711081),
                numpy.float64(0.08501822874734656),
                numpy.float64(0.08743490886564396),
            ],
            shape=(8,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        33,
        8,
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


def polydd(
    xh: _utils.Scalar[numpy.float64],
    xl: _utils.Scalar[numpy.float64],
    n: _utils.Scalar[numpy.int32],
    c: numpy.ndarray[tuple[int, typing.Literal[2]], numpy.dtype[numpy.float64]],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    xl = numpy.array(xl, copy=True)
    n = numpy.array(n, copy=True)
    i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    i = numpy.array((n) - (numpy.int32(1)))
    ch: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ch = numpy.array(
        fasttwosum(
            numpy.array(
                ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
            ),
            numpy.array(l),
            l,
        )
    )
    cl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cl = numpy.array(
        (((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]) + (l)
    )
    while True:
        if (i := i - 1) < (numpy.int32(0)):
            break

        ch = numpy.array(muldd(xh, xl, ch, cl, cl))
        ch = numpy.array(
            fastsum(
                numpy.array(
                    ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
                ),
                numpy.array(
                    ((c)[(i).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
                ),
                ch,
                cl,
                cl,
            )
        )

    l[()] = cl
    return numpy.array(ch)


def as_asin_refine(
    x: _utils.Scalar[numpy.float64], phi: _utils.Scalar[numpy.float64]
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    phi = numpy.array(phi, copy=True)
    s2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s2 = numpy.array((x) * (x))
    dx2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dx2 = numpy.array(
        _utils.mul_add_float64(numpy.array(x), numpy.array(x), numpy.array(-(s2)))
    )
    c2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    c2h = numpy.array(
        fasttwosum(numpy.array(numpy.float64(1.0)), numpy.array(-(s2)), c2l)
    )
    c2l = numpy.array((c2l) - (dx2))
    c2h = numpy.array(fasttwosum(c2h, c2l, c2l))
    ch: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ch = numpy.array(numpy.sqrt(c2h))
    cl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    cl = numpy.array(
        (
            (c2l)
            - (
                _utils.mul_add_float64(
                    numpy.array(ch), numpy.array(ch), numpy.array(-(c2h))
                )
            )
        )
        * ((numpy.float64(0.5)) / (ch))
    )
    jf: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    jf = numpy.array(numpy.rint((numpy.abs(phi)) * (numpy.float64(20.371832715762604))))
    j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    j = numpy.array((jf).astype(numpy.int64, casting="unsafe"))
    Ch: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    Ch = numpy.array(
        ((lut)[((numpy.int64(32)) - (j)).astype(numpy.uintp, casting="unsafe"), :])[
            numpy.uintp(1)
        ]
    )
    Cl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    Cl = numpy.array(
        ((lut)[((numpy.int64(32)) - (j)).astype(numpy.uintp, casting="unsafe"), :])[
            numpy.uintp(0)
        ]
    )
    Sh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    Sh = numpy.array(
        ((lut)[(j).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)]
    )
    Sl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    Sl = numpy.array(
        ((lut)[(j).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
    )
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ax = numpy.array(numpy.abs(x))
    dsh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dsh = numpy.array((ax) - (Sh))
    dsl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dsl = numpy.array(-(Sl))
    dch: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dch = numpy.array((ch) - (Ch))
    dcl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dcl = numpy.array((cl) - (Cl))
    Sc: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    Sc = numpy.array(
        (
            _utils.mul_add_float64(
                numpy.array(Sh), numpy.array(dch), numpy.array(numpy.float64(0.09375))
            )
        )
        - (numpy.float64(0.09375))
    )
    dSc: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dSc = numpy.array(
        _utils.mul_add_float64(numpy.array(Sh), numpy.array(dch), numpy.array(-(Sc)))
    )
    Cs: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    Cs = numpy.array(
        (
            _utils.mul_add_float64(
                numpy.array(Ch), numpy.array(dsh), numpy.array(numpy.float64(0.09375))
            )
        )
        - (numpy.float64(0.09375))
    )
    dCs: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dCs = numpy.array(
        _utils.mul_add_float64(numpy.array(Ch), numpy.array(dsh), numpy.array(-(Cs)))
    )
    v: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v = numpy.array((Cs) - (Sc))
    dv: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    dv = numpy.array(
        ((((Ch) * (dsl)) + ((Cl) * (dsh))) - (((Sh) * (dcl)) + ((Sl) * (dch))))
        - ((dSc) - (dCs))
    )
    v = numpy.array(fasttwosum(v, dv, dv))
    sgn: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sgn = numpy.array(numpy.copysign(numpy.float64(1.0), x))
    jt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    jt = numpy.array((jf) * (sgn))
    dv2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    v2 = numpy.array(muldd(v, dv, v, dv, dv2))
    v = numpy.array((v) * (sgn))
    dv = numpy.array((dv) * (sgn))
    fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fl = numpy.array(
        (v2)
        * (
            (numpy.float64(0.022372159104814857))
            + (
                (v2)
                * (
                    (numpy.float64(0.017352737142070387))
                    + ((v2) * (numpy.float64(0.013992707164303743)))
                )
            )
        )
    )
    fh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fh = numpy.array(polydd(v2, dv2, numpy.array(numpy.int32(5)), lut_0, fl))
    fh = numpy.array(muldd(v, dv, fh, fl, fl))
    ph: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ph = numpy.array((jt) * (numpy.float64(0.04908738521234035)))
    pl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    pl = numpy.array((jt) * (numpy.float64(1.684469643174416e-16)))
    ps: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ps = numpy.array((jt) * (numpy.float64(-3.917809439666406e-31)))
    pl = numpy.array(fastsum(fh, fl, pl, ps, ps))
    ph = numpy.array(fasttwosum(ph, pl, pl))
    pl = numpy.array(fasttwosum(pl, ps, ps))
    ph = numpy.array(fasttwosum(ph, pl, pl))
    pl = numpy.array(fasttwosum(pl, ps, ps))
    th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    th = numpy.array(ph)
    tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tl = numpy.array(pl)
    tn: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    tn = numpy.array(
        (
            (((th).view(numpy.uint64)) & (numpy.uint64(9218868437227405312)))
            - (numpy.uint64(238690780250636288))
        ).view(numpy.float64)
    )
    tl = numpy.array(
        (((tl).view(numpy.uint64)) & (numpy.uint64(9223372036854775807))).view(
            numpy.float64
        )
    )
    gap: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    gap = numpy.array(((tn).view(numpy.uint64)) - ((tl).view(numpy.uint64)))
    hard: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    hard = numpy.array(
        (
            ((gap) <= (numpy.uint64(2)))
            or (((gap) >> (numpy.uint64(52))) > (numpy.uint64(47)))
        ).astype(numpy.int32, casting="safe")
    )
    res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    res = numpy.array((ph) + (pl))
    if (hard) != (numpy.int32(0)):
        res = numpy.array(as_asin_database(x, res))

    return numpy.array(res)


def as_asin_database(
    x: _utils.Scalar[numpy.float64], f: _utils.Scalar[numpy.float64]
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    f = numpy.array(f, copy=True)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ax = numpy.array(numpy.abs(x))
    a: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    a = numpy.array(numpy.int32(0))
    b: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
        (), dtype=numpy.int32
    )
    b = numpy.array(numpy.int32(29))
    while True:
        if ((a) + (numpy.int32(1))) >= (b):
            break

        m: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        m = numpy.array(((a) + (b)) // (numpy.int32(2)))
        if (
            ((lut_0_1_2)[(m).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)]
        ) <= (ax):
            a = numpy.array(m)
        else:
            b = numpy.array(m)

    return numpy.array(
        (
            (
                (
                    ((lut_0_1_2)[(a).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(1)
                    ]
                )
                + (
                    ((lut_0_1_2)[(a).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(2)
                    ]
                )
            )
            if ((x) > (numpy.float64(0.0)))
            else (
                (
                    -(
                        ((lut_0_1_2)[(a).astype(numpy.uintp, casting="unsafe"), :])[
                            numpy.uintp(1)
                        ]
                    )
                )
                - (
                    ((lut_0_1_2)[(a).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(2)
                    ]
                )
            )
        )
        if (
            (
                ((lut_0_1_2)[(a).astype(numpy.uintp, casting="unsafe"), :])[
                    numpy.uintp(0)
                ]
            )
            == (ax)
        )
        else (f)
    )


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def asin(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]]:
    """Correctly-rounded binary64 arcsine function."""
    return asin_vectorised(x)  # type: ignore[return-value]


def asin_scalar(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(x)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    ax = numpy.array(((ix).view(numpy.uint64)) << (numpy.uint64(1)))
    t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    z: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    zl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    jd: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    f0h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    f0l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    eps: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    if (ax) > (numpy.uint64(9205357638345293824)):
        k: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        k = numpy.array(
            (((ix).view(numpy.uint64)) >> (numpy.uint64(63))).view(numpy.int64)
        )
        f0h = numpy.array(
            ((lut_0_1_2_3_4)[(k).astype(numpy.uintp, casting="unsafe"), :])[
                numpy.uintp(0)
            ]
        )
        f0l = numpy.array(
            ((lut_0_1_2_3_4)[(k).astype(numpy.uintp, casting="unsafe"), :])[
                numpy.uintp(1)
            ]
        )
        if (ax) >= (numpy.uint64(9214364837600034816)):
            if (ax) == (numpy.uint64(9214364837600034816)):
                return numpy.array((f0h) + (f0l))

            if (ax) > (numpy.uint64(18437736874454810624)):
                return numpy.array((x) + (x))

            return numpy.array(numpy.uint64(9221120237041090560).view(numpy.float64))

        t = numpy.array((numpy.float64(2.0)) - ((numpy.float64(2.0)) * (numpy.abs(x))))
        jd = numpy.array(numpy.rint((t) * (numpy.float64(32.0))))
        z = numpy.array(numpy.copysign(numpy.sqrt(t), -(x)))
        zl = numpy.array(
            (_utils.mul_add_float64(numpy.array(z), numpy.array(z), numpy.array(-(t))))
            * (((numpy.float64(-0.5)) / (t)) * (z))
        )
        t = numpy.array(
            ((numpy.float64(0.25)) * (t)) - ((jd) * (numpy.float64(0.0078125)))
        )
        eps = numpy.array(
            (numpy.abs((z) * (t))) * (numpy.float64(3.5475095083725705e-16))
        )
    else:
        if (ax) < (numpy.uint64(8984161086976851436)):
            return numpy.array(
                _utils.mul_add_float64(
                    numpy.array(numpy.float64(2.7755575615628914e-17)),
                    numpy.array(x),
                    numpy.array(x),
                )
            )

        f0h = numpy.array(numpy.float64(0.0))
        f0l = numpy.array(numpy.float64(0.0))
        t = numpy.array((x) * (x))
        jd = numpy.array(numpy.rint((t) * (numpy.float64(128.0))))
        t = numpy.array(
            _utils.mul_add_float64(
                numpy.array(x),
                numpy.array(x),
                numpy.array((numpy.float64(-0.0078125)) * (jd)),
            )
        )
        z = numpy.array(x)
        zl = numpy.array(numpy.float64(0.0))
        eps = numpy.array(
            (numpy.abs((z) * (t))) * (numpy.float64(3.2526065174565133e-16))
        )

    j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
        (), dtype=numpy.int64
    )
    j = numpy.array((jd).astype(numpy.int64, casting="unsafe"))
    c: numpy.ndarray[tuple[typing.Literal[8]], numpy.dtype[numpy.float64]]
    c = (lut_0_1_2_3)[(j).astype(numpy.uintp, casting="unsafe"), :]
    t2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t2 = numpy.array((t) * (t))
    d: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d = numpy.array(
        (t)
        * (
            (((c)[numpy.uintp(2)]) + ((t) * ((c)[numpy.uintp(3)])))
            + (
                (t2)
                * (
                    (((c)[numpy.uintp(4)]) + ((t) * ((c)[numpy.uintp(5)])))
                    + ((t2) * (((c)[numpy.uintp(6)]) + ((t) * ((c)[numpy.uintp(7)]))))
                )
            )
        )
    )
    fh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fh = numpy.array((c)[numpy.uintp(0)])
    fl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    fl = numpy.array(((c)[numpy.uintp(1)]) + (d))
    fh = numpy.array(muldd(z, zl, fh, fl, fl))
    fh = numpy.array(fastsum(f0h, f0l, fh, fl, fl))
    lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    lb = numpy.array((fh) + ((fl) - (eps)))
    ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ub = numpy.array((fh) + ((fl) + (eps)))
    if (lb) != (ub):
        return numpy.array(as_asin_refine(x, lb))

    return numpy.array(lb)


asin_vectorised = numpy.vectorize(
    asin_scalar, otypes=[numpy.dtype(numpy.float64)], signature="()->()"
)
