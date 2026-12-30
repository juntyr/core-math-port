# Correctly rounded e^x-1 function for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary64/expm1/expm1.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["expm1"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[460]], utils.float64]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0.11941886519949067, dtype=xp.float64, device=device),
                xp.full(shape, 0.2754060095862775, dtype=xp.float64, device=device),
                xp.full(shape, 0.27755765846625235, dtype=xp.float64, device=device),
                xp.full(shape, 0.2890189893844592, dtype=xp.float64, device=device),
                xp.full(shape, 0.37641383522340355, dtype=xp.float64, device=device),
                xp.full(shape, 0.3864676908333609, dtype=xp.float64, device=device),
                xp.full(shape, 0.4342466565055342, dtype=xp.float64, device=device),
                xp.full(shape, 0.5006933289508785, dtype=xp.float64, device=device),
                xp.full(shape, 0.837522455340574, dtype=xp.float64, device=device),
                xp.full(shape, 0.9072748486163491, dtype=xp.float64, device=device),
                xp.full(shape, 4.613042960553475, dtype=xp.float64, device=device),
                xp.full(shape, 6.0598594832526835, dtype=xp.float64, device=device),
                xp.full(shape, 16.55983372179868, dtype=xp.float64, device=device),
                xp.full(shape, 17.83500450381271, dtype=xp.float64, device=device),
                xp.full(shape, 28.26876911181362, dtype=xp.float64, device=device),
                xp.full(shape, 37.862797029174125, dtype=xp.float64, device=device),
                xp.full(shape, 49.229206176268114, dtype=xp.float64, device=device),
                xp.full(shape, 94.5946582241399, dtype=xp.float64, device=device),
                xp.full(shape, 143.5266815223847, dtype=xp.float64, device=device),
                xp.full(shape, 170.40063412375622, dtype=xp.float64, device=device),
                xp.full(shape, 170.71172754077605, dtype=xp.float64, device=device),
                xp.full(shape, 301.663664262519, dtype=xp.float64, device=device),
                xp.full(shape, 414.48199762232366, dtype=xp.float64, device=device),
                xp.full(shape, 470.2797657541442, dtype=xp.float64, device=device),
                xp.full(shape, 535.5022871124662, dtype=xp.float64, device=device),
                xp.full(shape, -0.10437659580587229, dtype=xp.float64, device=device),
                xp.full(shape, -0.26719162429499793, dtype=xp.float64, device=device),
                xp.full(shape, -0.2727912012622591, dtype=xp.float64, device=device),
                xp.full(shape, -0.31963083006878507, dtype=xp.float64, device=device),
                xp.full(shape, -0.36778644247009107, dtype=xp.float64, device=device),
                xp.full(shape, -0.3776469183707618, dtype=xp.float64, device=device),
                xp.full(shape, -0.40383574410560363, dtype=xp.float64, device=device),
                xp.full(shape, -0.5382665940940305, dtype=xp.float64, device=device),
                xp.full(shape, -0.5681328666204585, dtype=xp.float64, device=device),
                xp.full(shape, -0.9300183637496172, dtype=xp.float64, device=device),
                xp.full(shape, -1.0403571407112755, dtype=xp.float64, device=device),
                xp.full(shape, -1.1664532184587633, dtype=xp.float64, device=device),
                xp.full(shape, -1.8912684161004483, dtype=xp.float64, device=device),
                xp.full(shape, 0.16666666666666666, dtype=xp.float64, device=device),
                xp.full(shape, 9.251858538542969e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.041666666666666664, dtype=xp.float64, device=device),
                xp.full(shape, 2.312964634635329e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.008333333333333333, dtype=xp.float64, device=device),
                xp.full(shape, 1.1564823173247946e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.001388888888888889, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.3005439427021786e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0001984126984126984, dtype=xp.float64, device=device),
                xp.full(shape, 1.7209547147978358e-22, dtype=xp.float64, device=device),
                xp.full(shape, 2.48015873015873e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.1496993363906636e-23, dtype=xp.float64, device=device),
                xp.full(shape, 2.7557319223985893e-6, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8583040755160046e-22, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.755731922398589e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.4805440528173178e-23, dtype=xp.float64, device=device),
                xp.full(shape, 2.5052108385441717e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.4639725357390741e-24, dtype=xp.float64, device=device),
                xp.full(shape, 2.0876756987867674e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.8498580855208408e-25, dtype=xp.float64, device=device),
                xp.full(shape, 1.6059043836822621e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.2583393781282993e-26, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, -1.523477860336858e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0108892860517005, dtype=xp.float64, device=device),
                xp.full(shape, 5.1092250289734445e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0218971486541166, dtype=xp.float64, device=device),
                xp.full(shape, 7.60083887402709e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0330248790212284, dtype=xp.float64, device=device),
                xp.full(shape, 8.551889705537964e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0442737824274138, dtype=xp.float64, device=device),
                xp.full(shape, 1.7593257387720916e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0556451783605572, dtype=xp.float64, device=device),
                xp.full(shape, -7.899853966841582e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0671404006768237, dtype=xp.float64, device=device),
                xp.full(shape, -6.656660436056593e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0787607977571199, dtype=xp.float64, device=device),
                xp.full(shape, -3.046782079812471e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0905077326652577, dtype=xp.float64, device=device),
                xp.full(shape, 5.2660368715706944e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.102382583307841, dtype=xp.float64, device=device),
                xp.full(shape, 1.0410278456845571e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1143867425958924, dtype=xp.float64, device=device),
                xp.full(shape, 5.165856758795456e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1265216186082418, dtype=xp.float64, device=device),
                xp.full(shape, 8.912812676025407e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1387886347566916, dtype=xp.float64, device=device),
                xp.full(shape, 3.250710218863828e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1511892299529827, dtype=xp.float64, device=device),
                xp.full(shape, 3.829204836924094e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1637248587775775, dtype=xp.float64, device=device),
                xp.full(shape, 5.554203254218078e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1763969916502812, dtype=xp.float64, device=device),
                xp.full(shape, 3.982015231465646e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.189207115002721, dtype=xp.float64, device=device),
                xp.full(shape, 6.644981499252301e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.202156731452703, dtype=xp.float64, device=device),
                xp.full(shape, -7.712630692681488e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.215247359980469, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8987816313025296e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.22848053610687, dtype=xp.float64, device=device),
                xp.full(shape, 4.658027591836937e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.241857812073484, dtype=xp.float64, device=device),
                xp.full(
                    shape, -6.7113898212968784e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.255380757024691, dtype=xp.float64, device=device),
                xp.full(shape, 2.667932131342186e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.2690509571917332, dtype=xp.float64, device=device),
                xp.full(shape, 1.713594918243561e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.2828700160787783, dtype=xp.float64, device=device),
                xp.full(shape, 2.5382502794888315e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.2968395546510096, dtype=xp.float64, device=device),
                xp.full(shape, -7.181536135519455e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3109612115247644, dtype=xp.float64, device=device),
                xp.full(shape, -2.858731210038861e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3252366431597413, dtype=xp.float64, device=device),
                xp.full(shape, 8.927282594831731e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.339667524053303, dtype=xp.float64, device=device),
                xp.full(shape, 7.700948379802988e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3542555469368927, dtype=xp.float64, device=device),
                xp.full(shape, 9.593797919118849e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3690024229745905, dtype=xp.float64, device=device),
                xp.full(shape, -6.770511658794785e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.383909881963832, dtype=xp.float64, device=device),
                xp.full(shape, -9.614213209051323e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3989796725383112, dtype=xp.float64, device=device),
                xp.full(shape, -9.667293313452913e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4142135623730951, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2031642489053654e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.42961333839197, dtype=xp.float64, device=device),
                xp.full(shape, -3.023758134993988e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4451808069770467, dtype=xp.float64, device=device),
                xp.full(shape, -5.600377186075217e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.460917794180647, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.4839945568927964e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.4768261459394993, dtype=xp.float64, device=device),
                xp.full(shape, 1.4192920154284036e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4929077282912648, dtype=xp.float64, device=device),
                xp.full(shape, -1.016455327754295e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.5091644275934228, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1024941712342561e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.5255981507445384, dtype=xp.float64, device=device),
                xp.full(shape, 7.94983480969762e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.5422108254079407, dtype=xp.float64, device=device),
                xp.full(shape, 3.7812070533575275e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.559004400237837, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0136916471278304e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.5759808451078865, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0094406542311962e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.593142151342267, dtype=xp.float64, device=device),
                xp.full(shape, 2.4707192569797888e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.6104903319492543, dtype=xp.float64, device=device),
                xp.full(shape, -6.712955084707083e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.6280274218573478, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0125679913674774e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.645755478153965, dtype=xp.float64, device=device),
                xp.full(shape, 5.890992696713101e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.6636765803267364, dtype=xp.float64, device=device),
                xp.full(shape, 8.199010020581498e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.681792830507429, dtype=xp.float64, device=device),
                xp.full(shape, -8.0237193703977e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.7001063537185235, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8513804182631107e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.718619298122478, dtype=xp.float64, device=device),
                xp.full(shape, 3.164389299292957e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7373338352737062, dtype=xp.float64, device=device),
                xp.full(shape, 2.960140695448874e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7562521603732995, dtype=xp.float64, device=device),
                xp.full(shape, 6.429731796556571e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7753764925265212, dtype=xp.float64, device=device),
                xp.full(shape, 1.822745842791209e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7947090750031072, dtype=xp.float64, device=device),
                xp.full(shape, -9.969531538920349e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8142521755003989, dtype=xp.float64, device=device),
                xp.full(shape, 3.2831072242456266e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8340080864093424, dtype=xp.float64, device=device),
                xp.full(shape, 9.761887490727594e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8539791250833855, dtype=xp.float64, device=device),
                xp.full(shape, -6.122763413004143e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8741676341103, dtype=xp.float64, device=device),
                xp.full(shape, 3.40340353521653e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8945759815869656, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0619946056195964e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.9152065613971474, dtype=xp.float64, device=device),
                xp.full(shape, 1.0332385960676326e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.9360617934922943, dtype=xp.float64, device=device),
                xp.full(shape, 8.960767791036667e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.9571441241754002, dtype=xp.float64, device=device),
                xp.full(shape, 4.0388753109278167e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.978456026387951, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 9.336185335478462e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0001692397053021, dtype=xp.float64, device=device),
                xp.full(shape, -5.141333931318957e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0003385080526823, dtype=xp.float64, device=device),
                xp.full(shape, 6.962424022020573e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0005078050469876, dtype=xp.float64, device=device),
                xp.full(shape, -5.115123297685667e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0006771306930664, dtype=xp.float64, device=device),
                xp.full(shape, 8.422990024586488e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0008464849957674, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8245220747761684e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.001015867959941, dtype=xp.float64, device=device),
                xp.full(shape, -7.180424565592133e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0011852795904375, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8973728416792996e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0013547198921082, dtype=xp.float64, device=device),
                xp.full(shape, 9.06044106726912e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0015241888698057, dtype=xp.float64, device=device),
                xp.full(shape, -7.17327634990032e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0016936865283832, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3307196246722662e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0018632128726943, dtype=xp.float64, device=device),
                xp.full(shape, 2.572692594322112e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.002032767907594, dtype=xp.float64, device=device),
                xp.full(shape, -3.929937785484517e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.002202351637938, dtype=xp.float64, device=device),
                xp.full(shape, 8.461377247994717e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0023719640685822, dtype=xp.float64, device=device),
                xp.full(shape, -4.19488324163994e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0025416052043845, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6366159286922646e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0027112750502025, dtype=xp.float64, device=device),
                xp.full(shape, -2.610944063243938e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0028809736108952, dtype=xp.float64, device=device),
                xp.full(shape, 1.7530784779823324e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0030507008913223, dtype=xp.float64, device=device),
                xp.full(shape, 5.753923525628267e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0032204568963443, dtype=xp.float64, device=device),
                xp.full(shape, -8.684922005117958e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0033902416308227, dtype=xp.float64, device=device),
                xp.full(shape, 9.490035430981776e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0035600550996193, dtype=xp.float64, device=device),
                xp.full(shape, -8.710380605818421e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0037298973075977, dtype=xp.float64, device=device),
                xp.full(shape, 3.4958916958571545e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.003899768259621, dtype=xp.float64, device=device),
                xp.full(shape, 9.753787549840241e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.004069667960554, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0576221196292857e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0042395964152628, dtype=xp.float64, device=device),
                xp.full(shape, 4.209188738127126e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0044095536286128, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6700166857554785e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0045795396054717, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6231463554124514e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0047495543507072, dtype=xp.float64, device=device),
                xp.full(shape, 2.3028539278028114e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.004919597869188, dtype=xp.float64, device=device),
                xp.full(shape, 1.6418046976773032e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0050896701657839, dtype=xp.float64, device=device),
                xp.full(shape, 3.726698431828413e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.005259771245365, dtype=xp.float64, device=device),
                xp.full(shape, 9.499186535455033e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0054299011128027, dtype=xp.float64, device=device),
                xp.full(shape, -8.680931314444582e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0056000597729693, dtype=xp.float64, device=device),
                xp.full(shape, 4.0005474910301175e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.005770247230737, dtype=xp.float64, device=device),
                xp.full(shape, 7.190499111509974e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.00594046349098, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3908068671065786e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.006110708558573, dtype=xp.float64, device=device),
                xp.full(shape, -8.14020864257305e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.006280982438391, dtype=xp.float64, device=device),
                xp.full(shape, -5.762151043749534e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.00645128513531, dtype=xp.float64, device=device),
                xp.full(shape, 6.745278477310458e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0066216166542072, dtype=xp.float64, device=device),
                xp.full(shape, 1.8998557240346293e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0067919769999607, dtype=xp.float64, device=device),
                xp.full(shape, -9.637430032316406e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.006962366177449, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2528654462453979e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0071327841915512, dtype=xp.float64, device=device),
                xp.full(shape, 3.020578887843694e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.007303231047148, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.8693942586085655e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0074737067491204, dtype=xp.float64, device=device),
                xp.full(shape, 5.224029937687454e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0076442113023503, dtype=xp.float64, device=device),
                xp.full(shape, -9.361543551478456e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0078147447117207, dtype=xp.float64, device=device),
                xp.full(shape, -8.65251323306195e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.007985306982115, dtype=xp.float64, device=device),
                xp.full(shape, -3.252058756084308e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0081558981184175, dtype=xp.float64, device=device),
                xp.full(shape, -9.917232268060916e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0083265181255139, dtype=xp.float64, device=device),
                xp.full(shape, -7.136047404162522e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0084971670082898, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7268683712243217e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0086678447716324, dtype=xp.float64, device=device),
                xp.full(shape, -6.619954693673941e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0088385514204294, dtype=xp.float64, device=device),
                xp.full(shape, 3.56545690151302e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0090092869595693, dtype=xp.float64, device=device),
                xp.full(shape, 3.717310013708818e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0091800513939415, dtype=xp.float64, device=device),
                xp.full(shape, 7.062572406825526e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0093508447284363, dtype=xp.float64, device=device),
                xp.full(shape, -1.432141230342882e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0095216669679448, dtype=xp.float64, device=device),
                xp.full(shape, 1.566818801313411e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0096925181173586, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1043695780393687e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0098633981815708, dtype=xp.float64, device=device),
                xp.full(shape, -5.767317427160398e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0100343071654745, dtype=xp.float64, device=device),
                xp.full(shape, 4.8354849784403835e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0102052450739643, dtype=xp.float64, device=device),
                xp.full(shape, 7.015121289715441e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0103762119119353, dtype=xp.float64, device=device),
                xp.full(shape, 7.161802873619573e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0105472076842836, dtype=xp.float64, device=device),
                xp.full(shape, 1.0504659134084051e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.010718232395906, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.5, dtype=xp.float64, device=device),
                xp.full(shape, 2.2752803697148587e-30, dtype=xp.float64, device=device),
                xp.full(shape, 0.16666666666666666, dtype=xp.float64, device=device),
                xp.full(shape, 9.251858538539695e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.041666666666666664, dtype=xp.float64, device=device),
                xp.full(shape, 2.311375602431149e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.008333333333333333, dtype=xp.float64, device=device),
                xp.full(shape, 1.1645814375470794e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.0013888888892440137, dtype=xp.float64, device=device),
                xp.full(shape, -7.022792706270539e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.0001984126983733902, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0602991841308864e-20, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.0231869534531498e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.22119921692859512, dtype=xp.float64, device=device),
                xp.full(shape, -5.313807232301296e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.21509100668250825, dtype=xp.float64, device=device),
                xp.full(shape, 5.426586044764942e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.20893488914970404, dtype=xp.float64, device=device),
                xp.full(shape, 2.6020337682703143e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.2027304885886756, dtype=xp.float64, device=device),
                xp.full(shape, -3.661886830920417e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.19647742631093923, dtype=xp.float64, device=device),
                xp.full(shape, 5.0008114075382227e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.19017532065792075, dtype=xp.float64, device=device),
                xp.full(shape, 6.554697808700811e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.18382378697766022, dtype=xp.float64, device=device),
                xp.full(shape, -5.149396189997403e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.17742243760133536, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.7604408719539223e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.17097088181959963, dtype=xp.float64, device=device),
                xp.full(shape, 2.561592821517568e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.16446872585873495, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.8967887440685524e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.15791557285661761, dtype=xp.float64, device=device),
                xp.full(shape, 2.2088650680117402e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.15131102283849607, dtype=xp.float64, device=device),
                xp.full(shape, 1.7204900005057594e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.14465467269257748, dtype=xp.float64, device=device),
                xp.full(shape, 5.763785158040174e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.1379461161454243, dtype=xp.float64, device=device),
                xp.full(shape, 6.146598011714697e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.13118494373715683, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1452399010158893e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.12437074279646176, dtype=xp.float64, device=device),
                xp.full(shape, -5.224526916735663e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.11750309741540454, dtype=xp.float64, device=device),
                xp.full(shape, 5.530240945009792e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.11058158842404442, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.7460497709066285e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.10360579336484954, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0811956998712977e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.09657528646691327, dtype=xp.float64, device=device),
                xp.full(shape, -3.325048324577564e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.08948963861996584, dtype=xp.float64, device=device),
                xp.full(shape, 2.2920689673580445e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.08234841734818421, dtype=xp.float64, device=device),
                xp.full(shape, 1.0614261758612887e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.07515118678379518, dtype=xp.float64, device=device),
                xp.full(shape, -1.167464604196626e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.06789750764047242, dtype=xp.float64, device=device),
                xp.full(shape, -2.152447043447057e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.06058693718652419, dtype=xp.float64, device=device),
                xp.full(shape, 3.5480066918496995e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.05321902921787114, dtype=xp.float64, device=device),
                xp.full(shape, -3.392457164103672e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.04579333403081165, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.5877873473605866e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0383093983945747, dtype=xp.float64, device=device),
                xp.full(shape, -4.801151707083219e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.03076676552365587, dtype=xp.float64, device=device),
                xp.full(shape, 8.59650273368323e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.023164975049937975, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.7493026566356186e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.015503562994591547, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8192701381719798e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.007782061739756485, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 4.229455495208723e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.007843097206447935, dtype=xp.float64, device=device),
                xp.full(shape, 2.0530467874932267e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.015747708586685727, dtype=xp.float64, device=device),
                xp.full(shape, 1.8124461803844703e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0237143166023579, dtype=xp.float64, device=device),
                xp.full(shape, 2.1578125052084337e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.03174340749910265, dtype=xp.float64, device=device),
                xp.full(shape, 1.1038442468719412e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.03983547133623, dtype=xp.float64, device=device),
                xp.full(shape, -5.327900898877614e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.047991002016632756, dtype=xp.float64, device=device),
                xp.full(shape, 2.011958971782554e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.05621049731693195, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.2934210303960824e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.06449445891785943, dtype=xp.float64, device=device),
                xp.full(shape, -2.976174935473522e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.07284339243487747, dtype=xp.float64, device=device),
                xp.full(shape, -5.08832530424018e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.08125780744903965, dtype=xp.float64, device=device),
                xp.full(shape, 4.0889548002981385e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.08973821753809319, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0315852964578147e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.09828514030782587, dtype=xp.float64, device=device),
                xp.full(shape, 4.184587797682552e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.10689909742365744, dtype=xp.float64, device=device),
                xp.full(shape, 5.298211318168963e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1155806146424807, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4900036878700333e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.12433022184475073, dtype=xp.float64, device=device),
                xp.full(shape, -5.370737708558031e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.13314845306682632, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2069701773647767e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.1420358465335656, dtype=xp.float64, device=device),
                xp.full(shape, 3.7613173622701076e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1509929446911764, dtype=xp.float64, device=device),
                xp.full(shape, -9.002941214515411e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.16002029424032516, dtype=xp.float64, device=device),
                xp.full(shape, -4.156742078931154e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.16911844616950444, dtype=xp.float64, device=device),
                xp.full(shape, 5.439076284168112e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1782879557886632, dtype=xp.float64, device=device),
                xp.full(shape, 6.415816207759217e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.1875293827631006, dtype=xp.float64, device=device),
                xp.full(shape, -5.89991778046089e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.19684329114762478, dtype=xp.float64, device=device),
                xp.full(shape, 3.9295715071105525e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.20623024942098067, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.2223555445971666e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.2156908305205475, dtype=xp.float64, device=device),
                xp.full(shape, -2.822851245069697e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.2252256118773076, dtype=xp.float64, device=device),
                xp.full(shape, -3.104366491258746e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.234835175451091, dtype=xp.float64, device=device),
                xp.full(shape, 3.66171795099051e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.24452010776609512, dtype=xp.float64, device=device),
                xp.full(shape, 1.3050032175111173e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.25428099994668374, dtype=xp.float64, device=device),
                xp.full(shape, -1.541497933603795e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.2641184477534664, dtype=xp.float64, device=device),
                xp.full(shape, -3.187472928105996e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.27403305161966096, dtype=xp.float64, device=device),
                xp.full(shape, -2.133257464457841e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.2840254166877415, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)
