# Correctly rounded log(1+x) for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/1fdc53360d9e1d72bb1d3126c5faff6d6a1944df/src/binary64/log1p/log1p.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["log1p"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[471]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0.3333333333333333, dtype=xp.float64, device=device),
                xp.full(shape, 1.8503717077085944e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.25, dtype=xp.float64, device=device),
                xp.full(shape, 1.480959314983063e-26, dtype=xp.float64, device=device),
                xp.full(shape, 0.2, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230271317301e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.16666666666666666, dtype=xp.float64, device=device),
                xp.full(shape, -9.338820764972004e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.14285714285714285, dtype=xp.float64, device=device),
                xp.full(shape, 8.043908218114221e-18, dtype=xp.float64, device=device),
                xp.full(shape, 3.490488883071821e-29, dtype=xp.float64, device=device),
                xp.full(shape, -3.657776900127222e-14, dtype=xp.float64, device=device),
                xp.full(shape, -0.3465735942390893, dtype=xp.float64, device=device),
                xp.full(shape, -1.272877066394603e-28, dtype=xp.float64, device=device),
                xp.full(shape, 1.128688558916184e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.30325189897030214, dtype=xp.float64, device=device),
                xp.full(shape, 2.650191937567658e-29, dtype=xp.float64, device=device),
                xp.full(shape, 2.2227775419296888e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.25993020072019135, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6022661538905634e-28, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.5289396211038625e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.2166085057106102, dtype=xp.float64, device=device),
                xp.full(shape, 3.0321091170169657e-29, dtype=xp.float64, device=device),
                xp.full(shape, 5.069297698582655e-14, dtype=xp.float64, device=device),
                xp.full(shape, -0.17328678826652322, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.7991976676364525e-29, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.6770221006250374e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.12996510139782913, dtype=xp.float64, device=device),
                xp.full(shape, -4.635994551634659e-30, dtype=xp.float64, device=device),
                xp.full(shape, 2.3415355238480876e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.08664340956238448, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9173852981559953e-29, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.734359053957514e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.0433217095769578, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3799658208253054e-29, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.4805886252056986e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.043321703925357724, dtype=xp.float64, device=device),
                xp.full(shape, -3.790535294855601e-29, dtype=xp.float64, device=device),
                xp.full(shape, 1.2128199025240673e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.08664339144161204, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3913370763532092e-28, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.1196719565490138e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.12996509109598264, dtype=xp.float64, device=device),
                xp.full(shape, -8.550365205465717e-29, dtype=xp.float64, device=device),
                xp.full(shape, 4.039406366217252e-14, dtype=xp.float64, device=device),
                xp.full(shape, 0.1732867981409072, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7933681318627213e-28, dtype=xp.float64, device=device
                ),
                xp.full(shape, -6.025273770489546e-14, dtype=xp.float64, device=device),
                xp.full(shape, 0.21660850003263477, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8880446316802402e-28, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.9029947617630476e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.259930197943504, dtype=xp.float64, device=device),
                xp.full(shape, -1.604129377092513e-28, dtype=xp.float64, device=device),
                xp.full(shape, 3.6675038976677543e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.3032519013777346, dtype=xp.float64, device=device),
                xp.full(shape, 2.346114658914315e-29, dtype=xp.float64, device=device),
                xp.full(shape, 9.03614080295525e-14, dtype=xp.float64, device=device),
                xp.full(shape, -0.02166083814972808, dtype=xp.float64, device=device),
                xp.full(shape, -6.232044190254348e-29, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.2133018132246406e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.018953232390231278, dtype=xp.float64, device=device),
                xp.full(shape, 1.9935150436737024e-28, dtype=xp.float64, device=device),
                xp.full(shape, -3.977016158101138e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.016245635461928032, dtype=xp.float64, device=device),
                xp.full(shape, 1.2349341255741007e-28, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7881106211080862e-14, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.013538037966100092, dtype=xp.float64, device=device),
                xp.full(shape, 1.9600991825647759e-28, dtype=xp.float64, device=device),
                xp.full(shape, 3.5762821230998044e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.010830430346686626, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9878191392801914e-28, dtype=xp.float64, device=device
                ),
                xp.full(shape, -3.593318524471263e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.008122832450681017, dtype=xp.float64, device=device),
                xp.full(shape, 9.085502763279599e-29, dtype=xp.float64, device=device),
                xp.full(shape, -2.413181416410097e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.0054152050070115365, dtype=xp.float64, device=device),
                xp.full(shape, 1.8051038340171896e-28, dtype=xp.float64, device=device),
                xp.full(shape, -9.024391839988719e-14, dtype=xp.float64, device=device),
                xp.full(shape, -0.002707597426706343, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, -3.15700554895806e-29, dtype=xp.float64, device=device),
                xp.full(shape, -4.438879756174488e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.0027076120850324514, dtype=xp.float64, device=device),
                xp.full(shape, -9.937762599854552e-29, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8890618343455317e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.005415219015958428, dtype=xp.float64, device=device),
                xp.full(shape, 1.354079384383042e-28, dtype=xp.float64, device=device),
                xp.full(shape, 2.648787547416538e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.008122815843307762, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1122510366764825e-30, dtype=xp.float64, device=device
                ),
                xp.full(shape, -7.340773574192948e-14, dtype=xp.float64, device=device),
                xp.full(shape, 0.010830427745531779, dtype=xp.float64, device=device),
                xp.full(shape, 8.929076391630039e-29, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0948791037969876e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.013538034913835872, dtype=xp.float64, device=device),
                xp.full(shape, 1.9305385687165429e-28, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1247264178488656e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.016245632524260145, dtype=xp.float64, device=device),
                xp.full(shape, 2.4990170554789388e-29, dtype=xp.float64, device=device),
                xp.full(shape, -5.657531516759797e-14, dtype=xp.float64, device=device),
                xp.full(shape, 0.018953246127239254, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8344613129851583e-29, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.8576854033204012e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.0013538073581003118, dtype=xp.float64, device=device),
                xp.full(shape, 1.1686217358759985e-28, dtype=xp.float64, device=device),
                xp.full(shape, -4.034104270472757e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.0011845662875202834, dtype=xp.float64, device=device),
                xp.full(shape, 1.404009973870391e-28, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.0774796000332313e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0010153561142942635, dtype=xp.float64, device=device),
                xp.full(shape, -5.433498024814066e-29, dtype=xp.float64, device=device),
                xp.full(shape, 1.6618415933064737e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.0008461173047180637, dtype=xp.float64, device=device),
                xp.full(shape, 8.80108153457782e-29, dtype=xp.float64, device=device),
                xp.full(shape, 4.1280134134017224e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.0006769094125047559, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4532145801396695e-28, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.438534624609597e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.0005076728830317734, dtype=xp.float64, device=device),
                xp.full(shape, 1.6859322229114166e-28, dtype=xp.float64, device=device),
                xp.full(shape, 9.410162557367793e-14, dtype=xp.float64, device=device),
                xp.full(shape, -0.0003384375013411045, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1090049766742229e-30, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.8006683696216685e-13, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -0.00016923306793614756, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.6033889529050001e-28, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7342749815711204e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0001692319056019187, dtype=xp.float64, device=device),
                xp.full(shape, 1.6510080690668139e-28, dtype=xp.float64, device=device),
                xp.full(shape, -2.690203937922561e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.00033844773679447826, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.2865107345493895e-29, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.8869831490256793e-14, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005076772977190558, dtype=xp.float64, device=device),
                xp.full(shape, 1.9822155314551572e-28, dtype=xp.float64, device=device),
                xp.full(shape, 6.526775125133817e-16, dtype=xp.float64, device=device),
                xp.full(shape, 0.0006769056799384998, dtype=xp.float64, device=device),
                xp.full(shape, -4.922500256052395e-29, dtype=xp.float64, device=device),
                xp.full(shape, -3.130564265885368e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.0008461328779958421, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.5533487733002313e-29, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.807077231744788e-15, dtype=xp.float64, device=device),
                xp.full(shape, 0.0010153588855246198, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.2767427117080355e-29, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.120117271892569e-14, dtype=xp.float64, device=device),
                xp.full(shape, 0.0011845836979773594, dtype=xp.float64, device=device),
                xp.full(shape, 6.318855149463929e-29, dtype=xp.float64, device=device),
                xp.full(shape, 2.60414824845909e-13, dtype=xp.float64, device=device),
                xp.full(shape, -8.460521439701552e-5, dtype=xp.float64, device=device),
                xp.full(shape, -9.712140128135025e-29, dtype=xp.float64, device=device),
                xp.full(shape, -2.986506832639214e-13, dtype=xp.float64, device=device),
                xp.full(shape, -7.402622850349871e-5, dtype=xp.float64, device=device),
                xp.full(shape, 3.932399183726781e-29, dtype=xp.float64, device=device),
                xp.full(shape, 1.000448588440564e-13, dtype=xp.float64, device=device),
                xp.full(shape, -6.34471316516283e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9091446271098117e-28, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.0637457461517507e-13, dtype=xp.float64, device=device),
                xp.full(shape, -5.289772343530785e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.5385934816018816e-28, dtype=xp.float64, device=device),
                xp.full(shape, -4.160612369426621e-13, dtype=xp.float64, device=device),
                xp.full(shape, -4.23184019382461e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.1308489491448164e-28, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7363853975856337e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, -3.1738969482830726e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6003354773735187e-28, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.2651615762873333e-13, dtype=xp.float64, device=device),
                xp.full(shape, -2.1159425159567036e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4870885186807698e-28, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.22723578155497e-13, dtype=xp.float64, device=device),
                xp.full(shape, -1.0579768058960326e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7228450156377404e-28, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -4.2193409271485873e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0579880836303346e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.066603640926905e-28, dtype=xp.float64, device=device),
                xp.full(shape, 1.3283204115511192e-13, dtype=xp.float64, device=device),
                xp.full(shape, 2.1159872630960308e-5, dtype=xp.float64, device=device),
                xp.full(shape, 7.582077643761001e-29, dtype=xp.float64, device=device),
                xp.full(shape, 2.843132779626563e-13, dtype=xp.float64, device=device),
                xp.full(shape, 3.172507513227174e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.977812516276072e-28, dtype=xp.float64, device=device),
                xp.full(shape, -8.656180116755515e-14, dtype=xp.float64, device=device),
                xp.full(shape, 4.230529157212004e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.635630552961741e-28, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.8312875896217467e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.288561987981666e-5, dtype=xp.float64, device=device),
                xp.full(shape, -8.368784719608391e-29, dtype=xp.float64, device=device),
                xp.full(shape, 3.0647590088119876e-13, dtype=xp.float64, device=device),
                xp.full(shape, 6.34660591458669e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.3231985095898426e-28, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8183958406165062e-14, dtype=xp.float64, device=device
                ),
                xp.full(shape, 7.40317091185716e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.4142135679721832, dtype=xp.float64, device=device),
                xp.full(shape, 1.3542555570602417, dtype=xp.float64, device=device),
                xp.full(shape, 1.296839565038681, dtype=xp.float64, device=device),
                xp.full(shape, 1.2418578267097473, dtype=xp.float64, device=device),
                xp.full(shape, 1.1892071068286896, dtype=xp.float64, device=device),
                xp.full(shape, 1.138788640499115, dtype=xp.float64, device=device),
                xp.full(shape, 1.0905077457427979, dtype=xp.float64, device=device),
                xp.full(shape, 1.0442737936973572, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.9576032757759094, dtype=xp.float64, device=device),
                xp.full(shape, 0.9170040488243103, dtype=xp.float64, device=device),
                xp.full(shape, 0.8781260848045349, dtype=xp.float64, device=device),
                xp.full(shape, 0.840896412730217, dtype=xp.float64, device=device),
                xp.full(shape, 0.8052451610565186, dtype=xp.float64, device=device),
                xp.full(shape, 0.7711054086685181, dtype=xp.float64, device=device),
                xp.full(shape, 0.7384130656719208, dtype=xp.float64, device=device),
                xp.full(shape, 1.0218971371650696, dtype=xp.float64, device=device),
                xp.full(shape, 1.019133985042572, dtype=xp.float64, device=device),
                xp.full(shape, 1.0163783133029938, dtype=xp.float64, device=device),
                xp.full(shape, 1.0136300921440125, dtype=xp.float64, device=device),
                xp.full(shape, 1.0108892917633057, dtype=xp.float64, device=device),
                xp.full(shape, 1.0081559121608734, dtype=xp.float64, device=device),
                xp.full(shape, 1.005429893732071, dtype=xp.float64, device=device),
                xp.full(shape, 1.0027112662792206, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.9972960501909256, dtype=xp.float64, device=device),
                xp.full(shape, 0.9945994168519974, dtype=xp.float64, device=device),
                xp.full(shape, 0.9919100850820541, dtype=xp.float64, device=device),
                xp.full(shape, 0.9892280101776123, dtype=xp.float64, device=device),
                xp.full(shape, 0.9865531921386719, dtype=xp.float64, device=device),
                xp.full(shape, 0.9838856160640717, dtype=xp.float64, device=device),
                xp.full(shape, 0.9812252372503281, dtype=xp.float64, device=device),
                xp.full(shape, 1.0013547241687775, dtype=xp.float64, device=device),
                xp.full(shape, 1.001185268163681, dtype=xp.float64, device=device),
                xp.full(shape, 1.0010158717632294, dtype=xp.float64, device=device),
                xp.full(shape, 1.0008464753627777, dtype=xp.float64, device=device),
                xp.full(shape, 1.0006771385669708, dtype=xp.float64, device=device),
                xp.full(shape, 1.000507801771164, dtype=xp.float64, device=device),
                xp.full(shape, 1.0003384947776794, dtype=xp.float64, device=device),
                xp.full(shape, 1.0001692473888397, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998307824134827, dtype=xp.float64, device=device),
                xp.full(shape, 0.9996616095304489, dtype=xp.float64, device=device),
                xp.full(shape, 0.9994924515485764, dtype=xp.float64, device=device),
                xp.full(shape, 0.9993233233690262, dtype=xp.float64, device=device),
                xp.full(shape, 0.9991542249917984, dtype=xp.float64, device=device),
                xp.full(shape, 0.998985156416893, dtype=xp.float64, device=device),
                xp.full(shape, 0.99881611764431, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000846087932587, dtype=xp.float64, device=device),
                xp.full(shape, 1.000074028968811, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000634491443634, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000528991222382, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000423192977905, dtype=xp.float64, device=device),
                xp.full(shape, 1.000031739473343, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000211596488953, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000105798244476, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999894201755524, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999788403511047, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999682754278183, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999576956033707, dtype=xp.float64, device=device),
                xp.full(shape, 0.999947115778923, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999365359544754, dtype=xp.float64, device=device),
                xp.full(shape, 0.999925971031189, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, -0.5, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.3333333333333333, dtype=xp.float64, device=device),
                xp.full(shape, 1.850371707708594e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.25, dtype=xp.float64, device=device),
                xp.full(shape, -9.244510330277069e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.2, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251552e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.4065934121608734, dtype=xp.float64, device=device),
                xp.full(shape, 1.3913043439388275, dtype=xp.float64, device=device),
                xp.full(shape, 1.376344084739685, dtype=xp.float64, device=device),
                xp.full(shape, 1.3617021143436432, dtype=xp.float64, device=device),
                xp.full(shape, 1.3473684191703796, dtype=xp.float64, device=device),
                xp.full(shape, 1.3333333432674408, dtype=xp.float64, device=device),
                xp.full(shape, 1.319587618112564, dtype=xp.float64, device=device),
                xp.full(shape, 1.3061224520206451, dtype=xp.float64, device=device),
                xp.full(shape, 1.2929292917251587, dtype=xp.float64, device=device),
                xp.full(shape, 1.280000001192093, dtype=xp.float64, device=device),
                xp.full(shape, 1.2673267424106598, dtype=xp.float64, device=device),
                xp.full(shape, 1.2549019753932953, dtype=xp.float64, device=device),
                xp.full(shape, 1.2427184581756592, dtype=xp.float64, device=device),
                xp.full(shape, 1.2307692170143127, dtype=xp.float64, device=device),
                xp.full(shape, 1.2190476059913635, dtype=xp.float64, device=device),
                xp.full(shape, 1.2075471580028534, dtype=xp.float64, device=device),
                xp.full(shape, 1.1962616741657257, dtype=xp.float64, device=device),
                xp.full(shape, 1.185185194015503, dtype=xp.float64, device=device),
                xp.full(shape, 1.1743119359016418, dtype=xp.float64, device=device),
                xp.full(shape, 1.1636363565921783, dtype=xp.float64, device=device),
                xp.full(shape, 1.1531531512737274, dtype=xp.float64, device=device),
                xp.full(shape, 1.1428571343421936, dtype=xp.float64, device=device),
                xp.full(shape, 1.1327433586120605, dtype=xp.float64, device=device),
                xp.full(shape, 1.1228070259094238, dtype=xp.float64, device=device),
                xp.full(shape, 1.113043487071991, dtype=xp.float64, device=device),
                xp.full(shape, 1.1034482717514038, dtype=xp.float64, device=device),
                xp.full(shape, 1.0940170884132385, dtype=xp.float64, device=device),
                xp.full(shape, 1.0847457647323608, dtype=xp.float64, device=device),
                xp.full(shape, 1.075630247592926, dtype=xp.float64, device=device),
                xp.full(shape, 1.0666666626930237, dtype=xp.float64, device=device),
                xp.full(shape, 1.0578512251377106, dtype=xp.float64, device=device),
                xp.full(shape, 1.0491803288459778, dtype=xp.float64, device=device),
                xp.full(shape, 1.0406503975391388, dtype=xp.float64, device=device),
                xp.full(shape, 1.0322580635547638, dtype=xp.float64, device=device),
                xp.full(shape, 1.0239999890327454, dtype=xp.float64, device=device),
                xp.full(shape, 1.0158730149269104, dtype=xp.float64, device=device),
                xp.full(shape, 1.0078740119934082, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.9846153855323792, dtype=xp.float64, device=device),
                xp.full(shape, 0.969696968793869, dtype=xp.float64, device=device),
                xp.full(shape, 0.955223873257637, dtype=xp.float64, device=device),
                xp.full(shape, 0.9411764740943909, dtype=xp.float64, device=device),
                xp.full(shape, 0.9275362342596054, dtype=xp.float64, device=device),
                xp.full(shape, 0.9142857193946838, dtype=xp.float64, device=device),
                xp.full(shape, 0.9014084488153458, dtype=xp.float64, device=device),
                xp.full(shape, 0.8888888955116272, dtype=xp.float64, device=device),
                xp.full(shape, 0.8767123222351074, dtype=xp.float64, device=device),
                xp.full(shape, 0.8648648709058762, dtype=xp.float64, device=device),
                xp.full(shape, 0.8533333390951157, dtype=xp.float64, device=device),
                xp.full(shape, 0.8421052694320679, dtype=xp.float64, device=device),
                xp.full(shape, 0.8311688303947449, dtype=xp.float64, device=device),
                xp.full(shape, 0.8205128163099289, dtype=xp.float64, device=device),
                xp.full(shape, 0.8101265877485275, dtype=xp.float64, device=device),
                xp.full(shape, 0.7999999970197678, dtype=xp.float64, device=device),
                xp.full(shape, 0.790123462677002, dtype=xp.float64, device=device),
                xp.full(shape, 0.7804878056049347, dtype=xp.float64, device=device),
                xp.full(shape, 0.77108433842659, dtype=xp.float64, device=device),
                xp.full(shape, 0.7619047611951828, dtype=xp.float64, device=device),
                xp.full(shape, 0.7529411762952805, dtype=xp.float64, device=device),
                xp.full(shape, 0.7441860437393188, dtype=xp.float64, device=device),
                xp.full(shape, 0.7356321811676025, dtype=xp.float64, device=device),
                xp.full(shape, 0.7272727340459824, dtype=xp.float64, device=device),
                xp.full(shape, 0.7191011309623718, dtype=xp.float64, device=device),
                xp.full(shape, 0.7111111134290695, dtype=xp.float64, device=device),
                xp.full(shape, 0.5, dtype=xp.float64, device=device),
                xp.full(shape, 0.25, dtype=xp.float64, device=device),
                xp.full(shape, 0.125, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.4317381942116306e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.3411707613604449, dtype=xp.float64, device=device),
                xp.full(shape, 4.0013912138283334e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.33024168407700927, dtype=xp.float64, device=device),
                xp.full(shape, -5.834312866157871e-14, dtype=xp.float64, device=device),
                xp.full(shape, -0.3194307698349803, dtype=xp.float64, device=device),
                xp.full(shape, 2.0589937312616874e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.3087354718709321, dtype=xp.float64, device=device),
                xp.full(shape, -4.10542279907291e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.2981533709216819, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.9179600956244317e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.2876820799019697, dtype=xp.float64, device=device),
                xp.full(shape, 2.901974483200145e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.277319277267452, dtype=xp.float64, device=device),
                xp.full(shape, 3.910306005521957e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.2670627875777427, dtype=xp.float64, device=device),
                xp.full(shape, -3.465251888791423e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.25691041285335814, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6574839178152967e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.24686007886248262, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1415887706053916e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.23690975476165477, dtype=xp.float64, device=device),
                xp.full(shape, 2.3822881743566464e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.22705746227711643, dtype=xp.float64, device=device),
                xp.full(shape, 2.7945714282238234e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.21730128500348656, dtype=xp.float64, device=device),
                xp.full(shape, 2.708615599425364e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.2076393536026444, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0576762150473066e-14, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.19806990305187355, dtype=xp.float64, device=device),
                xp.full(shape, -2.540192818466683e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.18859116002840892, dtype=xp.float64, device=device),
                xp.full(shape, 1.5113494587817901e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.17920142270577344, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.3834330703842754e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.1698990442455397, dtype=xp.float64, device=device),
                xp.full(shape, -3.792449453029353e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.16068238960633607, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1428429246927808e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.1515498920734899, dtype=xp.float64, device=device),
                xp.full(shape, 4.4049225141438904e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.14250006097790902, dtype=xp.float64, device=device),
                xp.full(shape, 1.9554170652836846e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.13353138517413754, dtype=xp.float64, device=device),
                xp.full(shape, 1.5136391349708576e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.12464244148213766, dtype=xp.float64, device=device),
                xp.full(shape, -2.509147301913318e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.11583182297545136, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.2365244047734355e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.1070981434722853, dtype=xp.float64, device=device),
                xp.full(shape, -2.612379657200911e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.09844006908770098, dtype=xp.float64, device=device),
                xp.full(shape, 2.2426493126728326e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.08985632399981114, dtype=xp.float64, device=device),
                xp.full(shape, -4.50032233526228e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.08134564131614752, dtype=xp.float64, device=device),
                xp.full(shape, -8.398714884436042e-14, dtype=xp.float64, device=device),
                xp.full(shape, -0.0729067666170522, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0614111664603966e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.06453851741207473, dtype=xp.float64, device=device),
                xp.full(shape, 1.3723794718518895e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.056239704586005246, dtype=xp.float64, device=device),
                xp.full(shape, 1.3631357719125273e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.048009220117819495, dtype=xp.float64, device=device),
                xp.full(shape, 4.993089539480097e-14, dtype=xp.float64, device=device),
                xp.full(shape, -0.03984589993251575, dtype=xp.float64, device=device),
                xp.full(shape, 3.334806483348034e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.03174869738359121, dtype=xp.float64, device=device),
                xp.full(shape, -1.800157615691043e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.02371651590692636, dtype=xp.float64, device=device),
                xp.full(shape, 1.4896708715749982e-13, dtype=xp.float64, device=device),
                xp.full(shape, -0.01574835603696556, dtype=xp.float64, device=device),
                xp.full(shape, -9.877715405793228e-14, dtype=xp.float64, device=device),
                xp.full(shape, -0.00784317373563681, dtype=xp.float64, device=device),
                xp.full(shape, 1.1858461261560205e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, -4.530194485971635e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.0155041856050957, dtype=xp.float64, device=device),
                xp.full(shape, 4.529858811723982e-14, dtype=xp.float64, device=device),
                xp.full(shape, 0.030771659598030965, dtype=xp.float64, device=device),
                xp.full(shape, 3.9257853815446455e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.045809543714312895, dtype=xp.float64, device=device),
                xp.full(shape, -2.795029310822492e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.060624618091424054, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6407972428595914e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.07522341867661453, dtype=xp.float64, device=device),
                xp.full(shape, 3.8120527306180076e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.0896121531013705, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5138510210342702e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.10379679577727075, dtype=xp.float64, device=device),
                xp.full(shape, -4.651953004204541e-14, dtype=xp.float64, device=device),
                xp.full(shape, 0.1177830282058494, dtype=xp.float64, device=device),
                xp.full(shape, 1.0198511967129953e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.1315763652391979, dtype=xp.float64, device=device),
                xp.full(shape, -7.715560696105245e-14, dtype=xp.float64, device=device),
                xp.full(shape, 0.14518200285965577, dtype=xp.float64, device=device),
                xp.full(shape, -2.044955059142679e-14, dtype=xp.float64, device=device),
                xp.full(shape, 0.1586050234245704, dtype=xp.float64, device=device),
                xp.full(shape, 1.4090904680505034e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.17185024947593774, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.7685839756515255e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.18492233942561143, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.9340599350926274e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.19782574845248746, dtype=xp.float64, device=device),
                xp.full(shape, 4.544050862071814e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.2105647623548066, dtype=xp.float64, device=device),
                xp.full(shape, 1.8568266035034247e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.22314355503931438, dtype=xp.float64, device=device),
                xp.full(shape, -9.306682751802988e-14, dtype=xp.float64, device=device),
                xp.full(shape, 0.2355660638622794, dtype=xp.float64, device=device),
                xp.full(shape, 4.417179992524854e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.24783616297281696, dtype=xp.float64, device=device),
                xp.full(shape, 2.3999639248253294e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.2599575230397022, dtype=xp.float64, device=device),
                xp.full(shape, -3.687038376190463e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.27193371641533304, dtype=xp.float64, device=device),
                xp.full(shape, -9.383413327312139e-14, dtype=xp.float64, device=device),
                xp.full(shape, 0.2837681733635691, dtype=xp.float64, device=device),
                xp.full(shape, 4.1482013779496806e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.29546421661871136, dtype=xp.float64, device=device),
                xp.full(shape, 8.403851380030668e-14, dtype=xp.float64, device=device),
                xp.full(shape, 0.30702503902011813, dtype=xp.float64, device=device),
                xp.full(shape, 4.371652995193829e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.31845372180487175, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1113422665234201e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.32975327612803085, dtype=xp.float64, device=device),
                xp.full(shape, 1.391337365710706e-13, dtype=xp.float64, device=device),
                xp.full(shape, 0.34092658371082507, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


def fasttwosum[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    y: _utils.ShapedArray[Shape, Device, _utils.float64],
    e: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s = (x) + (y)
    z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = (s) - (x)
    e[0] = (y) - (z)
    out = s
    return out
    return out


def twosum[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    ch: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    ch = _utils._copy_array(xp, ch)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s = (xh) + (ch)
    d: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    d = (s) - (xh)
    l[0] = ((ch) - (d)) + ((xh) + ((d) - (s)))
    out = s
    return out
    return out


def fastsum[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    yh: _utils.ShapedArray[Shape, Device, _utils.float64],
    yl: _utils.ShapedArray[Shape, Device, _utils.float64],
    e: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    yh = _utils._copy_array(xp, yh)
    yl = _utils._copy_array(xp, yl)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_sl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_sl = [sl]
    impure = fasttwosum(xp, shape, device, xh, yh, e_sl)
    sl = e_sl[0]
    sh = impure
    e[0] = ((xl) + (yl)) + (sl)
    out = sh
    return out
    return out


def sum[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    ch: _utils.ShapedArray[Shape, Device, _utils.float64],
    cl: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    ch = _utils._copy_array(xp, ch)
    cl = _utils._copy_array(xp, cl)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_sl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_sl = [sl]
    impure = twosum(xp, shape, device, xh, ch, l_sl)
    sl = l_sl[0]
    sh = impure
    l[0] = ((xl) + (cl)) + (sl)
    out = sh
    return out
    return out


def muldd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    ch: _utils.ShapedArray[Shape, Device, _utils.float64],
    cl: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    ch = _utils._copy_array(xp, ch)
    cl = _utils._copy_array(xp, cl)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    l[0] = (((cl) * (xh)) + ((ch) * (xl))) + (
        _utils.mul_add_float64(xp, ch, xh, -(ahhh))
    )
    out = ahhh
    return out
    return out


def mulddd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    ch: _utils.ShapedArray[Shape, Device, _utils.float64],
    cl: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    ch = _utils._copy_array(xp, ch)
    cl = _utils._copy_array(xp, cl)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh = (ch) * (x)
    l[0] = ((cl) * (x)) + (_utils.mul_add_float64(xp, ch, x, -(ahhh)))
    out = ahhh
    return out
    return out


def polydd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    n: _utils.ShapedArray[Shape, Device, _utils.int32],
    c: _utils.ShapedArray[Shape, Device, _utils.usize],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    n = _utils._copy_array(xp, n)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = (n) - (xp.full(shape, 1, dtype=xp.int32, device=device))
    ch: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure = fasttwosum(
        xp,
        shape,
        device,
        _utils._index_array(
            xp,
            _utils.Constant.eval(xp, device, clut),
            (c)
            + (
                (xp.astype(i, xp.uint64))
                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
            ),
        ),
        l[0],
        l,
    )
    ch = impure
    cl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cl = (
        _utils._index_array(
            xp,
            _utils.Constant.eval(xp, device, clut),
            (
                (c)
                + (
                    (xp.astype(i, xp.uint64))
                    * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
        )
    ) + (l[0])
    r_break: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    r_break = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak):
            impure_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            impure_0 = (i := _utils._assign_pre_decrement(xp, i, cond_nobreak))
            cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0: _utils._cast_bool(
                    xp, (impure_0) < (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            if xp.any(cond):
                r_break = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                    shape=shape,
                )
                if xp.all(r_break):
                    break

                cond = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond,
                    ...,
                    shape=shape,
                )

            cond_nobreak = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_cl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_cl = [cl]
            impure_0_1 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, xh, xl, ch, cl, l_cl: muldd(
                    xp, shape, device, xh, xl, ch, cl, l_cl
                ),
                impure_0_1,
                ...,
                shape=shape,
                xh=xh,
                xl=xl,
                ch=ch,
                cl=cl,
                l_cl=l_cl,
            )
            cl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, l_cl: l_cl[0],
                cl,
                ...,
                shape=shape,
                l_cl=l_cl,
            )
            ch = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0_1: impure_0_1,
                ch,
                ...,
                shape=shape,
                impure_0_1=impure_0_1,
            )
            impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_cl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_cl = [cl]
            impure_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, c, i, ch, cl, e_cl: fastsum(
                    xp,
                    shape,
                    device,
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c)
                        + (
                            (xp.astype(i, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        ),
                    ),
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (
                            (c)
                            + (
                                (xp.astype(i, xp.uint64))
                                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            )
                        )
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    ch,
                    cl,
                    e_cl,
                ),
                impure_0_1_2,
                ...,
                shape=shape,
                c=c,
                i=i,
                ch=ch,
                cl=cl,
                e_cl=e_cl,
            )
            cl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, e_cl: e_cl[0],
                cl,
                ...,
                shape=shape,
                e_cl=e_cl,
            )
            ch = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0_1_2: impure_0_1_2,
                ch,
                ...,
                shape=shape,
                impure_0_1_2=impure_0_1_2,
            )

        if xp.all(r_break):
            break

    l[0] = cl
    out = ch
    return out
    return out


