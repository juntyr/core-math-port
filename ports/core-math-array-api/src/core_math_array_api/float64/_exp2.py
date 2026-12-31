# Correctly rounded exp2 function for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/7b70fd3d58466fb737558798cdf7fc6609d9ee7c/src/binary64/exp2/exp2.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["exp2"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[311]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0.0018476455676928627, dtype=xp.float64, device=device),
                xp.full(shape, 0.00185919233062784, dtype=xp.float64, device=device),
                xp.full(shape, 0.00284846580791962, dtype=xp.float64, device=device),
                xp.full(shape, 0.0028763223538210525, dtype=xp.float64, device=device),
                xp.full(shape, 0.007714926958388578, dtype=xp.float64, device=device),
                xp.full(shape, 0.024231918711723883, dtype=xp.float64, device=device),
                xp.full(shape, 0.08770224256779562, dtype=xp.float64, device=device),
                xp.full(shape, 0.09578891800370937, dtype=xp.float64, device=device),
                xp.full(shape, 0.12355887769708004, dtype=xp.float64, device=device),
                xp.full(shape, 0.1778592311907721, dtype=xp.float64, device=device),
                xp.full(shape, 0.19649005786728485, dtype=xp.float64, device=device),
                xp.full(shape, 0.6214979415205624, dtype=xp.float64, device=device),
                xp.full(shape, 0.8499330453128527, dtype=xp.float64, device=device),
                xp.full(shape, 1.6214979415205624, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00015437939628496522, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0001790952260489193, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00018180307074928715, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -0.00038686796803203853, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -0.00039076062694585036, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0005263730620179473, dtype=xp.float64, device=device),
                xp.full(shape, -0.0006883713813297973, dtype=xp.float64, device=device),
                xp.full(shape, -0.0007454354460954939, dtype=xp.float64, device=device),
                xp.full(shape, -0.001045424250995566, dtype=xp.float64, device=device),
                xp.full(shape, -0.0012160551746951969, dtype=xp.float64, device=device),
                xp.full(shape, -0.0025002480913021924, dtype=xp.float64, device=device),
                xp.full(shape, -0.0030030613364612027, dtype=xp.float64, device=device),
                xp.full(shape, -0.003376149446912915, dtype=xp.float64, device=device),
                xp.full(shape, -0.00416730405122838, dtype=xp.float64, device=device),
                xp.full(shape, -0.004390090261576362, dtype=xp.float64, device=device),
                xp.full(shape, -0.005659344016099413, dtype=xp.float64, device=device),
                xp.full(shape, -0.007506895627101766, dtype=xp.float64, device=device),
                xp.full(shape, -0.00805569542034636, dtype=xp.float64, device=device),
                xp.full(shape, -0.01777907660294222, dtype=xp.float64, device=device),
                xp.full(shape, -0.018912661424181635, dtype=xp.float64, device=device),
                xp.full(shape, -0.041311682156002484, dtype=xp.float64, device=device),
                xp.full(shape, -0.07779822632567704, dtype=xp.float64, device=device),
                xp.full(shape, -0.15006695468714726, dtype=xp.float64, device=device),
                xp.full(shape, -0.22876988070583898, dtype=xp.float64, device=device),
                xp.full(shape, -0.24928514095356566, dtype=xp.float64, device=device),
                xp.full(shape, -0.37850205847943763, dtype=xp.float64, device=device),
                xp.full(shape, -0.47095680395564515, dtype=xp.float64, device=device),
                xp.full(shape, -0.9042110819962906, dtype=xp.float64, device=device),
                xp.full(shape, -1.3785020584794376, dtype=xp.float64, device=device),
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
                xp.full(shape, 0.0001692253858788929, dtype=xp.float64, device=device),
                xp.full(shape, 5.66173538536829e-21, dtype=xp.float64, device=device),
                xp.full(shape, 1.4318615612930102e-8, dtype=xp.float64, device=device),
                xp.full(shape, -5.658823998678428e-25, dtype=xp.float64, device=device),
                xp.full(shape, 8.076910841165457e-13, dtype=xp.float64, device=device),
                xp.full(shape, -4.611190128844e-29, dtype=xp.float64, device=device),
                xp.full(shape, 3.4170458845140945e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0045988996358037e-33, dtype=xp.float64, device=device),
                xp.full(shape, 1.1565018170905508e-21, dtype=xp.float64, device=device),
                xp.full(shape, -8.74789726929187e-38, dtype=xp.float64, device=device),
                xp.full(shape, 3.261824437744861e-26, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8822354885763482e-42, dtype=xp.float64, device=device
                ),
            ],
            axis=0,
        )
    )
)
clut_0: typing.Final[_utils.Constant[tuple[typing.Literal[2]], _utils.uint64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 4260809581616653919, dtype=xp.uint64, device=device),
                xp.full(shape, 3458967, dtype=xp.uint64, device=device),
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
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    ch: _utils.ShapedArray[Shape, Device, _utils.float64],
    cl: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    ch = _utils._copy_array(xp, ch)
    cl = _utils._copy_array(xp, cl)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ahhh = (ch) * (xh)
    l[0] = ((cl) * (xh)) + (_utils.mul_add_float64(xp, ch, xh, -(ahhh)))
    out = ahhh
    return out
    return out


def polydd[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    n: _utils.ShapedArray[Shape, Device, _utils.int32],
    c: _utils.ShapedArray[Shape, Device, _utils.usize],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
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
    ch = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (c)
        + (
            (xp.astype(i, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        ),
    )
    cl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cl = _utils._index_array(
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
            impure: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            impure = (i := _utils._assign_pre_decrement(xp, i, cond_nobreak))
            cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure: _utils._cast_bool(
                    xp, (impure) < (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond,
                ...,
                shape=shape,
                impure=impure,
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
            impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            l_cl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_cl = [cl]
            impure_0 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, xh, ch, cl, l_cl: mulddd(
                    xp, shape, device, xh, ch, cl, l_cl
                ),
                impure_0,
                ...,
                shape=shape,
                xh=xh,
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
                lambda shape, impure_0: impure_0,
                ch,
                ...,
                shape=shape,
                impure_0=impure_0,
            )
            th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, ch, c, i: (
                    (ch)
                    + (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (c)
                            + (
                                (xp.astype(i, xp.uint64))
                                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                            ),
                        )
                    )
                ),
                th,
                ...,
                shape=shape,
                ch=ch,
                c=c,
                i=i,
            )
            tl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, c, i, th, ch: (
                    (
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (c)
                                + (
                                    (xp.astype(i, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 2, dtype=xp.uint64, device=device
                                        )
                                    )
                                ),
                            )
                        )
                        - (th)
                    )
                    + (ch)
                ),
                tl,
                ...,
                shape=shape,
                c=c,
                i=i,
                th=th,
                ch=ch,
            )
            ch = _utils._apply_where_with_out(
                xp, cond_nobreak, lambda shape, th: th, ch, ..., shape=shape, th=th
            )
            cl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, cl, tl, c, i: (
                    (cl)
                    + (
                        (tl)
                        + (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (
                                    (c)
                                    + (
                                        (xp.astype(i, xp.uint64))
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
                    )
                ),
                cl,
                ...,
                shape=shape,
                cl=cl,
                tl=tl,
                c=c,
                i=i,
            )

        if xp.all(r_break):
            break

    l[0] = cl
    out = ch
    return out
    return out


def as_ldexp[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    i: _utils.ShapedArray[Shape, Device, _utils.int64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    i = _utils._copy_array(xp, i)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix = x
    ix = _utils._view_uint64_as_float64(
        xp,
        (_utils._view_float64_as_uint64(xp, ix))
        + (
            (xp.astype(i, xp.uint64))
            << (xp.full(shape, 52, dtype=xp.uint64, device=device))
        ),
    )
    out = ix
    return out
    return out


def as_todenormal[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    exact: _utils.ShapedArray[Shape, Device, _utils.int32],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    exact = _utils._copy_array(xp, exact)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix = x
    ix = _utils._view_uint64_as_float64(
        xp,
        (_utils._view_float64_as_uint64(xp, ix))
        & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device)),
    )
    out = ix
    return out
    return out


def as_exp2_database[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    f: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    f = _utils._copy_array(xp, f)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix = x
    a: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    a = xp.full(shape, 0, dtype=xp.int32, device=device)
    b: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    b = xp.full(shape, 42, dtype=xp.int32, device=device)
    m: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    m = xp.full(shape, 21, dtype=xp.int32, device=device)
    r_return: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        r_break: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
            shape, dtype=xp.bool, device=device
        )
        r_break = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            r_break,
            ...,
            shape=shape,
        )
        cond_nobreak: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_nobreak = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_nobreak,
            ...,
            shape=shape,
        )
        while True:
            if xp.any(cond_nobreak):
                cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, a, b: _utils._cast_bool(xp, (a) > (b)),
                    cond,
                    ...,
                    shape=shape,
                    a=a,
                    b=b,
                )
                if xp.any(cond):
                    r_break = _utils._apply_where_with_out(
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

                    cond = _utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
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
                t: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                    shape, dtype=xp.uint64, device=device
                )
                t = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, m: _utils._view_float64_as_uint64(
                        xp,
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            xp.astype(m, xp.uint64),
                        ),
                    ),
                    t,
                    ...,
                    shape=shape,
                    m=m,
                )
                cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, t, ix: _utils._cast_bool(
                        xp, (t) < (_utils._view_float64_as_uint64(xp, ix))
                    ),
                    cond_0,
                    ...,
                    shape=shape,
                    t=t,
                    ix=ix,
                )
                cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, cond_0: cond_0,
                    cond_0_0,
                    ...,
                    shape=shape,
                    cond_0=cond_0,
                )
                if xp.any(cond_0_0):
                    a = _utils._apply_where_with_out(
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

                cond_nobreak = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, r_break: ~(r_break),
                    cond_nobreak,
                    ...,
                    shape=shape,
                    r_break=r_break,
                )
                cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, cond_0: ~(cond_0),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                    cond_0=cond_0,
                )
                if xp.any(cond_0_0_1):
                    cond_0_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_0_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda shape, t, ix: _utils._cast_bool(
                            xp, (t) == (_utils._view_float64_as_uint64(xp, ix))
                        ),
                        cond_0_0_0,
                        ...,
                        shape=shape,
                        t=t,
                        ix=ix,
                    )
                    cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                        shape, dtype=xp.bool, device=device
                    )
                    cond_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda shape, cond_0_0_0: cond_0_0_0,
                        cond_0_1,
                        ...,
                        shape=shape,
                        cond_0_0_0=cond_0_0_0,
                    )
                    if xp.any(cond_0_1):
                        p: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                            shape, dtype=xp.uint64, device=device
                        )
                        p = _utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape, m: (
                                (
                                    (
                                        _utils._index_array(
                                            xp,
                                            _utils.Constant.eval(xp, device, clut_0),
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
                                                * (
                                                    xp.full(
                                                        shape,
                                                        2,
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
                            p,
                            ...,
                            shape=shape,
                            m=m,
                        )
                        jf: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                            xp.zeros(shape, dtype=xp.float64, device=device)
                        )
                        jf = _utils._apply_where_with_out(
                            xp, cond_0_1, lambda shape, f: f, jf, ..., shape=shape, f=f
                        )
                        dy: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                            xp.zeros(shape, dtype=xp.float64, device=device)
                        )
                        dy = _utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape, m: _utils._view_uint64_as_float64(
                                xp,
                                (
                                    xp.astype(
                                        (
                                            xp.full(
                                                shape,
                                                15504,
                                                dtype=xp.int64,
                                                device=device,
                                            )
                                        )
                                        | (
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        8677191773140,
                                                        dtype=xp.int64,
                                                        device=device,
                                                    )
                                                )
                                                >> (xp.astype(m, xp.int64))
                                            )
                                            << (
                                                xp.full(
                                                    shape,
                                                    15,
                                                    dtype=xp.int64,
                                                    device=device,
                                                )
                                            )
                                        ),
                                        xp.uint64,
                                    )
                                )
                                << (xp.full(shape, 48, dtype=xp.uint64, device=device)),
                            ),
                            dy,
                            ...,
                            shape=shape,
                            m=m,
                        )
                        i: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                            shape, dtype=xp.int64, device=device
                        )
                        i = _utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape: xp.full(
                                shape, -1, dtype=xp.int64, device=device
                            ),
                            i,
                            ...,
                            shape=shape,
                        )
                        break_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                            xp.ones(shape, dtype=xp.bool, device=device)
                        )
                        break_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            break_0,
                            ...,
                            shape=shape,
                        )
                        cond_nobreak_0: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_nobreak_0 = _utils._apply_where_with_out(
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
                                cond_0_1_2: _utils.ShapedArray[
                                    Shape, Device, _utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2 = _utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak_0,
                                    lambda shape, i: _utils._cast_bool(
                                        xp,
                                        (i)
                                        > (
                                            xp.full(
                                                shape, 1, dtype=xp.int64, device=device
                                            )
                                        ),
                                    ),
                                    cond_0_1_2,
                                    ...,
                                    shape=shape,
                                    i=i,
                                )
                                if xp.any(cond_0_1_2):
                                    break_0 = _utils._apply_where_with_out(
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

                                cond_nobreak_0 = _utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak_0,
                                    lambda shape, break_0: ~(break_0),
                                    cond_nobreak_0,
                                    ...,
                                    shape=shape,
                                    break_0=break_0,
                                )
                                y: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                                    xp.zeros(shape, dtype=xp.float64, device=device)
                                )
                                y = _utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak_0,
                                    lambda shape, jf, i: _utils._view_uint64_as_float64(
                                        xp,
                                        (_utils._view_float64_as_uint64(xp, jf))
                                        + (xp.astype(i, xp.uint64)),
                                    ),
                                    y,
                                    ...,
                                    shape=shape,
                                    jf=jf,
                                    i=i,
                                )
                                cond_0_1_2_0: _utils.ShapedArray[
                                    Shape, Device, _utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_0 = _utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak_0,
                                    lambda shape, y, p: _utils._cast_bool(
                                        xp,
                                        (
                                            (_utils._view_float64_as_uint64(xp, y))
                                            & (
                                                xp.full(
                                                    shape,
                                                    3,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                        == (p),
                                    ),
                                    cond_0_1_2_0,
                                    ...,
                                    shape=shape,
                                    y=y,
                                    p=p,
                                )
                                if xp.any(cond_0_1_2_0):
                                    out = _utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda shape, y, dy: (y) + (dy),
                                        out,
                                        ...,
                                        shape=shape,
                                        y=y,
                                        dy=dy,
                                    )
                                    break_0 = _utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_0,
                                        lambda shape: xp.full(
                                            shape, True, dtype=xp.bool, device=device
                                        ),
                                        break_0,
                                        ...,
                                        shape=shape,
                                    )
                                    r_return = _utils._apply_where_with_out(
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

                                    cond_0_1_2_0 = _utils._apply_where_with_out(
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

                                cond_nobreak_0 = _utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak_0,
                                    lambda shape, break_0: ~(break_0),
                                    cond_nobreak_0,
                                    ...,
                                    shape=shape,
                                    break_0=break_0,
                                )
                                i = _utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak_0,
                                    lambda shape, i: (
                                        (i)
                                        + (
                                            xp.full(
                                                shape, 1, dtype=xp.int64, device=device
                                            )
                                        )
                                    ),
                                    i,
                                    ...,
                                    shape=shape,
                                    i=i,
                                )

                            if xp.all(break_0):
                                break

                        r_break = _utils._apply_where_with_out(
                            xp,
                            cond_0_1,
                            lambda shape, r_break, r_return: (r_break) | (r_return),
                            r_break,
                            ...,
                            shape=shape,
                            r_break=r_break,
                            r_return=r_return,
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

                    cond_0_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda shape, r_break: ~(r_break),
                        cond_0_0_1,
                        ...,
                        shape=shape,
                        r_break=r_break,
                    )
                    cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda shape, cond_0_0_0: ~(cond_0_0_0),
                        cond_0_1_0,
                        ...,
                        shape=shape,
                        cond_0_0_0=cond_0_0_0,
                    )
                    if xp.any(cond_0_1_0):
                        b = _utils._apply_where_with_out(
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

                    cond_0_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda shape, r_break: ~(r_break),
                        cond_0_0_1,
                        ...,
                        shape=shape,
                        r_break=r_break,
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
                m = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, a, b: (
                        ((a) + (b))
                        // (xp.full(shape, 2, dtype=xp.int32, device=device))
                    ),
                    m,
                    ...,
                    shape=shape,
                    a=a,
                    b=b,
                )

            if xp.all(r_break):
                break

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
            xp, cond_noreturn, lambda shape, f: f, out, ..., shape=shape, f=f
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