clut_0: typing.Final[utils.Constant[tuple[typing.Literal[2]], utils.uint64]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 8571910355427349843, dtype=xp.uint64, device=device),
                xp.full(shape, 3078, dtype=xp.uint64, device=device),
            ],
            axis=0,
        )
    )
)


def fasttwosum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    y: utils.ShapedArray[Shape, Device, utils.float64],
    e: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    y = utils._copy_array(xp, y)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s = (x) + (y)
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = (s) - (x)
    e[0] = (y) - (z)
    out = s
    return out
    return out


def fastsum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    yh: utils.ShapedArray[Shape, Device, utils.float64],
    yl: utils.ShapedArray[Shape, Device, utils.float64],
    e: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = utils._copy_array(xp, xh)
    xl = utils._copy_array(xp, xl)
    yh = utils._copy_array(xp, yh)
    yl = utils._copy_array(xp, yl)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_sl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_sl = [sl]
    impure = fasttwosum(xp, shape, device, xh, yh, e_sl)
    sl = e_sl[0]
    sh = impure
    e[0] = ((xl) + (yl)) + (sl)
    out = sh
    return out
    return out


def muldd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    ch: utils.ShapedArray[Shape, Device, utils.float64],
    cl: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = utils._copy_array(xp, xh)
    xl = utils._copy_array(xp, xl)
    ch = utils._copy_array(xp, ch)
    cl = utils._copy_array(xp, cl)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    l[0] = (((ch) * (xl)) + ((cl) * (xh))) + (
        utils.mul_add_float64(xp, ch, xh, -(ahhh))
    )
    out = ahhh
    return out
    return out


