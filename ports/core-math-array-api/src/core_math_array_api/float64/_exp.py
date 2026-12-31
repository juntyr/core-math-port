# Correctly rounded exponential function for binary64 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ffe7931e1b016bbf74cb15d982e22e84b8c7acea/src/binary64/exp/exp.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["exp"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[333]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, -24.96896403739838, dtype=xp.float64, device=device),
                xp.full(shape, 1.9689130580912089, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3533717516041823e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, -7.421123488171717, dtype=xp.float64, device=device),
                xp.full(shape, 1.2256796396039498, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8836527279112737e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.25769183680034063, dtype=xp.float64, device=device),
                xp.full(shape, 1.5456667084280928, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251563e-16, dtype=xp.float64, device=device),
                xp.full(shape, -0.11595781086814885, dtype=xp.float64, device=device),
                xp.full(shape, 1.7810255849331564, dtype=xp.float64, device=device),
                xp.full(shape, -3.594938872459226e-33, dtype=xp.float64, device=device),
                xp.full(shape, -0.1037516737020303, dtype=xp.float64, device=device),
                xp.full(shape, 1.8028982463054148, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251564e-16, dtype=xp.float64, device=device),
                xp.full(shape, -0.019571676994419418, dtype=xp.float64, device=device),
                xp.full(shape, 1.9612372097506556, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251562e-16, dtype=xp.float64, device=device),
                xp.full(shape, -0.0001997928992905134, dtype=xp.float64, device=device),
                xp.full(shape, 1.9996004541159633, dtype=xp.float64, device=device),
                xp.full(shape, 5.80132046194103e-34, dtype=xp.float64, device=device),
                xp.full(shape, -8.542005785074093e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.9998291671806772, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, -3.78359350122444e-9, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999962164065, dtype=xp.float64, device=device),
                xp.full(shape, 5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, -1.8593351875450545e-9, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999981406648, dtype=xp.float64, device=device),
                xp.full(shape, 5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, -1.4184426421272212e-9, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999985815574, dtype=xp.float64, device=device),
                xp.full(shape, -5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, -6.03594674424366e-10, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999993964054, dtype=xp.float64, device=device),
                xp.full(shape, -5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251565e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000000000000002, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.9103719434007728e-11, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000000000291036, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251564e-16, dtype=xp.float64, device=device),
                xp.full(shape, 9.023326530003611e-11, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000000000902334, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.843446835809514e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000000005843448, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.8367444215357543e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000000018367443, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251564e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1033070105112662e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.0000011033076193, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.809480788007787e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.000001809482425, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251563e-16, dtype=xp.float64, device=device),
                xp.full(shape, 0.005528277479060492, dtype=xp.float64, device=device),
                xp.full(shape, 1.0055435866030302, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251563e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.6744336219614115, dtype=xp.float64, device=device),
                xp.full(shape, 1.3339430572217077, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251564e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5234778603368574e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0108892860517005, dtype=xp.float64, device=device),
                xp.full(shape, 5.1092250289734445e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0218971486541166, dtype=xp.float64, device=device),
                xp.full(shape, 7.600838874027085e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0330248790212284, dtype=xp.float64, device=device),
                xp.full(shape, 8.551889705537965e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0442737824274138, dtype=xp.float64, device=device),
                xp.full(shape, 1.7593257387720928e-18, dtype=xp.float64, device=device),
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
                xp.full(shape, 5.1658567587954574e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1265216186082418, dtype=xp.float64, device=device),
                xp.full(shape, 8.912812676025407e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1387886347566916, dtype=xp.float64, device=device),
                xp.full(shape, 3.250710218863828e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1511892299529827, dtype=xp.float64, device=device),
                xp.full(shape, 3.8292048369240935e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1637248587775775, dtype=xp.float64, device=device),
                xp.full(shape, 5.554203254218078e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1763969916502812, dtype=xp.float64, device=device),
                xp.full(shape, 3.982015231465646e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.189207115002721, dtype=xp.float64, device=device),
                xp.full(shape, 6.644981499252301e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.202156731452703, dtype=xp.float64, device=device),
                xp.full(shape, -7.712630692681486e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.215247359980469, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8987816313025275e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.22848053610687, dtype=xp.float64, device=device),
                xp.full(shape, 4.6580275918369356e-17, dtype=xp.float64, device=device),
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
                xp.full(shape, -7.181536135519454e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3109612115247644, dtype=xp.float64, device=device),
                xp.full(shape, -2.85873121003886e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3252366431597413, dtype=xp.float64, device=device),
                xp.full(shape, 8.927282594831731e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.339667524053303, dtype=xp.float64, device=device),
                xp.full(shape, 7.700948379802988e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3542555469368927, dtype=xp.float64, device=device),
                xp.full(shape, 9.593797919118849e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3690024229745905, dtype=xp.float64, device=device),
                xp.full(shape, -6.770511658794786e-17, dtype=xp.float64, device=device),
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
                xp.full(shape, 7.949834809697623e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.5422108254079407, dtype=xp.float64, device=device),
                xp.full(shape, 3.7812070533575294e-17, dtype=xp.float64, device=device),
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
                    shape, -1.0125679913674775e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.645755478153965, dtype=xp.float64, device=device),
                xp.full(shape, 5.890992696713101e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.6636765803267364, dtype=xp.float64, device=device),
                xp.full(shape, 8.199010020581498e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.681792830507429, dtype=xp.float64, device=device),
                xp.full(shape, -8.0237193703977e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.7001063537185235, dtype=xp.float64, device=device),
                xp.full(shape, -1.851380418263111e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.718619298122478, dtype=xp.float64, device=device),
                xp.full(shape, 3.164389299292957e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7373338352737062, dtype=xp.float64, device=device),
                xp.full(shape, 2.960140695448874e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7562521603732995, dtype=xp.float64, device=device),
                xp.full(shape, 6.429731796556572e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7753764925265212, dtype=xp.float64, device=device),
                xp.full(shape, 1.822745842791208e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7947090750031072, dtype=xp.float64, device=device),
                xp.full(shape, -9.969531538920349e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8142521755003989, dtype=xp.float64, device=device),
                xp.full(shape, 3.2831072242456266e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8340080864093424, dtype=xp.float64, device=device),
                xp.full(shape, 9.761887490727595e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8539791250833855, dtype=xp.float64, device=device),
                xp.full(shape, -6.122763413004143e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8741676341103, dtype=xp.float64, device=device),
                xp.full(shape, 3.40340353521653e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8945759815869656, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0619946056195964e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.9152065613971474, dtype=xp.float64, device=device),
                xp.full(shape, 1.0332385960676327e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.9360617934922943, dtype=xp.float64, device=device),
                xp.full(shape, 8.96076779103667e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.9571441241754002, dtype=xp.float64, device=device),
                xp.full(shape, 4.038875310927817e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.978456026387951, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 9.336185335478464e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0001692397053021, dtype=xp.float64, device=device),
                xp.full(shape, -5.141333931318957e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0003385080526823, dtype=xp.float64, device=device),
                xp.full(shape, 6.962424022020571e-17, dtype=xp.float64, device=device),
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
                xp.full(shape, -7.173276349900319e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0016936865283832, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3307196246722662e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0018632128726943, dtype=xp.float64, device=device),
                xp.full(shape, 2.5726925943221133e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.002032767907594, dtype=xp.float64, device=device),
                xp.full(shape, -3.929937785484514e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.002202351637938, dtype=xp.float64, device=device),
                xp.full(shape, 8.461377247994717e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0023719640685822, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.1948832416399384e-17, dtype=xp.float64, device=device
                ),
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
                xp.full(shape, 2.3028539278028117e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.004919597869188, dtype=xp.float64, device=device),
                xp.full(shape, 1.6418046976773032e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0050896701657839, dtype=xp.float64, device=device),
                xp.full(shape, 3.726698431828413e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.005259771245365, dtype=xp.float64, device=device),
                xp.full(shape, 9.499186535455033e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0054299011128027, dtype=xp.float64, device=device),
                xp.full(shape, -8.68093131444458e-17, dtype=xp.float64, device=device),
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
                xp.full(shape, 6.745278477310456e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0066216166542072, dtype=xp.float64, device=device),
                xp.full(shape, 1.8998557240346293e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0067919769999607, dtype=xp.float64, device=device),
                xp.full(shape, -9.637430032316406e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.006962366177449, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2528654462453979e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0071327841915512, dtype=xp.float64, device=device),
                xp.full(shape, 3.020578887843696e-17, dtype=xp.float64, device=device),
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
                xp.full(shape, -3.252058756084309e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0081558981184175, dtype=xp.float64, device=device),
                xp.full(shape, -9.917232268060917e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0083265181255139, dtype=xp.float64, device=device),
                xp.full(shape, -7.136047404162522e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0084971670082898, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7268683712243214e-17, dtype=xp.float64, device=device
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
                xp.full(shape, 1.5668188013134103e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0096925181173586, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1043695780393691e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0098633981815708, dtype=xp.float64, device=device),
                xp.full(shape, -5.767317427160399e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0100343071654745, dtype=xp.float64, device=device),
                xp.full(shape, 4.835484978440381e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0102052450739643, dtype=xp.float64, device=device),
                xp.full(shape, 7.015121289715443e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0103762119119353, dtype=xp.float64, device=device),
                xp.full(shape, 7.161802873619573e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0105472076842836, dtype=xp.float64, device=device),
                xp.full(shape, 1.050465913408405e-16, dtype=xp.float64, device=device),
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
    l[0] = (((ch) * (xl)) + ((cl) * (xh))) + (
        _utils.mul_add_float64(xp, ch, xh, -(ahhh))
    )
    out = ahhh
    return out
    return out


def FastFMA_DW[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    ah: _utils.ShapedArray[Shape, Device, _utils.float64],
    al: _utils.ShapedArray[Shape, Device, _utils.float64],
    bh: _utils.ShapedArray[Shape, Device, _utils.float64],
    bl: _utils.ShapedArray[Shape, Device, _utils.float64],
    ch: _utils.ShapedArray[Shape, Device, _utils.float64],
    cl: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    ah = _utils._copy_array(xp, ah)
    al = _utils._copy_array(xp, al)
    bh = _utils._copy_array(xp, bh)
    bl = _utils._copy_array(xp, bl)
    ch = _utils._copy_array(xp, ch)
    cl = _utils._copy_array(xp, cl)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dh = _utils.mul_add_float64(xp, ah, bh, ch)
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = (ch) - (dh)
    e: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e = _utils.mul_add_float64(xp, ah, bh, t)
    f: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    f = (e) + (cl)
    g: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    g = ((ah) * (bl)) + (f)
    l[0] = ((al) * (bh)) + (g)
    out = dh
    return out
    return out


def opolydd[Shape: tuple[int, ...], Device: _utils.Device](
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
                lambda shape, xh, xl, ch, cl, c, i, l_cl: FastFMA_DW(
                    xp,
                    shape,
                    device,
                    xh,
                    xl,
                    ch,
                    cl,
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
                    l_cl,
                ),
                impure_0,
                ...,
                shape=shape,
                xh=xh,
                xl=xl,
                ch=ch,
                cl=cl,
                c=c,
                i=i,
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
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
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


def as_exp_database[Shape: tuple[int, ...], Device: _utils.Device](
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
    b = xp.full(shape, 21, dtype=xp.int32, device=device)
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
                lambda shape, a, b: _utils._cast_bool(
                    xp,
                    ((a) + (xp.full(shape, 1, dtype=xp.int32, device=device))) >= (b),
                ),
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
            m: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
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
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, x, m: _utils._cast_bool(
                    xp,
                    (x)
                    < (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.astype(m, xp.uint64))
                            * (xp.full(shape, 3, dtype=xp.uint64, device=device)),
                        )
                    ),
                ),
                cond_0,
                ...,
                shape=shape,
                x=x,
                m=m,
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
                b = _utils._apply_where_with_out(
                    xp, cond_0_0, lambda shape, m: m, b, ..., shape=shape, m=m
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
                a = _utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda shape, m: m, a, ..., shape=shape, m=m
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

        if xp.all(r_break):
            break

    r_return: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    r_return = xp.full(shape, False, dtype=xp.bool, device=device)
    cond_noreturn: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_noreturn = xp.full(shape, True, dtype=xp.bool, device=device)
    if xp.any(cond_noreturn):
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x, a: _utils._cast_bool(
                xp,
                (x)
                == (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (xp.astype(a, xp.uint64))
                        * (xp.full(shape, 3, dtype=xp.uint64, device=device)),
                    )
                ),
            ),
            cond_0_1,
            ...,
            shape=shape,
            x=x,
            a=a,
        )
        if xp.any(cond_0_1):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, a: (
                    (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (
                                (xp.astype(a, xp.uint64))
                                * (xp.full(shape, 3, dtype=xp.uint64, device=device))
                            )
                            + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                        )
                    )
                    + (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (
                                (xp.astype(a, xp.uint64))
                                * (xp.full(shape, 3, dtype=xp.uint64, device=device))
                            )
                            + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                        )
                    )
                ),
                out,
                ...,
                shape=shape,
                a=a,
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


