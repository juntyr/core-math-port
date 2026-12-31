# Correctly rounded log(1+x) for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/1fdc53360d9e1d72bb1d3126c5faff6d6a1944df/src/binary64/log1p/log1p.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["log1p"]

import typing

import numpy

from .. import _utils

lut: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[5], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(0.3333333333333333), numpy.float64(1.8503717077085944e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.25), numpy.float64(1.480959314983063e-26)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.2), numpy.float64(-1.1102230271317301e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-0.16666666666666666),
                numpy.float64(-9.338820764972004e-18),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.14285714285714285), numpy.float64(8.043908218114221e-18)],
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
lut_0_1_2_3: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[16], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(3.490488883071821e-29),
                numpy.float64(-3.657776900127222e-14),
                numpy.float64(-0.3465735942390893),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.272877066394603e-28),
                numpy.float64(1.128688558916184e-13),
                numpy.float64(-0.30325189897030214),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.650191937567658e-29),
                numpy.float64(2.2227775419296888e-13),
                numpy.float64(-0.25993020072019135),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.6022661538905634e-28),
                numpy.float64(-1.5289396211038625e-13),
                numpy.float64(-0.2166085057106102),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.0321091170169657e-29),
                numpy.float64(5.069297698582655e-14),
                numpy.float64(-0.17328678826652322),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.7991976676364525e-29),
                numpy.float64(2.6770221006250374e-13),
                numpy.float64(-0.12996510139782913),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.635994551634659e-30),
                numpy.float64(2.3415355238480876e-13),
                numpy.float64(-0.08664340956238448),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.9173852981559953e-29),
                numpy.float64(-1.734359053957514e-13),
                numpy.float64(-0.0433217095769578),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(0.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.3799658208253054e-29),
                numpy.float64(2.4805886252056986e-13),
                numpy.float64(0.043321703925357724),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.790535294855601e-29),
                numpy.float64(1.2128199025240673e-13),
                numpy.float64(0.08664339144161204),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.3913370763532092e-28),
                numpy.float64(2.1196719565490138e-13),
                numpy.float64(0.12996509109598264),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-8.550365205465717e-29),
                numpy.float64(4.039406366217252e-14),
                numpy.float64(0.1732867981409072),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.7933681318627213e-28),
                numpy.float64(-6.025273770489546e-14),
                numpy.float64(0.21660850003263477),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.8880446316802402e-28),
                numpy.float64(-1.9029947617630476e-13),
                numpy.float64(0.259930197943504),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.604129377092513e-28),
                numpy.float64(3.6675038976677543e-13),
                numpy.float64(0.3032519013777346),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        16,
        3,
    ),
    dtype=numpy.float64,
)
lut_0_1_2_3_4: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[16], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(2.346114658914315e-29),
                numpy.float64(9.03614080295525e-14),
                numpy.float64(-0.02166083814972808),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-6.232044190254348e-29),
                numpy.float64(-2.2133018132246406e-13),
                numpy.float64(-0.018953232390231278),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.9935150436737024e-28),
                numpy.float64(-3.977016158101138e-13),
                numpy.float64(-0.016245635461928032),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.2349341255741007e-28),
                numpy.float64(-1.7881106211080862e-14),
                numpy.float64(-0.013538037966100092),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.9600991825647759e-28),
                numpy.float64(3.5762821230998044e-13),
                numpy.float64(-0.010830430346686626),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.9878191392801914e-28),
                numpy.float64(-3.593318524471263e-13),
                numpy.float64(-0.008122832450681017),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(9.085502763279599e-29),
                numpy.float64(-2.413181416410097e-13),
                numpy.float64(-0.0054152050070115365),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.8051038340171896e-28),
                numpy.float64(-9.024391839988719e-14),
                numpy.float64(-0.002707597426706343),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(0.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.15700554895806e-29),
                numpy.float64(-4.438879756174488e-13),
                numpy.float64(0.0027076120850324514),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-9.937762599854552e-29),
                numpy.float64(-1.8890618343455317e-13),
                numpy.float64(0.005415219015958428),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.354079384383042e-28),
                numpy.float64(2.648787547416538e-13),
                numpy.float64(0.008122815843307762),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.1122510366764825e-30),
                numpy.float64(-7.340773574192948e-14),
                numpy.float64(0.010830427745531779),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(8.929076391630039e-29),
                numpy.float64(-2.0948791037969876e-13),
                numpy.float64(0.013538034913835872),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.9305385687165429e-28),
                numpy.float64(-2.1247264178488656e-13),
                numpy.float64(0.016245632524260145),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.4990170554789388e-29),
                numpy.float64(-5.657531516759797e-14),
                numpy.float64(0.018953246127239254),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        16,
        3,
    ),
    dtype=numpy.float64,
)
lut_0_1_2_3_4_5: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[16], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(-2.8344613129851583e-29),
                numpy.float64(1.8576854033204012e-13),
                numpy.float64(-0.0013538073581003118),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.1686217358759985e-28),
                numpy.float64(-4.034104270472757e-13),
                numpy.float64(-0.0011845662875202834),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.404009973870391e-28),
                numpy.float64(-4.0774796000332313e-13),
                numpy.float64(-0.0010153561142942635),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-5.433498024814066e-29),
                numpy.float64(1.6618415933064737e-13),
                numpy.float64(-0.0008461173047180637),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(8.80108153457782e-29),
                numpy.float64(4.1280134134017224e-13),
                numpy.float64(-0.0006769094125047559),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.4532145801396695e-28),
                numpy.float64(-4.438534624609597e-13),
                numpy.float64(-0.0005076728830317734),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.6859322229114166e-28),
                numpy.float64(9.410162557367793e-14),
                numpy.float64(-0.0003384375013411045),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.1090049766742229e-30),
                numpy.float64(-1.8006683696216685e-13),
                numpy.float64(-0.00016923306793614756),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(0.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.6033889529050001e-28),
                numpy.float64(-1.7342749815711204e-13),
                numpy.float64(0.0001692319056019187),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.6510080690668139e-28),
                numpy.float64(-2.690203937922561e-13),
                numpy.float64(0.00033844773679447826),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.2865107345493895e-29),
                numpy.float64(1.8869831490256793e-14),
                numpy.float64(0.0005076772977190558),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.9822155314551572e-28),
                numpy.float64(6.526775125133817e-16),
                numpy.float64(0.0006769056799384998),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.922500256052395e-29),
                numpy.float64(-3.130564265885368e-13),
                numpy.float64(0.0008461328779958421),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.5533487733002313e-29),
                numpy.float64(-4.807077231744788e-15),
                numpy.float64(0.0010153588855246198),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.2767427117080355e-29),
                numpy.float64(2.120117271892569e-14),
                numpy.float64(0.0011845836979773594),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        16,
        3,
    ),
    dtype=numpy.float64,
)
lut_0_1_2_3_4_5_6: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[16], typing.Literal[3]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(6.318855149463929e-29),
                numpy.float64(2.60414824845909e-13),
                numpy.float64(-8.460521439701552e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-9.712140128135025e-29),
                numpy.float64(-2.986506832639214e-13),
                numpy.float64(-7.402622850349871e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.932399183726781e-29),
                numpy.float64(1.000448588440564e-13),
                numpy.float64(-6.34471316516283e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.9091446271098117e-28),
                numpy.float64(3.0637457461517507e-13),
                numpy.float64(-5.289772343530785e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.5385934816018816e-28),
                numpy.float64(-4.160612369426621e-13),
                numpy.float64(-4.23184019382461e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.1308489491448164e-28),
                numpy.float64(-1.7363853975856337e-13),
                numpy.float64(-3.1738969482830726e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.6003354773735187e-28),
                numpy.float64(1.2651615762873333e-13),
                numpy.float64(-2.1159425159567036e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.4870885186807698e-28),
                numpy.float64(-4.22723578155497e-13),
                numpy.float64(-1.0579768058960326e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.0), numpy.float64(0.0), numpy.float64(0.0)],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.7228450156377404e-28),
                numpy.float64(-4.2193409271485873e-13),
                numpy.float64(1.0579880836303346e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.066603640926905e-28),
                numpy.float64(1.3283204115511192e-13),
                numpy.float64(2.1159872630960308e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(7.582077643761001e-29),
                numpy.float64(2.843132779626563e-13),
                numpy.float64(3.172507513227174e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.977812516276072e-28),
                numpy.float64(-8.656180116755515e-14),
                numpy.float64(4.230529157212004e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.635630552961741e-28),
                numpy.float64(-3.8312875896217467e-13),
                numpy.float64(5.288561987981666e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-8.368784719608391e-29),
                numpy.float64(3.0647590088119876e-13),
                numpy.float64(6.34660591458669e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.3231985095898426e-28),
                numpy.float64(-2.8183958406165062e-14),
                numpy.float64(7.40317091185716e-5),
            ],
            shape=(3,),
            dtype=numpy.float64,
        ),
    ],
    shape=(
        16,
        3,
    ),
    dtype=numpy.float64,
)
lut_0_1_2_3_4_5_6_7: typing.Final[
    numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(1.4142135679721832),
        numpy.float64(1.3542555570602417),
        numpy.float64(1.296839565038681),
        numpy.float64(1.2418578267097473),
        numpy.float64(1.1892071068286896),
        numpy.float64(1.138788640499115),
        numpy.float64(1.0905077457427979),
        numpy.float64(1.0442737936973572),
        numpy.float64(1.0),
        numpy.float64(0.9576032757759094),
        numpy.float64(0.9170040488243103),
        numpy.float64(0.8781260848045349),
        numpy.float64(0.840896412730217),
        numpy.float64(0.8052451610565186),
        numpy.float64(0.7711054086685181),
        numpy.float64(0.7384130656719208),
    ],
    shape=(16,),
    dtype=numpy.float64,
)
lut_0_1_2_3_4_5_6_7_8: typing.Final[
    numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(1.0218971371650696),
        numpy.float64(1.019133985042572),
        numpy.float64(1.0163783133029938),
        numpy.float64(1.0136300921440125),
        numpy.float64(1.0108892917633057),
        numpy.float64(1.0081559121608734),
        numpy.float64(1.005429893732071),
        numpy.float64(1.0027112662792206),
        numpy.float64(1.0),
        numpy.float64(0.9972960501909256),
        numpy.float64(0.9945994168519974),
        numpy.float64(0.9919100850820541),
        numpy.float64(0.9892280101776123),
        numpy.float64(0.9865531921386719),
        numpy.float64(0.9838856160640717),
        numpy.float64(0.9812252372503281),
    ],
    shape=(16,),
    dtype=numpy.float64,
)
lut_0_1_2_3_4_5_6_7_8_9: typing.Final[
    numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(1.0013547241687775),
        numpy.float64(1.001185268163681),
        numpy.float64(1.0010158717632294),
        numpy.float64(1.0008464753627777),
        numpy.float64(1.0006771385669708),
        numpy.float64(1.000507801771164),
        numpy.float64(1.0003384947776794),
        numpy.float64(1.0001692473888397),
        numpy.float64(1.0),
        numpy.float64(0.9998307824134827),
        numpy.float64(0.9996616095304489),
        numpy.float64(0.9994924515485764),
        numpy.float64(0.9993233233690262),
        numpy.float64(0.9991542249917984),
        numpy.float64(0.998985156416893),
        numpy.float64(0.99881611764431),
    ],
    shape=(16,),
    dtype=numpy.float64,
)
lut_0_1_2_3_4_5_6_7_8_9_10: typing.Final[
    numpy.ndarray[tuple[typing.Literal[16]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(1.0000846087932587),
        numpy.float64(1.000074028968811),
        numpy.float64(1.0000634491443634),
        numpy.float64(1.0000528991222382),
        numpy.float64(1.0000423192977905),
        numpy.float64(1.000031739473343),
        numpy.float64(1.0000211596488953),
        numpy.float64(1.0000105798244476),
        numpy.float64(1.0),
        numpy.float64(0.9999894201755524),
        numpy.float64(0.9999788403511047),
        numpy.float64(0.9999682754278183),
        numpy.float64(0.9999576956033707),
        numpy.float64(0.999947115778923),
        numpy.float64(0.9999365359544754),
        numpy.float64(0.999925971031189),
    ],
    shape=(16,),
    dtype=numpy.float64,
)
lut_0_1: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[5], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [numpy.float64(1.0), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(-0.5), numpy.float64(0.0)], shape=(2,), dtype=numpy.float64
        ),
        _utils.stack_into(
            [numpy.float64(0.3333333333333333), numpy.float64(1.850371707708594e-17)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-0.25), numpy.float64(-9.244510330277069e-33)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(0.2), numpy.float64(-1.1102230246251552e-17)],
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
rf: typing.Final[
    numpy.ndarray[tuple[typing.Literal[64]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [
        numpy.float64(1.4065934121608734),
        numpy.float64(1.3913043439388275),
        numpy.float64(1.376344084739685),
        numpy.float64(1.3617021143436432),
        numpy.float64(1.3473684191703796),
        numpy.float64(1.3333333432674408),
        numpy.float64(1.319587618112564),
        numpy.float64(1.3061224520206451),
        numpy.float64(1.2929292917251587),
        numpy.float64(1.280000001192093),
        numpy.float64(1.2673267424106598),
        numpy.float64(1.2549019753932953),
        numpy.float64(1.2427184581756592),
        numpy.float64(1.2307692170143127),
        numpy.float64(1.2190476059913635),
        numpy.float64(1.2075471580028534),
        numpy.float64(1.1962616741657257),
        numpy.float64(1.185185194015503),
        numpy.float64(1.1743119359016418),
        numpy.float64(1.1636363565921783),
        numpy.float64(1.1531531512737274),
        numpy.float64(1.1428571343421936),
        numpy.float64(1.1327433586120605),
        numpy.float64(1.1228070259094238),
        numpy.float64(1.113043487071991),
        numpy.float64(1.1034482717514038),
        numpy.float64(1.0940170884132385),
        numpy.float64(1.0847457647323608),
        numpy.float64(1.075630247592926),
        numpy.float64(1.0666666626930237),
        numpy.float64(1.0578512251377106),
        numpy.float64(1.0491803288459778),
        numpy.float64(1.0406503975391388),
        numpy.float64(1.0322580635547638),
        numpy.float64(1.0239999890327454),
        numpy.float64(1.0158730149269104),
        numpy.float64(1.0078740119934082),
        numpy.float64(1.0),
        numpy.float64(0.9846153855323792),
        numpy.float64(0.969696968793869),
        numpy.float64(0.955223873257637),
        numpy.float64(0.9411764740943909),
        numpy.float64(0.9275362342596054),
        numpy.float64(0.9142857193946838),
        numpy.float64(0.9014084488153458),
        numpy.float64(0.8888888955116272),
        numpy.float64(0.8767123222351074),
        numpy.float64(0.8648648709058762),
        numpy.float64(0.8533333390951157),
        numpy.float64(0.8421052694320679),
        numpy.float64(0.8311688303947449),
        numpy.float64(0.8205128163099289),
        numpy.float64(0.8101265877485275),
        numpy.float64(0.7999999970197678),
        numpy.float64(0.790123462677002),
        numpy.float64(0.7804878056049347),
        numpy.float64(0.77108433842659),
        numpy.float64(0.7619047611951828),
        numpy.float64(0.7529411762952805),
        numpy.float64(0.7441860437393188),
        numpy.float64(0.7356321811676025),
        numpy.float64(0.7272727340459824),
        numpy.float64(0.7191011309623718),
        numpy.float64(0.7111111134290695),
    ],
    shape=(64,),
    dtype=numpy.float64,
)
lut_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: typing.Final[
    numpy.ndarray[tuple[typing.Literal[3]], numpy.dtype[numpy.float64]]
] = _utils.stack_into(
    [numpy.float64(0.5), numpy.float64(0.25), numpy.float64(0.125)],
    shape=(3,),
    dtype=numpy.float64,
)
lf: typing.Final[
    numpy.ndarray[
        tuple[typing.Literal[64], typing.Literal[2]], numpy.dtype[numpy.float64]
    ]
] = _utils.stack_into(
    [
        _utils.stack_into(
            [
                numpy.float64(-4.4317381942116306e-13),
                numpy.float64(-0.3411707613604449),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.0013912138283334e-13),
                numpy.float64(-0.33024168407700927),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-5.834312866157871e-14), numpy.float64(-0.3194307698349803)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.0589937312616874e-13), numpy.float64(-0.3087354718709321)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.10542279907291e-13), numpy.float64(-0.2981533709216819)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.9179600956244317e-13),
                numpy.float64(-0.2876820799019697),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.901974483200145e-13), numpy.float64(-0.277319277267452)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.910306005521957e-13), numpy.float64(-0.2670627875777427)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.465251888791423e-13),
                numpy.float64(-0.25691041285335814),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.6574839178152967e-13),
                numpy.float64(-0.24686007886248262),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.1415887706053916e-13),
                numpy.float64(-0.23690975476165477),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.3822881743566464e-13),
                numpy.float64(-0.22705746227711643),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.7945714282238234e-13),
                numpy.float64(-0.21730128500348656),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.708615599425364e-13), numpy.float64(-0.2076393536026444)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.0576762150473066e-14),
                numpy.float64(-0.19806990305187355),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.540192818466683e-13),
                numpy.float64(-0.18859116002840892),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.5113494587817901e-13),
                numpy.float64(-0.17920142270577344),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-4.3834330703842754e-13),
                numpy.float64(-0.1698990442455397),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.792449453029353e-13),
                numpy.float64(-0.16068238960633607),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.1428429246927808e-13),
                numpy.float64(-0.1515498920734899),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(4.4049225141438904e-13),
                numpy.float64(-0.14250006097790902),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.9554170652836846e-13),
                numpy.float64(-0.13353138517413754),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.5136391349708576e-13),
                numpy.float64(-0.12464244148213766),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.509147301913318e-13),
                numpy.float64(-0.11583182297545136),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-3.2365244047734355e-13),
                numpy.float64(-0.1070981434722853),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.612379657200911e-13),
                numpy.float64(-0.09844006908770098),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(2.2426493126728326e-13),
                numpy.float64(-0.08985632399981114),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.50032233526228e-13), numpy.float64(-0.08134564131614752)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-8.398714884436042e-14), numpy.float64(-0.0729067666170522)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.0614111664603966e-13),
                numpy.float64(-0.06453851741207473),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.3723794718518895e-13),
                numpy.float64(-0.056239704586005246),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.3631357719125273e-13),
                numpy.float64(-0.048009220117819495),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.993089539480097e-14), numpy.float64(-0.03984589993251575)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.334806483348034e-13), numpy.float64(-0.03174869738359121)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.800157615691043e-13),
                numpy.float64(-0.02371651590692636),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(1.4896708715749982e-13),
                numpy.float64(-0.01574835603696556),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-9.877715405793228e-14),
                numpy.float64(-0.00784317373563681),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.1858461261560205e-20), numpy.float64(0.0)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.530194485971635e-13), numpy.float64(0.0155041856050957)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.529858811723982e-14), numpy.float64(0.030771659598030965)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(3.9257853815446455e-13),
                numpy.float64(0.045809543714312895),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.795029310822492e-13),
                numpy.float64(0.060624618091424054),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.6407972428595914e-13),
                numpy.float64(0.07522341867661453),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(3.8120527306180076e-13), numpy.float64(0.0896121531013705)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.5138510210342702e-13),
                numpy.float64(0.10379679577727075),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-4.651953004204541e-14), numpy.float64(0.1177830282058494)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.0198511967129953e-13), numpy.float64(0.1315763652391979)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-7.715560696105245e-14), numpy.float64(0.14518200285965577)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-2.044955059142679e-14), numpy.float64(0.1586050234245704)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.4090904680505034e-13), numpy.float64(0.17185024947593774)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.7685839756515255e-13),
                numpy.float64(0.18492233942561143),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-2.9340599350926274e-13),
                numpy.float64(0.19782574845248746),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.544050862071814e-13), numpy.float64(0.2105647623548066)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.8568266035034247e-13), numpy.float64(0.22314355503931438)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.306682751802988e-14), numpy.float64(0.2355660638622794)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.417179992524854e-13), numpy.float64(0.24783616297281696)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(2.3999639248253294e-13), numpy.float64(0.2599575230397022)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-3.687038376190463e-13), numpy.float64(0.27193371641533304)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(-9.383413327312139e-14), numpy.float64(0.2837681733635691)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.1482013779496806e-13), numpy.float64(0.29546421661871136)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(8.403851380030668e-14), numpy.float64(0.30702503902011813)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(4.371652995193829e-13), numpy.float64(0.31845372180487175)],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [
                numpy.float64(-1.1113422665234201e-13),
                numpy.float64(0.32975327612803085),
            ],
            shape=(2,),
            dtype=numpy.float64,
        ),
        _utils.stack_into(
            [numpy.float64(1.391337365710706e-13), numpy.float64(0.34092658371082507)],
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


def twosum(
    xh: _utils.Scalar[numpy.float64],
    ch: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    xh = numpy.array(xh, copy=True)
    ch = numpy.array(ch, copy=True)
    s: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    s = numpy.array((xh) + (ch))
    d: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    d = numpy.array((s) - (xh))
    l[()] = ((ch) - (d)) + ((xh) + ((d) - (s)))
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


def sum(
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
    sl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    sh = numpy.array(twosum(xh, ch, sl))
    l[()] = ((xl) + (cl)) + (sl)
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
    x: _utils.Scalar[numpy.float64],
    ch: _utils.Scalar[numpy.float64],
    cl: _utils.Scalar[numpy.float64],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    ch = numpy.array(ch, copy=True)
    cl = numpy.array(cl, copy=True)
    ahhh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ahhh = numpy.array((ch) * (x))
    l[()] = ((cl) * (x)) + (
        _utils.mul_add_float64(numpy.array(ch), numpy.array(x), numpy.array(-(ahhh)))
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


def polyddd(
    x: _utils.Scalar[numpy.float64],
    n: _utils.Scalar[numpy.int32],
    c: numpy.ndarray[tuple[int, typing.Literal[2]], numpy.dtype[numpy.float64]],
    l: _utils.Scalar[numpy.float64],
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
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

        ch = numpy.array(mulddd(x, ch, cl, cl))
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


def as_log1p_refine(
    x: _utils.Scalar[numpy.float64], a: _utils.Scalar[numpy.float64]
) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    a = numpy.array(a, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(x)
    ln22: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ln21: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ln20: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    ax = numpy.array(((ix).view(numpy.uint64)) << (numpy.uint64(1)))
    if (ax) < (numpy.uint64(9124292845052624896)):
        if (ax) < (numpy.uint64(8736983277098762240)):
            if (ax) == (numpy.uint64(0)):
                return numpy.array(x)

            return numpy.array(
                _utils.mul_add_float64(
                    numpy.array(numpy.abs(x)),
                    numpy.array(numpy.float64(-5.551115123125783e-17)),
                    numpy.array(x),
                )
            )

        x2h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x2h = numpy.array((x) * (x))
        x2l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x2l = numpy.array(
            _utils.mul_add_float64(numpy.array(x), numpy.array(x), numpy.array(-(x2h)))
        )
        x3l: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x3h: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x3h = numpy.array(mulddd(x, x2h, x2l, x3l))
        sl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        sl = numpy.array(
            (x)
            * (
                (
                    (numpy.float64(-0.12499999999979157))
                    + ((x) * (numpy.float64(0.1111111111108786)))
                )
                + (
                    (x2h)
                    * (
                        (numpy.float64(-0.10000021855066944))
                        + ((x) * (numpy.float64(0.09090930947431196)))
                    )
                )
            )
        )
        sh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        sh = numpy.array(polyddd(x, numpy.array(numpy.int32(5)), lut, sl))
        sh = numpy.array(muldd(sh, sl, x3h, x3l, sl))
        x2h = numpy.array((x2h) * (numpy.float64(-0.5)))
        x2l = numpy.array((x2l) * (numpy.float64(-0.5)))
        ln22 = numpy.array(x)
        ln21 = numpy.array(fastsum(x2h, x2l, sh, sl, ln20))
    else:
        j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        j = numpy.array(
            (numpy.rint((a) * (numpy.float64(94548.4621996991)))).astype(
                numpy.int64, casting="unsafe"
            )
        )
        i: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        i = numpy.array((j) + (numpy.int64(34952)))
        j1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        j1 = numpy.array(
            (((i) >> (numpy.int64(12))) & (numpy.int64(15))).astype(
                numpy.int32, casting="unsafe"
            )
        )
        j2: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        j2 = numpy.array(
            (((i) >> (numpy.int64(8))) & (numpy.int64(15))).astype(
                numpy.int32, casting="unsafe"
            )
        )
        j3: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        j3 = numpy.array(
            (((i) >> (numpy.int64(4))) & (numpy.int64(15))).astype(
                numpy.int32, casting="unsafe"
            )
        )
        j4: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        j4 = numpy.array(
            ((i) & (numpy.int64(15))).astype(numpy.int32, casting="unsafe")
        )
        je: numpy.ndarray[tuple[()], numpy.dtype[numpy.int32]] = numpy.zeros(
            (), dtype=numpy.int32
        )
        je = numpy.array(
            ((i) >> (numpy.int64(16))).astype(numpy.int32, casting="unsafe")
        )
        L_part: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        L_part = numpy.array(
            (
                (
                    ((lut_0_1_2_3)[(j1).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(0)
                    ]
                )
                + (
                    ((lut_0_1_2_3_4)[(j2).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(0)
                    ]
                )
            )
            + (
                (
                    ((lut_0_1_2_3_4_5)[(j3).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(0)
                    ]
                )
                + (
                    (
                        (lut_0_1_2_3_4_5_6)[
                            (j4).astype(numpy.uintp, casting="unsafe"), :
                        ]
                    )[numpy.uintp(0)]
                )
            )
        )
        L_part_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        L_part_0 = numpy.array(
            (
                (
                    ((lut_0_1_2_3)[(j1).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(1)
                    ]
                )
                + (
                    ((lut_0_1_2_3_4)[(j2).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(1)
                    ]
                )
            )
            + (
                (
                    ((lut_0_1_2_3_4_5)[(j3).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(1)
                    ]
                )
                + (
                    (
                        (lut_0_1_2_3_4_5_6)[
                            (j4).astype(numpy.uintp, casting="unsafe"), :
                        ]
                    )[numpy.uintp(1)]
                )
            )
        )
        L_part_0_1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        L_part_0_1 = numpy.array(
            (
                (
                    ((lut_0_1_2_3)[(j1).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(2)
                    ]
                )
                + (
                    ((lut_0_1_2_3_4)[(j2).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(2)
                    ]
                )
            )
            + (
                (
                    ((lut_0_1_2_3_4_5)[(j3).astype(numpy.uintp, casting="unsafe"), :])[
                        numpy.uintp(2)
                    ]
                )
                + (
                    (
                        (lut_0_1_2_3_4_5_6)[
                            (j4).astype(numpy.uintp, casting="unsafe"), :
                        ]
                    )[numpy.uintp(2)]
                )
            )
        )
        t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        dt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        if (
            (((ix).view(numpy.uint64)).view(numpy.int64))
            < (numpy.int64(5084563979301289984))
        ) and (((ix).view(numpy.uint64)) < (numpy.uint64(13826050856027422720))):
            t = numpy.array(twosum(numpy.array(numpy.float64(1.0)), x, dt))
            if (((dt).view(numpy.uint64)) << (numpy.uint64(1))) == (numpy.uint64(0)):
                dt = numpy.array(numpy.float64(0.0))

        else:
            if (((ix).view(numpy.uint64)).view(numpy.int64)) >= (
                numpy.int64(5084563979301289984)
            ):
                t = numpy.array(x)
            else:
                t = numpy.array((numpy.float64(1.0)) + (x))

            dt = numpy.array(numpy.float64(0.0))

        t = numpy.array(
            (
                ((t).view(numpy.uint64))
                - (((je).astype(numpy.uint64, casting="unsafe")) << (numpy.uint64(52)))
            ).view(numpy.float64)
        )
        t12: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t12 = numpy.array(
            ((lut_0_1_2_3_4_5_6_7)[(j1).astype(numpy.uintp, casting="unsafe")])
            * ((lut_0_1_2_3_4_5_6_7_8)[(j2).astype(numpy.uintp, casting="unsafe")])
        )
        t34: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        t34 = numpy.array(
            ((lut_0_1_2_3_4_5_6_7_8_9)[(j3).astype(numpy.uintp, casting="unsafe")])
            * ((lut_0_1_2_3_4_5_6_7_8_9_10)[(j4).astype(numpy.uintp, casting="unsafe")])
        )
        th: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        th = numpy.array((t12) * (t34))
        tl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        tl = numpy.array(
            _utils.mul_add_float64(
                numpy.array(t12), numpy.array(t34), numpy.array(-(th))
            )
        )
        dh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        dh = numpy.array((th) * (t))
        dl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        dl = numpy.array(
            _utils.mul_add_float64(numpy.array(th), numpy.array(t), numpy.array(-(dh)))
        )
        sh_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        sh_0 = numpy.array((tl) * (t))
        sl_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        sl_0 = numpy.array(
            _utils.mul_add_float64(
                numpy.array(tl), numpy.array(t), numpy.array(-(sh_0))
            )
        )
        xl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        xh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        xh = numpy.array(fasttwosum(numpy.array((dh) - (numpy.float64(1.0))), dl, xl))
        xh = numpy.array(fastsum(xh, xl, sh_0, sl_0, xl))
        if ((dt).view(numpy.uint64)) != (numpy.uint64(0)):
            dt = numpy.array(
                (
                    ((dt).view(numpy.uint64))
                    - (
                        ((je).astype(numpy.uint64, casting="unsafe"))
                        << (numpy.uint64(52))
                    )
                ).view(numpy.float64)
            )
            ddh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            ddh = numpy.array((th) * (dt))
            ddl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            ddl = numpy.array(
                (
                    _utils.mul_add_float64(
                        numpy.array(th), numpy.array(dt), numpy.array(-(ddh))
                    )
                )
                + ((tl) * (dt))
            )
            xh = numpy.array(fastsum(xh, xl, ddh, ddl, xl))

        sl_0 = numpy.array(
            (xh)
            * (
                (
                    (numpy.float64(-0.16666666666666666))
                    + ((xh) * (numpy.float64(0.14285714285714285)))
                )
                + (
                    ((xh) * (xh))
                    * (
                        (numpy.float64(-0.12500000001309675))
                        + ((xh) * (numpy.float64(0.11111111112421457)))
                    )
                )
            )
        )
        sh_0 = numpy.array(polydd(xh, xl, numpy.array(numpy.int32(5)), lut_0_1, sl_0))
        sh_0 = numpy.array(muldd(xh, xl, sh_0, sl_0, sl_0))
        if (je) != (numpy.int32(0)):
            ln22 = numpy.array(
                (numpy.float64(0.6931471805601177))
                * ((je).astype(numpy.float64, casting="safe"))
            )
            ln21 = numpy.array(
                (numpy.float64(-1.7239444525615996e-13))
                * ((je).astype(numpy.float64, casting="safe"))
            )
            ln20 = numpy.array(
                (numpy.float64(1.1612227229362532e-26))
                * ((je).astype(numpy.float64, casting="safe"))
            )
            ln22 = numpy.array((ln22) + (L_part_0_1))
            ln21 = numpy.array(fastsum(ln21, ln20, L_part_0, L_part, ln20))
        else:
            ln22 = numpy.array(L_part_0_1)
            ln21 = numpy.array(L_part_0)
            ln20 = numpy.array(L_part)

        ln21 = numpy.array(sum(ln21, ln20, sh_0, sl_0, ln20))

    ln22 = numpy.array(fasttwosum(ln22, ln21, ln21))
    ln21 = numpy.array(fasttwosum(ln21, ln20, ln20))
    t_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    t_0 = numpy.array(ln21)
    if (((t_0).view(numpy.uint64)) & (numpy.uint64(1048575))) == (numpy.uint64(0)):
        w: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        w = numpy.array(ln20)
        if (
            (((w).view(numpy.uint64)) ^ ((t_0).view(numpy.uint64)))
            >> (numpy.uint64(63))
        ) != (numpy.uint64(0)):
            t_0 = numpy.array(
                (((t_0).view(numpy.uint64)) - (numpy.uint64(1))).view(numpy.float64)
            )
        else:
            t_0 = numpy.array(
                (((t_0).view(numpy.uint64)) + (numpy.uint64(1))).view(numpy.float64)
            )

        ln21 = numpy.array(t_0)

    return numpy.array((ln22) + (ln21))


@numpy.errstate(divide="ignore", over="ignore", under="ignore", invalid="ignore")
def log1p(
    x: numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]],
) -> numpy.ndarray[_utils.S_co, numpy.dtype[numpy.float64]]:
    """Correctly rounded log(1+x) for binary64 values."""
    return log1p_vectorised(x)  # type: ignore[return-value]


def log1p_scalar(x: _utils.Scalar[numpy.float64]) -> _utils.Scalar[numpy.float64]:
    x = numpy.array(x, copy=True)
    ix: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ix = numpy.array(x)
    ax: numpy.ndarray[tuple[()], numpy.dtype[numpy.uint64]] = numpy.zeros(
        (), dtype=numpy.uint64
    )
    ax = numpy.array(((ix).view(numpy.uint64)) << (numpy.uint64(1)))
    ln1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ln0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    eps: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    if (ax) < (numpy.uint64(9178336040581070848)):
        if (ax) < (numpy.uint64(8736983277098762240)):
            if (ax) == (numpy.uint64(0)):
                return numpy.array(x)

            res: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            res = numpy.array(
                _utils.mul_add_float64(
                    numpy.array(numpy.abs(x)),
                    numpy.array(numpy.float64(-5.551115123125783e-17)),
                    numpy.array(x),
                )
            )
            return numpy.array(res)

        x2: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x2 = numpy.array((x) * (x))
        if (ax) < (numpy.uint64(9106278446543142912)):
            ln1 = numpy.array(x)
            eps = numpy.array((numpy.float64(8.809142651444724e-20)) * (x))
            if (ax) < (numpy.uint64(9026117451808505856)):
                ln0 = numpy.array(
                    (x2)
                    * (
                        (numpy.float64(-0.5000000000000516))
                        + ((x) * (numpy.float64(0.33333333333338494)))
                    )
                )
            else:
                ln0 = numpy.array(
                    (x2)
                    * (
                        (
                            (numpy.float64(-0.49999999999999983))
                            + ((x) * (numpy.float64(0.3333333333333331)))
                        )
                        + (
                            (x2)
                            * (
                                (numpy.float64(-0.2500000124176421))
                                + ((x) * (numpy.float64(0.20000001241526807)))
                            )
                        )
                    )
                )

        else:
            x3: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            x3 = numpy.array((x2) * (x))
            x4: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            x4 = numpy.array((x2) * (x2))
            hx: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            hx = numpy.array((numpy.float64(-0.5)) * (x))
            ln1 = numpy.array(
                _utils.mul_add_float64(numpy.array(hx), numpy.array(x), numpy.array(x))
            )
            ln0 = numpy.array(
                _utils.mul_add_float64(
                    numpy.array(hx), numpy.array(x), numpy.array((x) - (ln1))
                )
            )
            f: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
                (), dtype=numpy.float64
            )
            f = numpy.array(
                (
                    (
                        (numpy.float64(0.3333333333333333))
                        + ((x) * (numpy.float64(-0.25)))
                    )
                    + (
                        (x2)
                        * (
                            (numpy.float64(0.20000000000001175))
                            + ((x) * (numpy.float64(-0.16666666666668725)))
                        )
                    )
                )
                + (
                    (x4)
                    * (
                        (
                            (
                                (numpy.float64(0.14285714283910433))
                                + ((x) * (numpy.float64(-0.1249999999746985)))
                            )
                            + (
                                (x2)
                                * (
                                    (numpy.float64(0.11111112429520291))
                                    + ((x) * (numpy.float64(-0.10000001594045592)))
                                )
                            )
                        )
                        + (
                            (x4)
                            * (
                                (
                                    (numpy.float64(0.09090414682710687))
                                    + ((x) * (numpy.float64(-0.08332796485529335)))
                                )
                                + (
                                    (x2)
                                    * (
                                        (numpy.float64(0.07784130897129093))
                                        + ((x) * (numpy.float64(-0.07234720451604476)))
                                    )
                                )
                            )
                        )
                    )
                )
            )
            ln0 = numpy.array((ln0) + ((x3) * (f)))
            eps = numpy.array((x3) * (numpy.float64(3.7990444123892075e-16)))

    else:
        t: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        dt: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        if (
            (((ix).view(numpy.uint64)).view(numpy.int64))
            < (numpy.int64(4845873199050653696))
        ) and (((ix).view(numpy.uint64)) < (numpy.uint64(13830554455654793216))):
            t = numpy.array(fasttwosum(numpy.array(numpy.float64(1.0)), x, dt))
        else:
            if ((ix).view(numpy.uint64)) < (numpy.uint64(5084563979301289984)):
                t = numpy.array(x)
                dt = numpy.array(numpy.float64(1.0))
            else:
                if ((ix).view(numpy.uint64)) < (numpy.uint64(9218868437227405312)):
                    t = numpy.array(x)
                    dt = numpy.array(numpy.float64(0.0))
                else:
                    if (ax) > (numpy.uint64(18437736874454810624)):
                        return numpy.array((x) + (x))

                    if ((ix).view(numpy.uint64)) == (numpy.uint64(9218868437227405312)):
                        return numpy.array(x)

                    if ((ix).view(numpy.uint64)) == (
                        numpy.uint64(13830554455654793216)
                    ):
                        return numpy.array(numpy.float64(-numpy.inf))

                    return numpy.array(
                        numpy.uint64(9221120237041090560).view(numpy.float64)
                    )

        j: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        j = numpy.array(
            (((t).view(numpy.uint64)) - (numpy.uint64(4604543590893355008))).view(
                numpy.int64
            )
        )
        j1: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        j1 = numpy.array(((j) >> (numpy.int64(46))) & (numpy.int64(63)))
        je: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        je = numpy.array((j) >> (numpy.int64(52)))
        eoff: numpy.ndarray[tuple[()], numpy.dtype[numpy.int64]] = numpy.zeros(
            (), dtype=numpy.int64
        )
        eoff = numpy.array(
            (((je).view(numpy.uint64)) << (numpy.uint64(52))).view(numpy.int64)
        )
        rs: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        rs = numpy.array((rf)[(j1).astype(numpy.uintp, casting="unsafe")])
        if (je) < (numpy.int64(1022)):
            rs = numpy.array(
                (((rs).view(numpy.uint64)) - ((eoff).view(numpy.uint64))).view(
                    numpy.float64
                )
            )
        else:
            rs = numpy.array(
                (((rs).view(numpy.uint64)) - (numpy.uint64(4598175219545276416))).view(
                    numpy.float64
                )
            )
            t = numpy.array(
                (t)
                * (
                    (lut_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15)[
                        ((je) - (numpy.int64(1022))).astype(
                            numpy.uintp, casting="unsafe"
                        )
                    ]
                )
            )
            dt = numpy.array(
                (dt)
                * (
                    (lut_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15)[
                        ((je) - (numpy.int64(1022))).astype(
                            numpy.uintp, casting="unsafe"
                        )
                    ]
                )
            )

        dh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        dh = numpy.array((rs) * (t))
        dl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        dl = numpy.array(
            (
                _utils.mul_add_float64(
                    numpy.array(rs), numpy.array(t), numpy.array(-(dh))
                )
            )
            + ((rs) * (dt))
        )
        xl: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        xh: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        xh = numpy.array(fasttwosum(numpy.array((dh) - (numpy.float64(1.0))), dl, xl))
        x2_0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        x2_0 = numpy.array((xh) * (xh))
        xl = numpy.array(
            (xl)
            + (
                (x2_0)
                * (
                    (
                        (numpy.float64(-0.5000000000000068))
                        + ((xh) * (numpy.float64(0.3333333333332143)))
                    )
                    + (
                        (x2_0)
                        * (
                            (
                                (numpy.float64(-0.2499999994364062))
                                + ((xh) * (numpy.float64(0.20000000456291744)))
                            )
                            + (
                                (x2_0)
                                * (
                                    (numpy.float64(-0.16668167978041729))
                                    + ((xh) * (numpy.float64(0.1428137457240121)))
                                )
                            )
                        )
                    )
                )
            )
        )
        L1: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        L1 = numpy.array(
            (numpy.float64(0.6931471805601177))
            * ((je).astype(numpy.float64, casting="unsafe"))
        )
        L0: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
            (), dtype=numpy.float64
        )
        L0 = numpy.array(
            (numpy.float64(-1.7239444525614835e-13))
            * ((je).astype(numpy.float64, casting="unsafe"))
        )
        ln1 = numpy.array(
            (((lf)[(j1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(1)])
            + (L1)
        )
        ln0 = numpy.array(
            (((lf)[(j1).astype(numpy.uintp, casting="unsafe"), :])[numpy.uintp(0)])
            + (L0)
        )
        ln1 = numpy.array(fastsum(ln1, ln0, xh, xl, ln0))
        eps = numpy.array(numpy.float64(4.404571325722362e-20))

    lb: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    lb = numpy.array((ln1) + ((ln0) - (eps)))
    ub: numpy.ndarray[tuple[()], numpy.dtype[numpy.float64]] = numpy.zeros(
        (), dtype=numpy.float64
    )
    ub = numpy.array((ln1) + ((ln0) + (eps)))
    if (lb) != (ub):
        return numpy.array(as_log1p_refine(x, lb))

    return numpy.array(lb)


log1p_vectorised = numpy.vectorize(
    log1p_scalar, otypes=[numpy.dtype(numpy.float64)], signature="()->()"
)