def mulddd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    c: utils.ShapedArray[Shape, Device, utils.float64],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = utils._copy_array(xp, xh)
    xl = utils._copy_array(xp, xl)
    c = utils._copy_array(xp, c)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    h = (c) * (xh)
    l[0] = ((c) * (xl)) + (utils.mul_add_float64(xp, c, xh, -(h)))
    out = h
    return out
    return out


def opolydd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: utils.ShapedArray[Shape, Device, utils.float64],
    xl: utils.ShapedArray[Shape, Device, utils.float64],
    n: utils.ShapedArray[Shape, Device, utils.int32],
    c: utils.ShapedArray[Shape, Device, utils.usize],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    xh = utils._copy_array(xp, xh)
    xl = utils._copy_array(xp, xl)
    n = utils._copy_array(xp, n)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = (n) - (xp.full(shape, 1, dtype=xp.int32, device=device))
    ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ch = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (c)
        + (
            (xp.astype(i, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        ),
    )
    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cl = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (
            (c)
            + (
                (xp.astype(i, xp.uint64))
                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
            )
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    r_break = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak):
            impure: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            impure = (i := utils._assign_pre_decrement(xp, i, cond_nobreak))
            cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure: utils._cast_bool(
                    xp, (impure) < (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond,
                ...,
                shape=shape,
                impure=impure,
            )
            if xp.any(cond):
                r_break = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                    shape=shape,
                )
                if xp.all(r_break):
                    break

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond,
                    ...,
                    shape=shape,
                )

            cond_nobreak = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            impure_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_cl = [cl]
            impure_0 = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, xh, xl, ch, cl, l_cl: muldd(
                    xp, shape, device, xh, xl, ch, cl, l_cl
                ),
                impure_0,
                ...,
                shape=shape,
                xh=xh,
                xl=xl,
                ch=ch,
                cl=cl,
                l_cl=l_cl,
            )
            cl = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, l_cl: l_cl[0],
                cl,
                ...,
                shape=shape,
                l_cl=l_cl,
            )
            ch = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0: impure_0,
                ch,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            impure_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_cl = [cl]
            impure_0_1 = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, c, i, ch, cl, e_cl: fastsum(
                    xp,
                    shape,
                    device,
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (c)
                        + (
                            (xp.astype(i, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        ),
                    ),
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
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
                impure_0_1,
                ...,
                shape=shape,
                c=c,
                i=i,
                ch=ch,
                cl=cl,
                e_cl=e_cl,
            )
            cl = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, e_cl: e_cl[0],
                cl,
                ...,
                shape=shape,
                e_cl=e_cl,
            )
            ch = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0_1: impure_0_1,
                ch,
                ...,
                shape=shape,
                impure_0_1=impure_0_1,
            )

        if xp.all(r_break):
            break

    l[0] = cl
    out = ch
    return out
    return out