def as_exp_accurate[Shape: tuple[int, ...], Device: _utils.Device](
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
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = xp.round(
        (x) * (xp.full(shape, 5909.278887481194, dtype=xp.float64, device=device))
    )
    jt: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    jt = xp.astype(t, xp.int64)
    i0: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    i0 = ((jt) >> (xp.full(shape, 6, dtype=xp.int64, device=device))) & (
        xp.full(shape, 63, dtype=xp.int64, device=device)
    )
    i1: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    i1 = (jt) & (xp.full(shape, 63, dtype=xp.int64, device=device))
    ie: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    ie = (jt) >> (xp.full(shape, 12, dtype=xp.int64, device=device))
    t0h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t0h = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (
            (xp.full(shape, 63, dtype=xp.uint64, device=device))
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
        (xp.full(shape, 63, dtype=xp.uint64, device=device))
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
            (xp.full(shape, 191, dtype=xp.uint64, device=device))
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
        (xp.full(shape, 191, dtype=xp.uint64, device=device))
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
    impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_dxl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_dxl = [dxl]
    impure_0 = fasttwosum(xp, shape, device, dx, dxl, e_dxl)
    dxl = e_dxl[0]
    dxh = impure_0
    dxl = (dxl) + (dxll)
    fl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    fh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_fl = [fl]
    impure_0_1 = opolydd(
        xp,
        shape,
        device,
        dxh,
        dxl,
        xp.full(shape, 7, dtype=xp.int32, device=device),
        xp.full(shape, 319, dtype=xp.uint64, device=device),
        l_fl,
    )
    fl = l_fl[0]
    fh = impure_0_1
    impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_fl_0 = [fl]
    impure_0_1_2 = muldd(xp, shape, device, dxh, dxl, fh, fl, l_fl_0)
    fl = l_fl_0[0]
    fh = impure_0_1_2
    impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_fl_0_1 = [fl]
    impure_0_1_2_3 = muldd(xp, shape, device, fh, fl, th, tl, l_fl_0_1)
    fl = l_fl_0_1[0]
    fh = impure_0_1_2_3
    impure_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_fl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    e_fl = [fl]
    impure_0_1_2_3_4 = fastsum(xp, shape, device, th, tl, fh, fl, e_fl)
    fl = e_fl[0]
    fh = impure_0_1_2_3_4
    cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = _utils._cast_bool(
        xp,
        (_utils._view_float64_as_uint64(xp, ix))
        > (xp.full(shape, 13872814373467765970, dtype=xp.uint64, device=device)),
    )
    cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0 = cond
    if xp.any(cond_0):
        ix = _utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ie: _utils._view_uint64_as_float64(
                xp,
                xp.astype(
                    ((xp.full(shape, 1, dtype=xp.int64, device=device)) - (ie))
                    << (xp.full(shape, 52, dtype=xp.int64, device=device)),
                    xp.uint64,
                ),
            ),
            ix,
            ...,
            shape=shape,
            ie=ie,
        )
        e: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.float64] = (
            xp.zeros(shape, dtype=xp.float64, device=device)
        )
        e_e: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        e_e = [e]
        impure_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, ix, fh, e_e: fasttwosum(xp, shape, device, ix, fh, e_e),
            impure_0_1_2_3_4_5,
            ...,
            shape=shape,
            ix=ix,
            fh=fh,
            e_e=e_e,
        )
        e = _utils._apply_where_with_out(
            xp, cond_0, lambda shape, e_e: e_e[0], e, ..., shape=shape, e_e=e_e
        )
        fh = _utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, impure_0_1_2_3_4_5: impure_0_1_2_3_4_5,
            fh,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5=impure_0_1_2_3_4_5,
        )
        fl = _utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, fl, e: (fl) + (e),
            fl,
            ...,
            shape=shape,
            fl=fl,
            e=e,
        )
        impure_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.float64] = (
            xp.zeros(shape, dtype=xp.float64, device=device)
        )
        impure_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, fh, fl: as_todenormal(xp, shape, device, (fh) + (fl)),
            impure_0_1_2_3_4_5_6,
            ...,
            shape=shape,
            fh=fh,
            fl=fl,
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

    cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_0 = ~(cond)
    if xp.any(cond_0_0):
        impure_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.float64] = (
            xp.zeros(shape, dtype=xp.float64, device=device)
        )
        e_fl_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        e_fl_0 = [fl]
        impure_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, fh, fl, e_fl_0: fasttwosum(xp, shape, device, fh, fl, e_fl_0),
            impure_0_1_2_3_4_5_6_7,
            ...,
            shape=shape,
            fh=fh,
            fl=fl,
            e_fl_0=e_fl_0,
        )
        fl = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, e_fl_0: e_fl_0[0],
            fl,
            ...,
            shape=shape,
            e_fl_0=e_fl_0,
        )
        fh = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, impure_0_1_2_3_4_5_6_7: impure_0_1_2_3_4_5_6_7,
            fh,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5_6_7=impure_0_1_2_3_4_5_6_7,
        )
        ix = _utils._apply_where_with_out(
            xp, cond_0_0, lambda shape, fl: fl, ix, ..., shape=shape, fl=fl
        )
        d: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        d = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, ix: (
                (
                    (_utils._view_float64_as_uint64(xp, ix))
                    + (xp.full(shape, 4, dtype=xp.uint64, device=device))
                )
                & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device))
            ),
            d,
            ...,
            shape=shape,
            ix=ix,
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, d: _utils._cast_bool(
                xp, (d) <= (xp.full(shape, 4, dtype=xp.uint64, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            d=d,
        )
        if xp.any(cond_0_1):
            impure_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[
                Shape, Device, _utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            impure_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, x, fh: as_exp_database(xp, shape, device, x, fh),
                impure_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                x=x,
                fh=fh,
            )
            fh = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, impure_0_1_2_3_4_5_6_7_8: impure_0_1_2_3_4_5_6_7_8,
                fh,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8=impure_0_1_2_3_4_5_6_7_8,
            )

        impure_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[
            Shape, Device, _utils.float64
        ] = xp.zeros(shape, dtype=xp.float64, device=device)
        impure_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, fh, ie: as_ldexp(xp, shape, device, fh, ie),
            impure_0_1_2_3_4_5_6_7_8_9,
            ...,
            shape=shape,
            fh=fh,
            ie=ie,
        )
        fh = _utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, impure_0_1_2_3_4_5_6_7_8_9: impure_0_1_2_3_4_5_6_7_8_9,
            fh,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5_6_7_8_9=impure_0_1_2_3_4_5_6_7_8_9,
        )

    out = fh
    return out
    return out