def polyddd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    n: _utils.ShapedArray[Shape, Device, _utils.int32],
    c: _utils.ShapedArray[Shape, Device, _utils.usize],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    n = _utils._copy_array(xp, n)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = (n) - (xp.full(shape, 1, dtype=xp.int32, device=device))
    ch: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure = fasttwosum(
        xp,
        shape,
        device,
        _utils._index_array(
            xp,
            _utils.Constant.eval(xp, device, clut),
            (c)
            + (
                (xp.astype(i, xp.uint64))
                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
            ),
        ),
        l[0],
        l,
    )
    ch = impure
    cl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cl = (
        _utils._index_array(
            xp,
            _utils.Constant.eval(xp, device, clut),
            (
                (c)
                + (
                    (xp.astype(i, xp.uint64))
                    * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
        )
    ) + (l[0])
    r_break: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    r_break = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak):
            impure_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            impure_0 = (i := _utils._assign_pre_decrement(xp, i, cond_nobreak))
            cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0: _utils._cast_bool(
                    xp, (impure_0) < (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            if xp.any(cond):
                r_break = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                    shape=shape,
                )
                if xp.all(r_break):
                    break

                cond = _utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond,
                    ...,
                    shape=shape,
                )

            cond_nobreak = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_cl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_cl = [cl]
            impure_0_1 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, x, ch, cl, l_cl: mulddd(
                    xp, shape, device, x, ch, cl, l_cl
                ),
                impure_0_1,
                ...,
                shape=shape,
                x=x,
                ch=ch,
                cl=cl,
                l_cl=l_cl,
            )
            cl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, l_cl: l_cl[0],
                cl,
                ...,
                shape=shape,
                l_cl=l_cl,
            )
            ch = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0_1: impure_0_1,
                ch,
                ...,
                shape=shape,
                impure_0_1=impure_0_1,
            )
            impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_cl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_cl = [cl]
            impure_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, c, i, ch, cl, e_cl: fastsum(
                    xp,
                    shape,
                    device,
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (c)
                        + (
                            (xp.astype(i, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        ),
                    ),
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (
                            (c)
                            + (
                                (xp.astype(i, xp.uint64))
                                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            )
                        )
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    ch,
                    cl,
                    e_cl,
                ),
                impure_0_1_2,
                ...,
                shape=shape,
                c=c,
                i=i,
                ch=ch,
                cl=cl,
                e_cl=e_cl,
            )
            cl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, e_cl: e_cl[0],
                cl,
                ...,
                shape=shape,
                e_cl=e_cl,
            )
            ch = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0_1_2: impure_0_1_2,
                ch,
                ...,
                shape=shape,
                impure_0_1_2=impure_0_1_2,
            )

        if xp.all(r_break):
            break

    l[0] = cl
    out = ch
    return out
    return out