def opolyddd[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    n: utils.ShapedArray[Shape, Device, utils.int32],
    c: utils.ShapedArray[Shape, Device, utils.usize],
    l: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    n = utils._copy_array(xp, n)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = (n) - (xp.full(shape, 1, dtype=xp.int32, device=device))
    ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure = fasttwosum(
        xp,
        shape,
        device,
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut),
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
    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cl = (
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut),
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
    r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
        shape, dtype=xp.bool, device=device
    )
    r_break = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_nobreak: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_nobreak = xp.full(shape, True, dtype=xp.bool, device=device)
    while True:
        if xp.any(cond_nobreak):
            impure_0: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            impure_0 = (i := utils._assign_pre_decrement(xp, i, cond_nobreak))
            cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0: utils._cast_bool(
                    xp, (impure_0) < (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            if xp.any(cond):
                r_break = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_break,
                    ...,
                    shape=shape,
                )
                if xp.all(r_break):
                    break

                cond = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond,
                    ...,
                    shape=shape,
                )

            cond_nobreak = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, r_break: ~(r_break),
                cond_nobreak,
                ...,
                shape=shape,
                r_break=r_break,
            )
            impure_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_cl = [cl]
            impure_0_1 = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, ch, cl, x, l_cl: mulddd(
                    xp, shape, device, ch, cl, x, l_cl
                ),
                impure_0_1,
                ...,
                shape=shape,
                ch=ch,
                cl=cl,
                x=x,
                l_cl=l_cl,
            )
            cl = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, l_cl: l_cl[0],
                cl,
                ...,
                shape=shape,
                l_cl=l_cl,
            )
            ch = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0_1: impure_0_1,
                ch,
                ...,
                shape=shape,
                impure_0_1=impure_0_1,
            )
            impure_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_cl = [cl]
            impure_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, c, i, ch, cl, e_cl: fastsum(
                    xp,
                    shape,
                    device,
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (c)
                        + (
                            (xp.astype(i, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        ),
                    ),
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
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
            cl = utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, e_cl: e_cl[0],
                cl,
                ...,
                shape=shape,
                e_cl=e_cl,
            )
            ch = utils._apply_where_with_out(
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


def as_ldexp[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    i: utils.ShapedArray[Shape, Device, utils.int64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    i = utils._copy_array(xp, i)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix = x
    ix = utils._view_uint64_as_float64(
        xp,
        (utils._view_float64_as_uint64(xp, ix))
        + (
            (xp.astype(i, xp.uint64))
            << (xp.full(shape, 52, dtype=xp.uint64, device=device))
        ),
    )
    out = ix
    return out
    return out


def as_expm1_database[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    f: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    f = utils._copy_array(xp, f)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix = x
    a: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    a = xp.full(shape, 0, dtype=xp.int32, device=device)
    b: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    b = xp.full(shape, 37, dtype=xp.int32, device=device)
    m: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    m = xp.full(shape, 18, dtype=xp.int32, device=device)
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        r_break: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
            shape, dtype=xp.bool, device=device
        )
        r_break = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            r_break,
            ...,
            shape=shape,
        )
        cond_nobreak: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_nobreak = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_nobreak,
            ...,
            shape=shape,
        )
        while True:
            if xp.any(cond_nobreak):
                cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, a, b: utils._cast_bool(xp, (a) > (b)),
                    cond,
                    ...,
                    shape=shape,
                    a=a,
                    b=b,
                )
                if xp.any(cond):
                    r_break = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_break,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_break):
                        break

                    cond = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond,
                        ...,
                        shape=shape,
                    )

                cond_nobreak = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, r_break: ~(r_break),
                    cond_nobreak,
                    ...,
                    shape=shape,
                    r_break=r_break,
                )
                cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, m, ix: utils._cast_bool(
                        xp,
                        (
                            utils._view_float64_as_uint64(
                                xp,
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    xp.astype(m, xp.uint64),
                                ),
                            )
                        )
                        < (utils._view_float64_as_uint64(xp, ix)),
                    ),
                    cond_0,
                    ...,
                    shape=shape,
                    m=m,
                    ix=ix,
                )
                cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, cond_0: cond_0,
                    cond_0_0,
                    ...,
                    shape=shape,
                    cond_0=cond_0,
                )
                if xp.any(cond_0_0):
                    a = utils._apply_where_with_out(
                        xp,
                        cond_0_0,
                        lambda shape, m: (
                            (m) + (xp.full(shape, 1, dtype=xp.int32, device=device))
                        ),
                        a,
                        ...,
                        shape=shape,
                        m=m,
                    )

                cond_nobreak = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, r_break: ~(r_break),
                    cond_nobreak,
                    ...,
                    shape=shape,
                    r_break=r_break,
                )
                cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, cond_0: ~(cond_0),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                    cond_0=cond_0,
                )
                if xp.any(cond_0_0_1):
                    cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        shape, dtype=xp.bool, device=device
                    )
                    cond_0_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda shape, m, ix: utils._cast_bool(
                            xp,
                            (
                                utils._view_float64_as_uint64(
                                    xp,
                                    utils._index_array(
                                        xp,
                                        utils.Constant.eval(xp, device, clut),
                                        xp.astype(m, xp.uint64),
                                    ),
                                )
                            )
                            == (utils._view_float64_as_uint64(xp, ix)),
                        ),
                        cond_0_0_0,
                        ...,
                        shape=shape,
                        m=m,
                        ix=ix,
                    )
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        shape, dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda shape, cond_0_0_0: cond_0_0_0,
                        cond_0_1,
                        ...,
                        shape=shape,
                        cond_0_0_0=cond_0_0_0,
                    )
                    if xp.any(cond_0_1):
                        jf: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            shape, dtype=xp.float64, device=device
                        )
                        jf = utils._apply_where_with_out(
                            xp, cond_0_1, lambda shape, f: f, jf, ..., shape=shape, f=f
                        )
                        dr: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                            shape, dtype=xp.float64, device=device
                        )
                        dr = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape, m, jf: utils._view_uint64_as_float64(
                                xp,
                                (
                                    (
                                        (
                                            xp.full(
                                                shape,
                                                206401791260,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        )
                                        >> (xp.astype(m, xp.uint64))
                                    )
                                    << (
                                        xp.full(
                                            shape, 63, dtype=xp.uint64, device=device
                                        )
                                    )
                                )
                                | (
                                    (
                                        (
                                            (
                                                (utils._view_float64_as_uint64(xp, jf))
                                                >> (
                                                    xp.full(
                                                        shape,
                                                        52,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                            )
                                            & (
                                                xp.full(
                                                    shape,
                                                    2047,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                        - (
                                            xp.full(
                                                shape,
                                                54,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        )
                                    )
                                    << (
                                        xp.full(
                                            shape, 52, dtype=xp.uint64, device=device
                                        )
                                    )
                                ),
                            ),
                            dr,
                            ...,
                            shape=shape,
                            m=m,
                            jf=jf,
                        )
                        t: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                            shape, dtype=xp.uint64, device=device
                        )
                        t = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape, m: (
                                (
                                    (
                                        utils._index_array(
                                            xp,
                                            utils.Constant.eval(xp, device, clut_0),
                                            xp.astype(
                                                (m)
                                                >> (
                                                    xp.full(
                                                        shape,
                                                        5,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                ),
                                                xp.uint64,
                                            ),
                                        )
                                    )
                                    >> (
                                        xp.astype(
                                            (
                                                (m)
                                                << (
                                                    xp.full(
                                                        shape,
                                                        1,
                                                        dtype=xp.int32,
                                                        device=device,
                                                    )
                                                )
                                            )
                                            & (
                                                xp.full(
                                                    shape,
                                                    63,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            ),
                                            xp.uint64,
                                        )
                                    )
                                )
                                & (xp.full(shape, 3, dtype=xp.uint64, device=device))
                            ),
                            t,
                            ...,
                            shape=shape,
                            m=m,
                        )
                        k: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                            shape, dtype=xp.int64, device=device
                        )
                        k = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape: xp.full(
                                shape, -1, dtype=xp.int64, device=device
                            ),
                            k,
                            ...,
                            shape=shape,
                        )
                        break_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.ones(
                            shape, dtype=xp.bool, device=device
                        )
                        break_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            break_0,
                            ...,
                            shape=shape,
                        )
                        cond_nobreak_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                            xp.zeros(shape, dtype=xp.bool, device=device)
                        )
                        cond_nobreak_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            cond_nobreak_0,
                            ...,
                            shape=shape,
                        )
                        while True:
                            if xp.any(cond_nobreak_0):
                                cond_0_1_2: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak_0,
                                    lambda shape, k: utils._cast_bool(
                                        xp,
                                        (k)
                                        > (
                                            xp.full(
                                                shape, 1, dtype=xp.int64, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_2,
                                    ...,
                                    shape=shape,
                                    k=k,
                                )
                                if xp.any(cond_0_1_2):
                                    break_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda shape: xp.full(
                                            shape, True, dtype=xp.bool, device=device
                                        ),
                                        break_0,
                                        ...,
                                        shape=shape,
                                    )
                                    if xp.all(break_0):
                                        break

                                    cond_0_1_2 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2,
                                        lambda shape: xp.full(
                                            shape, False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2,
                                        ...,
                                        shape=shape,
                                    )

                                cond_nobreak_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak_0,
                                    lambda shape, break_0: ~(break_0),
                                    cond_nobreak_0,
                                    ...,
                                    shape=shape,
                                    break_0=break_0,
                                )
                                r: utils.ShapedArray[Shape, Device, utils.float64] = (
                                    xp.zeros(shape, dtype=xp.float64, device=device)
                                )
                                r = utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak_0,
                                    lambda shape, jf, k: utils._view_uint64_as_float64(
                                        xp,
                                        (utils._view_float64_as_uint64(xp, jf))
                                        + (xp.astype(k, xp.uint64)),
                                    ),
                                    r,
                                    ...,
                                    shape=shape,
                                    jf=jf,
                                    k=k,
                                )
                                cond_0_1_2_0: utils.ShapedArray[
                                    Shape, Device, utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak_0,
                                    lambda shape, r, t: utils._cast_bool(
                                        xp,
                                        (
                                            (utils._view_float64_as_uint64(xp, r))
                                            & (
                                                xp.full(
                                                    shape,
                                                    3,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                        == (t),
                                    ),
                                    cond_0_1_2_0,
                                    ...,
                                    shape=shape,
                                    r=r,
                                    t=t,
                                )
                                if xp.any(cond_0_1_2_0):
                                    out = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda shape, r, dr: (r) + (dr),
                                        out,
                                        ...,
                                        shape=shape,
                                        r=r,
                                        dr=dr,
                                    )
                                    break_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda shape: xp.full(
                                            shape, True, dtype=xp.bool, device=device
                                        ),
                                        break_0,
                                        ...,
                                        shape=shape,
                                    )
                                    r_return = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda shape: xp.full(
                                            shape, True, dtype=xp.bool, device=device
                                        ),
                                        r_return,
                                        ...,
                                        shape=shape,
                                    )
                                    if xp.all(r_return):
                                        return out

                                    cond_0_1_2_0 = utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda shape: xp.full(
                                            shape, False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_0,
                                        ...,
                                        shape=shape,
                                    )
                                    if xp.all(break_0):
                                        break

                                cond_nobreak_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak_0,
                                    lambda shape, break_0: ~(break_0),
                                    cond_nobreak_0,
                                    ...,
                                    shape=shape,
                                    break_0=break_0,
                                )
                                k = utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak_0,
                                    lambda shape, k: (
                                        (k)
                                        + (
                                            xp.full(
                                                shape, 1, dtype=xp.int64, device=device
                                            )
                                        )
                                    ),
                                    k,
                                    ...,
                                    shape=shape,
                                    k=k,
                                )

                            if xp.all(break_0):
                                break

                        r_break = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape, r_break, r_return: (r_break) | (r_return),
                            r_break,
                            ...,
                            shape=shape,
                            r_break=r_break,
                            r_return=r_return,
                        )
                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        r_break = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_break,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_break):
                            break

                        cond_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1,
                            ...,
                            shape=shape,
                        )

                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda shape, r_break: ~(r_break),
                        cond_0_0_1,
                        ...,
                        shape=shape,
                        r_break=r_break,
                    )
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        shape, dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda shape, cond_0_0_0: ~(cond_0_0_0),
                        cond_0_1_0,
                        ...,
                        shape=shape,
                        cond_0_0_0=cond_0_0_0,
                    )
                    if xp.any(cond_0_1_0):
                        b = utils._apply_where_with_out(
                            xp,
                            cond_0_1_0,
                            lambda shape, m: (
                                (m) - (xp.full(shape, 1, dtype=xp.int32, device=device))
                            ),
                            b,
                            ...,
                            shape=shape,
                            m=m,
                        )

                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda shape, r_break: ~(r_break),
                        cond_0_0_1,
                        ...,
                        shape=shape,
                        r_break=r_break,
                    )

                cond_nobreak = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, r_break: ~(r_break),
                    cond_nobreak,
                    ...,
                    shape=shape,
                    r_break=r_break,
                )
                m = utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, a, b: (
                        ((a) + (b))
                        >> (xp.full(shape, 1, dtype=xp.int32, device=device))
                    ),
                    m,
                    ...,
                    shape=shape,
                    a=a,
                    b=b,
                )

            if xp.all(r_break):
                break

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        out = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, f: f, out, ..., shape=shape, f=f
        )
        r_return = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            r_return,
            ...,
            shape=shape,
        )
        if xp.all(r_return):
            return out

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            cond_noreturn,
            ...,
            shape=shape,
        )

    r_return = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.all(r_return):
        return out

    cond_noreturn = xp.full(shape, False, dtype=xp.bool, device=device)
    print("not all control flow returned in as_expm1_database\n", end="")
    raise RuntimeError()