def as_exp2_accurate[Shape: tuple[int, ...], Device: _utils.Device](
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
    sx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sx = (xp.full(shape, 4096.0, dtype=xp.float64, device=device)) * (x)
    fx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    fx = xp.round(sx)
    z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = (sx) - (fx)
    k: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    k = xp.astype(fx, xp.int64)
    i1: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    i1 = (k) & (xp.full(shape, 63, dtype=xp.int64, device=device))
    i0: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    i0 = ((k) >> (xp.full(shape, 6, dtype=xp.int64, device=device))) & (
        xp.full(shape, 63, dtype=xp.int64, device=device)
    )
    ie: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    ie = (k) >> (xp.full(shape, 12, dtype=xp.int64, device=device))
    t0h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t0h = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (
            (xp.full(shape, 43, dtype=xp.uint64, device=device))
            + (
                (xp.astype(i0, xp.uint64))
                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
            )
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    t0l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t0l = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (xp.full(shape, 43, dtype=xp.uint64, device=device))
        + (
            (xp.astype(i0, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        ),
    )
    t1h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t1h = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (
            (xp.full(shape, 171, dtype=xp.uint64, device=device))
            + (
                (xp.astype(i1, xp.uint64))
                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
            )
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    t1l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t1l = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (xp.full(shape, 171, dtype=xp.uint64, device=device))
        + (
            (xp.astype(i1, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        ),
    )
    tl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_tl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_tl = [tl]
    impure = muldd(xp, shape, device, t0h, t0l, t1h, t1l, l_tl)
    tl = l_tl[0]
    th = impure
    fl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    fh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_fl = [fl]
    impure_0 = polydd(
        xp,
        shape,
        device,
        z,
        xp.full(shape, 6, dtype=xp.int32, device=device),
        xp.full(shape, 299, dtype=xp.uint64, device=device),
        l_fl,
    )
    fl = l_fl[0]
    fh = impure_0
    impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_fl_0 = [fl]
    impure_0_1 = mulddd(xp, shape, device, z, fh, fl, l_fl_0)
    fl = l_fl_0[0]
    fh = impure_0_1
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
            lambda shape, ix: _utils._cast_bool(
                xp,
                (_utils._view_float64_as_uint64(xp, ix))
                <= (
                    xp.full(shape, 13875572859742453760, dtype=xp.uint64, device=device)
                ),
            ),
            cond,
            ...,
            shape=shape,
            ix=ix,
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
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x: (
                    (
                        _utils._cast_bool(
                            xp,
                            (
                                xp.full(
                                    shape,
                                    -8.008566259537294e-17,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            <= (x),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (x)
                            <= (
                                xp.full(
                                    shape,
                                    1.6017132519074586e-16,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            ),
                        )
                    )
                ),
                cond_0_0,
                ...,
                shape=shape,
                x=x,
            )
            cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, cond_0_0: cond_0_0,
                cond_0_1,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, x: _utils.mul_add_float64(
                        xp,
                        x,
                        xp.full(shape, 0.5, dtype=xp.float64, device=device),
                        xp.full(shape, 1.0, dtype=xp.float64, device=device),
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
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, cond_0_0: ~(cond_0_0),
                cond_0_1_0,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_0):
                cond_0_1_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, k: _utils._cast_bool(
                        xp,
                        ((k) & (xp.full(shape, 4095, dtype=xp.int64, device=device)))
                        == (xp.full(shape, 0, dtype=xp.int64, device=device)),
                    ),
                    cond_0_1_0_0,
                    ...,
                    shape=shape,
                    k=k,
                )
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, cond_0_1_0_0: cond_0_1_0_0,
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2):
                    e: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                        xp.zeros(shape, dtype=xp.float64, device=device)
                    )
                    e_e: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                    e_e = [e]
                    impure_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, th, fh, e_e: fasttwosum(
                            xp, shape, device, th, fh, e_e
                        ),
                        impure_0_1_2,
                        ...,
                        shape=shape,
                        th=th,
                        fh=fh,
                        e_e=e_e,
                    )
                    e = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, e_e: e_e[0],
                        e,
                        ...,
                        shape=shape,
                        e_e=e_e,
                    )
                    fh = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, impure_0_1_2: impure_0_1_2,
                        fh,
                        ...,
                        shape=shape,
                        impure_0_1_2=impure_0_1_2,
                    )
                    impure_0_1_2_3: _utils.ShapedArray[
                        Shape, Device, _utils.float64
                    ] = xp.zeros(shape, dtype=xp.float64, device=device)
                    e_e_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                    e_e_0 = [e]
                    impure_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, e, fl, e_e_0: fasttwosum(
                            xp, shape, device, e, fl, e_e_0
                        ),
                        impure_0_1_2_3,
                        ...,
                        shape=shape,
                        e=e,
                        fl=fl,
                        e_e_0=e_e_0,
                    )
                    e = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, e_e_0: e_e_0[0],
                        e,
                        ...,
                        shape=shape,
                        e_e_0=e_e_0,
                    )
                    fl = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, impure_0_1_2_3: impure_0_1_2_3,
                        fl,
                        ...,
                        shape=shape,
                        impure_0_1_2_3=impure_0_1_2_3,
                    )
                    ix = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, fl: fl,
                        ix,
                        ...,
                        shape=shape,
                        fl=fl,
                    )
                    cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, ix: _utils._cast_bool(
                            xp,
                            (
                                (_utils._view_float64_as_uint64(xp, ix))
                                & (
                                    xp.full(
                                        shape,
                                        4503599627370495,
                                        dtype=xp.uint64,
                                        device=device,
                                    )
                                )
                            )
                            == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_2_3,
                        ...,
                        shape=shape,
                        ix=ix,
                    )
                    if xp.any(cond_0_1_2_3):
                        v: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                            shape, dtype=xp.float64, device=device
                        )
                        v = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, e: e,
                            v,
                            ...,
                            shape=shape,
                            e=e,
                        )
                        d: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
                            shape, dtype=xp.int64, device=device
                        )
                        d = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, ix, v: (
                                (
                                    (
                                        (
                                            xp.astype(
                                                (_utils._view_float64_as_uint64(xp, ix))
                                                ^ (
                                                    _utils._view_float64_as_uint64(
                                                        xp, v
                                                    )
                                                ),
                                                xp.int64,
                                            )
                                        )
                                        >> (
                                            xp.full(
                                                shape, 63, dtype=xp.int64, device=device
                                            )
                                        )
                                    )
                                    * (xp.full(shape, 2, dtype=xp.int64, device=device))
                                )
                                + (xp.full(shape, 1, dtype=xp.int64, device=device))
                            ),
                            d,
                            ...,
                            shape=shape,
                            ix=ix,
                            v=v,
                        )
                        ix = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, ix, d: _utils._view_uint64_as_float64(
                                xp,
                                (_utils._view_float64_as_uint64(xp, ix))
                                + (xp.astype(d, xp.uint64)),
                            ),
                            ix,
                            ...,
                            shape=shape,
                            ix=ix,
                            d=d,
                        )
                        fl = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, ix: ix,
                            fl,
                            ...,
                            shape=shape,
                            ix=ix,
                        )

                    cond_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2,
                        ...,
                        shape=shape,
                        r_return=r_return,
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
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, cond_0_1_0_0: ~(cond_0_1_0_0),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    cond_0_1_0_0=cond_0_1_0_0,
                )
                if xp.any(cond_0_1_2_0):
                    impure_0_1_2_3_4: _utils.ShapedArray[
                        Shape, Device, _utils.float64
                    ] = xp.zeros(shape, dtype=xp.float64, device=device)
                    l_fl_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                    l_fl_0_1 = [fl]
                    impure_0_1_2_3_4 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, fh, fl, th, tl, l_fl_0_1: muldd(
                            xp, shape, device, fh, fl, th, tl, l_fl_0_1
                        ),
                        impure_0_1_2_3_4,
                        ...,
                        shape=shape,
                        fh=fh,
                        fl=fl,
                        th=th,
                        tl=tl,
                        l_fl_0_1=l_fl_0_1,
                    )
                    fl = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, l_fl_0_1: l_fl_0_1[0],
                        fl,
                        ...,
                        shape=shape,
                        l_fl_0_1=l_fl_0_1,
                    )
                    fh = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, impure_0_1_2_3_4: impure_0_1_2_3_4,
                        fh,
                        ...,
                        shape=shape,
                        impure_0_1_2_3_4=impure_0_1_2_3_4,
                    )
                    impure_0_1_2_3_4_5: _utils.ShapedArray[
                        Shape, Device, _utils.float64
                    ] = xp.zeros(shape, dtype=xp.float64, device=device)
                    e_fl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                    e_fl = [fl]
                    impure_0_1_2_3_4_5 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, th, tl, fh, fl, e_fl: fastsum(
                            xp, shape, device, th, tl, fh, fl, e_fl
                        ),
                        impure_0_1_2_3_4_5,
                        ...,
                        shape=shape,
                        th=th,
                        tl=tl,
                        fh=fh,
                        fl=fl,
                        e_fl=e_fl,
                    )
                    fl = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, e_fl: e_fl[0],
                        fl,
                        ...,
                        shape=shape,
                        e_fl=e_fl,
                    )
                    fh = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, impure_0_1_2_3_4_5: impure_0_1_2_3_4_5,
                        fh,
                        ...,
                        shape=shape,
                        impure_0_1_2_3_4_5=impure_0_1_2_3_4_5,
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
            impure_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            e_fl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_fl_0 = [fl]
            impure_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, fh, fl, e_fl_0: fasttwosum(
                    xp, shape, device, fh, fl, e_fl_0
                ),
                impure_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                fh=fh,
                fl=fl,
                e_fl_0=e_fl_0,
            )
            fl = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, e_fl_0: e_fl_0[0],
                fl,
                ...,
                shape=shape,
                e_fl_0=e_fl_0,
            )
            fh = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0_1_2_3_4_5_6: impure_0_1_2_3_4_5_6,
                fh,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6=impure_0_1_2_3_4_5_6,
            )
            ix = _utils._apply_where_with_out(
                xp, cond_0, lambda shape, fl: fl, ix, ..., shape=shape, fl=fl
            )
            d_0: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                shape, dtype=xp.uint64, device=device
            )
            d_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ix: (
                    (
                        (_utils._view_float64_as_uint64(xp, ix))
                        + (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    )
                    & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device))
                ),
                d_0,
                ...,
                shape=shape,
                ix=ix,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, d_0: _utils._cast_bool(
                    xp, (d_0) <= (xp.full(shape, 2, dtype=xp.uint64, device=device))
                ),
                cond_0_1_0_1,
                ...,
                shape=shape,
                d_0=d_0,
            )
            if xp.any(cond_0_1_0_1):
                impure_0_1_2_3_4_5_6_7: _utils.ShapedArray[
                    Shape, Device, _utils.float64
                ] = xp.zeros(shape, dtype=xp.float64, device=device)
                impure_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, x, fh: as_exp2_database(xp, shape, device, x, fh),
                    impure_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                    x=x,
                    fh=fh,
                )
                fh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, impure_0_1_2_3_4_5_6_7: impure_0_1_2_3_4_5_6_7,
                    fh,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4_5_6_7=impure_0_1_2_3_4_5_6_7,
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
            impure_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[
                Shape, Device, _utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            impure_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, fh, ie: as_ldexp(xp, shape, device, fh, ie),
                impure_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                fh=fh,
                ie=ie,
            )
            fh = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0_1_2_3_4_5_6_7_8: impure_0_1_2_3_4_5_6_7_8,
                fh,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8=impure_0_1_2_3_4_5_6_7_8,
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
            ix = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, ie: _utils._view_uint64_as_float64(
                    xp,
                    (
                        (xp.full(shape, 1, dtype=xp.uint64, device=device))
                        - (xp.astype(ie, xp.uint64))
                    )
                    << (xp.full(shape, 52, dtype=xp.uint64, device=device)),
                ),
                ix,
                ...,
                shape=shape,
                ie=ie,
            )
            impure_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[
                Shape, Device, _utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            l_fl_0_1_2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_fl_0_1_2 = [fl]
            impure_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, fh, fl, th, tl, l_fl_0_1_2: muldd(
                    xp, shape, device, fh, fl, th, tl, l_fl_0_1_2
                ),
                impure_0_1_2_3_4_5_6_7_8_9,
                ...,
                shape=shape,
                fh=fh,
                fl=fl,
                th=th,
                tl=tl,
                l_fl_0_1_2=l_fl_0_1_2,
            )
            fl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, l_fl_0_1_2: l_fl_0_1_2[0],
                fl,
                ...,
                shape=shape,
                l_fl_0_1_2=l_fl_0_1_2,
            )
            fh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9: impure_0_1_2_3_4_5_6_7_8_9,
                fh,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9=impure_0_1_2_3_4_5_6_7_8_9,
            )
            impure_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[
                Shape, Device, _utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            e_fl_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_fl_0_1 = [fl]
            impure_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, th, tl, fh, fl, e_fl_0_1: fastsum(
                    xp, shape, device, th, tl, fh, fl, e_fl_0_1
                ),
                impure_0_1_2_3_4_5_6_7_8_9_10,
                ...,
                shape=shape,
                th=th,
                tl=tl,
                fh=fh,
                fl=fl,
                e_fl_0_1=e_fl_0_1,
            )
            fl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, e_fl_0_1: e_fl_0_1[0],
                fl,
                ...,
                shape=shape,
                e_fl_0_1=e_fl_0_1,
            )
            fh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10: (
                    impure_0_1_2_3_4_5_6_7_8_9_10
                ),
                fh,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9_10=impure_0_1_2_3_4_5_6_7_8_9_10,
            )
            e_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2_3_4_5_6_7_8_9_10_11: _utils.ShapedArray[
                Shape, Device, _utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            e_e_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_e_0_1 = [e_0]
            impure_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, ix, fh, e_e_0_1: fasttwosum(
                    xp, shape, device, ix, fh, e_e_0_1
                ),
                impure_0_1_2_3_4_5_6_7_8_9_10_11,
                ...,
                shape=shape,
                ix=ix,
                fh=fh,
                e_e_0_1=e_e_0_1,
            )
            e_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, e_e_0_1: e_e_0_1[0],
                e_0,
                ...,
                shape=shape,
                e_e_0_1=e_e_0_1,
            )
            fh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11: (
                    impure_0_1_2_3_4_5_6_7_8_9_10_11
                ),
                fh,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9_10_11=impure_0_1_2_3_4_5_6_7_8_9_10_11,
            )
            fl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, fl, e_0: (fl) + (e_0),
                fl,
                ...,
                shape=shape,
                fl=fl,
                e_0=e_0,
            )
            impure_0_1_2_3_4_5_6_7_8_9_10_11_12: _utils.ShapedArray[
                Shape, Device, _utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            impure_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, fh, fl: as_todenormal(
                    xp,
                    shape,
                    device,
                    (fh) + (fl),
                    xp.full(shape, 0, dtype=xp.int32, device=device),
                ),
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12,
                ...,
                shape=shape,
                fh=fh,
                fl=fl,
            )
            fh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11_12: (
                    impure_0_1_2_3_4_5_6_7_8_9_10_11_12
                ),
                fh,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9_10_11_12=impure_0_1_2_3_4_5_6_7_8_9_10_11_12,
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
            xp, cond_noreturn, lambda shape, fh: fh, out, ..., shape=shape, fh=fh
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


