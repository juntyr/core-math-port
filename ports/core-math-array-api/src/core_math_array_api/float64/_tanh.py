# Correctly rounded hyperbolic tangent function for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/tanh/tanh.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["tanh"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[316]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0.2090839974007307, dtype=xp.float64, device=device),
                xp.full(shape, 0.2060895682174111, dtype=xp.float64, device=device),
                xp.full(shape, 6.938893903907228e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.25045124584266104, dtype=xp.float64, device=device),
                xp.full(shape, 0.2453427932931634, dtype=xp.float64, device=device),
                xp.full(shape, -4.930380657631324e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.2732616759729058, dtype=xp.float64, device=device),
                xp.full(shape, 0.2666572131426731, dtype=xp.float64, device=device),
                xp.full(shape, -2.465190328815662e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.29014730604948313, dtype=xp.float64, device=device),
                xp.full(shape, 0.28227038751434835, dtype=xp.float64, device=device),
                xp.full(shape, 1.3877787807814457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.30366226016540027, dtype=xp.float64, device=device),
                xp.full(shape, 0.29466049539433053, dtype=xp.float64, device=device),
                xp.full(shape, -1.232595164407831e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.31632581559201983, dtype=xp.float64, device=device),
                xp.full(shape, 0.3061809362935471, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.7755575615628914e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.461477120447514, dtype=xp.float64, device=device),
                xp.full(shape, 0.43128734008648434, dtype=xp.float64, device=device),
                xp.full(shape, 1.3877787807814457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.47467676321215935, dtype=xp.float64, device=device),
                xp.full(shape, 0.44197029676395017, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.7755575615628914e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.503783454716579, dtype=xp.float64, device=device),
                xp.full(shape, 0.4650874392328906, dtype=xp.float64, device=device),
                xp.full(shape, -4.930380657631324e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.5312951816943817, dtype=xp.float64, device=device),
                xp.full(shape, 0.4863705116640336, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.7755575615628914e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.6013177353473791, dtype=xp.float64, device=device),
                xp.full(shape, 0.5379865745157587, dtype=xp.float64, device=device),
                xp.full(shape, 2.7755575615628914e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6444266668744435, dtype=xp.float64, device=device),
                xp.full(shape, 0.5679060815628252, dtype=xp.float64, device=device),
                xp.full(shape, -4.930380657631324e-32, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 7.180385960686095e-29, dtype=xp.float64, device=device),
                xp.full(shape, 0.5, dtype=xp.float64, device=device),
                xp.full(shape, -1.523885870582321e-28, dtype=xp.float64, device=device),
                xp.full(shape, 0.16666666666666666, dtype=xp.float64, device=device),
                xp.full(shape, 9.213309146126262e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.3333333333333333, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8503717077079184e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.13333333333333333, dtype=xp.float64, device=device),
                xp.full(shape, 1.8503716978873156e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.05396825396825397, dtype=xp.float64, device=device),
                xp.full(shape, 2.555280216203743e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.021869488536155203, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7506565827004166e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.008863235529902196, dtype=xp.float64, device=device),
                xp.full(shape, -7.74871507811202e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.0035921280365724616, dtype=xp.float64, device=device),
                xp.full(shape, -3.90923225015485e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.0014558343870500075, dtype=xp.float64, device=device),
                xp.full(shape, -4.528021102697416e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005900274408832999, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.0907881059533396e-20, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -0.00023912911212249058, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.1938491442160294e-20, dtype=xp.float64, device=device
                ),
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
            ],
            axis=0,
        )
    )
)