def as_expm1_accurate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix = x
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: utils._cast_bool(
                xp,
                (xp.abs(x)) < (xp.full(shape, 0.25, dtype=xp.float64, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            x=x,
        )
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: cond,
            cond_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0):
            fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            fl = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x: (
                    (x)
                    * (
                        (
                            xp.full(
                                shape,
                                1.147074559877144e-11,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (x)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        7.647163730401437e-13,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (x)
                                    * (
                                        (
                                            xp.full(
                                                shape,
                                                4.7794758077432926e-14,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (x)
                                            * (
                                                (
                                                    xp.full(
                                                        shape,
                                                        2.811458162324019e-15,
                                                        dtype=xp.float64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (x)
                                                    * (
                                                        (
                                                            xp.full(
                                                                shape,
                                                                1.5631408654506689e-16,
                                                                dtype=xp.float64,
                                                                device=device,
                                                            )
                                                        )
                                                        + (
                                                            (x)
                                                            * (
                                                                xp.full(
                                                                    shape,
                                                                    8.220634658394565e-18,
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
                            )
                        )
                    )
                ),
                fl,
                ...,
                shape=shape,
                x=x,
            )
            fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl = [fl]
            impure = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x, l_fl: opolyddd(
                    xp,
                    shape,
                    device,
                    x,
                    xp.full(shape, 11, dtype=xp.int32, device=device),
                    xp.full(shape, 38, dtype=xp.uint64, device=device),
                    l_fl,
                ),
                impure,
                ...,
                shape=shape,
                x=x,
                l_fl=l_fl,
            )
            fl = utils._apply_where_with_out(
                xp, cond_0, lambda shape, l_fl: l_fl[0], fl, ..., shape=shape, l_fl=l_fl
            )
            fh = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure: impure,
                fh,
                ...,
                shape=shape,
                impure=impure,
            )
            impure_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_fl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl_0 = [fl]
            impure_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, fh, fl, x, l_fl_0: mulddd(
                    xp, shape, device, fh, fl, x, l_fl_0
                ),
                impure_0,
                ...,
                shape=shape,
                fh=fh,
                fl=fl,
                x=x,
                l_fl_0=l_fl_0,
            )
            fl = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, l_fl_0: l_fl_0[0],
                fl,
                ...,
                shape=shape,
                l_fl_0=l_fl_0,
            )
            fh = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0: impure_0,
                fh,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            impure_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_fl_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl_0_1 = [fl]
            impure_0_1 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, fh, fl, x, l_fl_0_1: mulddd(
                    xp, shape, device, fh, fl, x, l_fl_0_1
                ),
                impure_0_1,
                ...,
                shape=shape,
                fh=fh,
                fl=fl,
                x=x,
                l_fl_0_1=l_fl_0_1,
            )
            fl = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, l_fl_0_1: l_fl_0_1[0],
                fl,
                ...,
                shape=shape,
                l_fl_0_1=l_fl_0_1,
            )
            fh = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0_1: impure_0_1,
                fh,
                ...,
                shape=shape,
                impure_0_1=impure_0_1,
            )
            impure_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_fl_0_1_2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl_0_1_2 = [fl]
            impure_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, fh, fl, x, l_fl_0_1_2: mulddd(
                    xp, shape, device, fh, fl, x, l_fl_0_1_2
                ),
                impure_0_1_2,
                ...,
                shape=shape,
                fh=fh,
                fl=fl,
                x=x,
                l_fl_0_1_2=l_fl_0_1_2,
            )
            fl = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, l_fl_0_1_2: l_fl_0_1_2[0],
                fl,
                ...,
                shape=shape,
                l_fl_0_1_2=l_fl_0_1_2,
            )
            fh = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0_1_2: impure_0_1_2,
                fh,
                ...,
                shape=shape,
                impure_0_1_2=impure_0_1_2,
            )
            hx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            hx = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x: (
                    (xp.full(shape, 0.5, dtype=xp.float64, device=device)) * (x)
                ),
                hx,
                ...,
                shape=shape,
                x=x,
            )
            x2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            x2h = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x, hx: (x) * (hx),
                x2h,
                ...,
                shape=shape,
                x=x,
                hx=hx,
            )
            x2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            x2l = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x, hx, x2h: utils.mul_add_float64(xp, x, hx, -(x2h)),
                x2l,
                ...,
                shape=shape,
                x=x,
                hx=hx,
                x2h=x2h,
            )
            impure_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_fl = [fl]
            impure_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x2h, x2l, fh, fl, e_fl: fastsum(
                    xp, shape, device, x2h, x2l, fh, fl, e_fl
                ),
                impure_0_1_2_3,
                ...,
                shape=shape,
                x2h=x2h,
                x2l=x2l,
                fh=fh,
                fl=fl,
                e_fl=e_fl,
            )
            fl = utils._apply_where_with_out(
                xp, cond_0, lambda shape, e_fl: e_fl[0], fl, ..., shape=shape, e_fl=e_fl
            )
            fh = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0_1_2_3: impure_0_1_2_3,
                fh,
                ...,
                shape=shape,
                impure_0_1_2_3=impure_0_1_2_3,
            )
            v2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            v0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            e_v2: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_v2 = [v2]
            impure_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x, fh, e_v2: fasttwosum(xp, shape, device, x, fh, e_v2),
                impure_0_1_2_3_4,
                ...,
                shape=shape,
                x=x,
                fh=fh,
                e_v2=e_v2,
            )
            v2 = utils._apply_where_with_out(
                xp, cond_0, lambda shape, e_v2: e_v2[0], v2, ..., shape=shape, e_v2=e_v2
            )
            v0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0_1_2_3_4: impure_0_1_2_3_4,
                v0,
                ...,
                shape=shape,
                impure_0_1_2_3_4=impure_0_1_2_3_4,
            )
            v1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            e_v2_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_v2_0 = [v2]
            impure_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, v2, fl, e_v2_0: fasttwosum(
                    xp, shape, device, v2, fl, e_v2_0
                ),
                impure_0_1_2_3_4_5,
                ...,
                shape=shape,
                v2=v2,
                fl=fl,
                e_v2_0=e_v2_0,
            )
            v2 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, e_v2_0: e_v2_0[0],
                v2,
                ...,
                shape=shape,
                e_v2_0=e_v2_0,
            )
            v1 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0_1_2_3_4_5: impure_0_1_2_3_4_5,
                v1,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5=impure_0_1_2_3_4_5,
            )
            impure_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            e_v1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_v1 = [v1]
            impure_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, v0, v1, e_v1: fasttwosum(xp, shape, device, v0, v1, e_v1),
                impure_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                v0=v0,
                v1=v1,
                e_v1=e_v1,
            )
            v1 = utils._apply_where_with_out(
                xp, cond_0, lambda shape, e_v1: e_v1[0], v1, ..., shape=shape, e_v1=e_v1
            )
            v0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0_1_2_3_4_5_6: impure_0_1_2_3_4_5_6,
                v0,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6=impure_0_1_2_3_4_5_6,
            )
            impure_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            e_v2_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_v2_0_1 = [v2]
            impure_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, v1, v2, e_v2_0_1: fasttwosum(
                    xp, shape, device, v1, v2, e_v2_0_1
                ),
                impure_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                v1=v1,
                v2=v2,
                e_v2_0_1=e_v2_0_1,
            )
            v2 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, e_v2_0_1: e_v2_0_1[0],
                v2,
                ...,
                shape=shape,
                e_v2_0_1=e_v2_0_1,
            )
            v1 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0_1_2_3_4_5_6_7: impure_0_1_2_3_4_5_6_7,
                v1,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7=impure_0_1_2_3_4_5_6_7,
            )
            ix = utils._apply_where_with_out(
                xp, cond_0, lambda shape, v1: v1, ix, ..., shape=shape, v1=v1
            )
            cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ix: utils._cast_bool(
                    xp,
                    (
                        (utils._view_float64_as_uint64(xp, ix))
                        & (
                            xp.full(
                                shape, 4503599627370495, dtype=xp.uint64, device=device
                            )
                        )
                    )
                    == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_1,
                ...,
                shape=shape,
                ix=ix,
            )
            if xp.any(cond_0_1):
                cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ix: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float64_as_uint64(xp, ix))
                            << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                        )
                        == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    ix=ix,
                )
                if xp.any(cond_0_1_2):
                    impure_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                        Shape, Device, utils.float64
                    ] = xp.zeros(shape, dtype=xp.float64, device=device)
                    impure_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, x, v0: as_expm1_database(
                            xp, shape, device, x, v0
                        ),
                        impure_0_1_2_3_4_5_6_7_8,
                        ...,
                        shape=shape,
                        x=x,
                        v0=v0,
                    )
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, impure_0_1_2_3_4_5_6_7_8: (
                            impure_0_1_2_3_4_5_6_7_8
                        ),
                        out,
                        ...,
                        shape=shape,
                        impure_0_1_2_3_4_5_6_7_8=impure_0_1_2_3_4_5_6_7_8,
                    )
                    r_return = utils._apply_where_with_out(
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

                    cond_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                v = utils._apply_where_with_out(
                    xp, cond_0_1, lambda shape, v2: v2, v, ..., shape=shape, v2=v2
                )
                d: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                    shape, dtype=xp.int64, device=device
                )
                d = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ix, v: xp.astype(
                        (
                            (
                                xp.astype(
                                    (
                                        (
                                            xp.astype(
                                                utils._view_float64_as_uint64(xp, ix),
                                                xp.int64,
                                            )
                                        )
                                        >> (
                                            xp.full(
                                                shape, 63, dtype=xp.int64, device=device
                                            )
                                        )
                                    )
                                    ^ (
                                        (
                                            xp.astype(
                                                utils._view_float64_as_uint64(xp, v),
                                                xp.int64,
                                            )
                                        )
                                        >> (
                                            xp.full(
                                                shape, 63, dtype=xp.int64, device=device
                                            )
                                        )
                                    ),
                                    xp.uint64,
                                )
                            )
                            << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                        )
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                        xp.int64,
                    ),
                    d,
                    ...,
                    shape=shape,
                    ix=ix,
                    v=v,
                )
                ix = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ix, d: utils._view_uint64_as_float64(
                        xp,
                        (utils._view_float64_as_uint64(xp, ix))
                        + (xp.astype(d, xp.uint64)),
                    ),
                    ix,
                    ...,
                    shape=shape,
                    ix=ix,
                    d=d,
                )
                v1 = utils._apply_where_with_out(
                    xp, cond_0_1, lambda shape, ix: ix, v1, ..., shape=shape, ix=ix
                )

            cond_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, v0, v1: (v0) + (v1),
                out,
                ...,
                shape=shape,
                v0=v0,
                v1=v1,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: ~(cond),
            cond_0_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0_0):
            t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, x: xp.round(
                    (x)
                    * (
                        xp.full(
                            shape, 5909.278887481194, dtype=xp.float64, device=device
                        )
                    )
                ),
                t,
                ...,
                shape=shape,
                x=x,
            )
            jt: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            jt = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, t: xp.astype(t, xp.int64),
                jt,
                ...,
                shape=shape,
                t=t,
            )
            i0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            i0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, jt: (
                    ((jt) >> (xp.full(shape, 6, dtype=xp.int64, device=device)))
                    & (xp.full(shape, 63, dtype=xp.int64, device=device))
                ),
                i0,
                ...,
                shape=shape,
                jt=jt,
            )
            i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            i1 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, jt: (
                    (jt) & (xp.full(shape, 63, dtype=xp.int64, device=device))
                ),
                i1,
                ...,
                shape=shape,
                jt=jt,
            )
            ie: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            ie = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, jt: (
                    (jt) >> (xp.full(shape, 12, dtype=xp.int64, device=device))
                ),
                ie,
                ...,
                shape=shape,
                jt=jt,
            )
            t0h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t0h = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, i0: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full(shape, 60, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(i0, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                ),
                t0h,
                ...,
                shape=shape,
                i0=i0,
            )
            t0l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t0l = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, i0: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 60, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i0, xp.uint64))
                        * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    ),
                ),
                t0l,
                ...,
                shape=shape,
                i0=i0,
            )
            t1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t1h = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, i1: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full(shape, 188, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(i1, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                ),
                t1h,
                ...,
                shape=shape,
                i1=i1,
            )
            t1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t1l = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, i1: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 188, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i1, xp.uint64))
                        * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    ),
                ),
                t1l,
                ...,
                shape=shape,
                i1=i1,
            )
            tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[
                Shape, Device, utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            l_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_tl = [tl]
            impure_0_1_2_3_4_5_6_7_8_9 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, t0h, t0l, t1h, t1l, l_tl: muldd(
                    xp, shape, device, t0h, t0l, t1h, t1l, l_tl
                ),
                impure_0_1_2_3_4_5_6_7_8_9,
                ...,
                shape=shape,
                t0h=t0h,
                t0l=t0l,
                t1h=t1h,
                t1l=t1l,
                l_tl=l_tl,
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, l_tl: l_tl[0],
                tl,
                ...,
                shape=shape,
                l_tl=l_tl,
            )
            th = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9: impure_0_1_2_3_4_5_6_7_8_9,
                th,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9=impure_0_1_2_3_4_5_6_7_8_9,
            )
            dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dx = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, x, t: (
                    (x)
                    - (
                        (
                            xp.full(
                                shape,
                                0.00016922538588914904,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (t)
                    )
                ),
                dx,
                ...,
                shape=shape,
                x=x,
                t=t,
            )
            dxl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dxl = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, t: (
                    (
                        xp.full(
                            shape,
                            1.0256140314162804e-14,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                    * (t)
                ),
                dxl,
                ...,
                shape=shape,
                t=t,
            )
            dxll: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dxll = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, t, dxl: (
                    (
                        (
                            xp.full(
                                shape,
                                3.2042720746546034e-31,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (t)
                    )
                    + (
                        utils.mul_add_float64(
                            xp,
                            xp.full(
                                shape,
                                1.0256140314162804e-14,
                                dtype=xp.float64,
                                device=device,
                            ),
                            t,
                            -(dxl),
                        )
                    )
                ),
                dxll,
                ...,
                shape=shape,
                t=t,
                dxl=dxl,
            )
            dxh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dxh = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, dx, dxl: (dx) + (dxl),
                dxh,
                ...,
                shape=shape,
                dx=dx,
                dxl=dxl,
            )
            dxl = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, dx, dxh, dxl, dxll: (((dx) - (dxh)) + (dxl)) + (dxll),
                dxl,
                ...,
                shape=shape,
                dx=dx,
                dxh=dxh,
                dxl=dxl,
                dxll=dxll,
            )
            fl_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            fh_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[
                Shape, Device, utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            l_fl_0_1_2_3: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl_0_1_2_3 = [fl_0]
            impure_0_1_2_3_4_5_6_7_8_9_10 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, dxh, dxl, l_fl_0_1_2_3: opolydd(
                    xp,
                    shape,
                    device,
                    dxh,
                    dxl,
                    xp.full(shape, 7, dtype=xp.int32, device=device),
                    xp.full(shape, 316, dtype=xp.uint64, device=device),
                    l_fl_0_1_2_3,
                ),
                impure_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                shape=shape,
                dxh=dxh,
                dxl=dxl,
                l_fl_0_1_2_3=l_fl_0_1_2_3,
            )
            fl_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, l_fl_0_1_2_3: l_fl_0_1_2_3[0],
                fl_0,
                ...,
                shape=shape,
                l_fl_0_1_2_3=l_fl_0_1_2_3,
            )
            fh_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10: (
                    impure_0_1_2_3_4_5_6_7_8_9_10
                ),
                fh_0,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9_10=impure_0_1_2_3_4_5_6_7_8_9_10,
            )
            impure_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                Shape, Device, utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            l_fl_0_1_2_3_4: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl_0_1_2_3_4 = [fl_0]
            impure_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, dxh, dxl, fh_0, fl_0, l_fl_0_1_2_3_4: muldd(
                    xp, shape, device, dxh, dxl, fh_0, fl_0, l_fl_0_1_2_3_4
                ),
                impure_0_1_2_3_4_5_6_7_8_9_10_11,
                ...,
                shape=shape,
                dxh=dxh,
                dxl=dxl,
                fh_0=fh_0,
                fl_0=fl_0,
                l_fl_0_1_2_3_4=l_fl_0_1_2_3_4,
            )
            fl_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, l_fl_0_1_2_3_4: l_fl_0_1_2_3_4[0],
                fl_0,
                ...,
                shape=shape,
                l_fl_0_1_2_3_4=l_fl_0_1_2_3_4,
            )
            fh_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11: (
                    impure_0_1_2_3_4_5_6_7_8_9_10_11
                ),
                fh_0,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9_10_11=impure_0_1_2_3_4_5_6_7_8_9_10_11,
            )
            impure_0_1_2_3_4_5_6_7_8_9_10_11_12: utils.ShapedArray[
                Shape, Device, utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            l_fl_0_1_2_3_4_5: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl_0_1_2_3_4_5 = [fl_0]
            impure_0_1_2_3_4_5_6_7_8_9_10_11_12 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, fh_0, fl_0, th, tl, l_fl_0_1_2_3_4_5: muldd(
                    xp, shape, device, fh_0, fl_0, th, tl, l_fl_0_1_2_3_4_5
                ),
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12,
                ...,
                shape=shape,
                fh_0=fh_0,
                fl_0=fl_0,
                th=th,
                tl=tl,
                l_fl_0_1_2_3_4_5=l_fl_0_1_2_3_4_5,
            )
            fl_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, l_fl_0_1_2_3_4_5: l_fl_0_1_2_3_4_5[0],
                fl_0,
                ...,
                shape=shape,
                l_fl_0_1_2_3_4_5=l_fl_0_1_2_3_4_5,
            )
            fh_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12: (
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12
                ),
                fh_0,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12=impure_0_1_2_3_4_5_6_7_8_9_10_11_12,
            )
            impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13: utils.ShapedArray[
                Shape, Device, utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            e_fl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_fl_0 = [fl_0]
            impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, th, tl, fh_0, fl_0, e_fl_0: fastsum(
                    xp, shape, device, th, tl, fh_0, fl_0, e_fl_0
                ),
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                ...,
                shape=shape,
                th=th,
                tl=tl,
                fh_0=fh_0,
                fl_0=fl_0,
                e_fl_0=e_fl_0,
            )
            fl_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, e_fl_0: e_fl_0[0],
                fl_0,
                ...,
                shape=shape,
                e_fl_0=e_fl_0,
            )
            fh_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13: (
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13
                ),
                fh_0,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13=impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
            )
            off: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            off = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, ie: utils._view_uint64_as_float64(
                    xp,
                    (
                        xp.astype(
                            (xp.full(shape, 3071, dtype=xp.int64, device=device))
                            - (ie),
                            xp.uint64,
                        )
                    )
                    << (xp.full(shape, 52, dtype=xp.uint64, device=device)),
                ),
                off,
                ...,
                shape=shape,
                ie=ie,
            )
            e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, ie: utils._cast_bool(
                    xp, (ie) < (xp.full(shape, 53, dtype=xp.int64, device=device))
                ),
                cond_0_0_0,
                ...,
                shape=shape,
                ie=ie,
            )
            cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, cond_0_0_0: cond_0_0_0,
                cond_0_1_0,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0):
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: utils.ShapedArray[
                    Shape, Device, utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                e_e: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_e = [e]
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, off, fh_0, e_e: fasttwosum(
                        xp, shape, device, off, fh_0, e_e
                    ),
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                    ...,
                    shape=shape,
                    off=off,
                    fh_0=fh_0,
                    e_e=e_e,
                )
                e = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, e_e: e_e[0],
                    e,
                    ...,
                    shape=shape,
                    e_e=e_e,
                )
                fh_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: (
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14
                    ),
                    fh_0,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14=impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_0_1,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1):
                cond_0_1_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, ie: utils._cast_bool(
                        xp, (ie) < (xp.full(shape, 104, dtype=xp.int64, device=device))
                    ),
                    cond_0_1_0_0,
                    ...,
                    shape=shape,
                    ie=ie,
                )
                cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, cond_0_1_0_0: cond_0_1_0_0,
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0):
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: utils.ShapedArray[
                        Shape, Device, utils.float64
                    ] = xp.zeros(shape, dtype=xp.float64, device=device)
                    e_e_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    e_e_0 = [e]
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = (
                        utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_0,
                            lambda shape, fh_0, off, e_e_0: fasttwosum(
                                xp, shape, device, fh_0, off, e_e_0
                            ),
                            impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                            ...,
                            shape=shape,
                            fh_0=fh_0,
                            off=off,
                            e_e_0=e_e_0,
                        )
                    )
                    e = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, e_e_0: e_e_0[0],
                        e,
                        ...,
                        shape=shape,
                        e_e_0=e_e_0,
                    )
                    fh_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: (
                            impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15
                        ),
                        fh_0,
                        ...,
                        shape=shape,
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15=impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                    )

                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, cond_0_1_0_0: ~(cond_0_1_0_0),
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1):
                    e = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, 0.0, dtype=xp.float64, device=device
                        ),
                        e,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            fl_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, fl_0, e: (fl_0) + (e),
                fl_0,
                ...,
                shape=shape,
                fl_0=fl_0,
                e=e,
            )
            impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16: utils.ShapedArray[
                Shape, Device, utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            e_fl_0_1: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_fl_0_1 = [fl_0]
            impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16 = (
                utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, fh_0, fl_0, e_fl_0_1: fasttwosum(
                        xp, shape, device, fh_0, fl_0, e_fl_0_1
                    ),
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                    ...,
                    shape=shape,
                    fh_0=fh_0,
                    fl_0=fl_0,
                    e_fl_0_1=e_fl_0_1,
                )
            )
            fl_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, e_fl_0_1: e_fl_0_1[0],
                fl_0,
                ...,
                shape=shape,
                e_fl_0_1=e_fl_0_1,
            )
            fh_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16: (
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16
                ),
                fh_0,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16=impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
            )
            ix = utils._apply_where_with_out(
                xp, cond_0_0, lambda shape, fl_0: fl_0, ix, ..., shape=shape, fl_0=fl_0
            )
            d_0: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
                shape, dtype=xp.uint64, device=device
            )
            d_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, ix: (
                    (
                        (utils._view_float64_as_uint64(xp, ix))
                        + (xp.full(shape, 8, dtype=xp.uint64, device=device))
                    )
                    & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device))
                ),
                d_0,
                ...,
                shape=shape,
                ix=ix,
            )
            cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, d_0: utils._cast_bool(
                    xp, (d_0) <= (xp.full(shape, 8, dtype=xp.uint64, device=device))
                ),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                d_0=d_0,
            )
            if xp.any(cond_0_1_0_1_2):
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17: utils.ShapedArray[
                    Shape, Device, utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17 = (
                    utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda shape, x, fh_0: as_expm1_database(
                            xp, shape, device, x, fh_0
                        ),
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                        ...,
                        shape=shape,
                        x=x,
                        fh_0=fh_0,
                    )
                )
                fh_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17: (
                        impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17
                    ),
                    fh_0,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17=impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18: utils.ShapedArray[
                Shape, Device, utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18 = (
                utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, fh_0, ie: as_ldexp(xp, shape, device, fh_0, ie),
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18,
                    ...,
                    shape=shape,
                    fh_0=fh_0,
                    ie=ie,
                )
            )
            fh_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18: (
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18
                ),
                fh_0,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18=impure_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18,
            )
            out = utils._apply_where_with_out(
                xp, cond_0_0, lambda shape, fh_0: fh_0, out, ..., shape=shape, fh_0=fh_0
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_0,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )

    r_return = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.all(r_return):
        return out

    cond_noreturn = xp.full(shape, False, dtype=xp.bool, device=device)
    print("not all control flow returned in as_expm1_accurate\n", end="")
    raise RuntimeError()