def as_log1p_refine[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    a: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    a = _utils._copy_array(xp, a)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix = x
    ln22: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ln21: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ln20: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ax: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ax = (_utils._view_float64_as_uint64(xp, ix)) << (
        xp.full(shape, 1, dtype=xp.uint64, device=device)
    )
    r_return: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils._cast_bool(
                xp,
                (ax)
                < (xp.full(shape, 9124292845052624896, dtype=xp.uint64, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            ax=ax,
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: cond,
            cond_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0):
            cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax)
                    < (
                        xp.full(
                            shape, 8736983277098762240, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1):
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ax: _utils._cast_bool(
                        xp, (ax) == (xp.full(shape, 0, dtype=xp.uint64, device=device))
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                if xp.any(cond_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp, cond_0_1_2, lambda shape, x: x, out, ..., shape=shape, x=x
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, x: _utils.mul_add_float64(
                        xp,
                        xp.abs(x),
                        xp.full(
                            shape,
                            -5.551115123125783e-17,
                            dtype=xp.float64,
                            device=device,
                        ),
                        x,
                    ),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1,
                    ...,
                    shape=shape,
                )

            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            x2h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            x2h = _utils._apply_where_with_out(
                xp, cond_0, lambda shape, x: (x) * (x), x2h, ..., shape=shape, x=x
            )
            x2l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            x2l = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x, x2h: _utils.mul_add_float64(xp, x, x, -(x2h)),
                x2l,
                ...,
                shape=shape,
                x=x,
                x2h=x2h,
            )
            x3l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            x3h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_x3l: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_x3l = [x3l]
            impure = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x, x2h, x2l, l_x3l: mulddd(
                    xp, shape, device, x, x2h, x2l, l_x3l
                ),
                impure,
                ...,
                shape=shape,
                x=x,
                x2h=x2h,
                x2l=x2l,
                l_x3l=l_x3l,
            )
            x3l = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, l_x3l: l_x3l[0],
                x3l,
                ...,
                shape=shape,
                l_x3l=l_x3l,
            )
            x3h = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure: impure,
                x3h,
                ...,
                shape=shape,
                impure=impure,
            )
            sl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            sl = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x, x2h: (
                    (x)
                    * (
                        (
                            (
                                xp.full(
                                    shape,
                                    -0.12499999999979157,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (x)
                                * (
                                    xp.full(
                                        shape,
                                        0.1111111111108786,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (
                            (x2h)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        -0.10000021855066944,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (x)
                                    * (
                                        xp.full(
                                            shape,
                                            0.09090930947431196,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                ),
                sl,
                ...,
                shape=shape,
                x=x,
                x2h=x2h,
            )
            sh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_sl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_sl = [sl]
            impure_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x, l_sl: polyddd(
                    xp,
                    shape,
                    device,
                    x,
                    xp.full(shape, 5, dtype=xp.int32, device=device),
                    xp.full(shape, 0, dtype=xp.uint64, device=device),
                    l_sl,
                ),
                impure_0,
                ...,
                shape=shape,
                x=x,
                l_sl=l_sl,
            )
            sl = _utils._apply_where_with_out(
                xp, cond_0, lambda shape, l_sl: l_sl[0], sl, ..., shape=shape, l_sl=l_sl
            )
            sh = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0: impure_0,
                sh,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_sl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_sl_0 = [sl]
            impure_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, sh, sl, x3h, x3l, l_sl_0: muldd(
                    xp, shape, device, sh, sl, x3h, x3l, l_sl_0
                ),
                impure_0_1,
                ...,
                shape=shape,
                sh=sh,
                sl=sl,
                x3h=x3h,
                x3l=x3l,
                l_sl_0=l_sl_0,
            )
            sl = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, l_sl_0: l_sl_0[0],
                sl,
                ...,
                shape=shape,
                l_sl_0=l_sl_0,
            )
            sh = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0_1: impure_0_1,
                sh,
                ...,
                shape=shape,
                impure_0_1=impure_0_1,
            )
            x2h = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x2h: (
                    (x2h) * (xp.full(shape, -0.5, dtype=xp.float64, device=device))
                ),
                x2h,
                ...,
                shape=shape,
                x2h=x2h,
            )
            x2l = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x2l: (
                    (x2l) * (xp.full(shape, -0.5, dtype=xp.float64, device=device))
                ),
                x2l,
                ...,
                shape=shape,
                x2l=x2l,
            )
            ln22 = _utils._apply_where_with_out(
                xp, cond_0, lambda shape, x: x, ln22, ..., shape=shape, x=x
            )
            impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_ln20: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_ln20 = [ln20]
            impure_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x2h, x2l, sh, sl, e_ln20: fastsum(
                    xp, shape, device, x2h, x2l, sh, sl, e_ln20
                ),
                impure_0_1_2,
                ...,
                shape=shape,
                x2h=x2h,
                x2l=x2l,
                sh=sh,
                sl=sl,
                e_ln20=e_ln20,
            )
            ln20 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, e_ln20: e_ln20[0],
                ln20,
                ...,
                shape=shape,
                e_ln20=e_ln20,
            )
            ln21 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0_1_2: impure_0_1_2,
                ln21,
                ...,
                shape=shape,
                impure_0_1_2=impure_0_1_2,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: ~(cond),
            cond_0_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0_0):
            j: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            j = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, a: xp.astype(
                    xp.round(
                        (a)
                        * (
                            xp.full(
                                shape, 94548.4621996991, dtype=xp.float64, device=device
                            )
                        )
                    ),
                    xp.int64,
                ),
                j,
                ...,
                shape=shape,
                a=a,
            )
            i: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            i = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, j: (
                    (j) + (xp.full(shape, 34952, dtype=xp.int64, device=device))
                ),
                i,
                ...,
                shape=shape,
                j=j,
            )
            j1: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            j1 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, i: xp.astype(
                    ((i) >> (xp.full(shape, 12, dtype=xp.int64, device=device)))
                    & (xp.full(shape, 15, dtype=xp.int64, device=device)),
                    xp.int32,
                ),
                j1,
                ...,
                shape=shape,
                i=i,
            )
            j2: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            j2 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, i: xp.astype(
                    ((i) >> (xp.full(shape, 8, dtype=xp.int64, device=device)))
                    & (xp.full(shape, 15, dtype=xp.int64, device=device)),
                    xp.int32,
                ),
                j2,
                ...,
                shape=shape,
                i=i,
            )
            j3: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            j3 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, i: xp.astype(
                    ((i) >> (xp.full(shape, 4, dtype=xp.int64, device=device)))
                    & (xp.full(shape, 15, dtype=xp.int64, device=device)),
                    xp.int32,
                ),
                j3,
                ...,
                shape=shape,
                i=i,
            )
            j4: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            j4 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, i: xp.astype(
                    (i) & (xp.full(shape, 15, dtype=xp.int64, device=device)), xp.int32
                ),
                j4,
                ...,
                shape=shape,
                i=i,
            )
            je: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            je = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, i: xp.astype(
                    (i) >> (xp.full(shape, 16, dtype=xp.int64, device=device)), xp.int32
                ),
                je,
                ...,
                shape=shape,
                i=i,
            )
            L_part: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            L_part = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, j1, j2, j3, j4: (
                    (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 10, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(j1, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 3, dtype=xp.uint64, device=device
                                        )
                                    )
                                ),
                            )
                        )
                        + (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 58, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(j2, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 3, dtype=xp.uint64, device=device
                                        )
                                    )
                                ),
                            )
                        )
                    )
                    + (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 106, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(j3, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 3, dtype=xp.uint64, device=device
                                        )
                                    )
                                ),
                            )
                        )
                        + (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 154, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(j4, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 3, dtype=xp.uint64, device=device
                                        )
                                    )
                                ),
                            )
                        )
                    )
                ),
                L_part,
                ...,
                shape=shape,
                j1=j1,
                j2=j2,
                j3=j3,
                j4=j4,
            )
            L_part_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            L_part_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, j1, j2, j3, j4: (
                    (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (
                                    (xp.full(shape, 10, dtype=xp.uint64, device=device))
                                    + (
                                        (xp.astype(j1, xp.uint64))
                                        * (
                                            xp.full(
                                                shape, 3, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                )
                                + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                            )
                        )
                        + (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (
                                    (xp.full(shape, 58, dtype=xp.uint64, device=device))
                                    + (
                                        (xp.astype(j2, xp.uint64))
                                        * (
                                            xp.full(
                                                shape, 3, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                )
                                + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                    + (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (
                                    (
                                        xp.full(
                                            shape, 106, dtype=xp.uint64, device=device
                                        )
                                    )
                                    + (
                                        (xp.astype(j3, xp.uint64))
                                        * (
                                            xp.full(
                                                shape, 3, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                )
                                + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                            )
                        )
                        + (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (
                                    (
                                        xp.full(
                                            shape, 154, dtype=xp.uint64, device=device
                                        )
                                    )
                                    + (
                                        (xp.astype(j4, xp.uint64))
                                        * (
                                            xp.full(
                                                shape, 3, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                )
                                + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                ),
                L_part_0,
                ...,
                shape=shape,
                j1=j1,
                j2=j2,
                j3=j3,
                j4=j4,
            )
            L_part_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            L_part_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, j1, j2, j3, j4: (
                    (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (
                                    (xp.full(shape, 10, dtype=xp.uint64, device=device))
                                    + (
                                        (xp.astype(j1, xp.uint64))
                                        * (
                                            xp.full(
                                                shape, 3, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                )
                                + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                            )
                        )
                        + (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (
                                    (xp.full(shape, 58, dtype=xp.uint64, device=device))
                                    + (
                                        (xp.astype(j2, xp.uint64))
                                        * (
                                            xp.full(
                                                shape, 3, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                )
                                + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                    + (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (
                                    (
                                        xp.full(
                                            shape, 106, dtype=xp.uint64, device=device
                                        )
                                    )
                                    + (
                                        (xp.astype(j3, xp.uint64))
                                        * (
                                            xp.full(
                                                shape, 3, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                )
                                + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                            )
                        )
                        + (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (
                                    (
                                        xp.full(
                                            shape, 154, dtype=xp.uint64, device=device
                                        )
                                    )
                                    + (
                                        (xp.astype(j4, xp.uint64))
                                        * (
                                            xp.full(
                                                shape, 3, dtype=xp.uint64, device=device
                                            )
                                        )
                                    )
                                )
                                + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                            )
                        )
                    )
                ),
                L_part_0_1,
                ...,
                shape=shape,
                j1=j1,
                j2=j2,
                j3=j3,
                j4=j4,
            )
            t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dt: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cond_0_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, ix: (
                    (
                        _utils._cast_bool(
                            xp,
                            (
                                xp.astype(
                                    _utils._view_float64_as_uint64(xp, ix), xp.int64
                                )
                            )
                            < (
                                xp.full(
                                    shape,
                                    5084563979301289984,
                                    dtype=xp.int64,
                                    device=device,
                                )
                            ),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (_utils._view_float64_as_uint64(xp, ix))
                            < (
                                xp.full(
                                    shape,
                                    13826050856027422720,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        )
                    )
                ),
                cond_0_0_0,
                ...,
                shape=shape,
                ix=ix,
            )
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, cond_0_0_0: cond_0_0_0,
                cond_0_1_0,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0):
                impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                l_dt: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                l_dt = [dt]
                impure_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x, l_dt: twosum(
                        xp,
                        shape,
                        device,
                        xp.full(shape, 1.0, dtype=xp.float64, device=device),
                        x,
                        l_dt,
                    ),
                    impure_0_1_2_3,
                    ...,
                    shape=shape,
                    x=x,
                    l_dt=l_dt,
                )
                dt = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, l_dt: l_dt[0],
                    dt,
                    ...,
                    shape=shape,
                    l_dt=l_dt,
                )
                t = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, impure_0_1_2_3: impure_0_1_2_3,
                    t,
                    ...,
                    shape=shape,
                    impure_0_1_2_3=impure_0_1_2_3,
                )
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, dt: _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float64_as_uint64(xp, dt))
                            << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                        )
                        == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    dt=dt,
                )
                if xp.any(cond_0_1_2_0):
                    dt = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, 0.0, dtype=xp.float64, device=device
                        ),
                        dt,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_0_1,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1):
                cond_0_1_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, ix: _utils._cast_bool(
                        xp,
                        (xp.astype(_utils._view_float64_as_uint64(xp, ix), xp.int64))
                        >= (
                            xp.full(
                                shape,
                                5084563979301289984,
                                dtype=xp.int64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_0_0,
                    ...,
                    shape=shape,
                    ix=ix,
                )
                cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, cond_0_1_0_0: cond_0_1_0_0,
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1):
                    t = _utils._apply_where_with_out(
                        xp, cond_0_1_2_0_1, lambda shape, x: x, t, ..., shape=shape, x=x
                    )

                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, cond_0_1_0_0: ~(cond_0_1_0_0),
                    cond_0_1_2_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1_2):
                    t = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, x: (
                            (xp.full(shape, 1.0, dtype=xp.float64, device=device)) + (x)
                        ),
                        t,
                        ...,
                        shape=shape,
                        x=x,
                    )

                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                dt = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, 0.0, dtype=xp.float64, device=device),
                    dt,
                    ...,
                    shape=shape,
                )

            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            t = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, t, je: _utils._view_uint64_as_float64(
                    xp,
                    (_utils._view_float64_as_uint64(xp, t))
                    - (
                        (xp.astype(je, xp.uint64))
                        << (xp.full(shape, 52, dtype=xp.uint64, device=device))
                    ),
                ),
                t,
                ...,
                shape=shape,
                t=t,
                je=je,
            )
            t12: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t12 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, j1, j2: (
                    (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 202, dtype=xp.uint64, device=device))
                            + (xp.astype(j1, xp.uint64)),
                        )
                    )
                    * (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 218, dtype=xp.uint64, device=device))
                            + (xp.astype(j2, xp.uint64)),
                        )
                    )
                ),
                t12,
                ...,
                shape=shape,
                j1=j1,
                j2=j2,
            )
            t34: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t34 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, j3, j4: (
                    (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 234, dtype=xp.uint64, device=device))
                            + (xp.astype(j3, xp.uint64)),
                        )
                    )
                    * (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 250, dtype=xp.uint64, device=device))
                            + (xp.astype(j4, xp.uint64)),
                        )
                    )
                ),
                t34,
                ...,
                shape=shape,
                j3=j3,
                j4=j4,
            )
            th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, t12, t34: (t12) * (t34),
                th,
                ...,
                shape=shape,
                t12=t12,
                t34=t34,
            )
            tl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, t12, t34, th: _utils.mul_add_float64(xp, t12, t34, -(th)),
                tl,
                ...,
                shape=shape,
                t12=t12,
                t34=t34,
                th=th,
            )
            dh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dh = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, th, t: (th) * (t),
                dh,
                ...,
                shape=shape,
                th=th,
                t=t,
            )
            dl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dl = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, th, t, dh: _utils.mul_add_float64(xp, th, t, -(dh)),
                dl,
                ...,
                shape=shape,
                th=th,
                t=t,
                dh=dh,
            )
            sh_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            sh_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, tl, t: (tl) * (t),
                sh_0,
                ...,
                shape=shape,
                tl=tl,
                t=t,
            )
            sl_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            sl_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, tl, t, sh_0: _utils.mul_add_float64(xp, tl, t, -(sh_0)),
                sl_0,
                ...,
                shape=shape,
                tl=tl,
                t=t,
                sh_0=sh_0,
            )
            xl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            xh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            e_xl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_xl = [xl]
            impure_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, dh, dl, e_xl: fasttwosum(
                    xp,
                    shape,
                    device,
                    (dh) - (xp.full(shape, 1.0, dtype=xp.float64, device=device)),
                    dl,
                    e_xl,
                ),
                impure_0_1_2_3_4,
                ...,
                shape=shape,
                dh=dh,
                dl=dl,
                e_xl=e_xl,
            )
            xl = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, e_xl: e_xl[0],
                xl,
                ...,
                shape=shape,
                e_xl=e_xl,
            )
            xh = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, impure_0_1_2_3_4: impure_0_1_2_3_4,
                xh,
                ...,
                shape=shape,
                impure_0_1_2_3_4=impure_0_1_2_3_4,
            )
            impure_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            e_xl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_xl_0 = [xl]
            impure_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, xh, xl, sh_0, sl_0, e_xl_0: fastsum(
                    xp, shape, device, xh, xl, sh_0, sl_0, e_xl_0
                ),
                impure_0_1_2_3_4_5,
                ...,
                shape=shape,
                xh=xh,
                xl=xl,
                sh_0=sh_0,
                sl_0=sl_0,
                e_xl_0=e_xl_0,
            )
            xl = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, e_xl_0: e_xl_0[0],
                xl,
                ...,
                shape=shape,
                e_xl_0=e_xl_0,
            )
            xh = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, impure_0_1_2_3_4_5: impure_0_1_2_3_4_5,
                xh,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5=impure_0_1_2_3_4_5,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, dt: _utils._cast_bool(
                    xp,
                    (_utils._view_float64_as_uint64(xp, dt))
                    != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                dt=dt,
            )
            if xp.any(cond_0_1_0_1_2):
                dt = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, dt, je: _utils._view_uint64_as_float64(
                        xp,
                        (_utils._view_float64_as_uint64(xp, dt))
                        - (
                            (xp.astype(je, xp.uint64))
                            << (xp.full(shape, 52, dtype=xp.uint64, device=device))
                        ),
                    ),
                    dt,
                    ...,
                    shape=shape,
                    dt=dt,
                    je=je,
                )
                ddh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                ddh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, th, dt: (th) * (dt),
                    ddh,
                    ...,
                    shape=shape,
                    th=th,
                    dt=dt,
                )
                ddl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                ddl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, th, dt, ddh, tl: (
                        (_utils.mul_add_float64(xp, th, dt, -(ddh))) + ((tl) * (dt))
                    ),
                    ddl,
                    ...,
                    shape=shape,
                    th=th,
                    dt=dt,
                    ddh=ddh,
                    tl=tl,
                )
                impure_0_1_2_3_4_5_6: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                e_xl_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                e_xl_0_1 = [xl]
                impure_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, xh, xl, ddh, ddl, e_xl_0_1: fastsum(
                        xp, shape, device, xh, xl, ddh, ddl, e_xl_0_1
                    ),
                    impure_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                    xh=xh,
                    xl=xl,
                    ddh=ddh,
                    ddl=ddl,
                    e_xl_0_1=e_xl_0_1,
                )
                xl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, e_xl_0_1: e_xl_0_1[0],
                    xl,
                    ...,
                    shape=shape,
                    e_xl_0_1=e_xl_0_1,
                )
                xh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, impure_0_1_2_3_4_5_6: impure_0_1_2_3_4_5_6,
                    xh,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6=impure_0_1_2_3_4_5_6,
                )

            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            sl_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, xh: (
                    (xh)
                    * (
                        (
                            (
                                xp.full(
                                    shape,
                                    -0.16666666666666666,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (xh)
                                * (
                                    xp.full(
                                        shape,
                                        0.14285714285714285,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (
                            ((xh) * (xh))
                            * (
                                (
                                    xp.full(
                                        shape,
                                        -0.12500000001309675,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (xh)
                                    * (
                                        xp.full(
                                            shape,
                                            0.11111111112421457,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                ),
                sl_0,
                ...,
                shape=shape,
                xh=xh,
            )
            impure_0_1_2_3_4_5_6_7: _utils.ShapedArray[
                Shape, Device, _utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            l_sl_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_sl_0_1 = [sl_0]
            impure_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, xh, xl, l_sl_0_1: polydd(
                    xp,
                    shape,
                    device,
                    xh,
                    xl,
                    xp.full(shape, 5, dtype=xp.int32, device=device),
                    xp.full(shape, 266, dtype=xp.uint64, device=device),
                    l_sl_0_1,
                ),
                impure_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                xh=xh,
                xl=xl,
                l_sl_0_1=l_sl_0_1,
            )
            sl_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, l_sl_0_1: l_sl_0_1[0],
                sl_0,
                ...,
                shape=shape,
                l_sl_0_1=l_sl_0_1,
            )
            sh_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, impure_0_1_2_3_4_5_6_7: impure_0_1_2_3_4_5_6_7,
                sh_0,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7=impure_0_1_2_3_4_5_6_7,
            )
            impure_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[
                Shape, Device, _utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            l_sl_0_1_2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_sl_0_1_2 = [sl_0]
            impure_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, xh, xl, sh_0, sl_0, l_sl_0_1_2: muldd(
                    xp, shape, device, xh, xl, sh_0, sl_0, l_sl_0_1_2
                ),
                impure_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                xh=xh,
                xl=xl,
                sh_0=sh_0,
                sl_0=sl_0,
                l_sl_0_1_2=l_sl_0_1_2,
            )
            sl_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, l_sl_0_1_2: l_sl_0_1_2[0],
                sl_0,
                ...,
                shape=shape,
                l_sl_0_1_2=l_sl_0_1_2,
            )
            sh_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, impure_0_1_2_3_4_5_6_7_8: impure_0_1_2_3_4_5_6_7_8,
                sh_0,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8=impure_0_1_2_3_4_5_6_7_8,
            )
            cond_0_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, je: _utils._cast_bool(
                    xp, (je) != (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond_0_0_0_1,
                ...,
                shape=shape,
                je=je,
            )
            cond_0_1_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, cond_0_0_0_1: cond_0_0_0_1,
                cond_0_1_0_1_2_3,
                ...,
                shape=shape,
                cond_0_0_0_1=cond_0_0_0_1,
            )
            if xp.any(cond_0_1_0_1_2_3):
                ln22 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, je: (
                        (
                            xp.full(
                                shape,
                                0.6931471805601177,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (xp.astype(je, xp.float64))
                    ),
                    ln22,
                    ...,
                    shape=shape,
                    je=je,
                )
                ln21 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, je: (
                        (
                            xp.full(
                                shape,
                                -1.7239444525615996e-13,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (xp.astype(je, xp.float64))
                    ),
                    ln21,
                    ...,
                    shape=shape,
                    je=je,
                )
                ln20 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, je: (
                        (
                            xp.full(
                                shape,
                                1.1612227229362532e-26,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (xp.astype(je, xp.float64))
                    ),
                    ln20,
                    ...,
                    shape=shape,
                    je=je,
                )
                ln22 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, ln22, L_part_0_1: (ln22) + (L_part_0_1),
                    ln22,
                    ...,
                    shape=shape,
                    ln22=ln22,
                    L_part_0_1=L_part_0_1,
                )
                impure_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                e_ln20_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                e_ln20_0 = [ln20]
                impure_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, ln21, ln20, L_part_0, L_part, e_ln20_0: fastsum(
                        xp, shape, device, ln21, ln20, L_part_0, L_part, e_ln20_0
                    ),
                    impure_0_1_2_3_4_5_6_7_8_9,
                    ...,
                    shape=shape,
                    ln21=ln21,
                    ln20=ln20,
                    L_part_0=L_part_0,
                    L_part=L_part,
                    e_ln20_0=e_ln20_0,
                )
                ln20 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, e_ln20_0: e_ln20_0[0],
                    ln20,
                    ...,
                    shape=shape,
                    e_ln20_0=e_ln20_0,
                )
                ln21 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, impure_0_1_2_3_4_5_6_7_8_9: (
                        impure_0_1_2_3_4_5_6_7_8_9
                    ),
                    ln21,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7_8_9=impure_0_1_2_3_4_5_6_7_8_9,
                )

            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, cond_0_0_0_1: ~(cond_0_0_0_1),
                cond_0_1_0_1_2_3_4,
                ...,
                shape=shape,
                cond_0_0_0_1=cond_0_0_0_1,
            )
            if xp.any(cond_0_1_0_1_2_3_4):
                ln22 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape, L_part_0_1: L_part_0_1,
                    ln22,
                    ...,
                    shape=shape,
                    L_part_0_1=L_part_0_1,
                )
                ln21 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape, L_part_0: L_part_0,
                    ln21,
                    ...,
                    shape=shape,
                    L_part_0=L_part_0,
                )
                ln20 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape, L_part: L_part,
                    ln20,
                    ...,
                    shape=shape,
                    L_part=L_part,
                )

            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            impure_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[
                Shape, Device, _utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            l_ln20: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_ln20 = [ln20]
            impure_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, ln21, ln20, sh_0, sl_0, l_ln20: sum(
                    xp, shape, device, ln21, ln20, sh_0, sl_0, l_ln20
                ),
                impure_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                shape=shape,
                ln21=ln21,
                ln20=ln20,
                sh_0=sh_0,
                sl_0=sl_0,
                l_ln20=l_ln20,
            )
            ln20 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, l_ln20: l_ln20[0],
                ln20,
                ...,
                shape=shape,
                l_ln20=l_ln20,
            )
            ln21 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10: (
                    impure_0_1_2_3_4_5_6_7_8_9_10
                ),
                ln21,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9_10=impure_0_1_2_3_4_5_6_7_8_9_10,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        impure_0_1_2_3_4_5_6_7_8_9_10_11: _utils.ShapedArray[
            Shape, Device, _utils.float64
        ] = xp.zeros(shape, dtype=xp.float64, device=device)
        e_ln21: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        e_ln21 = [ln21]
        impure_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ln22, ln21, e_ln21: fasttwosum(
                xp, shape, device, ln22, ln21, e_ln21
            ),
            impure_0_1_2_3_4_5_6_7_8_9_10_11,
            ...,
            shape=shape,
            ln22=ln22,
            ln21=ln21,
            e_ln21=e_ln21,
        )
        ln21 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e_ln21: e_ln21[0],
            ln21,
            ...,
            shape=shape,
            e_ln21=e_ln21,
        )
        ln22 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11: (
                impure_0_1_2_3_4_5_6_7_8_9_10_11
            ),
            ln22,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5_6_7_8_9_10_11=impure_0_1_2_3_4_5_6_7_8_9_10_11,
        )
        impure_0_1_2_3_4_5_6_7_8_9_10_11_12: _utils.ShapedArray[
            Shape, Device, _utils.float64
        ] = xp.zeros(shape, dtype=xp.float64, device=device)
        e_ln20_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        e_ln20_0_1 = [ln20]
        impure_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ln21, ln20, e_ln20_0_1: fasttwosum(
                xp, shape, device, ln21, ln20, e_ln20_0_1
            ),
            impure_0_1_2_3_4_5_6_7_8_9_10_11_12,
            ...,
            shape=shape,
            ln21=ln21,
            ln20=ln20,
            e_ln20_0_1=e_ln20_0_1,
        )
        ln20 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e_ln20_0_1: e_ln20_0_1[0],
            ln20,
            ...,
            shape=shape,
            e_ln20_0_1=e_ln20_0_1,
        )
        ln21 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12: (
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12
            ),
            ln21,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5_6_7_8_9_10_11_12=impure_0_1_2_3_4_5_6_7_8_9_10_11_12,
        )
        t_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ln21: ln21,
            t_0,
            ...,
            shape=shape,
            ln21=ln21,
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t_0: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float64_as_uint64(xp, t_0))
                    & (xp.full(shape, 1048575, dtype=xp.uint64, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            t_0=t_0,
        )
        if xp.any(cond_0_1_2_3):
            w: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            w = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, ln20: ln20,
                w,
                ...,
                shape=shape,
                ln20=ln20,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, w, t_0: _utils._cast_bool(
                    xp,
                    (
                        (
                            (_utils._view_float64_as_uint64(xp, w))
                            ^ (_utils._view_float64_as_uint64(xp, t_0))
                        )
                        >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
                    )
                    != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                w=w,
                t_0=t_0,
            )
            cond_0_1_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, cond_0_0_1: cond_0_0_1,
                cond_0_1_0_1_2_3_4_5,
                ...,
                shape=shape,
                cond_0_0_1=cond_0_0_1,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5):
                t_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape, t_0: _utils._view_uint64_as_float64(
                        xp,
                        (_utils._view_float64_as_uint64(xp, t_0))
                        - (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    t_0,
                    ...,
                    shape=shape,
                    t_0=t_0,
                )

            cond_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, cond_0_0_1: ~(cond_0_0_1),
                cond_0_1_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                cond_0_0_1=cond_0_0_1,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6):
                t_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6,
                    lambda shape, t_0: _utils._view_uint64_as_float64(
                        xp,
                        (_utils._view_float64_as_uint64(xp, t_0))
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    t_0,
                    ...,
                    shape=shape,
                    t_0=t_0,
                )

            cond_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            ln21 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, t_0: t_0,
                ln21,
                ...,
                shape=shape,
                t_0=t_0,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ln22, ln21: (ln22) + (ln21),
            out,
            ...,
            shape=shape,
            ln22=ln22,
            ln21=ln21,
        )
        r_return = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    return out