def exp[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    """Correctly rounded exponential function for binary64 values."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = exp_impl(xp, shape, device, x)
    return out


def exp_impl[Shape: tuple[int, ...], Device: _utils.Device](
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
    aix: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    aix = (_utils._view_float64_as_uint64(xp, ix)) & (
        xp.full(shape, 9223372036854775807, dtype=xp.uint64, device=device)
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
            lambda shape, aix: _utils._cast_bool(
                xp,
                (aix)
                <= (
                    xp.full(shape, 4363988038922010624, dtype=xp.uint64, device=device)
                ),
            ),
            cond,
            ...,
            shape=shape,
            aix=aix,
        )
        if xp.any(cond):
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: (
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device)) + (x)
                ),
                out,
                ...,
                shape=shape,
                x=x,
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
            lambda shape, aix: _utils._cast_bool(
                xp,
                (aix)
                >= (
                    xp.full(shape, 4649454530587146736, dtype=xp.uint64, device=device)
                ),
            ),
            cond_0,
            ...,
            shape=shape,
            aix=aix,
        )
        if xp.any(cond_0):
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, aix: _utils._cast_bool(
                    xp,
                    (aix)
                    > (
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
                lambda shape, aix: _utils._cast_bool(
                    xp,
                    (aix)
                    == (
                        xp.full(
                            shape, 9218868437227405312, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                aix=aix,
            )
            if xp.any(cond_0_0_1):
                cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, ix: _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float64_as_uint64(xp, ix))
                            >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
                        )
                        != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    ix=ix,
                )
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, cond_0_1: cond_0_1,
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1=cond_0_1,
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

                cond_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, cond_0_1: ~(cond_0_1),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    cond_0_1=cond_0_1,
                )
                if xp.any(cond_0_1_2_0):
                    out = _utils._apply_where_with_out(
                        xp, cond_0_1_2_0, lambda shape, x: x, out, ..., shape=shape, x=x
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

                cond_0_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1,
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
                    == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                ix=ix,
            )
            if xp.any(cond_0_0_1_2):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(
                        shape, float("inf"), dtype=xp.float64, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2,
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
            cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, aix: _utils._cast_bool(
                    xp,
                    (aix)
                    >= (
                        xp.full(
                            shape, 4649765476928139346, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                aix=aix,
            )
            if xp.any(cond_0_0_1_2_3):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, 0.0, dtype=xp.float64, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3,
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
        t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: xp.round(
                (x)
                * (xp.full(shape, 5909.278887481194, dtype=xp.float64, device=device))
            ),
            t,
            ...,
            shape=shape,
            x=x,
        )
        jt: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        jt = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t: xp.astype(t, xp.int64),
            jt,
            ...,
            shape=shape,
            t=t,
        )
        i0: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        i0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jt: (
                ((jt) >> (xp.full(shape, 6, dtype=xp.int64, device=device)))
                & (xp.full(shape, 63, dtype=xp.int64, device=device))
            ),
            i0,
            ...,
            shape=shape,
            jt=jt,
        )
        i1: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        i1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jt: (
                (jt) & (xp.full(shape, 63, dtype=xp.int64, device=device))
            ),
            i1,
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
                (jt) >> (xp.full(shape, 12, dtype=xp.int64, device=device))
            ),
            ie,
            ...,
            shape=shape,
            jt=jt,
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
                    (xp.full(shape, 63, dtype=xp.uint64, device=device))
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
                (xp.full(shape, 63, dtype=xp.uint64, device=device))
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
                    (xp.full(shape, 191, dtype=xp.uint64, device=device))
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
                (xp.full(shape, 191, dtype=xp.uint64, device=device))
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
        dx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        dx = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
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
        dx2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        dx2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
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
            cond_noreturn,
            lambda shape, dx, dx2: (
                (
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                    + ((dx) * (xp.full(shape, 0.5, dtype=xp.float64, device=device)))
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
        fh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        fh = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, th: th, fh, ..., shape=shape, th=th
        )
        tx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        tx = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, th, dx: (th) * (dx),
            tx,
            ...,
            shape=shape,
            th=th,
            dx=dx,
        )
        fl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        fl = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, tl, tx, p: (tl) + ((tx) * (p)),
            fl,
            ...,
            shape=shape,
            tl=tl,
            tx=tx,
            p=p,
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ix: _utils._cast_bool(
                xp,
                (_utils._view_float64_as_uint64(xp, ix))
                > (
                    xp.full(shape, 13872814373467765970, dtype=xp.uint64, device=device)
                ),
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            ix=ix,
        )
        cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3: cond_0_1_2_3,
            cond_0_0_1_2_3_4,
            ...,
            shape=shape,
            cond_0_1_2_3=cond_0_1_2_3,
        )
        if xp.any(cond_0_0_1_2_3_4):
            ix = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, ie: _utils._view_uint64_as_float64(
                    xp,
                    xp.astype(
                        ((xp.full(shape, 1, dtype=xp.int64, device=device)) - (ie))
                        << (xp.full(shape, 52, dtype=xp.int64, device=device)),
                        xp.uint64,
                    ),
                ),
                ix,
                ...,
                shape=shape,
                ie=ie,
            )
            e: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            e_e: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            e_e = [e]
            impure_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, ix, fh, e_e: fasttwosum(xp, shape, device, ix, fh, e_e),
                impure_0,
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
                lambda shape, impure_0: impure_0,
                fh,
                ...,
                shape=shape,
                impure_0=impure_0,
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
            ub: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ub = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, fh, fl: (
                    (fh)
                    + (
                        (fl)
                        + (
                            xp.full(
                                shape,
                                2.498747194400186e-19,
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
            lb: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            lb = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, fh, fl: (
                    (fh)
                    + (
                        (fl)
                        - (
                            xp.full(
                                shape,
                                2.498747194400186e-19,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                lb,
                ...,
                shape=shape,
                fh=fh,
                fl=fl,
            )
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, ub, lb: _utils._cast_bool(xp, (ub) != (lb)),
                cond_0_1_0,
                ...,
                shape=shape,
                ub=ub,
                lb=lb,
            )
            if xp.any(cond_0_1_0):
                impure_0_1: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                impure_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x: as_exp_accurate(xp, shape, device, x),
                    impure_0_1,
                    ...,
                    shape=shape,
                    x=x,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, impure_0_1: impure_0_1,
                    out,
                    ...,
                    shape=shape,
                    impure_0_1=impure_0_1,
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

            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4,
                lambda shape, lb: as_todenormal(xp, shape, device, lb),
                impure_0_1_2,
                ...,
                shape=shape,
                lb=lb,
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

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3: ~(cond_0_1_2_3),
            cond_0_0_1_2_3_4_5,
            ...,
            shape=shape,
            cond_0_1_2_3=cond_0_1_2_3,
        )
        if xp.any(cond_0_0_1_2_3_4_5):
            ub_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            ub_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, fh, fl: (
                    (fh)
                    + (
                        (fl)
                        + (
                            xp.full(
                                shape,
                                2.498747194400186e-19,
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
            lb_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            lb_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, fh, fl: (
                    (fh)
                    + (
                        (fl)
                        - (
                            xp.full(
                                shape,
                                2.498747194400186e-19,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                ),
                lb_0,
                ...,
                shape=shape,
                fh=fh,
                fl=fl,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, ub_0, lb_0: _utils._cast_bool(xp, (ub_0) != (lb_0)),
                cond_0_1_0_1,
                ...,
                shape=shape,
                ub_0=ub_0,
                lb_0=lb_0,
            )
            if xp.any(cond_0_1_0_1):
                impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                    xp.zeros(shape, dtype=xp.float64, device=device)
                )
                impure_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, x: as_exp_accurate(xp, shape, device, x),
                    impure_0_1_2_3,
                    ...,
                    shape=shape,
                    x=x,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, impure_0_1_2_3: impure_0_1_2_3,
                    out,
                    ...,
                    shape=shape,
                    impure_0_1_2_3=impure_0_1_2_3,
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

            cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_0_1_2_3_4_5,
                ...,
                shape=shape,
                r_return=r_return,
            )
            impure_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                xp.zeros(shape, dtype=xp.float64, device=device)
            )
            impure_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
                lambda shape, lb_0, ie: as_ldexp(xp, shape, device, lb_0, ie),
                impure_0_1_2_3_4,
                ...,
                shape=shape,
                lb_0=lb_0,
                ie=ie,
            )
            fh = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5,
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