def expm1[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly rounded e^x-1 function for binary64 values."""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = expm1_impl(xp, shape, device, x)
    return out


def expm1_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix = x
    aix: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    aix = (utils._view_float64_as_uint64(xp, ix)) & (
        xp.full(shape, 9223372036854775807, dtype=xp.uint64, device=device)
    )
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, aix: utils._cast_bool(
                xp,
                (aix)
                < (xp.full(shape, 4598175219545276416, dtype=xp.uint64, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            aix=aix,
        )
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: cond,
            cond_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0):
            cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, aix: utils._cast_bool(
                    xp,
                    (aix)
                    < (
                        xp.full(
                            shape, 4368491638549381120, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1,
                ...,
                shape=shape,
                aix=aix,
            )
            if xp.any(cond_0_1):
                cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, aix: utils._cast_bool(
                        xp, (aix) == (xp.full(shape, 0, dtype=xp.uint64, device=device))
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    aix=aix,
                )
                if xp.any(cond_0_1_2):
                    out = utils._apply_where_with_out(
                        xp, cond_0_1_2, lambda shape, x: x, out, ..., shape=shape, x=x
                    )
                    r_return = utils._apply_where_with_out(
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

                    cond_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                res: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                res = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, x: utils.mul_add_float64(
                        xp,
                        xp.full(
                            shape,
                            5.551115123125783e-17,
                            dtype=xp.float64,
                            device=device,
                        ),
                        xp.abs(x),
                        x,
                    ),
                    res,
                    ...,
                    shape=shape,
                    x=x,
                )
                out = utils._apply_where_with_out(
                    xp, cond_0_1, lambda shape, res: res, out, ..., shape=shape, res=res
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1,
                    ...,
                    shape=shape,
                )

            cond_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            sx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            sx = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x: (
                    (xp.full(shape, 128.0, dtype=xp.float64, device=device)) * (x)
                ),
                sx,
                ...,
                shape=shape,
                x=x,
            )
            fx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            fx = utils._apply_where_with_out(
                xp, cond_0, lambda shape, sx: xp.round(sx), fx, ..., shape=shape, sx=sx
            )
            z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, sx, fx: (sx) - (fx),
                z,
                ...,
                shape=shape,
                sx=sx,
                fx=fx,
            )
            z2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            z2 = utils._apply_where_with_out(
                xp, cond_0, lambda shape, z: (z) * (z), z2, ..., shape=shape, z=z
            )
            i: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            i = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, fx: xp.astype(fx, xp.int64),
                i,
                ...,
                shape=shape,
                fx=fx,
            )
            th: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            th = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, i: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full(shape, 330, dtype=xp.uint64, device=device))
                        + (
                            (
                                xp.astype(
                                    (i)
                                    + (
                                        xp.full(
                                            shape, 32, dtype=xp.int64, device=device
                                        )
                                    ),
                                    xp.uint64,
                                )
                            )
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                ),
                th,
                ...,
                shape=shape,
                i=i,
            )
            tl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            tl = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, i: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 330, dtype=xp.uint64, device=device))
                    + (
                        (
                            xp.astype(
                                (i)
                                + (xp.full(shape, 32, dtype=xp.int64, device=device)),
                                xp.uint64,
                            )
                        )
                        * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    ),
                ),
                tl,
                ...,
                shape=shape,
                i=i,
            )
            fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            fh = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z: (
                    (z) * (xp.full(shape, 0.0078125, dtype=xp.float64, device=device))
                ),
                fh,
                ...,
                shape=shape,
                z=z,
            )
            fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            fl = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z2, z: (
                    (z2)
                    * (
                        (
                            (
                                xp.full(
                                    shape,
                                    3.0517578125e-5,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (z)
                                * (
                                    xp.full(
                                        shape,
                                        7.947285970050844e-8,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (
                            (z2)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        1.5522042910260805e-10,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z)
                                    * (
                                        (
                                            xp.full(
                                                shape,
                                                2.4253205264225237e-13,
                                                dtype=xp.float64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (z)
                                            * (
                                                xp.full(
                                                    shape,
                                                    3.1579677127348593e-16,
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
                ),
                fl,
                ...,
                shape=shape,
                z2=z2,
                z=z,
            )
            eps: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            eps = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z2: (
                    (
                        (z2)
                        * (
                            xp.full(
                                shape,
                                4.404571325722362e-20,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                    + (
                        xp.full(
                            shape,
                            4.930380657631324e-32,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
                eps,
                ...,
                shape=shape,
                z2=z2,
            )
            rl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            rh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_rl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_rl = [rl]
            impure = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, th, fh, e_rl: fasttwosum(xp, shape, device, th, fh, e_rl),
                impure,
                ...,
                shape=shape,
                th=th,
                fh=fh,
                e_rl=e_rl,
            )
            rl = utils._apply_where_with_out(
                xp, cond_0, lambda shape, e_rl: e_rl[0], rl, ..., shape=shape, e_rl=e_rl
            )
            rh = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure: impure,
                rh,
                ...,
                shape=shape,
                impure=impure,
            )
            rl = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, rl, tl, fl: (rl) + ((tl) + (fl)),
                rl,
                ...,
                shape=shape,
                rl=rl,
                tl=tl,
                fl=fl,
            )
            impure_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_fl = [fl]
            impure_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, th, tl, fh, fl, l_fl: muldd(
                    xp, shape, device, th, tl, fh, fl, l_fl
                ),
                impure_0,
                ...,
                shape=shape,
                th=th,
                tl=tl,
                fh=fh,
                fl=fl,
                l_fl=l_fl,
            )
            fl = utils._apply_where_with_out(
                xp, cond_0, lambda shape, l_fl: l_fl[0], fl, ..., shape=shape, l_fl=l_fl
            )
            fh = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0: impure_0,
                fh,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            impure_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            e_fl = [fl]
            impure_0_1 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, rh, rl, fh, fl, e_fl: fastsum(
                    xp, shape, device, rh, rl, fh, fl, e_fl
                ),
                impure_0_1,
                ...,
                shape=shape,
                rh=rh,
                rl=rl,
                fh=fh,
                fl=fl,
                e_fl=e_fl,
            )
            fl = utils._apply_where_with_out(
                xp, cond_0, lambda shape, e_fl: e_fl[0], fl, ..., shape=shape, e_fl=e_fl
            )
            fh = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0_1: impure_0_1,
                fh,
                ...,
                shape=shape,
                impure_0_1=impure_0_1,
            )
            ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ub = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, fh, fl, eps: (fh) + ((fl) + (eps)),
                ub,
                ...,
                shape=shape,
                fh=fh,
                fl=fl,
                eps=eps,
            )
            lb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            lb = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, fh, fl, eps: (fh) + ((fl) - (eps)),
                lb,
                ...,
                shape=shape,
                fh=fh,
                fl=fl,
                eps=eps,
            )
            cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ub, lb: utils._cast_bool(xp, (ub) != (lb)),
                cond_0_1_0,
                ...,
                shape=shape,
                ub=ub,
                lb=lb,
            )
            if xp.any(cond_0_1_0):
                impure_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                impure_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x: as_expm1_accurate(xp, shape, device, x),
                    impure_0_1_2,
                    ...,
                    shape=shape,
                    x=x,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, impure_0_1_2: impure_0_1_2,
                    out,
                    ...,
                    shape=shape,
                    impure_0_1_2=impure_0_1_2,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                )

            cond_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp, cond_0, lambda shape, lb: lb, out, ..., shape=shape, lb=lb
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond: ~(cond),
            cond_0_0,
            ...,
            shape=shape,
            cond=cond,
        )
        if xp.any(cond_0_0):
            cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, aix: utils._cast_bool(
                    xp,
                    (aix)
                    >= (
                        xp.full(
                            shape, 4649454530587146736, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1_0_1,
                ...,
                shape=shape,
                aix=aix,
            )
            if xp.any(cond_0_1_0_1):
                cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, aix: utils._cast_bool(
                        xp,
                        (aix)
                        > (
                            xp.full(
                                shape,
                                9218868437227405312,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    aix=aix,
                )
                if xp.any(cond_0_1_2_0):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, x: (x) + (x),
                        out,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, aix: utils._cast_bool(
                        xp,
                        (aix)
                        == (
                            xp.full(
                                shape,
                                9218868437227405312,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    aix=aix,
                )
                if xp.any(cond_0_1_2_0_1):
                    cond_0_1_2_0_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_0_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, ix: utils._cast_bool(
                            xp,
                            (
                                (utils._view_float64_as_uint64(xp, ix))
                                >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
                            )
                            != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_2_0_0,
                        ...,
                        shape=shape,
                        ix=ix,
                    )
                    cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, cond_0_1_2_0_0: cond_0_1_2_0_0,
                        cond_0_1_2_3,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                    )
                    if xp.any(cond_0_1_2_3):
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape: xp.full(
                                shape, -1.0, dtype=xp.float64, device=device
                            ),
                            out,
                            ...,
                            shape=shape,
                        )
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_2_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, cond_0_1_2_0_0: ~(cond_0_1_2_0_0),
                        cond_0_1_2_3_0,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                    )
                    if xp.any(cond_0_1_2_3_0):
                        out = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, x: x,
                            out,
                            ...,
                            shape=shape,
                            x=x,
                        )
                        r_return = utils._apply_where_with_out(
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

                        cond_0_1_2_3_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3_0,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_2_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0_1,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )

                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, ix: utils._cast_bool(
                        xp,
                        (
                            (utils._view_float64_as_uint64(xp, ix))
                            >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
                        )
                        == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1_2_0_1_2,
                    ...,
                    shape=shape,
                    ix=ix,
                )
                if xp.any(cond_0_1_2_0_1_2):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, float("inf"), dtype=xp.float64, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, ix: utils._cast_bool(
                    xp,
                    (utils._view_float64_as_uint64(xp, ix))
                    >= (
                        xp.full(
                            shape, 13853739099206662138, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                ix=ix,
            )
            if xp.any(cond_0_1_0_1_2):
                cond_0_1_2_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, ix: utils._cast_bool(
                        xp,
                        (utils._view_float64_as_uint64(xp, ix))
                        >= (
                            xp.full(
                                shape,
                                13853836650999914722,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_2_0_1_2_3,
                    ...,
                    shape=shape,
                    ix=ix,
                )
                if xp.any(cond_0_1_2_0_1_2_3):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape: xp.full(
                            shape, -1.0, dtype=xp.float64, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2_3,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, x: (
                        (
                            (
                                (
                                    (
                                        xp.full(
                                            shape,
                                            36.7368005696771,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                    + (x)
                                )
                                + (
                                    xp.full(
                                        shape,
                                        6.739832990259606e-16,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                            * (
                                xp.full(
                                    shape,
                                    8.008566259537294e-17,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                        - (
                            xp.full(
                                shape,
                                0.9999999999999999,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    ),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2,
                    ...,
                    shape=shape,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, x: xp.round(
                    (x)
                    * (
                        xp.full(
                            shape, 5909.278887481194, dtype=xp.float64, device=device
                        )
                    )
                ),
                t,
                ...,
                shape=shape,
                x=x,
            )
            jt: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            jt = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, t: xp.astype(t, xp.int64),
                jt,
                ...,
                shape=shape,
                t=t,
            )
            i0: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            i0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, jt: (
                    ((jt) >> (xp.full(shape, 6, dtype=xp.int64, device=device)))
                    & (xp.full(shape, 63, dtype=xp.int64, device=device))
                ),
                i0,
                ...,
                shape=shape,
                jt=jt,
            )
            i1: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            i1 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, jt: (
                    (jt) & (xp.full(shape, 63, dtype=xp.int64, device=device))
                ),
                i1,
                ...,
                shape=shape,
                jt=jt,
            )
            ie: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            ie = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, jt: (
                    (jt) >> (xp.full(shape, 12, dtype=xp.int64, device=device))
                ),
                ie,
                ...,
                shape=shape,
                jt=jt,
            )
            t0h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t0h = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, i0: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full(shape, 60, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(i0, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                ),
                t0h,
                ...,
                shape=shape,
                i0=i0,
            )
            t0l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t0l = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, i0: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 60, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i0, xp.uint64))
                        * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    ),
                ),
                t0l,
                ...,
                shape=shape,
                i0=i0,
            )
            t1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t1h = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, i1: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full(shape, 188, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(i1, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                ),
                t1h,
                ...,
                shape=shape,
                i1=i1,
            )
            t1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t1l = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, i1: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 188, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i1, xp.uint64))
                        * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    ),
                ),
                t1l,
                ...,
                shape=shape,
                i1=i1,
            )
            tl_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            th_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_tl: list[utils.ShapedArray[Shape, Device, utils.float64]]
            l_tl = [tl_0]
            impure_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, t0h, t0l, t1h, t1l, l_tl: muldd(
                    xp, shape, device, t0h, t0l, t1h, t1l, l_tl
                ),
                impure_0_1_2_3,
                ...,
                shape=shape,
                t0h=t0h,
                t0l=t0l,
                t1h=t1h,
                t1l=t1l,
                l_tl=l_tl,
            )
            tl_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, l_tl: l_tl[0],
                tl_0,
                ...,
                shape=shape,
                l_tl=l_tl,
            )
            th_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, impure_0_1_2_3: impure_0_1_2_3,
                th_0,
                ...,
                shape=shape,
                impure_0_1_2_3=impure_0_1_2_3,
            )
            dx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dx = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, x, t: (
                    (
                        (x)
                        - (
                            (
                                xp.full(
                                    shape,
                                    0.00016922538588914904,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (t)
                        )
                    )
                    + (
                        (
                            xp.full(
                                shape,
                                1.0256140314162804e-14,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (t)
                    )
                ),
                dx,
                ...,
                shape=shape,
                x=x,
                t=t,
            )
            dx2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dx2 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, dx: (dx) * (dx),
                dx2,
                ...,
                shape=shape,
                dx=dx,
            )
            p: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            p = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, dx, dx2: (
                    (
                        (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                        + (
                            (dx)
                            * (xp.full(shape, 0.5, dtype=xp.float64, device=device))
                        )
                    )
                    + (
                        (dx2)
                        * (
                            (
                                xp.full(
                                    shape,
                                    0.16666666674124284,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (dx)
                                * (
                                    xp.full(
                                        shape,
                                        0.04166666665427057,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                    )
                ),
                p,
                ...,
                shape=shape,
                dx=dx,
                dx2=dx2,
            )
            fh_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            fh_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, th_0: th_0,
                fh_0,
                ...,
                shape=shape,
                th_0=th_0,
            )
            tx: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            tx = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, th_0, dx: (th_0) * (dx),
                tx,
                ...,
                shape=shape,
                th_0=th_0,
                dx=dx,
            )
            fl_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            fl_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, tl_0, tx, p: (tl_0) + ((tx) * (p)),
                fl_0,
                ...,
                shape=shape,
                tl_0=tl_0,
                tx=tx,
                p=p,
            )
            eps_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            eps_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, th_0: (
                    (xp.full(shape, 1.64e-19, dtype=xp.float64, device=device)) * (th_0)
                ),
                eps_0,
                ...,
                shape=shape,
                th_0=th_0,
            )
            off: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            off = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, ie: utils._view_uint64_as_float64(
                    xp,
                    (
                        xp.astype(
                            (xp.full(shape, 3071, dtype=xp.int64, device=device))
                            - (ie),
                            xp.uint64,
                        )
                    )
                    << (xp.full(shape, 52, dtype=xp.uint64, device=device)),
                ),
                off,
                ...,
                shape=shape,
                ie=ie,
            )
            e: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, ie: utils._cast_bool(
                    xp, (ie) < (xp.full(shape, 53, dtype=xp.int64, device=device))
                ),
                cond_0_0_0,
                ...,
                shape=shape,
                ie=ie,
            )
            cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, cond_0_0_0: cond_0_0_0,
                cond_0_1_0_1_2_3,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2_3):
                impure_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                e_e: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_e = [e]
                impure_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, off, fh_0, e_e: fasttwosum(
                        xp, shape, device, off, fh_0, e_e
                    ),
                    impure_0_1_2_3_4,
                    ...,
                    shape=shape,
                    off=off,
                    fh_0=fh_0,
                    e_e=e_e,
                )
                e = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, e_e: e_e[0],
                    e,
                    ...,
                    shape=shape,
                    e_e=e_e,
                )
                fh_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, impure_0_1_2_3_4: impure_0_1_2_3_4,
                    fh_0,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4=impure_0_1_2_3_4,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, cond_0_0_0: ~(cond_0_0_0),
                cond_0_1_0_1_2_3_4,
                ...,
                shape=shape,
                cond_0_0_0=cond_0_0_0,
            )
            if xp.any(cond_0_1_0_1_2_3_4):
                cond_0_1_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape, ie: utils._cast_bool(
                        xp, (ie) < (xp.full(shape, 75, dtype=xp.int64, device=device))
                    ),
                    cond_0_1_0_0,
                    ...,
                    shape=shape,
                    ie=ie,
                )
                cond_0_1_2_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape, cond_0_1_0_0: cond_0_1_0_0,
                    cond_0_1_2_0_1_2_3_4,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4):
                    impure_0_1_2_3_4_5: utils.ShapedArray[
                        Shape, Device, utils.float64
                    ] = xp.zeros(shape, dtype=xp.float64, device=device)
                    e_e_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
                    e_e_0 = [e]
                    impure_0_1_2_3_4_5 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, fh_0, off, e_e_0: fasttwosum(
                            xp, shape, device, fh_0, off, e_e_0
                        ),
                        impure_0_1_2_3_4_5,
                        ...,
                        shape=shape,
                        fh_0=fh_0,
                        off=off,
                        e_e_0=e_e_0,
                    )
                    e = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, e_e_0: e_e_0[0],
                        e,
                        ...,
                        shape=shape,
                        e_e_0=e_e_0,
                    )
                    fh_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4,
                        lambda shape, impure_0_1_2_3_4_5: impure_0_1_2_3_4_5,
                        fh_0,
                        ...,
                        shape=shape,
                        impure_0_1_2_3_4_5=impure_0_1_2_3_4_5,
                    )

                cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape, cond_0_1_0_0: ~(cond_0_1_0_0),
                    cond_0_1_2_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0_1_2_3_4_5):
                    e = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2_3_4_5,
                        lambda shape: xp.full(
                            shape, 0.0, dtype=xp.float64, device=device
                        ),
                        e,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2_3_4,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            fl_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, fl_0, e: (fl_0) + (e),
                fl_0,
                ...,
                shape=shape,
                fl_0=fl_0,
                e=e,
            )
            ub_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ub_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, fh_0, fl_0, eps_0: (fh_0) + ((fl_0) + (eps_0)),
                ub_0,
                ...,
                shape=shape,
                fh_0=fh_0,
                fl_0=fl_0,
                eps_0=eps_0,
            )
            lb_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            lb_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, fh_0, fl_0, eps_0: (fh_0) + ((fl_0) - (eps_0)),
                lb_0,
                ...,
                shape=shape,
                fh_0=fh_0,
                fl_0=fl_0,
                eps_0=eps_0,
            )
            cond_0_1_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, ub_0, lb_0: utils._cast_bool(xp, (ub_0) != (lb_0)),
                cond_0_1_0_1_2_3_4_5,
                ...,
                shape=shape,
                ub_0=ub_0,
                lb_0=lb_0,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5):
                impure_0_1_2_3_4_5_6: utils.ShapedArray[
                    Shape, Device, utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                impure_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape, x: as_expm1_accurate(xp, shape, device, x),
                    impure_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                    x=x,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape, impure_0_1_2_3_4_5_6: impure_0_1_2_3_4_5_6,
                    out,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6=impure_0_1_2_3_4_5_6,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                )

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            impure_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            impure_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, lb_0, ie: as_ldexp(xp, shape, device, lb_0, ie),
                impure_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                lb_0=lb_0,
                ie=ie,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, impure_0_1_2_3_4_5_6_7: impure_0_1_2_3_4_5_6_7,
                out,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7=impure_0_1_2_3_4_5_6_7,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_0,
                ...,
                shape=shape,
            )

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )

    r_return = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.all(r_return):
        return out

    cond_noreturn = xp.full(shape, False, dtype=xp.bool, device=device)
    print("not all control flow returned in cr_expm1\n", end="")
    raise RuntimeError()