def log1p[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    """Correctly rounded log(1+x) for binary64 values."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = log1p_impl(xp, shape, device, x)
    return out


def log1p_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix = x
    ax: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ax = (_utils._view_float64_as_uint64(xp, ix)) << (
        xp.full(shape, 1, dtype=xp.uint64, device=device)
    )
    ln1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ln0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    eps: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r_return: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils._cast_bool(
                xp,
                (ax)
                < (xp.full(shape, 9178336040581070848, dtype=xp.uint64, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            ax=ax,
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: cond,
            cond_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0):
            cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax)
                    < (
                        xp.full(
                            shape, 8736983277098762240, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1):
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ax: _utils._cast_bool(
                        xp, (ax) == (xp.full(shape, 0, dtype=xp.uint64, device=device))
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                if xp.any(cond_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp, cond_0_1_2, lambda shape, x: x, out, ..., shape=shape, x=x
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                res: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                res = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, x: _utils.mul_add_float64(
                        xp,
                        xp.abs(x),
                        xp.full(
                            shape,
                            -5.551115123125783e-17,
                            dtype=xp.float64,
                            device=device,
                        ),
                        x,
                    ),
                    res,
                    ...,
                    shape=shape,
                    x=x,
                )
                out = _utils._apply_where_with_out(
                    xp, cond_0_1, lambda shape, res: res, out, ..., shape=shape, res=res
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1,
                    ...,
                    shape=shape,
                )

            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            x2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            x2 = _utils._apply_where_with_out(
                xp, cond_0, lambda shape, x: (x) * (x), x2, ..., shape=shape, x=x
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax)
                    < (
                        xp.full(
                            shape, 9106278446543142912, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0,
                ...,
                shape=shape,
                ax=ax,
            )
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, cond_0_0: cond_0_0,
                cond_0_1_0,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_0):
                ln1 = _utils._apply_where_with_out(
                    xp, cond_0_1_0, lambda shape, x: x, ln1, ..., shape=shape, x=x
                )
                eps = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x: (
                        (
                            xp.full(
                                shape,
                                8.809142651444724e-20,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (x)
                    ),
                    eps,
                    ...,
                    shape=shape,
                    x=x,
                )
                cond_0_1_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, ax: _utils._cast_bool(
                        xp,
                        (ax)
                        < (
                            xp.full(
                                shape,
                                9026117451808505856,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_0_0,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, cond_0_1_0_0: cond_0_1_0_0,
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0):
                    ln0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, x2, x: (
                            (x2)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        -0.5000000000000516,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (x)
                                    * (
                                        xp.full(
                                            shape,
                                            0.33333333333338494,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        ),
                        ln0,
                        ...,
                        shape=shape,
                        x2=x2,
                        x=x,
                    )

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, cond_0_1_0_0: ~(cond_0_1_0_0),
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1):
                    ln0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, x2, x: (
                            (x2)
                            * (
                                (
                                    (
                                        xp.full(
                                            shape,
                                            -0.49999999999999983,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (x)
                                        * (
                                            xp.full(
                                                shape,
                                                0.3333333333333331,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                                + (
                                    (x2)
                                    * (
                                        (
                                            xp.full(
                                                shape,
                                                -0.2500000124176421,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (x)
                                            * (
                                                xp.full(
                                                    shape,
                                                    0.20000001241526807,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                )
                            )
                        ),
                        ln0,
                        ...,
                        shape=shape,
                        x2=x2,
                        x=x,
                    )

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, cond_0_0: ~(cond_0_0),
                cond_0_1_0_1,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_0_1):
                x3: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                x3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, x2, x: (x2) * (x),
                    x3,
                    ...,
                    shape=shape,
                    x2=x2,
                    x=x,
                )
                x4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                x4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, x2: (x2) * (x2),
                    x4,
                    ...,
                    shape=shape,
                    x2=x2,
                )
                hx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                hx = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, x: (
                        (xp.full(shape, -0.5, dtype=xp.float64, device=device)) * (x)
                    ),
                    hx,
                    ...,
                    shape=shape,
                    x=x,
                )
                ln1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, hx, x: _utils.mul_add_float64(xp, hx, x, x),
                    ln1,
                    ...,
                    shape=shape,
                    hx=hx,
                    x=x,
                )
                ln0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, hx, x, ln1: _utils.mul_add_float64(
                        xp, hx, x, (x) - (ln1)
                    ),
                    ln0,
                    ...,
                    shape=shape,
                    hx=hx,
                    x=x,
                    ln1=ln1,
                )
                f: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                f = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, x, x2, x4: (
                        (
                            (
                                (
                                    xp.full(
                                        shape,
                                        0.3333333333333333,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (x)
                                    * (
                                        xp.full(
                                            shape,
                                            -0.25,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                            + (
                                (x2)
                                * (
                                    (
                                        xp.full(
                                            shape,
                                            0.20000000000001175,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (
                                        (x)
                                        * (
                                            xp.full(
                                                shape,
                                                -0.16666666666668725,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                    )
                                )
                            )
                        )
                        + (
                            (x4)
                            * (
                                (
                                    (
                                        (
                                            xp.full(
                                                shape,
                                                0.14285714283910433,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (x)
                                            * (
                                                xp.full(
                                                    shape,
                                                    -0.1249999999746985,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                    + (
                                        (x2)
                                        * (
                                            (
                                                xp.full(
                                                    shape,
                                                    0.11111112429520291,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (x)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        -0.10000001594045592,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                        )
                                    )
                                )
                                + (
                                    (x4)
                                    * (
                                        (
                                            (
                                                xp.full(
                                                    shape,
                                                    0.09090414682710687,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (x)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        -0.08332796485529335,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                        )
                                        + (
                                            (x2)
                                            * (
                                                (
                                                    xp.full(
                                                        shape,
                                                        0.07784130897129093,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (x)
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            -0.07234720451604476,
                                                            dtype=xp.float64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    ),
                    f,
                    ...,
                    shape=shape,
                    x=x,
                    x2=x2,
                    x4=x4,
                )
                ln0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, ln0, x3, f: (ln0) + ((x3) * (f)),
                    ln0,
                    ...,
                    shape=shape,
                    ln0=ln0,
                    x3=x3,
                    f=f,
                )
                eps = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, x3: (
                        (x3)
                        * (
                            xp.full(
                                shape,
                                3.7990444123892075e-16,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    ),
                    eps,
                    ...,
                    shape=shape,
                    x3=x3,
                )

            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: ~(cond),
            cond_0_0_1,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0_0_1):
            t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dt: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cond_0_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, ix: (
                    (
                        _utils._cast_bool(
                            xp,
                            (
                                xp.astype(
                                    _utils._view_float64_as_uint64(xp, ix), xp.int64
                                )
                            )
                            < (
                                xp.full(
                                    shape,
                                    4845873199050653696,
                                    dtype=xp.int64,
                                    device=device,
                                )
                            ),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (_utils._view_float64_as_uint64(xp, ix))
                            < (
                                xp.full(
                                    shape,
                                    13830554455654793216,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        )
                    )
                ),
                cond_0_0_0,
                ...,
                shape=shape,
                ix=ix,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, cond_0_0_0: cond_0_0_0,
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2):
                impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                e_dt: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                e_dt = [dt]
                impure = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, x, e_dt: fasttwosum(
                        xp,
                        shape,
                        device,
                        xp.full(shape, 1.0, dtype=xp.float64, device=device),
                        x,
                        e_dt,
                    ),
                    impure,
                    ...,
                    shape=shape,
                    x=x,
                    e_dt=e_dt,
                )
                dt = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, e_dt: e_dt[0],
                    dt,
                    ...,
                    shape=shape,
                    e_dt=e_dt,
                )
                t = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, impure: impure,
                    t,
                    ...,
                    shape=shape,
                    impure=impure,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_0_1_2_3,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2_3):
                cond_0_1_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, ix: _utils._cast_bool(
                        xp,
                        (_utils._view_float64_as_uint64(xp, ix))
                        < (
                            xp.full(
                                shape,
                                5084563979301289984,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_0_0_1,
                    ...,
                    shape=shape,
                    ix=ix,
                )
                cond_0_1_2_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, cond_0_1_0_0_1: cond_0_1_0_0_1,
                    cond_0_1_2_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1_0_0_1=cond_0_1_0_0_1,
                )
                if xp.any(cond_0_1_2_0_1_2):
                    t = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape, x: x,
                        t,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    dt = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, 1.0, dtype=xp.float64, device=device
                        ),
                        dt,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, cond_0_1_0_0_1: ~(cond_0_1_0_0_1),
                    cond_0_1_2_0_1_2_3,
                    ...,
                    shape=shape,
                    cond_0_1_0_0_1=cond_0_1_0_0_1,
                )
                if xp.any(cond_0_1_2_0_1_2_3):
                    cond_0_1_2_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_0_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, ix: _utils._cast_bool(
                            xp,
                            (_utils._view_float64_as_uint64(xp, ix))
                            < (
                                xp.full(
                                    shape,
                                    9218868437227405312,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_2_0_0,
                        ...,
                        shape=shape,
                        ix=ix,
                    )
                    cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, cond_0_1_2_0_0: cond_0_1_2_0_0,
                        cond_0_1_2_3,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                    )
                    if xp.any(cond_0_1_2_3):
                        t = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, x: x,
                            t,
                            ...,
                            shape=shape,
                            x=x,
                        )
                        dt = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape: xp.full(
                                shape, 0.0, dtype=xp.float64, device=device
                            ),
                            dt,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2_3,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, cond_0_1_2_0_0: ~(cond_0_1_2_0_0),
                        cond_0_1_2_3_0,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                    )
                    if xp.any(cond_0_1_2_3_0):
                        cond_0_1_2_3_4: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, ax: _utils._cast_bool(
                                xp,
                                (ax)
                                > (
                                    xp.full(
                                        shape,
                                        18437736874454810624,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2_3_4,
                            ...,
                            shape=shape,
                            ax=ax,
                        )
                        if xp.any(cond_0_1_2_3_4):
                            out = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4,
                                lambda shape, x: (x) + (x),
                                out,
                                ...,
                                shape=shape,
                                x=x,
                            )
                            r_return = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4,
                                lambda shape: xp.full(
                                    shape, True, dtype=xp.bool, device=device
                                ),
                                r_return,
                                ...,
                                shape=shape,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4,
                                lambda shape: xp.full(
                                    shape, False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4,
                                ...,
                                shape=shape,
                            )

                        cond_0_1_2_3_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_0: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, ix: _utils._cast_bool(
                                xp,
                                (_utils._view_float64_as_uint64(xp, ix))
                                == (
                                    xp.full(
                                        shape,
                                        9218868437227405312,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2_3_4_0,
                            ...,
                            shape=shape,
                            ix=ix,
                        )
                        if xp.any(cond_0_1_2_3_4_0):
                            out = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0,
                                lambda shape, x: x,
                                out,
                                ...,
                                shape=shape,
                                x=x,
                            )
                            r_return = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0,
                                lambda shape: xp.full(
                                    shape, True, dtype=xp.bool, device=device
                                ),
                                r_return,
                                ...,
                                shape=shape,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_3_4_0 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0,
                                lambda shape: xp.full(
                                    shape, False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_0,
                                ...,
                                shape=shape,
                            )

                        cond_0_1_2_3_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_0_1: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0_1 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, ix: _utils._cast_bool(
                                xp,
                                (_utils._view_float64_as_uint64(xp, ix))
                                == (
                                    xp.full(
                                        shape,
                                        13830554455654793216,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2_3_4_0_1,
                            ...,
                            shape=shape,
                            ix=ix,
                        )
                        if xp.any(cond_0_1_2_3_4_0_1):
                            out = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1,
                                lambda shape: xp.full(
                                    shape,
                                    float("-inf"),
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                out,
                                ...,
                                shape=shape,
                            )
                            r_return = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1,
                                lambda shape: xp.full(
                                    shape, True, dtype=xp.bool, device=device
                                ),
                                r_return,
                                ...,
                                shape=shape,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_3_4_0_1 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1,
                                lambda shape: xp.full(
                                    shape, False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_0_1,
                                ...,
                                shape=shape,
                            )

                        cond_0_1_2_3_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, float("nan"), dtype=xp.float64, device=device
                            ),
                            out,
                            ...,
                            shape=shape,
                        )
                        r_return = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3_0,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1_2_3,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )

                cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            j: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            j = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, t: xp.astype(
                    (_utils._view_float64_as_uint64(xp, t))
                    - (
                        xp.full(
                            shape, 4604543590893355008, dtype=xp.uint64, device=device
                        )
                    ),
                    xp.int64,
                ),
                j,
                ...,
                shape=shape,
                t=t,
            )
            j1: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            j1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, j: (
                    ((j) >> (xp.full(shape, 46, dtype=xp.int64, device=device)))
                    & (xp.full(shape, 63, dtype=xp.int64, device=device))
                ),
                j1,
                ...,
                shape=shape,
                j=j,
            )
            je: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            je = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, j: (
                    (j) >> (xp.full(shape, 52, dtype=xp.int64, device=device))
                ),
                je,
                ...,
                shape=shape,
                j=j,
            )
            eoff: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            eoff = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, je: xp.astype(
                    (xp.astype(je, xp.uint64))
                    << (xp.full(shape, 52, dtype=xp.uint64, device=device)),
                    xp.int64,
                ),
                eoff,
                ...,
                shape=shape,
                je=je,
            )
            rs: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            rs = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, j1: _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 276, dtype=xp.uint64, device=device))
                    + (xp.astype(j1, xp.uint64)),
                ),
                rs,
                ...,
                shape=shape,
                j1=j1,
            )
            cond_0_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, je: _utils._cast_bool(
                    xp, (je) < (xp.full(shape, 1022, dtype=xp.int64, device=device))
                ),
                cond_0_0_0_1,
                ...,
                shape=shape,
                je=je,
            )
            cond_0_1_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, cond_0_0_0_1: cond_0_0_0_1,
                cond_0_1_0_1_2_3_4,
                ...,
                shape=shape,
                cond_0_0_0_1=cond_0_0_0_1,
            )
            if xp.any(cond_0_1_0_1_2_3_4):
                rs = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape, rs, eoff: _utils._view_uint64_as_float64(
                        xp,
                        (_utils._view_float64_as_uint64(xp, rs))
                        - (xp.astype(eoff, xp.uint64)),
                    ),
                    rs,
                    ...,
                    shape=shape,
                    rs=rs,
                    eoff=eoff,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, cond_0_0_0_1: ~(cond_0_0_0_1),
                cond_0_1_0_1_2_3_4_5,
                ...,
                shape=shape,
                cond_0_0_0_1=cond_0_0_0_1,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5):
                rs = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape, rs: _utils._view_uint64_as_float64(
                        xp,
                        (_utils._view_float64_as_uint64(xp, rs))
                        - (
                            xp.full(
                                shape,
                                4598175219545276416,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    rs,
                    ...,
                    shape=shape,
                    rs=rs,
                )
                t = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape, t, je: (
                        (t)
                        * (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 340, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (je)
                                        - (
                                            xp.full(
                                                shape,
                                                1022,
                                                dtype=xp.int64,
                                                device=device,
                                            )
                                        ),
                                        xp.uint64,
                                    )
                                ),
                            )
                        )
                    ),
                    t,
                    ...,
                    shape=shape,
                    t=t,
                    je=je,
                )
                dt = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape, dt, je: (
                        (dt)
                        * (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 340, dtype=xp.uint64, device=device))
                                + (
                                    xp.astype(
                                        (je)
                                        - (
                                            xp.full(
                                                shape,
                                                1022,
                                                dtype=xp.int64,
                                                device=device,
                                            )
                                        ),
                                        xp.uint64,
                                    )
                                ),
                            )
                        )
                    ),
                    dt,
                    ...,
                    shape=shape,
                    dt=dt,
                    je=je,
                )

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            dh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, rs, t: (rs) * (t),
                dh,
                ...,
                shape=shape,
                rs=rs,
                t=t,
            )
            dl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, rs, t, dh, dt: (
                    (_utils.mul_add_float64(xp, rs, t, -(dh))) + ((rs) * (dt))
                ),
                dl,
                ...,
                shape=shape,
                rs=rs,
                t=t,
                dh=dh,
                dt=dt,
            )
            xl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            xh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_xl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_xl = [xl]
            impure_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, dh, dl, e_xl: fasttwosum(
                    xp,
                    shape,
                    device,
                    (dh) - (xp.full(shape, 1.0, dtype=xp.float64, device=device)),
                    dl,
                    e_xl,
                ),
                impure_0,
                ...,
                shape=shape,
                dh=dh,
                dl=dl,
                e_xl=e_xl,
            )
            xl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, e_xl: e_xl[0],
                xl,
                ...,
                shape=shape,
                e_xl=e_xl,
            )
            xh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, impure_0: impure_0,
                xh,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            x2_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            x2_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, xh: (xh) * (xh),
                x2_0,
                ...,
                shape=shape,
                xh=xh,
            )
            xl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, xl, x2_0, xh: (
                    (xl)
                    + (
                        (x2_0)
                        * (
                            (
                                (
                                    xp.full(
                                        shape,
                                        -0.5000000000000068,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (xh)
                                    * (
                                        xp.full(
                                            shape,
                                            0.3333333333332143,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                            + (
                                (x2_0)
                                * (
                                    (
                                        (
                                            xp.full(
                                                shape,
                                                -0.2499999994364062,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (xh)
                                            * (
                                                xp.full(
                                                    shape,
                                                    0.20000000456291744,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                        )
                                    )
                                    + (
                                        (x2_0)
                                        * (
                                            (
                                                xp.full(
                                                    shape,
                                                    -0.16668167978041729,
                                                    dtype=xp.float64,
                                                    device=device,
                                                )
                                            )
                                            + (
                                                (xh)
                                                * (
                                                    xp.full(
                                                        shape,
                                                        0.1428137457240121,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    )
                ),
                xl,
                ...,
                shape=shape,
                xl=xl,
                x2_0=x2_0,
                xh=xh,
            )
            L1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            L1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, je: (
                    (
                        xp.full(
                            shape, 0.6931471805601177, dtype=xp.float64, device=device
                        )
                    )
                    * (xp.astype(je, xp.float64))
                ),
                L1,
                ...,
                shape=shape,
                je=je,
            )
            L0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            L0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, je: (
                    (
                        xp.full(
                            shape,
                            -1.7239444525614835e-13,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                    * (xp.astype(je, xp.float64))
                ),
                L0,
                ...,
                shape=shape,
                je=je,
            )
            ln1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, j1, L1: (
                    (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (
                                (xp.full(shape, 343, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(j1, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 2, dtype=xp.uint64, device=device
                                        )
                                    )
                                )
                            )
                            + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                        )
                    )
                    + (L1)
                ),
                ln1,
                ...,
                shape=shape,
                j1=j1,
                L1=L1,
            )
            ln0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, j1, L0: (
                    (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 343, dtype=xp.uint64, device=device))
                            + (
                                (xp.astype(j1, xp.uint64))
                                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            ),
                        )
                    )
                    + (L0)
                ),
                ln0,
                ...,
                shape=shape,
                j1=j1,
                L0=L0,
            )
            impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_ln0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_ln0 = [ln0]
            impure_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, ln1, ln0, xh, xl, e_ln0: fastsum(
                    xp, shape, device, ln1, ln0, xh, xl, e_ln0
                ),
                impure_0_1,
                ...,
                shape=shape,
                ln1=ln1,
                ln0=ln0,
                xh=xh,
                xl=xl,
                e_ln0=e_ln0,
            )
            ln0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, e_ln0: e_ln0[0],
                ln0,
                ...,
                shape=shape,
                e_ln0=e_ln0,
            )
            ln1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, impure_0_1: impure_0_1,
                ln1,
                ...,
                shape=shape,
                impure_0_1=impure_0_1,
            )
            eps = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape: xp.full(
                    shape, 4.404571325722362e-20, dtype=xp.float64, device=device
                ),
                eps,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        lb: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        lb = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ln1, ln0, eps: (ln1) + ((ln0) - (eps)),
            lb,
            ...,
            shape=shape,
            ln1=ln1,
            ln0=ln0,
            eps=eps,
        )
        ub: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ub = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ln1, ln0, eps: (ln1) + ((ln0) + (eps)),
            ub,
            ...,
            shape=shape,
            ln1=ln1,
            ln0=ln0,
            eps=eps,
        )
        cond_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lb, ub: _utils._cast_bool(xp, (lb) != (ub)),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            lb=lb,
            ub=ub,
        )
        if xp.any(cond_0_1_2_3_4_5):
            impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, x, lb: as_log1p_refine(xp, shape, device, x, lb),
                impure_0_1_2,
                ...,
                shape=shape,
                x=x,
                lb=lb,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, impure_0_1_2: impure_0_1_2,
                out,
                ...,
                shape=shape,
                impure_0_1_2=impure_0_1_2,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5,
                ...,
                shape=shape,
            )

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, lb: lb, out, ..., shape=shape, lb=lb
        )
        r_return = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    return out