def as_tanh_database[Shape: tuple[int, ...], Device: _utils.Device](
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
    a: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    a = xp.full(shape, 0, dtype=xp.int32, device=device)
    b: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    b = xp.full(shape, 11, dtype=xp.int32, device=device)
    m: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    m = xp.full(shape, 5, dtype=xp.int32, device=device)
    ax: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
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
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, m, ax: _utils._cast_bool(
                    xp,
                    (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.astype(m, xp.uint64))
                            * (xp.full(shape, 3, dtype=xp.uint64, device=device)),
                        )
                    )
                    < (ax),
                ),
                cond_0,
                ...,
                shape=shape,
                m=m,
                ax=ax,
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
                cond_0_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, m, ax: _utils._cast_bool(
                        xp,
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.astype(m, xp.uint64))
                                * (xp.full(shape, 3, dtype=xp.uint64, device=device)),
                            )
                        )
                        == (ax),
                    ),
                    cond_0_0_0,
                    ...,
                    shape=shape,
                    m=m,
                    ax=ax,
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
                    f = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape, x, m: (
                            (
                                (
                                    xp.copysign(
                                        xp.full(
                                            shape, 1.0, dtype=xp.float64, device=device
                                        ),
                                        x,
                                    )
                                )
                                * (
                                    _utils._index_array(
                                        xp,
                                        _utils.Constant.eval(xp, device, clut),
                                        (
                                            (xp.astype(m, xp.uint64))
                                            * (
                                                xp.full(
                                                    shape,
                                                    3,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                        + (
                                            xp.full(
                                                shape, 1, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    )
                                )
                            )
                            + (
                                (
                                    xp.copysign(
                                        xp.full(
                                            shape, 1.0, dtype=xp.float64, device=device
                                        ),
                                        x,
                                    )
                                )
                                * (
                                    _utils._index_array(
                                        xp,
                                        _utils.Constant.eval(xp, device, clut),
                                        (
                                            (xp.astype(m, xp.uint64))
                                            * (
                                                xp.full(
                                                    shape,
                                                    3,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        )
                                        + (
                                            xp.full(
                                                shape, 2, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    )
                                )
                            )
                        ),
                        f,
                        ...,
                        shape=shape,
                        x=x,
                        m=m,
                    )
                    r_break = _utils._apply_where_with_out(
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

                    cond_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1,
                        ...,
                        shape=shape,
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
                cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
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
                    ((a) + (b)) // (xp.full(shape, 2, dtype=xp.int32, device=device))
                ),
                m,
                ...,
                shape=shape,
                a=a,
                b=b,
            )

        if xp.all(r_break):
            break

    out = f
    return out
    return out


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


def fasttwosub[Shape: tuple[int, ...], Device: _utils.Device](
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
    s = (x) - (y)
    z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = (x) - (s)
    e[0] = (z) - (y)
    out = s
    return out
    return out


def muldd_acc[Shape: tuple[int, ...], Device: _utils.Device](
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
    plh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    plh = (xl) * (ch)
    phl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    phl = (xh) * (cl)
    phh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    phh = (xh) * (ch)
    phh_rest: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    phh_rest = _utils.mul_add_float64(xp, xh, ch, -(phh))
    phh_rest = (phh_rest) + ((phl) + (plh))
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure = fasttwosum(xp, shape, device, phh, phh_rest, l)
    out = impure
    return out
    return out


def mulddd_acc[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
    c: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    c = _utils._copy_array(xp, c)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    pl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    pl = (xl) * (c)
    ph: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ph = (xh) * (c)
    ph_rest: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ph_rest = _utils.mul_add_float64(xp, xh, c, -(ph))
    ph_rest = (ph_rest) + (pl)
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure = fasttwosum(xp, shape, device, ph, ph_rest, l)
    out = impure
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
    cl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_t: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_t = [t]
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
        e_t,
    )
    t = e_t[0]
    ch = impure
    cl = (t) + (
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
                lambda shape, xh, xl, ch, cl, l_cl: muldd_acc(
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
            th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            tl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_tl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_tl = [tl]
            impure_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, c, i, ch, e_tl: fasttwosum(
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
                    ch,
                    e_tl,
                ),
                impure_0_1_2,
                ...,
                shape=shape,
                c=c,
                i=i,
                ch=ch,
                e_tl=e_tl,
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, e_tl: e_tl[0],
                tl,
                ...,
                shape=shape,
                e_tl=e_tl,
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, impure_0_1_2: impure_0_1_2,
                th,
                ...,
                shape=shape,
                impure_0_1_2=impure_0_1_2,
            )
            ch = _utils._apply_where_with_out(
                xp, cond_nobreak, lambda shape, th: th, ch, ..., shape=shape, th=th
            )
            cl = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, cl, c, i, tl: (
                    (
                        (cl)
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
                    + (tl)
                ),
                cl,
                ...,
                shape=shape,
                cl=cl,
                c=c,
                i=i,
                tl=tl,
            )

        if xp.all(r_break):
            break

    l[0] = cl
    out = ch
    return out
    return out


def as_exp_accurate[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    t: _utils.ShapedArray[Shape, Device, _utils.float64],
    th: _utils.ShapedArray[Shape, Device, _utils.float64],
    tl: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    t = _utils._copy_array(xp, t)
    th = _utils._copy_array(xp, th)
    tl = _utils._copy_array(xp, tl)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dx = (x) - (
        (xp.full(shape, 0.00016922538588914904, dtype=xp.float64, device=device)) * (t)
    )
    dxl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dxl = (xp.full(shape, 1.0256140314162804e-14, dtype=xp.float64, device=device)) * (
        t
    )
    dxll: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dxll = (
        (xp.full(shape, 3.2042720746546034e-31, dtype=xp.float64, device=device)) * (t)
    ) + (
        _utils.mul_add_float64(
            xp,
            xp.full(shape, 1.0256140314162804e-14, dtype=xp.float64, device=device),
            t,
            -(dxl),
        )
    )
    dxh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dxh = (dx) + (dxl)
    dxl = (((dx) - (dxh)) + (dxl)) + (dxll)
    fl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    fl = (dxh) * (
        (xp.full(shape, 0.041666666666666664, dtype=xp.float64, device=device))
        + (
            (dxh)
            * (
                (xp.full(shape, 0.008333333338507347, dtype=xp.float64, device=device))
                + (
                    (dxh)
                    * (
                        xp.full(
                            shape,
                            0.0013888888882434365,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            )
        )
    )
    fh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_fl = [fl]
    impure = polydd(
        xp,
        shape,
        device,
        dxh,
        dxl,
        xp.full(shape, 3, dtype=xp.int32, device=device),
        xp.full(shape, 36, dtype=xp.uint64, device=device),
        l_fl,
    )
    fl = l_fl[0]
    fh = impure
    impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_fl_0 = [fl]
    impure_0 = muldd_acc(xp, shape, device, dxh, dxl, fh, fl, l_fl_0)
    fl = l_fl_0[0]
    fh = impure_0
    impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_fl_0_1 = [fl]
    impure_0_1 = muldd_acc(xp, shape, device, th, tl, fh, fl, l_fl_0_1)
    fl = l_fl_0_1[0]
    fh = impure_0_1
    zh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    zh = (th) + (fh)
    zl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    zl = ((th) - (zh)) + (fh)
    uh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    uh = (zh) + (tl)
    ul: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ul = (((zh) - (uh)) + (tl)) + (zl)
    vh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    vh = (uh) + (fl)
    vl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    vl = (((uh) - (vh)) + (fl)) + (ul)
    l[0] = vl
    out = vh
    return out
    return out


def as_tanh_zero[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x2 = (x) * (x)
    x2l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x2l = _utils.mul_add_float64(xp, x, x, -(x2))
    y2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    y2 = (x2) * (
        (xp.full(shape, 9.691532755754035e-5, dtype=xp.float64, device=device))
        + (
            (x2)
            * (
                (xp.full(shape, -3.927741240271311e-5, dtype=xp.float64, device=device))
                + (
                    (x2)
                    * (
                        (
                            xp.full(
                                shape,
                                1.590775186439605e-5,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        + (
                            (x2)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        -6.360840639260085e-6,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (x2)
                                    * (
                                        xp.full(
                                            shape,
                                            2.1673633623487625e-6,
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
    y1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_y2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_y2 = [y2]
    impure = polydd(
        xp,
        shape,
        device,
        x2,
        x2l,
        xp.full(shape, 9, dtype=xp.int32, device=device),
        xp.full(shape, 42, dtype=xp.uint64, device=device),
        l_y2,
    )
    y2 = l_y2[0]
    y1 = impure
    impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_y2_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_y2_0 = [y2]
    impure_0 = mulddd_acc(xp, shape, device, y1, y2, x, l_y2_0)
    y2 = l_y2_0[0]
    y1 = impure_0
    impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_y2_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_y2_0_1 = [y2]
    impure_0_1 = muldd_acc(xp, shape, device, y1, y2, x2, x2l, l_y2_0_1)
    y2 = l_y2_0_1[0]
    y1 = impure_0_1
    y0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_y1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_y1 = [y1]
    impure_0_1_2 = fasttwosum(xp, shape, device, x, y1, e_y1)
    y1 = e_y1[0]
    y0 = impure_0_1_2
    impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_y2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_y2 = [y2]
    impure_0_1_2_3 = fasttwosum(xp, shape, device, y1, y2, e_y2)
    y2 = e_y2[0]
    y1 = impure_0_1_2_3
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = y1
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
            lambda shape, t: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float64_as_uint64(xp, t))
                    & (xp.full(shape, 1048575, dtype=xp.uint64, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            t=t,
        )
        if xp.any(cond):
            w: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            w = _utils._apply_where_with_out(
                xp, cond, lambda shape, y2: y2, w, ..., shape=shape, y2=y2
            )
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, w, t: _utils._cast_bool(
                    xp,
                    (
                        (
                            (_utils._view_float64_as_uint64(xp, w))
                            ^ (_utils._view_float64_as_uint64(xp, t))
                        )
                        >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
                    )
                    != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                w=w,
                t=t,
            )
            cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, cond_0: cond_0,
                cond_0_1,
                ...,
                shape=shape,
                cond_0=cond_0,
            )
            if xp.any(cond_0_1):
                t = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, t: _utils._view_uint64_as_float64(
                        xp,
                        (_utils._view_float64_as_uint64(xp, t))
                        - (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    t,
                    ...,
                    shape=shape,
                    t=t,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, cond_0: ~(cond_0),
                cond_0_1_0,
                ...,
                shape=shape,
                cond_0=cond_0,
            )
            if xp.any(cond_0_1_0):
                t = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, t: _utils._view_uint64_as_float64(
                        xp,
                        (_utils._view_float64_as_uint64(xp, t))
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    t,
                    ...,
                    shape=shape,
                    t=t,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            y1 = _utils._apply_where_with_out(
                xp, cond, lambda shape, t: t, y1, ..., shape=shape, t=t
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: _utils._cast_bool(
                    xp,
                    (xp.abs(x))
                    == (
                        xp.full(
                            shape, 0.2090839974007307, dtype=xp.float64, device=device
                        )
                    ),
                ),
                cond_0_0,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0_0):
                impure_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                impure_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, x, y0, y1: as_tanh_database(
                        xp, shape, device, x, (y0) + (y1)
                    ),
                    impure_0_1_2_3_4,
                    ...,
                    shape=shape,
                    x=x,
                    y0=y0,
                    y1=y1,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, impure_0_1_2_3_4: impure_0_1_2_3_4,
                    out,
                    ...,
                    shape=shape,
                    impure_0_1_2_3_4=impure_0_1_2_3_4,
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

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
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
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y0, y1: (y0) + (y1),
            out,
            ...,
            shape=shape,
            y0=y0,
            y1=y1,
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


def tanh[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    """Correctly rounded hyperbolic tangent function for binary64 values."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = tanh_impl(xp, shape, device, x)
    return out


def tanh_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ax: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
    ix: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ix = ax
    aix: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    aix = _utils._view_float64_as_uint64(xp, ix)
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
            lambda shape, aix: _utils._cast_bool(
                xp,
                (aix)
                >= (
                    xp.full(shape, 4626058566311021002, dtype=xp.uint64, device=device)
                ),
            ),
            cond,
            ...,
            shape=shape,
            aix=aix,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, aix: _utils._cast_bool(
                    xp,
                    (aix)
                    > (
                        xp.full(
                            shape, 9218868437227405312, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0,
                ...,
                shape=shape,
                aix=aix,
            )
            if xp.any(cond_0):
                out = _utils._apply_where_with_out(
                    xp, cond_0, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0,
                    ...,
                    shape=shape,
                )

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            f: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            f = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: xp.copysign(
                    xp.full(shape, 1.0, dtype=xp.float64, device=device), x
                ),
                f,
                ...,
                shape=shape,
                x=x,
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, aix: _utils._cast_bool(
                    xp,
                    (aix)
                    == (
                        xp.full(
                            shape, 9218868437227405312, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0,
                ...,
                shape=shape,
                aix=aix,
            )
            if xp.any(cond_0_0):
                out = _utils._apply_where_with_out(
                    xp, cond_0_0, lambda shape, f: f, out, ..., shape=shape, f=f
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

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            df: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            df = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: xp.copysign(
                    xp.full(
                        shape, 2.7755575615628914e-17, dtype=xp.float64, device=device
                    ),
                    x,
                ),
                df,
                ...,
                shape=shape,
                x=x,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, f, df: (f) - (df),
                out,
                ...,
                shape=shape,
                f=f,
                df=df,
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
        v0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        v0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils.mul_add_float64(
                xp,
                ax,
                xp.full(shape, -11818.557774962388, dtype=xp.float64, device=device),
                xp.full(shape, 50331648.5, dtype=xp.float64, device=device),
            ),
            v0,
            ...,
            shape=shape,
            ax=ax,
        )
        jt: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        jt = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, v0: v0, jt, ..., shape=shape, v0=v0
        )
        v: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        v = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, v0: v0, v, ..., shape=shape, v0=v0
        )
        v = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v: _utils._view_uint64_as_float64(
                xp,
                (_utils._view_float64_as_uint64(xp, v))
                & (
                    xp.full(shape, 18446744073575333888, dtype=xp.uint64, device=device)
                ),
            ),
            v,
            ...,
            shape=shape,
            v=v,
        )
        t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v: (
                (v) - (xp.full(shape, 50331648.0, dtype=xp.float64, device=device))
            ),
            t,
            ...,
            shape=shape,
            v=v,
        )
        i1: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        i1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jt: xp.astype(
                (
                    (_utils._view_float64_as_uint64(xp, jt))
                    >> (xp.full(shape, 27, dtype=xp.uint64, device=device))
                )
                & (xp.full(shape, 63, dtype=xp.uint64, device=device)),
                xp.int64,
            ),
            i1,
            ...,
            shape=shape,
            jt=jt,
        )
        i0: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        i0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jt: xp.astype(
                (
                    (_utils._view_float64_as_uint64(xp, jt))
                    >> (xp.full(shape, 33, dtype=xp.uint64, device=device))
                )
                & (xp.full(shape, 63, dtype=xp.uint64, device=device)),
                xp.int64,
            ),
            i0,
            ...,
            shape=shape,
            jt=jt,
        )
        ie: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        ie = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jt: (
                (
                    xp.astype(
                        (_utils._view_float64_as_uint64(xp, jt))
                        << (xp.full(shape, 13, dtype=xp.uint64, device=device)),
                        xp.int64,
                    )
                )
                >> (xp.full(shape, 52, dtype=xp.int64, device=device))
            ),
            ie,
            ...,
            shape=shape,
            jt=jt,
        )
        sp: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        sp = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ie: _utils._view_uint64_as_float64(
                xp,
                (
                    xp.astype(
                        (xp.full(shape, 1023, dtype=xp.int64, device=device)) + (ie),
                        xp.uint64,
                    )
                )
                << (xp.full(shape, 52, dtype=xp.uint64, device=device)),
            ),
            sp,
            ...,
            shape=shape,
            ie=ie,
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
        th: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        th = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t0h, t1h: (t0h) * (t1h),
            th,
            ...,
            shape=shape,
            t0h=t0h,
            t1h=t1h,
        )
        tl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, aix: _utils._cast_bool(
                xp,
                (aix)
                < (xp.full(shape, 4615475797513820176, dtype=xp.uint64, device=device)),
            ),
            cond_0_1,
            ...,
            shape=shape,
            aix=aix,
        )
        cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1: cond_0_1,
            cond_0_0_1,
            ...,
            shape=shape,
            cond_0_1=cond_0_1,
        )
        if xp.any(cond_0_0_1):
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, aix: _utils._cast_bool(
                    xp,
                    (aix)
                    < (
                        xp.full(
                            shape, 4598175219545276416, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                aix=aix,
            )
            if xp.any(cond_0_1_0):
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, aix: _utils._cast_bool(
                        xp,
                        (aix)
                        <= (
                            xp.full(
                                shape,
                                4489265212858409599,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    aix=aix,
                )
                if xp.any(cond_0_1_2):
                    cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, aix: _utils._cast_bool(
                            xp,
                            (aix)
                            == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                        ),
                        cond_0_1_2_3,
                        ...,
                        shape=shape,
                        aix=aix,
                    )
                    if xp.any(cond_0_1_2_3):
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, x: x,
                            out,
                            ...,
                            shape=shape,
                            x=x,
                        )
                        r_return = _utils._apply_where_with_out(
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

                        cond_0_1_2_3 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3,
                            ...,
                            shape=shape,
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
                    res: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    res = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, x: _utils.mul_add_float64(
                            xp,
                            x,
                            xp.full(
                                shape,
                                -2.7755575615628914e-17,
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
                        xp,
                        cond_0_1_2,
                        lambda shape, res: res,
                        out,
                        ...,
                        shape=shape,
                        res=res,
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

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                x2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                x2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x: (x) * (x),
                    x2,
                    ...,
                    shape=shape,
                    x=x,
                )
                x3: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                x3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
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
                    cond_0_1_0,
                    lambda shape, x2: (x2) * (x2),
                    x4,
                    ...,
                    shape=shape,
                    x2=x2,
                )
                x8: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                x8 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x4: (x4) * (x4),
                    x8,
                    ...,
                    shape=shape,
                    x4=x4,
                )
                p1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                p1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x2, x4: (
                        (
                            (
                                xp.full(
                                    shape,
                                    -0.008863221769815069,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (x2)
                                * (
                                    xp.full(
                                        shape,
                                        0.003591725367929998,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (
                            (x4)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        -0.001449063961717272,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (x2)
                                    * (
                                        xp.full(
                                            shape,
                                            0.0005287354884097332,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    ),
                    p1,
                    ...,
                    shape=shape,
                    x2=x2,
                    x4=x4,
                )
                p0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                p0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x2, x4: (
                        (
                            (
                                xp.full(
                                    shape,
                                    -0.3333333333333333,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            + (
                                (x2)
                                * (
                                    xp.full(
                                        shape,
                                        0.13333333333332006,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            )
                        )
                        + (
                            (x4)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        -0.053968253965448285,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (x2)
                                    * (
                                        xp.full(
                                            shape,
                                            0.021869488267393555,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    ),
                    p0,
                    ...,
                    shape=shape,
                    x2=x2,
                    x4=x4,
                )
                p0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, p0, x8, p1: (p0) + ((x8) * (p1)),
                    p0,
                    ...,
                    shape=shape,
                    p0=p0,
                    x8=x8,
                    p1=p1,
                )
                p0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, p0, x3: (p0) * (x3),
                    p0,
                    ...,
                    shape=shape,
                    p0=p0,
                    x3=x3,
                )
                rl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                rh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                e_rl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                e_rl = [rl]
                impure = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x, p0, e_rl: fasttwosum(
                        xp, shape, device, x, p0, e_rl
                    ),
                    impure,
                    ...,
                    shape=shape,
                    x=x,
                    p0=p0,
                    e_rl=e_rl,
                )
                rl = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, e_rl: e_rl[0],
                    rl,
                    ...,
                    shape=shape,
                    e_rl=e_rl,
                )
                rh = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, impure: impure,
                    rh,
                    ...,
                    shape=shape,
                    impure=impure,
                )
                e: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                e = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x3: (
                        (x3)
                        * (
                            xp.full(
                                shape,
                                3.885780586188048e-16,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    ),
                    e,
                    ...,
                    shape=shape,
                    x3=x3,
                )
                lb: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                lb = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, rh, rl, e: (rh) + ((rl) - (e)),
                    lb,
                    ...,
                    shape=shape,
                    rh=rh,
                    rl=rl,
                    e=e,
                )
                ub: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                ub = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, rh, rl, e: (rh) + ((rl) + (e)),
                    ub,
                    ...,
                    shape=shape,
                    rh=rh,
                    rl=rl,
                    e=e,
                )
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, lb, ub: _utils._cast_bool(xp, (lb) == (ub)),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    lb=lb,
                    ub=ub,
                )
                if xp.any(cond_0_1_2_0):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, lb: lb,
                        out,
                        ...,
                        shape=shape,
                        lb=lb,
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

                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                impure_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x: as_tanh_zero(xp, shape, device, x),
                    impure_0,
                    ...,
                    shape=shape,
                    x=x,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, impure_0: impure_0,
                    out,
                    ...,
                    shape=shape,
                    impure_0=impure_0,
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

            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            t0l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t0l = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, i0: _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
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
            t1l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t1l = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, i1: _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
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
            tl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, t0h, t1l, t1h, t0l, th: (
                    (((t0h) * (t1l)) + ((t1h) * (t0l)))
                    + (_utils.mul_add_float64(xp, t0h, t1h, -(th)))
                ),
                tl,
                ...,
                shape=shape,
                t0h=t0h,
                t1l=t1l,
                t1h=t1h,
                t0l=t0l,
                th=th,
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, th, sp: (th) * (sp),
                th,
                ...,
                shape=shape,
                th=th,
                sp=sp,
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, tl, sp: (tl) * (sp),
                tl,
                ...,
                shape=shape,
                tl=tl,
                sp=sp,
            )
            dx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dx = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, t, ax: (
                    (
                        (
                            (
                                xp.full(
                                    shape,
                                    -8.461269294457452e-5,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (t)
                        )
                        - (ax)
                    )
                    - (
                        (
                            xp.full(
                                shape,
                                -5.128070157081402e-15,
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
                t=t,
                ax=ax,
            )
            dx2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dx2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, dx: (dx) * (dx),
                dx2,
                ...,
                shape=shape,
                dx=dx,
            )
            p: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            p = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, dx, dx2: (
                    (dx)
                    * (
                        (
                            (xp.full(shape, 2.0, dtype=xp.float64, device=device))
                            + (
                                (dx)
                                * (xp.full(shape, 2.0, dtype=xp.float64, device=device))
                            )
                        )
                        + (
                            (dx2)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        1.3333333339299427,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (dx)
                                    * (
                                        xp.full(
                                            shape,
                                            0.6666666664683292,
                                            dtype=xp.float64,
                                            device=device,
                                        )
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
            rh_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            rh_0 = _utils._apply_where_with_out(
                xp, cond_0_0_1, lambda shape, th: th, rh_0, ..., shape=shape, th=th
            )
            rl_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            rl_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, tl, rh_0, p: (tl) + ((rh_0) * (p)),
                rl_0,
                ...,
                shape=shape,
                tl=tl,
                rh_0=rh_0,
                p=p,
            )
            impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_rl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_rl_0 = [rl_0]
            impure_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, rh_0, rl_0, e_rl_0: fasttwosum(
                    xp, shape, device, rh_0, rl_0, e_rl_0
                ),
                impure_0_1,
                ...,
                shape=shape,
                rh_0=rh_0,
                rl_0=rl_0,
                e_rl_0=e_rl_0,
            )
            rl_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, e_rl_0: e_rl_0[0],
                rl_0,
                ...,
                shape=shape,
                e_rl_0=e_rl_0,
            )
            rh_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, impure_0_1: impure_0_1,
                rh_0,
                ...,
                shape=shape,
                impure_0_1=impure_0_1,
            )
            ph: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ph = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, rh_0: rh_0,
                ph,
                ...,
                shape=shape,
                rh_0=rh_0,
            )
            pl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            pl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, rl_0: rl_0,
                pl,
                ...,
                shape=shape,
                rl_0=rl_0,
            )
            qh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            qh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, rh_0: rh_0,
                qh,
                ...,
                shape=shape,
                rh_0=rh_0,
            )
            ql: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ql = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, rl_0: rl_0,
                ql,
                ...,
                shape=shape,
                rl_0=rl_0,
            )
            qd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_qd: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_qd = [qd]
            impure_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, qh, e_qd: fasttwosum(
                    xp,
                    shape,
                    device,
                    xp.full(shape, 1.0, dtype=xp.float64, device=device),
                    qh,
                    e_qd,
                ),
                impure_0_1_2,
                ...,
                shape=shape,
                qh=qh,
                e_qd=e_qd,
            )
            qd = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, e_qd: e_qd[0],
                qd,
                ...,
                shape=shape,
                e_qd=e_qd,
            )
            qh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, impure_0_1_2: impure_0_1_2,
                qh,
                ...,
                shape=shape,
                impure_0_1_2=impure_0_1_2,
            )
            ql = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, ql, qd: (ql) + (qd),
                ql,
                ...,
                shape=shape,
                ql=ql,
                qd=qd,
            )
            rqh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            rqh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, qh: (
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device)) / (qh)
                ),
                rqh,
                ...,
                shape=shape,
                qh=qh,
            )
            rql: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            rql = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, ql, rqh, qh: (
                    (
                        ((ql) * (rqh))
                        + (
                            _utils.mul_add_float64(
                                xp,
                                rqh,
                                qh,
                                xp.full(shape, -1.0, dtype=xp.float64, device=device),
                            )
                        )
                    )
                    * (-(rqh))
                ),
                rql,
                ...,
                shape=shape,
                ql=ql,
                rqh=rqh,
                qh=qh,
            )
            impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            l_pl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            l_pl = [pl]
            impure_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, ph, pl, rqh, rql, l_pl: muldd_acc(
                    xp, shape, device, ph, pl, rqh, rql, l_pl
                ),
                impure_0_1_2_3,
                ...,
                shape=shape,
                ph=ph,
                pl=pl,
                rqh=rqh,
                rql=rql,
                l_pl=l_pl,
            )
            pl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, l_pl: l_pl[0],
                pl,
                ...,
                shape=shape,
                l_pl=l_pl,
            )
            ph = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, impure_0_1_2_3: impure_0_1_2_3,
                ph,
                ...,
                shape=shape,
                impure_0_1_2_3=impure_0_1_2_3,
            )
            e_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, rh_0: (
                    (rh_0)
                    * (
                        xp.full(
                            shape,
                            2.278518628114068e-19,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
                e_0,
                ...,
                shape=shape,
                rh_0=rh_0,
            )
            impure_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            e_rl_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_rl_0_1 = [rl_0]
            impure_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, ph, e_rl_0_1: fasttwosub(
                    xp,
                    shape,
                    device,
                    xp.full(shape, 0.5, dtype=xp.float64, device=device),
                    ph,
                    e_rl_0_1,
                ),
                impure_0_1_2_3_4,
                ...,
                shape=shape,
                ph=ph,
                e_rl_0_1=e_rl_0_1,
            )
            rl_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, e_rl_0_1: e_rl_0_1[0],
                rl_0,
                ...,
                shape=shape,
                e_rl_0_1=e_rl_0_1,
            )
            rh_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, impure_0_1_2_3_4: impure_0_1_2_3_4,
                rh_0,
                ...,
                shape=shape,
                impure_0_1_2_3_4=impure_0_1_2_3_4,
            )
            rl_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, rl_0, pl: (rl_0) - (pl),
                rl_0,
                ...,
                shape=shape,
                rl_0=rl_0,
                pl=pl,
            )
            rh_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, rh_0, x: (
                    (rh_0)
                    * (
                        xp.copysign(
                            xp.full(shape, 2.0, dtype=xp.float64, device=device), x
                        )
                    )
                ),
                rh_0,
                ...,
                shape=shape,
                rh_0=rh_0,
                x=x,
            )
            rl_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, rl_0, x: (
                    (rl_0)
                    * (
                        xp.copysign(
                            xp.full(shape, 2.0, dtype=xp.float64, device=device), x
                        )
                    )
                ),
                rl_0,
                ...,
                shape=shape,
                rl_0=rl_0,
                x=x,
            )
            lb_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            lb_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, rh_0, rl_0, e_0: (rh_0) + ((rl_0) - (e_0)),
                lb_0,
                ...,
                shape=shape,
                rh_0=rh_0,
                rl_0=rl_0,
                e_0=e_0,
            )
            ub_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ub_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, rh_0, rl_0, e_0: (rh_0) + ((rl_0) + (e_0)),
                ub_0,
                ...,
                shape=shape,
                rh_0=rh_0,
                rl_0=rl_0,
                e_0=e_0,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, lb_0, ub_0: _utils._cast_bool(xp, (lb_0) == (ub_0)),
                cond_0_1_0_1,
                ...,
                shape=shape,
                lb_0=lb_0,
                ub_0=ub_0,
            )
            if xp.any(cond_0_1_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, lb_0: lb_0,
                    out,
                    ...,
                    shape=shape,
                    lb_0=lb_0,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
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

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1: ~(cond_0_1),
            cond_0_0_1_2,
            ...,
            shape=shape,
            cond_0_1=cond_0_1,
        )
        if xp.any(cond_0_0_1_2):
            dx_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dx_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, t, ax: _utils.mul_add_float64(
                    xp,
                    xp.full(
                        shape, -8.461269293944645e-5, dtype=xp.float64, device=device
                    ),
                    t,
                    -(ax),
                ),
                dx_0,
                ...,
                shape=shape,
                t=t,
                ax=ax,
            )
            dx2_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            dx2_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, dx_0: (dx_0) * (dx_0),
                dx2_0,
                ...,
                shape=shape,
                dx_0=dx_0,
            )
            p_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            p_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, dx_0, dx2_0: (
                    (dx_0)
                    * (
                        (
                            (xp.full(shape, 2.0, dtype=xp.float64, device=device))
                            + (
                                (dx_0)
                                * (xp.full(shape, 2.0, dtype=xp.float64, device=device))
                            )
                        )
                        + (
                            (dx2_0)
                            * (
                                (
                                    xp.full(
                                        shape,
                                        1.3333333339299427,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                + (
                                    (dx_0)
                                    * (
                                        xp.full(
                                            shape,
                                            0.6666666664683292,
                                            dtype=xp.float64,
                                            device=device,
                                        )
                                    )
                                )
                            )
                        )
                    )
                ),
                p_0,
                ...,
                shape=shape,
                dx_0=dx_0,
                dx2_0=dx2_0,
            )
            rh_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            rh_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, th, sp: (th) * (sp),
                rh_0_1,
                ...,
                shape=shape,
                th=th,
                sp=sp,
            )
            rh_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, rh_0_1, p_0, ax: (
                    (rh_0_1)
                    + (
                        (
                            (p_0)
                            + (
                                (
                                    xp.full(
                                        shape,
                                        6.591949208711867e-17,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                * (ax)
                            )
                        )
                        * (rh_0_1)
                    )
                ),
                rh_0_1,
                ...,
                shape=shape,
                rh_0_1=rh_0_1,
                p_0=p_0,
                ax=ax,
            )
            e_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, rh_0_1: (
                    (rh_0_1)
                    * (
                        xp.full(
                            shape,
                            1.887379141862766e-15,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
                e_0_1,
                ...,
                shape=shape,
                rh_0_1=rh_0_1,
            )
            rh_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, rh_0_1: (
                    ((xp.full(shape, 2.0, dtype=xp.float64, device=device)) * (rh_0_1))
                    / (
                        (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                        + (rh_0_1)
                    )
                ),
                rh_0_1,
                ...,
                shape=shape,
                rh_0_1=rh_0_1,
            )
            one: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            one = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, x: xp.copysign(
                    xp.full(shape, 1.0, dtype=xp.float64, device=device), x
                ),
                one,
                ...,
                shape=shape,
                x=x,
            )
            rh_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, rh_0_1, x: xp.copysign(rh_0_1, x),
                rh_0_1,
                ...,
                shape=shape,
                rh_0_1=rh_0_1,
                x=x,
            )
            lb_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            lb_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, one, rh_0_1, e_0_1: (one) - ((rh_0_1) + (e_0_1)),
                lb_0_1,
                ...,
                shape=shape,
                one=one,
                rh_0_1=rh_0_1,
                e_0_1=e_0_1,
            )
            ub_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ub_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, one, rh_0_1, e_0_1: (one) - ((rh_0_1) - (e_0_1)),
                ub_0_1,
                ...,
                shape=shape,
                one=one,
                rh_0_1=rh_0_1,
                e_0_1=e_0_1,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, lb_0_1, ub_0_1: _utils._cast_bool(
                    xp, (lb_0_1) == (ub_0_1)
                ),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                lb_0_1=lb_0_1,
                ub_0_1=ub_0_1,
            )
            if xp.any(cond_0_1_0_1_2):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, lb_0_1: lb_0_1,
                    out,
                    ...,
                    shape=shape,
                    lb_0_1=lb_0_1,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2,
                    ...,
                    shape=shape,
                )

            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            t0l_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t0l_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, i0: _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 60, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i0, xp.uint64))
                        * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    ),
                ),
                t0l_0,
                ...,
                shape=shape,
                i0=i0,
            )
            t1l_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t1l_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, i1: _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 188, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i1, xp.uint64))
                        * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    ),
                ),
                t1l_0,
                ...,
                shape=shape,
                i1=i1,
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, t0h, t1l_0, t1h, t0l_0, th: (
                    (((t0h) * (t1l_0)) + ((t1h) * (t0l_0)))
                    + (_utils.mul_add_float64(xp, t0h, t1h, -(th)))
                ),
                tl,
                ...,
                shape=shape,
                t0h=t0h,
                t1l_0=t1l_0,
                t1h=t1h,
                t0l_0=t0l_0,
                th=th,
            )
            th = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, th, sp: (th) * (sp),
                th,
                ...,
                shape=shape,
                th=th,
                sp=sp,
            )
            tl = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, tl, sp: (tl) * (sp),
                tl,
                ...,
                shape=shape,
                tl=tl,
                sp=sp,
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
        rl_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rh_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.float64] = (
            xp.zeros(shape, dtype=xp.float64, device=device)
        )
        l_rl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        l_rl = [rl_0_1]
        impure_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax, t, th, tl, l_rl: as_exp_accurate(
                xp,
                shape,
                device,
                (xp.full(shape, -2.0, dtype=xp.float64, device=device)) * (ax),
                t,
                th,
                tl,
                l_rl,
            ),
            impure_0_1_2_3_4_5,
            ...,
            shape=shape,
            ax=ax,
            t=t,
            th=th,
            tl=tl,
            l_rl=l_rl,
        )
        rl_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l_rl: l_rl[0],
            rl_0_1,
            ...,
            shape=shape,
            l_rl=l_rl,
        )
        rh_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2_3_4_5: impure_0_1_2_3_4_5,
            rh_0_1_2,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5=impure_0_1_2_3_4_5,
        )
        qd_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        qh_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.float64] = (
            xp.zeros(shape, dtype=xp.float64, device=device)
        )
        e_qd_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        e_qd_0 = [qd_0]
        impure_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, rh_0_1_2, e_qd_0: fasttwosum(
                xp,
                shape,
                device,
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                rh_0_1_2,
                e_qd_0,
            ),
            impure_0_1_2_3_4_5_6,
            ...,
            shape=shape,
            rh_0_1_2=rh_0_1_2,
            e_qd_0=e_qd_0,
        )
        qd_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e_qd_0: e_qd_0[0],
            qd_0,
            ...,
            shape=shape,
            e_qd_0=e_qd_0,
        )
        qh_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2_3_4_5_6: impure_0_1_2_3_4_5_6,
            qh_0,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5_6=impure_0_1_2_3_4_5_6,
        )
        ql_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ql_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, rl_0_1, qd_0: (rl_0_1) + (qd_0),
            ql_0,
            ...,
            shape=shape,
            rl_0_1=rl_0_1,
            qd_0=qd_0,
        )
        impure_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.float64] = (
            xp.zeros(shape, dtype=xp.float64, device=device)
        )
        e_ql: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        e_ql = [ql_0]
        impure_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, qh_0, ql_0, e_ql: fasttwosum(
                xp, shape, device, qh_0, ql_0, e_ql
            ),
            impure_0_1_2_3_4_5_6_7,
            ...,
            shape=shape,
            qh_0=qh_0,
            ql_0=ql_0,
            e_ql=e_ql,
        )
        ql_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e_ql: e_ql[0],
            ql_0,
            ...,
            shape=shape,
            e_ql=e_ql,
        )
        qh_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2_3_4_5_6_7: impure_0_1_2_3_4_5_6_7,
            qh_0,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5_6_7=impure_0_1_2_3_4_5_6_7,
        )
        rqh_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rqh_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, qh_0: (
                (xp.full(shape, 1.0, dtype=xp.float64, device=device)) / (qh_0)
            ),
            rqh_0,
            ...,
            shape=shape,
            qh_0=qh_0,
        )
        rql_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        rql_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ql_0, rqh_0, qh_0: (
                (
                    ((ql_0) * (rqh_0))
                    + (
                        _utils.mul_add_float64(
                            xp,
                            rqh_0,
                            qh_0,
                            xp.full(shape, -1.0, dtype=xp.float64, device=device),
                        )
                    )
                )
                * (-(rqh_0))
            ),
            rql_0,
            ...,
            shape=shape,
            ql_0=ql_0,
            rqh_0=rqh_0,
            qh_0=qh_0,
        )
        pl_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ph_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[Shape, Device, _utils.float64] = (
            xp.zeros(shape, dtype=xp.float64, device=device)
        )
        l_pl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        l_pl_0 = [pl_0]
        impure_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, rh_0_1_2, rl_0_1, rqh_0, rql_0, l_pl_0: muldd_acc(
                xp, shape, device, rh_0_1_2, rl_0_1, rqh_0, rql_0, l_pl_0
            ),
            impure_0_1_2_3_4_5_6_7_8,
            ...,
            shape=shape,
            rh_0_1_2=rh_0_1_2,
            rl_0_1=rl_0_1,
            rqh_0=rqh_0,
            rql_0=rql_0,
            l_pl_0=l_pl_0,
        )
        pl_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l_pl_0: l_pl_0[0],
            pl_0,
            ...,
            shape=shape,
            l_pl_0=l_pl_0,
        )
        ph_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2_3_4_5_6_7_8: impure_0_1_2_3_4_5_6_7_8,
            ph_0,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5_6_7_8=impure_0_1_2_3_4_5_6_7_8,
        )
        impure_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[
            Shape, Device, _utils.float64
        ] = xp.zeros(shape, dtype=xp.float64, device=device)
        e_rl_0_1_2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        e_rl_0_1_2 = [rl_0_1]
        impure_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ph_0, e_rl_0_1_2: fasttwosub(
                xp,
                shape,
                device,
                xp.full(shape, 0.5, dtype=xp.float64, device=device),
                ph_0,
                e_rl_0_1_2,
            ),
            impure_0_1_2_3_4_5_6_7_8_9,
            ...,
            shape=shape,
            ph_0=ph_0,
            e_rl_0_1_2=e_rl_0_1_2,
        )
        rl_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e_rl_0_1_2: e_rl_0_1_2[0],
            rl_0_1,
            ...,
            shape=shape,
            e_rl_0_1_2=e_rl_0_1_2,
        )
        rh_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2_3_4_5_6_7_8_9: impure_0_1_2_3_4_5_6_7_8_9,
            rh_0_1_2,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5_6_7_8_9=impure_0_1_2_3_4_5_6_7_8_9,
        )
        rl_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, rl_0_1, pl_0: (rl_0_1) - (pl_0),
            rl_0_1,
            ...,
            shape=shape,
            rl_0_1=rl_0_1,
            pl_0=pl_0,
        )
        impure_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[
            Shape, Device, _utils.float64
        ] = xp.zeros(shape, dtype=xp.float64, device=device)
        e_rl_0_1_2_3: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        e_rl_0_1_2_3 = [rl_0_1]
        impure_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, rh_0_1_2, rl_0_1, e_rl_0_1_2_3: fasttwosum(
                xp, shape, device, rh_0_1_2, rl_0_1, e_rl_0_1_2_3
            ),
            impure_0_1_2_3_4_5_6_7_8_9_10,
            ...,
            shape=shape,
            rh_0_1_2=rh_0_1_2,
            rl_0_1=rl_0_1,
            e_rl_0_1_2_3=e_rl_0_1_2_3,
        )
        rl_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e_rl_0_1_2_3: e_rl_0_1_2_3[0],
            rl_0_1,
            ...,
            shape=shape,
            e_rl_0_1_2_3=e_rl_0_1_2_3,
        )
        rh_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10: impure_0_1_2_3_4_5_6_7_8_9_10,
            rh_0_1_2,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5_6_7_8_9_10=impure_0_1_2_3_4_5_6_7_8_9_10,
        )
        res_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        res_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x, rh_0_1_2, rl_0_1: (
                (
                    (
                        xp.copysign(
                            xp.full(shape, 2.0, dtype=xp.float64, device=device), x
                        )
                    )
                    * (rh_0_1_2)
                )
                + (
                    (
                        xp.copysign(
                            xp.full(shape, 2.0, dtype=xp.float64, device=device), x
                        )
                    )
                    * (rl_0_1)
                )
            ),
            res_0,
            ...,
            shape=shape,
            x=x,
            rh_0_1_2=rh_0_1_2,
            rl_0_1=rl_0_1,
        )
        lu: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        lu = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, rl_0_1: rl_0_1,
            lu,
            ...,
            shape=shape,
            rl_0_1=rl_0_1,
        )
        cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lu: _utils._cast_bool(
                xp,
                (
                    (
                        (_utils._view_float64_as_uint64(xp, lu))
                        + (xp.full(shape, 32, dtype=xp.uint64, device=device))
                    )
                    & (xp.full(shape, 1048575, dtype=xp.uint64, device=device))
                )
                < (xp.full(shape, 65, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            lu=lu,
        )
        if xp.any(cond_0_1_2_3_4):
            impure_0_1_2_3_4_5_6_7_8_9_10_11: _utils.ShapedArray[
                Shape, Device, _utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            impure_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, x, res_0: as_tanh_database(xp, shape, device, x, res_0),
                impure_0_1_2_3_4_5_6_7_8_9_10_11,
                ...,
                shape=shape,
                x=x,
                res_0=res_0,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11: (
                    impure_0_1_2_3_4_5_6_7_8_9_10_11
                ),
                out,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9_10_11=impure_0_1_2_3_4_5_6_7_8_9_10_11,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4,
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
            xp,
            cond_noreturn,
            lambda shape, res_0: res_0,
            out,
            ...,
            shape=shape,
            res_0=res_0,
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