def exp2[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    """Correctly rounded exp2 function for binary64 values."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = exp2_impl(xp, shape, device, x)
    return out


def exp2_impl[Shape: tuple[int, ...], Device: _utils.Device](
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
                xp, (ax) == (xp.full(shape, 0, dtype=xp.uint64, device=device))
            ),
            cond,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond):
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, 1.0, dtype=xp.float64, device=device),
                out,
                ...,
                shape=shape,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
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
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils._cast_bool(
                xp,
                (ax)
                >= (
                    xp.full(shape, 9304436830147444736, dtype=xp.uint64, device=device)
                ),
            ),
            cond_0,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0):
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax)
                    > (
                        xp.full(
                            shape, 18437736874454810624, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_0):
                out = _utils._apply_where_with_out(
                    xp, cond_0_0, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0,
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
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax)
                    == (
                        xp.full(
                            shape, 18437736874454810624, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, ix, x: xp.where(
                        _utils._cast_bool(
                            xp,
                            (
                                (_utils._view_float64_as_uint64(xp, ix))
                                >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
                            )
                            != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                        ),
                        xp.full(shape, 0.0, dtype=xp.float64, device=device),
                        x,
                    ),
                    out,
                    ...,
                    shape=shape,
                    ix=ix,
                    x=x,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1,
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
            cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ix: _utils._cast_bool(
                    xp,
                    (
                        (_utils._view_float64_as_uint64(xp, ix))
                        >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
                    )
                    != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                ix=ix,
            )
            cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, cond_0_0_1_2: cond_0_0_1_2,
                cond_0_1,
                ...,
                shape=shape,
                cond_0_0_1_2=cond_0_0_1_2,
            )
            if xp.any(cond_0_1):
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ix: _utils._cast_bool(
                        xp,
                        (_utils._view_float64_as_uint64(xp, ix))
                        >= (
                            xp.full(
                                shape,
                                13875814752300564480,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    ix=ix,
                )
                if xp.any(cond_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape: xp.full(
                            shape, 0.0, dtype=xp.float64, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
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

            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, r_return: ~(r_return),
                cond_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, cond_0_0_1_2: ~(cond_0_0_1_2),
                cond_0_1_0,
                ...,
                shape=shape,
                cond_0_0_1_2=cond_0_0_1_2,
            )
            if xp.any(cond_0_1_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x: (
                        (
                            xp.full(
                                shape,
                                8.98846567431158e307,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (x)
                    ),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0,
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

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils._cast_bool(
                xp,
                (ax)
                <= (
                    xp.full(shape, 8731963520286393852, dtype=xp.uint64, device=device)
                ),
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0_1_2_3):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, x: (
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                    + (
                        xp.copysign(
                            xp.full(
                                shape,
                                5.551115123125783e-17,
                                dtype=xp.float64,
                                device=device,
                            ),
                            x,
                        )
                    )
                ),
                out,
                ...,
                shape=shape,
                x=x,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3,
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
        m: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        m = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ix: (
                (_utils._view_float64_as_uint64(xp, ix))
                << (xp.full(shape, 12, dtype=xp.uint64, device=device))
            ),
            m,
            ...,
            shape=shape,
            ix=ix,
        )
        ex: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        ex = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: (
                ((ax) >> (xp.full(shape, 53, dtype=xp.uint64, device=device)))
                - (xp.full(shape, 1023, dtype=xp.uint64, device=device))
            ),
            ex,
            ...,
            shape=shape,
            ax=ax,
        )
        frac: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        frac = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ex, m: (
                ((ex) >> (xp.full(shape, 63, dtype=xp.uint64, device=device)))
                | ((m) << ((ex) & (xp.full(shape, 63, dtype=xp.uint64, device=device))))
            ),
            frac,
            ...,
            shape=shape,
            ex=ex,
            m=m,
        )
        sx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        sx = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: (
                (xp.full(shape, 4096.0, dtype=xp.float64, device=device)) * (x)
            ),
            sx,
            ...,
            shape=shape,
            x=x,
        )
        fx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        fx = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, sx: xp.round(sx),
            fx,
            ...,
            shape=shape,
            sx=sx,
        )
        z_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, sx, fx: (sx) - (fx),
            z_0,
            ...,
            shape=shape,
            sx=sx,
            fx=fx,
        )
        z2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        z2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z_0: (z_0) * (z_0),
            z2,
            ...,
            shape=shape,
            z_0=z_0,
        )
        k: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        k = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, fx: xp.astype(fx, xp.int64),
            k,
            ...,
            shape=shape,
            fx=fx,
        )
        i1: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        i1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, k: (k) & (xp.full(shape, 63, dtype=xp.int64, device=device)),
            i1,
            ...,
            shape=shape,
            k=k,
        )
        i0: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        i0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, k: (
                ((k) >> (xp.full(shape, 6, dtype=xp.int64, device=device)))
                & (xp.full(shape, 63, dtype=xp.int64, device=device))
            ),
            i0,
            ...,
            shape=shape,
            k=k,
        )
        ie: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        ie = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, k: (k) >> (xp.full(shape, 12, dtype=xp.int64, device=device)),
            ie,
            ...,
            shape=shape,
            k=k,
        )
        t0h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t0h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i0: _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut),
                (
                    (xp.full(shape, 43, dtype=xp.uint64, device=device))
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
        t0l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t0l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i0: _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut),
                (xp.full(shape, 43, dtype=xp.uint64, device=device))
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
        t1h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t1h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i1: _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut),
                (
                    (xp.full(shape, 171, dtype=xp.uint64, device=device))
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
        t1l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t1l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i1: _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut),
                (xp.full(shape, 171, dtype=xp.uint64, device=device))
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
        tl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        l_tl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        l_tl = [tl]
        impure = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t0h, t0l, t1h, t1l, l_tl: muldd(
                xp, shape, device, t0h, t0l, t1h, t1l, l_tl
            ),
            impure,
            ...,
            shape=shape,
            t0h=t0h,
            t0l=t0l,
            t1h=t1h,
            t1l=t1l,
            l_tl=l_tl,
        )
        tl = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l_tl: l_tl[0],
            tl,
            ...,
            shape=shape,
            l_tl=l_tl,
        )
        th = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure: impure,
            th,
            ...,
            shape=shape,
            impure=impure,
        )
        tz: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        tz = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, th, z_0: (th) * (z_0),
            tz,
            ...,
            shape=shape,
            th=th,
            z_0=z_0,
        )
        fh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        fh = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, th: th, fh, ..., shape=shape, th=th
        )
        fl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        fl = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, tz, z_0, z2, tl: (
                (
                    (tz)
                    * (
                        (
                            (
                                xp.full(
                                    shape,
                                    0.0001692253858788929,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (z_0)
                                * (
                                    xp.full(
                                        shape,
                                        1.4318615612930102e-8,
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
                                        8.076910844779527e-13,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (z_0)
                                    * (
                                        xp.full(
                                            shape,
                                            3.417045885940598e-17,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                )
                + (tl)
            ),
            fl,
            ...,
            shape=shape,
            tz=tz,
            z_0=z_0,
            z2=z2,
            tl=tl,
        )
        cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ix: _utils._cast_bool(
                xp,
                (_utils._view_float64_as_uint64(xp, ix))
                <= (
                    xp.full(shape, 13875572859742453760, dtype=xp.uint64, device=device)
                ),
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            ix=ix,
        )
        cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3_4: cond_0_1_2_3_4,
            cond_0_0_1_2_3,
            ...,
            shape=shape,
            cond_0_1_2_3_4=cond_0_1_2_3_4,
        )
        if xp.any(cond_0_0_1_2_3):
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, frac: _utils._cast_bool(
                    xp, (frac) != (xp.full(shape, 0, dtype=xp.uint64, device=device))
                ),
                cond_0_1_0_1,
                ...,
                shape=shape,
                frac=frac,
            )
            if xp.any(cond_0_1_0_1):
                ub: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                ub = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, fh, fl: (
                        (fh)
                        + (
                            (fl)
                            + (
                                xp.full(
                                    shape,
                                    2.1556988507621944e-19,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    ),
                    ub,
                    ...,
                    shape=shape,
                    fh=fh,
                    fl=fl,
                )
                fh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, fh, fl: (
                        (fh)
                        + (
                            (fl)
                            - (
                                xp.full(
                                    shape,
                                    2.1556988507621944e-19,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    ),
                    fh,
                    ...,
                    shape=shape,
                    fh=fh,
                    fl=fl,
                )
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, ub, fh: _utils._cast_bool(xp, (ub) != (fh)),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    ub=ub,
                    fh=fh,
                )
                if xp.any(cond_0_1_2_0):
                    impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                        xp.zeros(shape, dtype=xp.float64, device=device)
                    )
                    impure_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, x: as_exp2_accurate(xp, shape, device, x),
                        impure_0,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, impure_0: impure_0,
                        out,
                        ...,
                        shape=shape,
                        impure_0=impure_0,
                    )
                    r_return = _utils._apply_where_with_out(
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

                    cond_0_1_2_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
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

            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, fh, ie: as_ldexp(xp, shape, device, fh, ie),
                impure_0_1,
                ...,
                shape=shape,
                fh=fh,
                ie=ie,
            )
            fh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, impure_0_1: impure_0_1,
                fh,
                ...,
                shape=shape,
                impure_0_1=impure_0_1,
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
        cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3_4: ~(cond_0_1_2_3_4),
            cond_0_0_1_2_3_4,
            ...,
            shape=shape,
            cond_0_1_2_3_4=cond_0_1_2_3_4,
        )
        if xp.any(cond_0_0_1_2_3_4):
            ix = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, ie: _utils._view_uint64_as_float64(
                    xp,
                    (
                        (xp.full(shape, 1, dtype=xp.uint64, device=device))
                        - (xp.astype(ie, xp.uint64))
                    )
                    << (xp.full(shape, 52, dtype=xp.uint64, device=device)),
                ),
                ix,
                ...,
                shape=shape,
                ie=ie,
            )
            e: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_e: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_e = [e]
            impure_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, ix, fh, e_e: fasttwosum(xp, shape, device, ix, fh, e_e),
                impure_0_1_2,
                ...,
                shape=shape,
                ix=ix,
                fh=fh,
                e_e=e_e,
            )
            e = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, e_e: e_e[0],
                e,
                ...,
                shape=shape,
                e_e=e_e,
            )
            fh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, impure_0_1_2: impure_0_1_2,
                fh,
                ...,
                shape=shape,
                impure_0_1_2=impure_0_1_2,
            )
            fl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, fl, e: (fl) + (e),
                fl,
                ...,
                shape=shape,
                fl=fl,
                e=e,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, frac: _utils._cast_bool(
                    xp, (frac) != (xp.full(shape, 0, dtype=xp.uint64, device=device))
                ),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                frac=frac,
            )
            if xp.any(cond_0_1_0_1_2):
                ub_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                ub_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, fh, fl: (
                        (fh)
                        + (
                            (fl)
                            + (
                                xp.full(
                                    shape,
                                    2.1556988507621944e-19,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    ),
                    ub_0,
                    ...,
                    shape=shape,
                    fh=fh,
                    fl=fl,
                )
                fh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, fh, fl: (
                        (fh)
                        + (
                            (fl)
                            - (
                                xp.full(
                                    shape,
                                    2.1556988507621944e-19,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    ),
                    fh,
                    ...,
                    shape=shape,
                    fh=fh,
                    fl=fl,
                )
                cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, ub_0, fh: _utils._cast_bool(xp, (ub_0) != (fh)),
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    ub_0=ub_0,
                    fh=fh,
                )
                if xp.any(cond_0_1_2_0_1):
                    impure_0_1_2_3: _utils.ShapedArray[
                        Shape, Device, _utils.float64
                    ] = xp.zeros(shape, dtype=xp.float64, device=device)
                    impure_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, x: as_exp2_accurate(xp, shape, device, x),
                        impure_0_1_2_3,
                        ...,
                        shape=shape,
                        x=x,
                    )
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, impure_0_1_2_3: impure_0_1_2_3,
                        out,
                        ...,
                        shape=shape,
                        impure_0_1_2_3=impure_0_1_2_3,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1_2,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )

            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            impure_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            impure_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, fh, frac: as_todenormal(
                    xp,
                    shape,
                    device,
                    fh,
                    xp.astype(
                        _utils._cast_bool(
                            xp,
                            (frac)
                            == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                        ),
                        xp.int32,
                    ),
                ),
                impure_0_1_2_3_4,
                ...,
                shape=shape,
                fh=fh,
                frac=frac,
            )
            fh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, impure_0_1_2_3_4: impure_0_1_2_3_4,
                fh,
                ...,
                shape=shape,
                impure_0_1_2_3_4=impure_0_1_2_3_4,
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
            xp, cond_noreturn, lambda shape, fh: fh, out, ..., shape=shape, fh=fh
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
