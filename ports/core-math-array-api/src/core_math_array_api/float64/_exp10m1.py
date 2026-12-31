# Correctly-rounded exp10m1 function for binary64 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary64/exp10m1/exp10m1.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["exp10m1"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[1172]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0108892860517005, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5234778603368577e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0218971486541166, dtype=xp.float64, device=device),
                xp.full(shape, 5.109225028973444e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0330248790212284, dtype=xp.float64, device=device),
                xp.full(shape, 7.600838874027088e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0442737824274138, dtype=xp.float64, device=device),
                xp.full(shape, 8.551889705537965e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0556451783605572, dtype=xp.float64, device=device),
                xp.full(shape, 1.759325738772092e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0671404006768237, dtype=xp.float64, device=device),
                xp.full(shape, -7.899853966841582e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0787607977571199, dtype=xp.float64, device=device),
                xp.full(shape, -6.656660436056593e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0905077326652577, dtype=xp.float64, device=device),
                xp.full(shape, -3.046782079812471e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.102382583307841, dtype=xp.float64, device=device),
                xp.full(shape, 5.2660368715706944e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1143867425958924, dtype=xp.float64, device=device),
                xp.full(shape, 1.0410278456845571e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1265216186082418, dtype=xp.float64, device=device),
                xp.full(shape, 5.165856758795457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1387886347566916, dtype=xp.float64, device=device),
                xp.full(shape, 8.912812676025408e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1511892299529827, dtype=xp.float64, device=device),
                xp.full(shape, 3.250710218863827e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1637248587775775, dtype=xp.float64, device=device),
                xp.full(shape, 3.8292048369240935e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1763969916502812, dtype=xp.float64, device=device),
                xp.full(shape, 5.554203254218079e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.189207115002721, dtype=xp.float64, device=device),
                xp.full(shape, 3.982015231465646e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.202156731452703, dtype=xp.float64, device=device),
                xp.full(shape, 6.644981499252301e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.215247359980469, dtype=xp.float64, device=device),
                xp.full(shape, -7.712630692681488e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.22848053610687, dtype=xp.float64, device=device),
                xp.full(shape, -1.89878163130253e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.241857812073484, dtype=xp.float64, device=device),
                xp.full(shape, 4.658027591836937e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.255380757024691, dtype=xp.float64, device=device),
                xp.full(
                    shape, -6.7113898212968784e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.2690509571917332, dtype=xp.float64, device=device),
                xp.full(shape, 2.667932131342186e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.2828700160787783, dtype=xp.float64, device=device),
                xp.full(shape, 1.713594918243561e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.2968395546510096, dtype=xp.float64, device=device),
                xp.full(shape, 2.5382502794888315e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3109612115247644, dtype=xp.float64, device=device),
                xp.full(shape, -7.181536135519454e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3252366431597413, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8587312100388614e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.339667524053303, dtype=xp.float64, device=device),
                xp.full(shape, 8.927282594831732e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3542555469368927, dtype=xp.float64, device=device),
                xp.full(shape, 7.70094837980299e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3690024229745905, dtype=xp.float64, device=device),
                xp.full(shape, 9.593797919118849e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.383909881963832, dtype=xp.float64, device=device),
                xp.full(shape, -6.770511658794786e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3989796725383112, dtype=xp.float64, device=device),
                xp.full(shape, -9.614213209051323e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4142135623730951, dtype=xp.float64, device=device),
                xp.full(shape, -9.667293313452913e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.42961333839197, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2031642489053655e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.4451808069770467, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.0237581349939873e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.460917794180647, dtype=xp.float64, device=device),
                xp.full(shape, -5.600377186075216e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4768261459394993, dtype=xp.float64, device=device),
                xp.full(shape, -3.483994556892796e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4929077282912648, dtype=xp.float64, device=device),
                xp.full(shape, 1.4192920154284036e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.5091644275934228, dtype=xp.float64, device=device),
                xp.full(shape, -1.016455327754295e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.5255981507445384, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1024941712342561e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.5422108254079407, dtype=xp.float64, device=device),
                xp.full(shape, 7.949834809697621e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.559004400237837, dtype=xp.float64, device=device),
                xp.full(shape, 3.7812070533575275e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.5759808451078865, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0136916471278304e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.593142151342267, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0094406542311964e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.6104903319492543, dtype=xp.float64, device=device),
                xp.full(shape, 2.4707192569797888e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.6280274218573478, dtype=xp.float64, device=device),
                xp.full(shape, -6.712955084707084e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.645755478153965, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0125679913674773e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.6636765803267364, dtype=xp.float64, device=device),
                xp.full(shape, 5.8909926967131e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.681792830507429, dtype=xp.float64, device=device),
                xp.full(shape, 8.199010020581497e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7001063537185235, dtype=xp.float64, device=device),
                xp.full(shape, -8.0237193703977e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.718619298122478, dtype=xp.float64, device=device),
                xp.full(shape, -1.851380418263111e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7373338352737062, dtype=xp.float64, device=device),
                xp.full(shape, 3.164389299292957e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7562521603732995, dtype=xp.float64, device=device),
                xp.full(shape, 2.960140695448873e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7753764925265212, dtype=xp.float64, device=device),
                xp.full(shape, 6.429731796556572e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.7947090750031072, dtype=xp.float64, device=device),
                xp.full(shape, 1.8227458427912087e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8142521755003989, dtype=xp.float64, device=device),
                xp.full(shape, -9.969531538920349e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8340080864093424, dtype=xp.float64, device=device),
                xp.full(shape, 3.283107224245627e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8539791250833855, dtype=xp.float64, device=device),
                xp.full(shape, 9.761887490727594e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8741676341103, dtype=xp.float64, device=device),
                xp.full(shape, -6.122763413004143e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.8945759815869656, dtype=xp.float64, device=device),
                xp.full(shape, 3.4034035352165297e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.9152065613971474, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0619946056195963e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.9360617934922943, dtype=xp.float64, device=device),
                xp.full(shape, 1.0332385960676326e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.9571441241754002, dtype=xp.float64, device=device),
                xp.full(shape, 8.960767791036668e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.978456026387951, dtype=xp.float64, device=device),
                xp.full(shape, 4.0388753109278167e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0001692397053021, dtype=xp.float64, device=device),
                xp.full(shape, 9.336185335478462e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0003385080526823, dtype=xp.float64, device=device),
                xp.full(shape, -5.141333931318957e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0005078050469876, dtype=xp.float64, device=device),
                xp.full(shape, 6.962424022020573e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0006771306930664, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.1151232976856676e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0008464849957674, dtype=xp.float64, device=device),
                xp.full(shape, 8.422990024586487e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.001015867959941, dtype=xp.float64, device=device),
                xp.full(shape, -2.824522074776168e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0011852795904375, dtype=xp.float64, device=device),
                xp.full(shape, -7.180424565592132e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0013547198921082, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8973728416792993e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0015241888698057, dtype=xp.float64, device=device),
                xp.full(shape, 9.060441067269122e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0016936865283832, dtype=xp.float64, device=device),
                xp.full(shape, -7.17327634990032e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0018632128726943, dtype=xp.float64, device=device),
                xp.full(shape, -1.330719624672266e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.002032767907594, dtype=xp.float64, device=device),
                xp.full(shape, 2.5726925943221118e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.002202351637938, dtype=xp.float64, device=device),
                xp.full(shape, -3.929937785484517e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0023719640685822, dtype=xp.float64, device=device),
                xp.full(shape, 8.461377247994717e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0025416052043845, dtype=xp.float64, device=device),
                xp.full(shape, -4.19488324163994e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0027112750502025, dtype=xp.float64, device=device),
                xp.full(shape, -3.636615928692264e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0028809736108952, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.6109440632439383e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0030507008913223, dtype=xp.float64, device=device),
                xp.full(shape, 1.753078477982332e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0032204568963443, dtype=xp.float64, device=device),
                xp.full(shape, 5.753923525628267e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0033902416308227, dtype=xp.float64, device=device),
                xp.full(shape, -8.684922005117956e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0035600550996193, dtype=xp.float64, device=device),
                xp.full(shape, 9.490035430981778e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0037298973075977, dtype=xp.float64, device=device),
                xp.full(shape, -8.710380605818422e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.003899768259621, dtype=xp.float64, device=device),
                xp.full(shape, 3.4958916958571545e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.004069667960554, dtype=xp.float64, device=device),
                xp.full(shape, 9.753787549840241e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0042395964152628, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0576221196292857e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0044095536286128, dtype=xp.float64, device=device),
                xp.full(shape, 4.209188738127126e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0045795396054717, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6700166857554788e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0047495543507072, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6231463554124514e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.004919597869188, dtype=xp.float64, device=device),
                xp.full(shape, 2.3028539278028117e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0050896701657839, dtype=xp.float64, device=device),
                xp.full(shape, 1.6418046976773032e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.005259771245365, dtype=xp.float64, device=device),
                xp.full(shape, 3.7266984318284137e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0054299011128027, dtype=xp.float64, device=device),
                xp.full(shape, 9.499186535455032e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0056000597729693, dtype=xp.float64, device=device),
                xp.full(shape, -8.680931314444582e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.005770247230737, dtype=xp.float64, device=device),
                xp.full(shape, 4.000547491030117e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.00594046349098, dtype=xp.float64, device=device),
                xp.full(shape, 7.190499111509974e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.006110708558573, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3908068671065783e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.006280982438391, dtype=xp.float64, device=device),
                xp.full(shape, -8.14020864257305e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.00645128513531, dtype=xp.float64, device=device),
                xp.full(shape, -5.762151043749534e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0066216166542072, dtype=xp.float64, device=device),
                xp.full(shape, 6.745278477310457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0067919769999607, dtype=xp.float64, device=device),
                xp.full(shape, 1.8998557240346296e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.006962366177449, dtype=xp.float64, device=device),
                xp.full(shape, -9.637430032316407e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0071327841915512, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2528654462453979e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.007303231047148, dtype=xp.float64, device=device),
                xp.full(shape, 3.020578887843694e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0074737067491204, dtype=xp.float64, device=device),
                xp.full(shape, -4.869394258608565e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0076442113023503, dtype=xp.float64, device=device),
                xp.full(shape, 5.224029937687453e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0078147447117207, dtype=xp.float64, device=device),
                xp.full(shape, -9.361543551478456e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.007985306982115, dtype=xp.float64, device=device),
                xp.full(shape, -8.65251323306195e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0081558981184175, dtype=xp.float64, device=device),
                xp.full(shape, -3.252058756084308e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0083265181255139, dtype=xp.float64, device=device),
                xp.full(shape, -9.917232268060914e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0084971670082898, dtype=xp.float64, device=device),
                xp.full(shape, -7.136047404162523e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0086678447716324, dtype=xp.float64, device=device),
                xp.full(shape, -1.726868371224322e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0088385514204294, dtype=xp.float64, device=device),
                xp.full(shape, -6.61995469367394e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0090092869595693, dtype=xp.float64, device=device),
                xp.full(shape, 3.5654569015130204e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0091800513939415, dtype=xp.float64, device=device),
                xp.full(shape, 3.717310013708818e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0093508447284363, dtype=xp.float64, device=device),
                xp.full(shape, 7.062572406825528e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0095216669679448, dtype=xp.float64, device=device),
                xp.full(shape, -1.432141230342882e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0096925181173586, dtype=xp.float64, device=device),
                xp.full(shape, 1.566818801313411e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0098633981815708, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1043695780393688e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0100343071654745, dtype=xp.float64, device=device),
                xp.full(shape, -5.767317427160398e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0102052450739643, dtype=xp.float64, device=device),
                xp.full(shape, 4.835484978440383e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.0103762119119353, dtype=xp.float64, device=device),
                xp.full(shape, 7.015121289715442e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0105472076842836, dtype=xp.float64, device=device),
                xp.full(shape, 7.161802873619574e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.010718232395906, dtype=xp.float64, device=device),
                xp.full(shape, 1.050465913408405e-16, dtype=xp.float64, device=device),
                xp.full(shape, -0.046605936666163944, dtype=xp.float64, device=device),
                xp.full(shape, -0.10175654105426417, dtype=xp.float64, device=device),
                xp.full(shape, 6.9388939039072276e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.024936403812347477, dtype=xp.float64, device=device),
                xp.full(shape, -0.05580086943901499, dtype=xp.float64, device=device),
                xp.full(shape, 2.9531998087586773e-34, dtype=xp.float64, device=device),
                xp.full(shape, -0.014281879434668382, dtype=xp.float64, device=device),
                xp.full(shape, -0.03235040191375912, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.1735543882563945e-36, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.010860335665592144, dtype=xp.float64, device=device),
                xp.full(shape, -0.024696765904067105, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7347234759768069e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.010675179397871978, dtype=xp.float64, device=device),
                xp.full(shape, -0.024280868363275494, dtype=xp.float64, device=device),
                xp.full(shape, 1.7022841577632732e-35, dtype=xp.float64, device=device),
                xp.full(shape, -0.0030765961610263863, dtype=xp.float64, device=device),
                xp.full(shape, -0.007059091195671761, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.3368086899420173e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0023401053226875606, dtype=xp.float64, device=device),
                xp.full(shape, -0.0053738008272769065, dtype=xp.float64, device=device),
                xp.full(shape, 3.145969159551139e-36, dtype=xp.float64, device=device),
                xp.full(shape, -0.0018701585033350995, dtype=xp.float64, device=device),
                xp.full(shape, -0.004296940710253363, dtype=xp.float64, device=device),
                xp.full(shape, 1.5402042072747096e-34, dtype=xp.float64, device=device),
                xp.full(shape, -0.0014813462840435126, dtype=xp.float64, device=device),
                xp.full(shape, -0.00340511527193652, dtype=xp.float64, device=device),
                xp.full(shape, 5.137018575779635e-35, dtype=xp.float64, device=device),
                xp.full(shape, -0.0009396988277611991, dtype=xp.float64, device=device),
                xp.full(shape, -0.00216139732229344, dtype=xp.float64, device=device),
                xp.full(shape, 8.451300055222057e-35, dtype=xp.float64, device=device),
                xp.full(shape, -0.0009103958370665062, dtype=xp.float64, device=device),
                xp.full(shape, -0.0020940682564915282, dtype=xp.float64, device=device),
                xp.full(shape, 2.4480346245675927e-35, dtype=xp.float64, device=device),
                xp.full(shape, -0.0008761480707535742, dtype=xp.float64, device=device),
                xp.full(shape, -0.0020153718922814754, dtype=xp.float64, device=device),
                xp.full(shape, 9.897756723509906e-37, dtype=xp.float64, device=device),
                xp.full(shape, -0.0008504692393308297, dtype=xp.float64, device=device),
                xp.full(shape, -0.0019563616175818322, dtype=xp.float64, device=device),
                xp.full(shape, 4.5937264779949676e-35, dtype=xp.float64, device=device),
                xp.full(shape, -0.0003194320805477129, dtype=xp.float64, device=device),
                xp.full(shape, -0.000735249118697111, dtype=xp.float64, device=device),
                xp.full(shape, 4.667282471901783e-36, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00020174570892537495, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0004644287814973923, dtype=xp.float64, device=device),
                xp.full(shape, 1.1106048322393391e-35, dtype=xp.float64, device=device),
                xp.full(shape, -0.0001796579608849553, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00041359218973156445, dtype=xp.float64, device=device
                ),
                xp.full(shape, -2.71050543121376e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.0001143117061632809, dtype=xp.float64, device=device),
                xp.full(
                    shape, -0.00026317779321354445, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.4069290264001567e-37, dtype=xp.float64, device=device),
                xp.full(shape, -1.2157458222665074e-5, dtype=xp.float64, device=device),
                xp.full(shape, -2.7993190255543993e-5, dtype=xp.float64, device=device),
                xp.full(shape, 5.7157271490001665e-37, dtype=xp.float64, device=device),
                xp.full(shape, -1.0963910825982728e-5, dtype=xp.float64, device=device),
                xp.full(shape, -2.5245018967969437e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6940658945086003e-21, dtype=xp.float64, device=device
                ),
                xp.full(shape, -6.518039069196915e-6, dtype=xp.float64, device=device),
                xp.full(shape, -1.500822697172032e-5, dtype=xp.float64, device=device),
                xp.full(shape, 8.348388494934624e-38, dtype=xp.float64, device=device),
                xp.full(shape, -3.4851683572336964e-6, dtype=xp.float64, device=device),
                xp.full(shape, -8.024864506543417e-6, dtype=xp.float64, device=device),
                xp.full(shape, -8.470329472543002e-22, dtype=xp.float64, device=device),
                xp.full(shape, -3.186967668155905e-6, dtype=xp.float64, device=device),
                xp.full(shape, -7.338237319554581e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.812622530934032e-38, dtype=xp.float64, device=device),
                xp.full(shape, -9.60102678270208e-7, dtype=xp.float64, device=device),
                xp.full(shape, -2.2107156710931487e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.200978278849494e-38, dtype=xp.float64, device=device),
                xp.full(shape, -8.016827597857094e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.8459410682415904e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.688587121865412e-38, dtype=xp.float64, device=device),
                xp.full(shape, -6.148101477753907e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.4156516792532967e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.4706670582867685e-38, dtype=xp.float64, device=device),
                xp.full(shape, -3.10353674144654e-7, dtype=xp.float64, device=device),
                xp.full(shape, -7.146154883036422e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.5583820055007465e-39, dtype=xp.float64, device=device),
                xp.full(shape, -1.5427508477294704e-7, dtype=xp.float64, device=device),
                xp.full(shape, -3.55231447323875e-7, dtype=xp.float64, device=device),
                xp.full(shape, 9.06879539748006e-39, dtype=xp.float64, device=device),
                xp.full(shape, -1.0931077609319775e-7, dtype=xp.float64, device=device),
                xp.full(shape, -2.516973318600283e-7, dtype=xp.float64, device=device),
                xp.full(shape, 4.52486842323062e-39, dtype=xp.float64, device=device),
                xp.full(shape, -8.568014045236814e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.9728579471041403e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.5854055652405096e-39, dtype=xp.float64, device=device),
                xp.full(shape, -8.397180187661736e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.933522005404094e-7, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3234889800848441e-23, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.440060210518468e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.252620076120128e-7, dtype=xp.float64, device=device),
                xp.full(shape, -1.323488980084844e-23, dtype=xp.float64, device=device),
                xp.full(shape, -4.488272207896648e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.0334628145179563e-7, dtype=xp.float64, device=device),
                xp.full(shape, -6.61744490042422e-24, dtype=xp.float64, device=device),
                xp.full(shape, -2.946966043951171e-8, dtype=xp.float64, device=device),
                xp.full(shape, -6.785639852137051e-8, dtype=xp.float64, device=device),
                xp.full(shape, 7.182353897223793e-40, dtype=xp.float64, device=device),
                xp.full(shape, -1.0197498192444888e-8, dtype=xp.float64, device=device),
                xp.full(shape, -2.3480607048087868e-8, dtype=xp.float64, device=device),
                xp.full(shape, 4.104059765212358e-40, dtype=xp.float64, device=device),
                xp.full(shape, -8.20432164679529e-9, dtype=xp.float64, device=device),
                xp.full(shape, -1.8891148543601444e-8, dtype=xp.float64, device=device),
                xp.full(shape, -1.654361225106055e-24, dtype=xp.float64, device=device),
                xp.full(shape, -2.804104954806215e-9, dtype=xp.float64, device=device),
                xp.full(shape, -6.456690247283108e-9, dtype=xp.float64, device=device),
                xp.full(shape, 2.2142943255728123e-40, dtype=xp.float64, device=device),
                xp.full(shape, -2.083618036438233e-9, dtype=xp.float64, device=device),
                xp.full(shape, -4.797707818687199e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.1956784595855188e-40, dtype=xp.float64, device=device),
                xp.full(shape, -1.793935538933514e-9, dtype=xp.float64, device=device),
                xp.full(shape, -4.130689221209252e-9, dtype=xp.float64, device=device),
                xp.full(shape, -4.135903062765138e-25, dtype=xp.float64, device=device),
                xp.full(shape, -1.5114094641351693e-9, dtype=xp.float64, device=device),
                xp.full(shape, -3.4801488954720413e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.090859516230878e-41, dtype=xp.float64, device=device),
                xp.full(shape, -6.855065605550552e-10, dtype=xp.float64, device=device),
                xp.full(shape, -1.578437186237958e-9, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0339757656912846e-25, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -4.4781032056432956e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.0311213680887044e-9, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0339757656912845e-25, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.021848003458429e-10, dtype=xp.float64, device=device),
                xp.full(shape, -9.260647254763264e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.5579182459341072e-42, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6260933459794626e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, -8.349388480771597e-10, dtype=xp.float64, device=device),
                xp.full(shape, 2.2196976465898652e-42, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.1385337160951534e-10, dtype=xp.float64, device=device
                ),
                xp.full(shape, -7.226740945928617e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.1698788284564207e-26, dtype=xp.float64, device=device
                ),
                xp.full(shape, -7.200453668541016e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6579657278602406e-10, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.2924697071141053e-26, dtype=xp.float64, device=device
                ),
                xp.full(shape, -3.824933762909812e-11, dtype=xp.float64, device=device),
                xp.full(shape, -8.807235463777918e-11, dtype=xp.float64, device=device),
                xp.full(shape, 5.262577876692827e-43, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7470162596759448e-11, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -4.0226535966671365e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.241887794257078e-44, dtype=xp.float64, device=device),
                xp.full(shape, -8.978499082127086e-12, dtype=xp.float64, device=device),
                xp.full(shape, -2.067375814375285e-11, dtype=xp.float64, device=device),
                xp.full(shape, 3.50503241170365e-43, dtype=xp.float64, device=device),
                xp.full(
                    shape, -6.5085634850484066e-12, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.4986521257365537e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.833816154029176e-43, dtype=xp.float64, device=device),
                xp.full(shape, -5.898762490853673e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3582402578459852e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, -8.077935669463161e-28, dtype=xp.float64, device=device),
                xp.full(shape, -4.569377680161814e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0521380930544958e-11, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.5447709311923684e-43, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.3421606335798238e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, -7.695609253242826e-12, dtype=xp.float64, device=device),
                xp.full(shape, 1.0045928768338862e-43, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1975678160659048e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.060086894104031e-12, dtype=xp.float64, device=device),
                xp.full(shape, 9.430758241528125e-44, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1120198577083197e-12, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -4.8631054404547575e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 9.012978181463068e-44, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5534552872445309e-12, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -3.5769629870356425e-12, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -2.0194839173657898e-28, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.3766635939193838e-12, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -3.1698850694213574e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.9587540388196564e-44, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1746282301964445e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, -2.704681452656654e-12, dtype=xp.float64, device=device),
                xp.full(shape, 1.0591287395312915e-43, dtype=xp.float64, device=device),
                xp.full(shape, -8.947416756909026e-13, dtype=xp.float64, device=device),
                xp.full(shape, -2.060218844524263e-12, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0725427945064345e-44, dtype=xp.float64, device=device
                ),
                xp.full(shape, -6.687246518281381e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5397954146159187e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.454823587219177e-45, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.3075360726693404e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, -7.615883255465593e-13, dtype=xp.float64, device=device),
                xp.full(shape, -5.048709793414473e-29, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5549854908849633e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.88307150412606e-13, dtype=xp.float64, device=device),
                xp.full(shape, 1.552581792767721e-44, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8961892896979217e-13, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -4.3661371919524493e-13, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.1538868787934506e-44, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.7660447798721118e-14, dtype=xp.float64, device=device
                ),
                xp.full(shape, -6.369053476687318e-14, dtype=xp.float64, device=device),
                xp.full(shape, -6.310887241768094e-30, dtype=xp.float64, device=device),
                xp.full(shape, -2.359398059456574e-14, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.4327148001436386e-14, dtype=xp.float64, device=device
                ),
                xp.full(shape, 9.203718466869079e-46, dtype=xp.float64, device=device),
                xp.full(shape, -1.915974845557672e-14, dtype=xp.float64, device=device),
                xp.full(shape, -4.411695117932567e-14, dtype=xp.float64, device=device),
                xp.full(shape, 3.5937657423462865e-46, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4031144998836243e-14, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -3.2307905311957767e-14, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.401439755734739e-46, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0924727381887433e-14, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -2.5155114414557557e-14, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.7405248726300867e-46, dtype=xp.float64, device=device),
                xp.full(shape, -9.230157255226674e-15, dtype=xp.float64, device=device),
                xp.full(shape, -2.125322250187555e-14, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5777218104420234e-30, dtype=xp.float64, device=device
                ),
                xp.full(shape, -6.631784493686474e-15, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5270248115111423e-14, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.605333482882084e-46, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.9354876350892804e-15, dtype=xp.float64, device=device
                ),
                xp.full(shape, -6.759210069224899e-15, dtype=xp.float64, device=device),
                xp.full(shape, -3.944304526105058e-31, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.7297270182741814e-15, dtype=xp.float64, device=device
                ),
                xp.full(shape, -6.285428740221195e-15, dtype=xp.float64, device=device),
                xp.full(shape, 1.2588901641129791e-46, dtype=xp.float64, device=device),
                xp.full(shape, -1.849944132889522e-15, dtype=xp.float64, device=device),
                xp.full(shape, -4.2596537832632e-15, dtype=xp.float64, device=device),
                xp.full(shape, 1.3369158446739729e-46, dtype=xp.float64, device=device),
                xp.full(shape, -9.756383639946511e-16, dtype=xp.float64, device=device),
                xp.full(shape, -2.24649035308718e-15, dtype=xp.float64, device=device),
                xp.full(shape, 1.0619383832406536e-46, dtype=xp.float64, device=device),
                xp.full(shape, -6.630162344072662e-16, dtype=xp.float64, device=device),
                xp.full(shape, -1.526651297759216e-15, dtype=xp.float64, device=device),
                xp.full(shape, 4.804671050957231e-48, dtype=xp.float64, device=device),
                xp.full(shape, -3.008239601300039e-16, dtype=xp.float64, device=device),
                xp.full(shape, -6.926727662107818e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.9575930556016523e-47, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5588999956383353e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, -3.589499891425313e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.2347908568248454e-48, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2339383998602466e-16, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -2.8412481651911294e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.670724442355873e-48, dtype=xp.float64, device=device),
                xp.full(shape, -9.461463741145608e-17, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1785825368265548e-16, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.2325951644078308e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, -7.197661085091504e-17, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6573227118955042e-16, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -1.2325951644078305e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.815721664887898e-17, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3391194010573385e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.301215772058103e-49, dtype=xp.float64, device=device),
                xp.full(shape, 1.11184111572522e-16, dtype=xp.float64, device=device),
                xp.full(shape, 2.560108778846759e-16, dtype=xp.float64, device=device),
                xp.full(shape, 2.465190328815662e-32, dtype=xp.float64, device=device),
                xp.full(shape, 1.0516417695717492e-15, dtype=xp.float64, device=device),
                xp.full(shape, 2.421494661785792e-15, dtype=xp.float64, device=device),
                xp.full(shape, -5.406188408465018e-47, dtype=xp.float64, device=device),
                xp.full(shape, 2.1143266824502173e-15, dtype=xp.float64, device=device),
                xp.full(shape, 4.868417100729438e-15, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1667971821581261e-46, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.192433811885359e-15, dtype=xp.float64, device=device),
                xp.full(shape, 9.653435598611477e-15, dtype=xp.float64, device=device),
                xp.full(shape, -6.914238570018745e-48, dtype=xp.float64, device=device),
                xp.full(shape, 1.5593684370899797e-14, dtype=xp.float64, device=device),
                xp.full(shape, 3.590578517728875e-14, dtype=xp.float64, device=device),
                xp.full(shape, 3.155443620884047e-30, dtype=xp.float64, device=device),
                xp.full(shape, 1.7183524437334927e-14, dtype=xp.float64, device=device),
                xp.full(shape, 3.956652721450708e-14, dtype=xp.float64, device=device),
                xp.full(shape, 3.155443620884047e-30, dtype=xp.float64, device=device),
                xp.full(shape, 2.6756680769151508e-14, dtype=xp.float64, device=device),
                xp.full(shape, 6.160953427705061e-14, dtype=xp.float64, device=device),
                xp.full(shape, 6.310887241768093e-30, dtype=xp.float64, device=device),
                xp.full(shape, 2.924828813139505e-14, dtype=xp.float64, device=device),
                xp.full(shape, 6.734667224694718e-14, dtype=xp.float64, device=device),
                xp.full(shape, 6.310887241768092e-30, dtype=xp.float64, device=device),
                xp.full(shape, 3.060586381469234e-14, dtype=xp.float64, device=device),
                xp.full(shape, 7.047260577791894e-14, dtype=xp.float64, device=device),
                xp.full(shape, -4.203720026926239e-46, dtype=xp.float64, device=device),
                xp.full(shape, 4.4425906339484636e-14, dtype=xp.float64, device=device),
                xp.full(shape, 1.0229442968005223e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1856018897807106e-45, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.0445817811523855e-14, dtype=xp.float64, device=device),
                xp.full(shape, 1.1615578809671509e-13, dtype=xp.float64, device=device),
                xp.full(shape, -2.15854103222445e-46, dtype=xp.float64, device=device),
                xp.full(shape, 5.466888024069043e-14, dtype=xp.float64, device=device),
                xp.full(shape, 1.2587974869289845e-13, dtype=xp.float64, device=device),
                xp.full(shape, -3.929951152149365e-45, dtype=xp.float64, device=device),
                xp.full(shape, 6.055169003642362e-14, dtype=xp.float64, device=device),
                xp.full(shape, 1.394254188334748e-13, dtype=xp.float64, device=device),
                xp.full(shape, 1.2621774483536187e-29, dtype=xp.float64, device=device),
                xp.full(shape, 9.075053240793197e-14, dtype=xp.float64, device=device),
                xp.full(shape, 2.0896082310379903e-13, dtype=xp.float64, device=device),
                xp.full(shape, -3.808895173286805e-45, dtype=xp.float64, device=device),
                xp.full(shape, 9.24795500308886e-14, dtype=xp.float64, device=device),
                xp.full(shape, 2.1294203330794381e-13, dtype=xp.float64, device=device),
                xp.full(shape, -3.458517824468992e-46, dtype=xp.float64, device=device),
                xp.full(shape, 1.6920040080346769e-13, dtype=xp.float64, device=device),
                xp.full(shape, 3.8959832061875834e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5218978425291018e-44, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.759741745688481e-13, dtype=xp.float64, device=device),
                xp.full(shape, 4.0519551111424363e-13, dtype=xp.float64, device=device),
                xp.full(shape, -9.116709144954769e-45, dtype=xp.float64, device=device),
                xp.full(shape, 2.6236700406702635e-13, dtype=xp.float64, device=device),
                xp.full(shape, 6.041223524584255e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1951824933312907e-45, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.4398054441759143e-13, dtype=xp.float64, device=device),
                xp.full(shape, 7.920444738562359e-13, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.9653474589167815e-45, dtype=xp.float64, device=device
                ),
                xp.full(shape, 8.465621702483955e-13, dtype=xp.float64, device=device),
                xp.full(shape, 1.9492814335085425e-12, dtype=xp.float64, device=device),
                xp.full(shape, 2.0194839173657895e-28, dtype=xp.float64, device=device),
                xp.full(shape, 1.663660406320714e-12, dtype=xp.float64, device=device),
                xp.full(shape, 3.8307196514058305e-12, dtype=xp.float64, device=device),
                xp.full(shape, -4.169446827839077e-44, dtype=xp.float64, device=device),
                xp.full(shape, 1.3512049354586323e-11, dtype=xp.float64, device=device),
                xp.full(shape, 3.111264342015428e-11, dtype=xp.float64, device=device),
                xp.full(shape, 3.2311742677852636e-27, dtype=xp.float64, device=device),
                xp.full(shape, 1.7200594172338043e-11, dtype=xp.float64, device=device),
                xp.full(shape, 3.9605831732650144e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0184155091328135e-43, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.169239078140794e-11, dtype=xp.float64, device=device),
                xp.full(shape, 9.600027750916031e-11, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3158636885972825e-42, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.245396049420972e-11, dtype=xp.float64, device=device),
                xp.full(shape, 1.2077970750975976e-10, dtype=xp.float64, device=device),
                xp.full(shape, -2.250495875709201e-42, dtype=xp.float64, device=device),
                xp.full(shape, 5.7275368011013034e-11, dtype=xp.float64, device=device),
                xp.full(shape, 1.31881408586603e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3191056861425226e-42, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.578930032475433e-10, dtype=xp.float64, device=device),
                xp.full(shape, 5.938205850415696e-10, dtype=xp.float64, device=device),
                xp.full(shape, 5.169878828456422e-26, dtype=xp.float64, device=device),
                xp.full(shape, 2.879202638205841e-10, dtype=xp.float64, device=device),
                xp.full(shape, 6.629609076639483e-10, dtype=xp.float64, device=device),
                xp.full(shape, -5.045097236203953e-42, dtype=xp.float64, device=device),
                xp.full(shape, 3.3155911704578384e-10, dtype=xp.float64, device=device),
                xp.full(shape, 7.634430806473125e-10, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.0212016291848485e-41, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.5075188108070721e-9, dtype=xp.float64, device=device),
                xp.full(shape, 3.4711903471970563e-9, dtype=xp.float64, device=device),
                xp.full(shape, 2.0679515313825687e-25, dtype=xp.float64, device=device),
                xp.full(shape, 1.525828956128044e-9, dtype=xp.float64, device=device),
                xp.full(shape, 3.5133510150109177e-9, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0659169387596852e-41, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.6250887234835765e-9, dtype=xp.float64, device=device),
                xp.full(shape, 3.741905076486933e-9, dtype=xp.float64, device=device),
                xp.full(shape, -3.958454965319547e-41, dtype=xp.float64, device=device),
                xp.full(shape, 2.125601563265592e-9, dtype=xp.float64, device=device),
                xp.full(shape, 4.894378485197662e-9, dtype=xp.float64, device=device),
                xp.full(shape, 4.135903062765138e-25, dtype=xp.float64, device=device),
                xp.full(shape, 1.2625773598753446e-8, dtype=xp.float64, device=device),
                xp.full(shape, 2.9071918498595685e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.4603963642339768e-40, dtype=xp.float64, device=device),
                xp.full(shape, 1.5236817422360463e-8, dtype=xp.float64, device=device),
                xp.full(shape, 3.5084069276845106e-8, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.4693494373803186e-40, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.9558110695229497e-8, dtype=xp.float64, device=device),
                xp.full(shape, 4.503421514800308e-8, dtype=xp.float64, device=device),
                xp.full(shape, 3.3087224502121103e-24, dtype=xp.float64, device=device),
                xp.full(shape, 1.1162397064967377e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.5702372386933534e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.6469779601696883e-23, dtype=xp.float64, device=device),
                xp.full(shape, 1.9058025811081373e-7, dtype=xp.float64, device=device),
                xp.full(shape, 4.38827357629614e-7, dtype=xp.float64, device=device),
                xp.full(shape, -5.719582576399121e-40, dtype=xp.float64, device=device),
                xp.full(shape, 3.433522642527725e-7, dtype=xp.float64, device=device),
                xp.full(shape, 7.905981178367135e-7, dtype=xp.float64, device=device),
                xp.full(shape, 5.2939559203393765e-23, dtype=xp.float64, device=device),
                xp.full(shape, 3.558676111018288e-7, dtype=xp.float64, device=device),
                xp.full(shape, 8.194157921234101e-7, dtype=xp.float64, device=device),
                xp.full(shape, 5.293955920339376e-23, dtype=xp.float64, device=device),
                xp.full(shape, 1.1064543607203936e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.547708562476982e-6, dtype=xp.float64, device=device),
                xp.full(shape, 2.1175823681357506e-22, dtype=xp.float64, device=device),
                xp.full(shape, 2.004114474757146e-6, dtype=xp.float64, device=device),
                xp.full(shape, 4.614654761715925e-6, dtype=xp.float64, device=device),
                xp.full(shape, -2.111067715068136e-37, dtype=xp.float64, device=device),
                xp.full(shape, 3.5522637514078114e-6, dtype=xp.float64, device=device),
                xp.full(shape, 8.179423011672727e-6, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4569572665850856e-37, dtype=xp.float64, device=device
                ),
                xp.full(shape, 6.258458794025084e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.4410737757923469e-5, dtype=xp.float64, device=device),
                xp.full(shape, -6.738481027127807e-38, dtype=xp.float64, device=device),
                xp.full(shape, 1.0155477682268844e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.3384124927813074e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2495206831875177e-37, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0250197721912116e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.360223100298794e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.4309989096798088e-37, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.1964678555347335e-5, dtype=xp.float64, device=device),
                xp.full(shape, 2.7550069980216184e-5, dtype=xp.float64, device=device),
                xp.full(shape, -3.271499813580522e-37, dtype=xp.float64, device=device),
                xp.full(shape, 1.3908515082479666e-5, dtype=xp.float64, device=device),
                xp.full(shape, 3.202605231766495e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.3324001455409275e-37, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.4391432666645936e-5, dtype=xp.float64, device=device),
                xp.full(shape, 3.313804737800883e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4032438030420488e-37, dtype=xp.float64, device=device
                ),
                xp.full(shape, 3.0257902638489356e-5, dtype=xp.float64, device=device),
                xp.full(shape, 6.967382266869682e-5, dtype=xp.float64, device=device),
                xp.full(shape, -1.62700067282253e-36, dtype=xp.float64, device=device),
                xp.full(shape, 3.361735471532642e-5, dtype=xp.float64, device=device),
                xp.full(shape, 7.74098158185848e-5, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0371468755679468e-36, dtype=xp.float64, device=device
                ),
                xp.full(shape, 9.234825519025527e-5, dtype=xp.float64, device=device),
                xp.full(shape, 0.00021266232519197775, dtype=xp.float64, device=device),
                xp.full(shape, 1.3552527156068805e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.0002100454336993349, dtype=xp.float64, device=device),
                xp.full(shape, 0.0004837644607898546, dtype=xp.float64, device=device),
                xp.full(shape, 2.7105054312137608e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.00022306272721604387, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005137528362957568, dtype=xp.float64, device=device),
                xp.full(shape, 5.4210108624275216e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.0003827408686657376, dtype=xp.float64, device=device),
                xp.full(shape, 0.000881681871819568, dtype=xp.float64, device=device),
                xp.full(shape, 3.2312231214617763e-37, dtype=xp.float64, device=device),
                xp.full(shape, 0.0007525541784635281, dtype=xp.float64, device=device),
                xp.full(shape, 0.0017343222331894358, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9101454365316475e-35, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.001545621273283327, dtype=xp.float64, device=device),
                xp.full(shape, 0.0035652649946320432, dtype=xp.float64, device=device),
                xp.full(shape, 2.168404344971008e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.0018447379839232, dtype=xp.float64, device=device),
                xp.full(shape, 0.004256700303040137, dtype=xp.float64, device=device),
                xp.full(shape, -7.912682959556847e-35, dtype=xp.float64, device=device),
                xp.full(shape, 0.0026220092392108944, dtype=xp.float64, device=device),
                xp.full(shape, 0.006055661216403944, dtype=xp.float64, device=device),
                xp.full(shape, 4.336808689942018e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.003599170889165146, dtype=xp.float64, device=device),
                xp.full(shape, 0.008321832774268706, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.4910037509109023e-34, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.005402778944793803, dtype=xp.float64, device=device),
                xp.full(shape, 0.012518061399814494, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3411451608773426e-34, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.005930453128252843, dtype=xp.float64, device=device),
                xp.full(shape, 0.013749033410444615, dtype=xp.float64, device=device),
                xp.full(shape, 8.673617379884034e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.006643780469192701, dtype=xp.float64, device=device),
                xp.full(shape, 0.015415481249957385, dtype=xp.float64, device=device),
                xp.full(shape, 8.6736173798840345e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.026660350555483797, dtype=xp.float64, device=device),
                xp.full(shape, 0.06331110738354319, dtype=xp.float64, device=device),
                xp.full(
                    shape, -6.9388939039072276e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.05953461944860893, dtype=xp.float64, device=device),
                xp.full(shape, 0.14692394393340158, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7285750482220414e-33, dtype=xp.float64, device=device
                ),
                xp.full(shape, -10.198223373337672, dtype=xp.float64, device=device),
                xp.full(shape, -0.9999999999366457, dtype=xp.float64, device=device),
                xp.full(shape, 5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, -7.308678442861864, dtype=xp.float64, device=device),
                xp.full(shape, -0.9999999508728515, dtype=xp.float64, device=device),
                xp.full(shape, 5.551115123125782e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.5392362822715497, dtype=xp.float64, device=device),
                xp.full(shape, -0.7110892393291035, dtype=xp.float64, device=device),
                xp.full(shape, -6.386472229799444e-37, dtype=xp.float64, device=device),
                xp.full(shape, -0.4376987510539897, dtype=xp.float64, device=device),
                xp.full(shape, -0.6349929532417526, dtype=xp.float64, device=device),
                xp.full(shape, 2.0937753969168172e-33, dtype=xp.float64, device=device),
                xp.full(shape, -0.33261695918795026, dtype=xp.float64, device=device),
                xp.full(shape, -0.5350748489817068, dtype=xp.float64, device=device),
                xp.full(shape, 3.55558615313158e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.24611464978912448, dtype=xp.float64, device=device),
                xp.full(shape, -0.4326052014252973, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1029608768227501e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.22039948306237964, dtype=xp.float64, device=device),
                xp.full(shape, -0.3979944197530243, dtype=xp.float64, device=device),
                xp.full(shape, 2.8125335772671595e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.1882409792285576, dtype=xp.float64, device=device),
                xp.full(shape, -0.3517253777650251, dtype=xp.float64, device=device),
                xp.full(shape, 8.730859630346629e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.18564875989665647, dtype=xp.float64, device=device),
                xp.full(shape, -0.3478443816416121, dtype=xp.float64, device=device),
                xp.full(shape, 4.23561201663941e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.15344918309539277, dtype=xp.float64, device=device),
                xp.full(shape, -0.2976544794492409, dtype=xp.float64, device=device),
                xp.full(shape, 7.977566077567309e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.11781235516726395, dtype=xp.float64, device=device),
                xp.full(shape, -0.23759164872874153, dtype=xp.float64, device=device),
                xp.full(shape, 2.8904890293651966e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.11720854305544463, dtype=xp.float64, device=device),
                xp.full(shape, -0.23653091325061976, dtype=xp.float64, device=device),
                xp.full(shape, -3.233846275576754e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.11203348053484125, dtype=xp.float64, device=device),
                xp.full(shape, -0.22737897993029066, dtype=xp.float64, device=device),
                xp.full(shape, 8.51064677384757e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.11152114864288024, dtype=xp.float64, device=device),
                xp.full(shape, -0.22646699053097943, dtype=xp.float64, device=device),
                xp.full(shape, 5.431459352422928e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.10395724288069548, dtype=xp.float64, device=device),
                xp.full(shape, -0.21287672033271143, dtype=xp.float64, device=device),
                xp.full(shape, -2.904617696547826e-33, dtype=xp.float64, device=device),
                xp.full(shape, -0.09945511999965387, dtype=xp.float64, device=device),
                xp.full(shape, -0.20467454976541014, dtype=xp.float64, device=device),
                xp.full(shape, 1.1472058674127519e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.09803692951267862, dtype=xp.float64, device=device),
                xp.full(shape, -0.2020731660049452, dtype=xp.float64, device=device),
                xp.full(shape, 1.1139680144881891e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.0920488201239397, dtype=xp.float64, device=device),
                xp.full(shape, -0.19099504819408097, dtype=xp.float64, device=device),
                xp.full(shape, 2.3508912753474506e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.0770529916470598, dtype=xp.float64, device=device),
                xp.full(shape, -0.16257290509948155, dtype=xp.float64, device=device),
                xp.full(shape, 3.925923631809804e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.07385598011856892, dtype=xp.float64, device=device),
                xp.full(shape, -0.15638553084686505, dtype=xp.float64, device=device),
                xp.full(shape, 6.990586906306632e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.07271131516472992, dtype=xp.float64, device=device),
                xp.full(shape, -0.154159093117299, dtype=xp.float64, device=device),
                xp.full(shape, 2.283294275100854e-32, dtype=xp.float64, device=device),
                xp.full(shape, -0.07017830560098677, dtype=xp.float64, device=device),
                xp.full(shape, -0.14921133655571386, dtype=xp.float64, device=device),
                xp.full(shape, -7.573132413539989e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.06778046402407699, dtype=xp.float64, device=device),
                xp.full(shape, 0.1689083581633845, dtype=xp.float64, device=device),
                xp.full(shape, -4.86346872310464e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.06982040731802401, dtype=xp.float64, device=device),
                xp.full(shape, 0.17441180301318168, dtype=xp.float64, device=device),
                xp.full(shape, 4.4045830097958243e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.07558043473650357, dtype=xp.float64, device=device),
                xp.full(shape, 0.19009172304992675, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1665521256606049e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0781067892399873, dtype=xp.float64, device=device),
                xp.full(shape, 0.19703483558866433, dtype=xp.float64, device=device),
                xp.full(shape, 4.528428187001591e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.08352242304937484, dtype=xp.float64, device=device),
                xp.full(shape, 0.2120552667597312, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3073039185498202e-32, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.08485610605738732, dtype=xp.float64, device=device),
                xp.full(shape, 0.21578311086173133, dtype=xp.float64, device=device),
                xp.full(shape, 4.7110772655109254e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.08898127220697925, dtype=xp.float64, device=device),
                xp.full(shape, 0.2273863022514095, dtype=xp.float64, device=device),
                xp.full(shape, -4.924743483108072e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.08956800744315549, dtype=xp.float64, device=device),
                xp.full(shape, 0.22904563136052208, dtype=xp.float64, device=device),
                xp.full(shape, 5.455631077620209e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.09080915277687673, dtype=xp.float64, device=device),
                xp.full(shape, 0.23256307425507555, dtype=xp.float64, device=device),
                xp.full(shape, 1.6724367078903856e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.09448314362392263, dtype=xp.float64, device=device),
                xp.full(shape, 0.24303438871591204, dtype=xp.float64, device=device),
                xp.full(shape, -3.466419205130425e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.09564733752983344, dtype=xp.float64, device=device),
                xp.full(shape, 0.24637100589045477, dtype=xp.float64, device=device),
                xp.full(shape, -4.804521403548177e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.10798398868175792, dtype=xp.float64, device=device),
                xp.full(shape, 0.2822833073038508, dtype=xp.float64, device=device),
                xp.full(shape, -2.775557561562891e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.11480709484331975, dtype=xp.float64, device=device),
                xp.full(shape, 0.3025880656673615, dtype=xp.float64, device=device),
                xp.full(shape, 2.0676866084387734e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.1378284754956274, dtype=xp.float64, device=device),
                xp.full(shape, 0.37349940460592035, dtype=xp.float64, device=device),
                xp.full(shape, 4.133052750729516e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.1647326128852041, dtype=xp.float64, device=device),
                xp.full(shape, 0.46127721596936294, dtype=xp.float64, device=device),
                xp.full(shape, 5.261725078604153e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.23480125221491333, dtype=xp.float64, device=device),
                xp.full(shape, 0.7171223942702198, dtype=xp.float64, device=device),
                xp.full(shape, -6.405120735028172e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.2684332529078538, dtype=xp.float64, device=device),
                xp.full(shape, 0.8553816323220359, dtype=xp.float64, device=device),
                xp.full(shape, -1.572599438491908e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.3842592262306184, dtype=xp.float64, device=device),
                xp.full(shape, 1.4224745672296175, dtype=xp.float64, device=device),
                xp.full(shape, 4.3937970863966044e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.40087646018736, dtype=xp.float64, device=device),
                xp.full(shape, 1.5169608488891477, dtype=xp.float64, device=device),
                xp.full(shape, -4.953138227870099e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.4164353618779751, dtype=xp.float64, device=device),
                xp.full(shape, 1.6087674188032957, dtype=xp.float64, device=device),
                xp.full(shape, -6.980631678283157e-34, dtype=xp.float64, device=device),
                xp.full(shape, 0.4414850852827455, dtype=xp.float64, device=device),
                xp.full(shape, 1.76366300670465, dtype=xp.float64, device=device),
                xp.full(shape, 4.535805580978577e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.46076371772845026, dtype=xp.float64, device=device),
                xp.full(shape, 1.889107606708965, dtype=xp.float64, device=device),
                xp.full(shape, -6.386472229799444e-36, dtype=xp.float64, device=device),
                xp.full(shape, 0.5623012489460103, dtype=xp.float64, device=device),
                xp.full(shape, 2.6500704675824736, dtype=xp.float64, device=device),
                xp.full(shape, 2.0937753969168173e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.6604966849318432, dtype=xp.float64, device=device),
                xp.full(shape, 3.5761124182273485, dtype=xp.float64, device=device),
                xp.full(shape, 1.561814710572663e-32, dtype=xp.float64, device=device),
                xp.full(shape, 0.9395095500761126, dtype=xp.float64, device=device),
                xp.full(shape, 7.69980563608242, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8252536628569079e-31, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 9.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.083178781897253, dtype=xp.float64, device=device),
                xp.full(shape, 11.11096591612303, dtype=xp.float64, device=device),
                xp.full(shape, 1.3143890950198264e-31, dtype=xp.float64, device=device),
                xp.full(shape, 1.1159604077800511, dtype=xp.float64, device=device),
                xp.full(shape, 12.060518172016973, dtype=xp.float64, device=device),
                xp.full(shape, 2.0137067724953803e-31, dtype=xp.float64, device=device),
                xp.full(shape, 1.4607637177284503, dtype=xp.float64, device=device),
                xp.full(shape, 27.89107606708965, dtype=xp.float64, device=device),
                xp.full(shape, -6.386472229799444e-35, dtype=xp.float64, device=device),
                xp.full(shape, 1.6397630472104643, dtype=xp.float64, device=device),
                xp.full(shape, 42.62777324330933, dtype=xp.float64, device=device),
                xp.full(shape, 6.9131192671439945e-31, dtype=xp.float64, device=device),
                xp.full(shape, 1.797618453838866, dtype=xp.float64, device=device),
                xp.full(shape, 61.75068251591416, dtype=xp.float64, device=device),
                xp.full(shape, 2.144476202137901e-31, dtype=xp.float64, device=device),
                xp.full(shape, 1.865867168724591, dtype=xp.float64, device=device),
                xp.full(shape, 72.4289247539318, dtype=xp.float64, device=device),
                xp.full(shape, 1.9292794635314664e-30, dtype=xp.float64, device=device),
                xp.full(shape, 2.0, dtype=xp.float64, device=device),
                xp.full(shape, 99.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 3.0, dtype=xp.float64, device=device),
                xp.full(shape, 999.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 3.863966482921384, dtype=xp.float64, device=device),
                xp.full(shape, 7309.826593252415, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1602081555055959e-29, dtype=xp.float64, device=device
                ),
                xp.full(shape, 4.0, dtype=xp.float64, device=device),
                xp.full(shape, 9999.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 4.708287458043986, dtype=xp.float64, device=device),
                xp.full(shape, 51083.3013355332, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6379788070917125e-12, dtype=xp.float64, device=device
                ),
                xp.full(shape, 5.0, dtype=xp.float64, device=device),
                xp.full(shape, 99999.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 5.502345267820843, dtype=xp.float64, device=device),
                xp.full(shape, 317939.07168776484, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1742058855885023e-26, dtype=xp.float64, device=device
                ),
                xp.full(shape, 6.0, dtype=xp.float64, device=device),
                xp.full(shape, 999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 7.0, dtype=xp.float64, device=device),
                xp.full(shape, 9999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 8.0, dtype=xp.float64, device=device),
                xp.full(shape, 99999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 9.0, dtype=xp.float64, device=device),
                xp.full(shape, 999999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 10.0, dtype=xp.float64, device=device),
                xp.full(shape, 9999999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 11.0, dtype=xp.float64, device=device),
                xp.full(shape, 99999999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 12.0, dtype=xp.float64, device=device),
                xp.full(shape, 999999999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 13.0, dtype=xp.float64, device=device),
                xp.full(shape, 9999999999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 14.0, dtype=xp.float64, device=device),
                xp.full(shape, 99999999999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 15.0, dtype=xp.float64, device=device),
                xp.full(shape, 999999999999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 18.833700480884875, dtype=xp.float64, device=device),
                xp.full(shape, 6.818682690461511e18, dtype=xp.float64, device=device),
                xp.full(shape, -3.497083537467931e-13, dtype=xp.float64, device=device),
                xp.full(shape, 28.76092590541167, dtype=xp.float64, device=device),
                xp.full(shape, 5.766680701817873e28, dtype=xp.float64, device=device),
                xp.full(shape, 0.0005567486706843126, dtype=xp.float64, device=device),
                xp.full(shape, 29.659649213623798, dtype=xp.float64, device=device),
                xp.full(shape, 4.567191414711057e29, dtype=xp.float64, device=device),
                xp.full(shape, 0.001836498850214031, dtype=xp.float64, device=device),
                xp.full(shape, 102.94369860480049, dtype=xp.float64, device=device),
                xp.full(shape, 8.784126972985115e102, dtype=xp.float64, device=device),
                xp.full(shape, 2.0716749979567583e71, dtype=xp.float64, device=device),
                xp.full(shape, 125.42365441037042, dtype=xp.float64, device=device),
                xp.full(shape, 2.6524940010971458e125, dtype=xp.float64, device=device),
                xp.full(shape, 1.1373989664950355e94, dtype=xp.float64, device=device),
                xp.full(shape, 126.42365441037042, dtype=xp.float64, device=device),
                xp.full(shape, 2.6524940010971458e126, dtype=xp.float64, device=device),
                xp.full(shape, 1.1373989664950356e95, dtype=xp.float64, device=device),
                xp.full(shape, 163.14943911689107, dtype=xp.float64, device=device),
                xp.full(shape, 1.4107144565965284e163, dtype=xp.float64, device=device),
                xp.full(shape, 3.7995144550787474e131, dtype=xp.float64, device=device),
                xp.full(shape, 172.3777112815648, dtype=xp.float64, device=device),
                xp.full(shape, 2.3862243964599272e172, dtype=xp.float64, device=device),
                xp.full(shape, 1.7161994150326522e156, dtype=xp.float64, device=device),
                xp.full(shape, 229.94426408279878, dtype=xp.float64, device=device),
                xp.full(shape, 8.795571893350569e229, dtype=xp.float64, device=device),
                xp.full(shape, 9.389490375511714e197, dtype=xp.float64, device=device),
                xp.full(shape, 230.94426408279878, dtype=xp.float64, device=device),
                xp.full(shape, 8.79557189335057e230, dtype=xp.float64, device=device),
                xp.full(shape, -8.618206661096854e214, dtype=xp.float64, device=device),
                xp.full(shape, -2.749489348601285e-17, dtype=xp.float64, device=device),
                xp.full(shape, -6.330933187435228e-17, dtype=xp.float64, device=device),
                xp.full(shape, 7.634382978440934e-50, dtype=xp.float64, device=device),
                xp.full(shape, -4.883786564574005e-18, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1245334140952705e-17, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -7.7037197775489426e-34, dtype=xp.float64, device=device
                ),
                xp.full(shape, -3.668511918987101e-18, dtype=xp.float64, device=device),
                xp.full(shape, -8.447060858130678e-18, dtype=xp.float64, device=device),
                xp.full(
                    shape, -7.7037197775489426e-34, dtype=xp.float64, device=device
                ),
                xp.full(shape, -3.241509357160206e-18, dtype=xp.float64, device=device),
                xp.full(shape, -7.463851124597802e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.1425876157886775e-49, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4660775207085065e-18, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -3.3757682443570764e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.563984234563279e-50, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3136513527872175e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -3.024794022319309e-18, dtype=xp.float64, device=device),
                xp.full(shape, 5.1519619972764127e-51, dtype=xp.float64, device=device),
                xp.full(shape, -5.998159254894914e-19, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3811272085725302e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.1049297391299074e-50, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1008375229389392e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -2.534772070127692e-19, dtype=xp.float64, device=device),
                xp.full(shape, 1.8230852281246e-51, dtype=xp.float64, device=device),
                xp.full(shape, -7.128426391201714e-20, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6413808344886409e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.738163654148842e-51, dtype=xp.float64, device=device),
                xp.full(shape, -9.458763156549282e-21, dtype=xp.float64, device=device),
                xp.full(shape, -2.177960704243168e-20, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5046327690525278e-36, dtype=xp.float64, device=device
                ),
                xp.full(shape, -6.48288612816432e-21, dtype=xp.float64, device=device),
                xp.full(shape, -1.492739695828905e-20, dtype=xp.float64, device=device),
                xp.full(shape, 1.5046327690525278e-36, dtype=xp.float64, device=device),
                xp.full(shape, -4.937360516251494e-21, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1368692723458075e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, -7.523163845262639e-37, dtype=xp.float64, device=device),
                xp.full(shape, -1.470069776058238e-21, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.3849607520127938e-21, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.1872678643810297e-53, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0850970069927764e-21, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -2.4985281927540227e-21, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.2182130871409653e-54, dtype=xp.float64, device=device),
                xp.full(shape, -5.726604022617692e-22, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3185993055959234e-21, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.6272004445608675e-53, dtype=xp.float64, device=device),
                xp.full(shape, -3.303837161307113e-22, dtype=xp.float64, device=device),
                xp.full(shape, -7.607366197305522e-22, dtype=xp.float64, device=device),
                xp.full(shape, 1.3792243004751428e-54, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7629864209868415e-22, dtype=xp.float64, device=device
                ),
                xp.full(shape, -4.059426252115226e-22, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3509887016445745e-38, dtype=xp.float64, device=device
                ),
                xp.full(shape, -3.052750060326786e-23, dtype=xp.float64, device=device),
                xp.full(shape, -7.029216781545131e-23, dtype=xp.float64, device=device),
                xp.full(shape, 1.1879673935284141e-55, dtype=xp.float64, device=device),
                xp.full(shape, -2.548498343607875e-23, dtype=xp.float64, device=device),
                xp.full(shape, -5.86813429551151e-23, dtype=xp.float64, device=device),
                xp.full(shape, 8.375101982358027e-55, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1637888831643216e-23, dtype=xp.float64, device=device
                ),
                xp.full(shape, -2.679722933766356e-23, dtype=xp.float64, device=device),
                xp.full(shape, 1.4018835437048908e-55, dtype=xp.float64, device=device),
                xp.full(shape, -6.252307246474239e-25, dtype=xp.float64, device=device),
                xp.full(shape, -1.439646946255023e-24, dtype=xp.float64, device=device),
                xp.full(shape, -9.18354961579912e-41, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5510404580741313e-25, dtype=xp.float64, device=device
                ),
                xp.full(shape, -5.873987730386196e-25, dtype=xp.float64, device=device),
                xp.full(shape, 1.0062615704301466e-56, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4177490922610086e-25, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -3.2644879254460384e-25, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.0809763089167658e-57, dtype=xp.float64, device=device),
                xp.full(shape, -1.472126566898724e-26, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.3896966879415036e-26, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.3068332083508398e-58, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0931872721904775e-27, dtype=xp.float64, device=device
                ),
                xp.full(
                    shape, -2.5171567167966177e-27, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.675896569480291e-59, dtype=xp.float64, device=device),
                xp.full(shape, -5.420216272388604e-28, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2480509189605754e-27, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.4312935139080626e-59, dtype=xp.float64, device=device),
                xp.full(shape, -3.112774127762528e-28, dtype=xp.float64, device=device),
                xp.full(shape, -7.167427304443539e-28, dtype=xp.float64, device=device),
                xp.full(shape, -4.484155085839414e-44, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.0544974430291835e-28, dtype=xp.float64, device=device
                ),
                xp.full(shape, -7.033240278907427e-28, dtype=xp.float64, device=device),
                xp.full(shape, -4.484155085839414e-44, dtype=xp.float64, device=device),
                xp.full(shape, -2.613473434302854e-28, dtype=xp.float64, device=device),
                xp.full(shape, -6.017744970761705e-28, dtype=xp.float64, device=device),
                xp.full(shape, 1.2446030555722283e-60, dtype=xp.float64, device=device),
                xp.full(shape, -6.7650901109582e-29, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5577195642253785e-28, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.2446030555722283e-60, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.0835761861884726e-29, dtype=xp.float64, device=device
                ),
                xp.full(shape, -9.402781652423055e-29, dtype=xp.float64, device=device),
                xp.full(shape, 1.2446030555722283e-60, dtype=xp.float64, device=device),
                xp.full(shape, -3.981416651192178e-30, dtype=xp.float64, device=device),
                xp.full(shape, -9.167550630033384e-30, dtype=xp.float64, device=device),
                xp.full(shape, 1.2446030555722283e-60, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.0377612627580707e-30, dtype=xp.float64, device=device
                ),
                xp.full(shape, -6.994703799701501e-30, dtype=xp.float64, device=device),
                xp.full(
                    shape, -7.0064923216240846e-46, dtype=xp.float64, device=device
                ),
                xp.full(shape, -1.609569340749276e-30, dtype=xp.float64, device=device),
                xp.full(shape, -3.706170370149536e-30, dtype=xp.float64, device=device),
                xp.full(shape, 1.2446030555722283e-60, dtype=xp.float64, device=device),
                xp.full(shape, 4.975151907240091e-32, dtype=xp.float64, device=device),
                xp.full(shape, 1.1455710616991928e-31, dtype=xp.float64, device=device),
                xp.full(shape, -5.479648829487155e-64, dtype=xp.float64, device=device),
                xp.full(shape, 5.08330738348444e-32, dtype=xp.float64, device=device),
                xp.full(shape, 1.1704747804317838e-31, dtype=xp.float64, device=device),
                xp.full(shape, 1.0947644252537632e-47, dtype=xp.float64, device=device),
                xp.full(shape, 5.19146285972879e-32, dtype=xp.float64, device=device),
                xp.full(shape, 1.195378499164375e-31, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.7409574385515515e-64, dtype=xp.float64, device=device
                ),
                xp.full(shape, 6.03480575664303e-31, dtype=xp.float64, device=device),
                xp.full(shape, 1.3895653774360893e-30, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2446030555722283e-60, dtype=xp.float64, device=device
                ),
                xp.full(shape, 8.435587511475907e-31, dtype=xp.float64, device=device),
                xp.full(shape, 1.942365805457116e-30, dtype=xp.float64, device=device),
                xp.full(shape, 1.7516230804060213e-46, dtype=xp.float64, device=device),
                xp.full(shape, 1.440469052899726e-30, dtype=xp.float64, device=device),
                xp.full(shape, 3.3168025681261606e-30, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2446030555722283e-60, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.643747384680766e-30, dtype=xp.float64, device=device),
                xp.full(shape, 3.784868224613881e-30, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2446030555722283e-60, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.8546570101507816e-30, dtype=xp.float64, device=device),
                xp.full(shape, 6.573090677184142e-30, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2446030555722283e-60, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0616128108444183e-29, dtype=xp.float64, device=device),
                xp.full(shape, 2.444453832781865e-29, dtype=xp.float64, device=device),
                xp.full(
                    shape, -6.1614949797034685e-61, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.6139835679200557e-28, dtype=xp.float64, device=device),
                xp.full(shape, 6.018919596824109e-28, dtype=xp.float64, device=device),
                xp.full(shape, -3.733809166716685e-60, dtype=xp.float64, device=device),
                xp.full(shape, 3.835150090642412e-28, dtype=xp.float64, device=device),
                xp.full(shape, 8.83075942810798e-28, dtype=xp.float64, device=device),
                xp.full(shape, -3.609348861159462e-59, dtype=xp.float64, device=device),
                xp.full(shape, 4.468321417686318e-28, dtype=xp.float64, device=device),
                xp.full(shape, 1.0288690287070536e-27, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6179839722438968e-59, dtype=xp.float64, device=device
                ),
                xp.full(shape, 6.623394214134559e-28, dtype=xp.float64, device=device),
                xp.full(shape, 1.5250928782489247e-27, dtype=xp.float64, device=device),
                xp.full(shape, 8.968310171678828e-44, dtype=xp.float64, device=device),
                xp.full(shape, 7.754718607743205e-28, dtype=xp.float64, device=device),
                xp.full(shape, 1.7855899466553044e-27, dtype=xp.float64, device=device),
                xp.full(shape, -1.493523666686674e-59, dtype=xp.float64, device=device),
                xp.full(shape, 2.5811975327040583e-27, dtype=xp.float64, device=device),
                xp.full(shape, 5.9434269608773754e-27, dtype=xp.float64, device=device),
                xp.full(
                    shape, -6.3474755834183645e-59, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.9966887166828962e-27, dtype=xp.float64, device=device),
                xp.full(shape, 6.900130767377494e-27, dtype=xp.float64, device=device),
                xp.full(shape, -2.675896569480291e-58, dtype=xp.float64, device=device),
                xp.full(shape, 2.8211748400630845e-26, dtype=xp.float64, device=device),
                xp.full(shape, 6.495995131459119e-26, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0106176811246494e-57, dtype=xp.float64, device=device
                ),
                xp.full(shape, 9.224746110032317e-26, dtype=xp.float64, device=device),
                xp.full(shape, 2.1240762879615222e-25, dtype=xp.float64, device=device),
                xp.full(shape, 2.29588740394978e-41, dtype=xp.float64, device=device),
                xp.full(shape, 1.8387401255109585e-25, dtype=xp.float64, device=device),
                xp.full(shape, 4.233855602891533e-25, dtype=xp.float64, device=device),
                xp.full(shape, 4.59177480789956e-41, dtype=xp.float64, device=device),
                xp.full(shape, 8.664610080900342e-25, dtype=xp.float64, device=device),
                xp.full(shape, 1.9951002008887058e-24, dtype=xp.float64, device=device),
                xp.full(shape, 1.836709923159824e-40, dtype=xp.float64, device=device),
                xp.full(shape, 4.801416170275569e-24, dtype=xp.float64, device=device),
                xp.full(shape, 1.1055669298937085e-23, dtype=xp.float64, device=device),
                xp.full(shape, 7.346839692639296e-40, dtype=xp.float64, device=device),
                xp.full(shape, 4.72175208882681e-23, dtype=xp.float64, device=device),
                xp.full(shape, 1.087223597254611e-22, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6513542693698994e-54, dtype=xp.float64, device=device
                ),
                xp.full(shape, 2.132105438573753e-22, dtype=xp.float64, device=device),
                xp.full(shape, 4.909354199551456e-22, dtype=xp.float64, device=device),
                xp.full(shape, -3.504532125628336e-54, dtype=xp.float64, device=device),
                xp.full(shape, 8.56326938258118e-22, dtype=xp.float64, device=device),
                xp.full(shape, 1.971765642762375e-21, dtype=xp.float64, device=device),
                xp.full(shape, -1.697145704990513e-54, dtype=xp.float64, device=device),
                xp.full(shape, 3.3139867763063113e-21, dtype=xp.float64, device=device),
                xp.full(shape, 7.630736549502305e-21, dtype=xp.float64, device=device),
                xp.full(shape, -6.201260612132184e-53, dtype=xp.float64, device=device),
                xp.full(shape, 9.621624747371146e-21, dtype=xp.float64, device=device),
                xp.full(shape, 2.2154609713679402e-20, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7933250446683346e-52, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.6643634019896708e-20, dtype=xp.float64, device=device),
                xp.full(shape, 3.8323383587462724e-20, dtype=xp.float64, device=device),
                xp.full(shape, -8.139461036925926e-53, dtype=xp.float64, device=device),
                xp.full(shape, 1.6814926688312207e-20, dtype=xp.float64, device=device),
                xp.full(shape, 3.8717799532295424e-20, dtype=xp.float64, device=device),
                xp.full(shape, -7.34166873585985e-52, dtype=xp.float64, device=device),
                xp.full(shape, 1.7111965915519498e-20, dtype=xp.float64, device=device),
                xp.full(shape, 3.94017576288974e-20, dtype=xp.float64, device=device),
                xp.full(shape, 3.0092655381050557e-36, dtype=xp.float64, device=device),
                xp.full(shape, 2.4351419713799805e-20, dtype=xp.float64, device=device),
                xp.full(shape, 5.607121602623676e-20, dtype=xp.float64, device=device),
                xp.full(shape, -6.585473645239322e-52, dtype=xp.float64, device=device),
                xp.full(shape, 2.932777379665636e-20, dtype=xp.float64, device=device),
                xp.full(shape, 6.752969475488231e-20, dtype=xp.float64, device=device),
                xp.full(shape, 6.018531076210112e-36, dtype=xp.float64, device=device),
                xp.full(shape, 3.977136886442021e-20, dtype=xp.float64, device=device),
                xp.full(shape, 9.15769610751815e-20, dtype=xp.float64, device=device),
                xp.full(shape, 6.0185310762101114e-36, dtype=xp.float64, device=device),
                xp.full(shape, 4.0744698221096326e-20, dtype=xp.float64, device=device),
                xp.full(shape, 9.381813474243741e-20, dtype=xp.float64, device=device),
                xp.full(shape, -6.894332074332565e-52, dtype=xp.float64, device=device),
                xp.full(shape, 3.6445095484664396e-19, dtype=xp.float64, device=device),
                xp.full(shape, 8.391793357573284e-19, dtype=xp.float64, device=device),
                xp.full(shape, 4.814824860968089e-35, dtype=xp.float64, device=device),
                xp.full(shape, 4.1037346659536477e-19, dtype=xp.float64, device=device),
                xp.full(shape, 9.449198267427769e-19, dtype=xp.float64, device=device),
                xp.full(shape, -7.612478360135484e-51, dtype=xp.float64, device=device),
                xp.full(shape, 1.0887138930867879e-18, dtype=xp.float64, device=device),
                xp.full(shape, 2.506856380757151e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.9259299443872356e-34, dtype=xp.float64, device=device),
                xp.full(shape, 1.4664216094378341e-18, dtype=xp.float64, device=device),
                xp.full(shape, 3.3765605379358932e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.9259299443872356e-34, dtype=xp.float64, device=device),
                xp.full(shape, 1.6508499439192276e-18, dtype=xp.float64, device=device),
                xp.full(shape, 3.80122247163847e-18, dtype=xp.float64, device=device),
                xp.full(shape, -2.088859596418271e-50, dtype=xp.float64, device=device),
                xp.full(shape, 2.5164122188375045e-18, dtype=xp.float64, device=device),
                xp.full(shape, 5.794253262923308e-18, dtype=xp.float64, device=device),
                xp.full(shape, -2.309707815718257e-50, dtype=xp.float64, device=device),
                xp.full(shape, 2.250916880404462e-17, dtype=xp.float64, device=device),
                xp.full(shape, 5.1829276543879755e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4287463222384002e-50, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 9.0, dtype=xp.float64, device=device),
                xp.full(shape, 99.0, dtype=xp.float64, device=device),
                xp.full(shape, 999.0, dtype=xp.float64, device=device),
                xp.full(shape, 9999.0, dtype=xp.float64, device=device),
                xp.full(shape, 99999.0, dtype=xp.float64, device=device),
                xp.full(shape, 999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 9999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 99999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 999999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 9999999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 99999999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 999999999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 9999999999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 99999999999999.0, dtype=xp.float64, device=device),
                xp.full(shape, 999999999999999.0, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)


def a_mul[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    lo: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    a: _utils.ShapedArray[Shape, Device, _utils.float64],
    b: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> None:
    a = _utils._copy_array(xp, a)
    b = _utils._copy_array(xp, b)
    hi[0] = (a) * (b)
    lo[0] = _utils.mul_add_float64(xp, a, b, -(hi[0]))


def s_mul[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    lo: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    a: _utils.ShapedArray[Shape, Device, _utils.float64],
    bh: _utils.ShapedArray[Shape, Device, _utils.float64],
    bl: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> None:
    a = _utils._copy_array(xp, a)
    bh = _utils._copy_array(xp, bh)
    bl = _utils._copy_array(xp, bl)
    a_mul(xp, shape, device, hi, lo, a, bh)
    lo[0] = _utils.mul_add_float64(xp, a, bl, lo[0])


def d_mul[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    lo: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    ah: _utils.ShapedArray[Shape, Device, _utils.float64],
    al: _utils.ShapedArray[Shape, Device, _utils.float64],
    bh: _utils.ShapedArray[Shape, Device, _utils.float64],
    bl: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> None:
    ah = _utils._copy_array(xp, ah)
    al = _utils._copy_array(xp, al)
    bh = _utils._copy_array(xp, bh)
    bl = _utils._copy_array(xp, bl)
    a_mul(xp, shape, device, hi, lo, ah, bh)
    lo[0] = _utils.mul_add_float64(xp, ah, bl, lo[0])
    lo[0] = _utils.mul_add_float64(xp, al, bh, lo[0])


def fast_two_sum[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    lo: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    a: _utils.ShapedArray[Shape, Device, _utils.float64],
    b: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> None:
    a = _utils._copy_array(xp, a)
    b = _utils._copy_array(xp, b)
    e: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    hi[0] = (a) + (b)
    e = (hi[0]) - (a)
    lo[0] = (b) - (e)


def fast_sum[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    lo: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    a: _utils.ShapedArray[Shape, Device, _utils.float64],
    bh: _utils.ShapedArray[Shape, Device, _utils.float64],
    bl: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> None:
    a = _utils._copy_array(xp, a)
    bh = _utils._copy_array(xp, bh)
    bl = _utils._copy_array(xp, bl)
    fast_two_sum(xp, shape, device, hi, lo, a, bh)
    lo[0] = (lo[0]) + (bl)


def q_1[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    lo: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    zh: _utils.ShapedArray[Shape, Device, _utils.float64],
    zl: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> None:
    zh = _utils._copy_array(xp, zh)
    zl = _utils._copy_array(xp, zl)
    z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = (zh) + (zl)
    q: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    q = _utils.mul_add_float64(
        xp,
        xp.full(shape, 0.0416666666881331, dtype=xp.float64, device=device),
        zh,
        xp.full(shape, 0.16666666679041395, dtype=xp.float64, device=device),
    )
    q = _utils.mul_add_float64(
        xp, q, z, xp.full(shape, 0.5, dtype=xp.float64, device=device)
    )
    fast_two_sum(
        xp,
        shape,
        device,
        hi,
        lo,
        xp.full(shape, 1.0, dtype=xp.float64, device=device),
        (q) * (z),
    )
    d_mul(xp, shape, device, hi, lo, zh, zl, hi[0], lo[0])
    fast_sum(
        xp,
        shape,
        device,
        hi,
        lo,
        xp.full(shape, 1.0, dtype=xp.float64, device=device),
        hi[0],
        lo[0],
    )


def exp_1[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    lo: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    xh: _utils.ShapedArray[Shape, Device, _utils.float64],
    xl: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> None:
    xh = _utils._copy_array(xp, xh)
    xl = _utils._copy_array(xp, xl)
    k: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    k = xp.round(
        (xh) * (xp.full(shape, 5909.278887481194, dtype=xp.float64, device=device))
    )
    kh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    kl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    hi_kh: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    hi_kh = [kh]
    lo_kl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    lo_kl = [kl]
    s_mul(
        xp,
        shape,
        device,
        hi_kh,
        lo_kl,
        k,
        xp.full(shape, 0.0001692253858788929, dtype=xp.float64, device=device),
        xp.full(shape, 5.661735385366942e-21, dtype=xp.float64, device=device),
    )
    kh = hi_kh[0]
    kl = lo_kl[0]
    yh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    yl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    hi_yh: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    hi_yh = [yh]
    lo_yl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    lo_yl = [yl]
    fast_two_sum(xp, shape, device, hi_yh, lo_yl, (xh) - (kh), xl)
    yh = hi_yh[0]
    yl = lo_yl[0]
    yl = (yl) - (kl)
    K: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    K = xp.astype(k, xp.int64)
    M: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    M = ((K) >> (xp.full(shape, 12, dtype=xp.int64, device=device))) + (
        xp.full(shape, 1023, dtype=xp.int64, device=device)
    )
    i2: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    i2 = ((K) >> (xp.full(shape, 6, dtype=xp.int64, device=device))) & (
        xp.full(shape, 63, dtype=xp.int64, device=device)
    )
    i1: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    i1 = (K) & (xp.full(shape, 63, dtype=xp.int64, device=device))
    t1h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t1h = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (xp.astype(i2, xp.uint64))
        * (xp.full(shape, 2, dtype=xp.uint64, device=device)),
    )
    t1l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t1l = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (
            (xp.astype(i2, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    t2h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t2h = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (xp.full(shape, 128, dtype=xp.uint64, device=device))
        + (
            (xp.astype(i1, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        ),
    )
    t2l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t2l = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (
            (xp.full(shape, 128, dtype=xp.uint64, device=device))
            + (
                (xp.astype(i1, xp.uint64))
                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
            )
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    d_mul(xp, shape, device, hi, lo, t2h, t2l, t1h, t1l)
    qh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ql: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    hi_qh: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    hi_qh = [qh]
    lo_ql: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    lo_ql = [ql]
    q_1(xp, shape, device, hi_qh, lo_ql, yh, yl)
    qh = hi_qh[0]
    ql = lo_ql[0]
    d_mul(xp, shape, device, hi, lo, hi[0], lo[0], qh, ql)
    _d: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    _d = _utils._view_uint64_as_float64(
        xp,
        xp.astype(
            (M) << (xp.full(shape, 52, dtype=xp.int64, device=device)), xp.uint64
        ),
    )
    cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = _utils._cast_bool(
        xp, (M) == (xp.full(shape, 2047, dtype=xp.int64, device=device))
    )
    if xp.any(cond):
        hi[0] = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, hi: (
                (hi[0]) * (xp.full(shape, 2.0, dtype=xp.float64, device=device))
            ),
            hi[0],
            ...,
            shape=shape,
            hi=hi,
        )
        lo[0] = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, lo: (
                (lo[0]) * (xp.full(shape, 2.0, dtype=xp.float64, device=device))
            ),
            lo[0],
            ...,
            shape=shape,
            lo=lo,
        )
        _d = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, M: _utils._view_uint64_as_float64(
                xp,
                xp.astype(
                    ((M) - (xp.full(shape, 1, dtype=xp.int64, device=device)))
                    << (xp.full(shape, 52, dtype=xp.int64, device=device)),
                    xp.uint64,
                ),
            ),
            _d,
            ...,
            shape=shape,
            M=M,
        )

    hi[0] = (hi[0]) * (_d)
    lo[0] = (lo[0]) * (_d)


def q_2[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    lo: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    zh: _utils.ShapedArray[Shape, Device, _utils.float64],
    zl: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> None:
    zh = _utils._copy_array(xp, zh)
    zl = _utils._copy_array(xp, zl)
    z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = (zh) + (zl)
    q: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    q = _utils.mul_add_float64(
        xp,
        xp.full(shape, 0.000198412702925094, dtype=xp.float64, device=device),
        zh,
        xp.full(shape, 0.0013888890379584226, dtype=xp.float64, device=device),
    )
    q = _utils.mul_add_float64(
        xp, q, z, xp.full(shape, 0.008333333333333333, dtype=xp.float64, device=device)
    )
    q = _utils.mul_add_float64(
        xp, q, z, xp.full(shape, 0.041666666666666664, dtype=xp.float64, device=device)
    )
    a_mul(xp, shape, device, hi, lo, q, z)
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    lo_t: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    lo_t = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        hi,
        lo_t,
        xp.full(shape, 0.16666666666666666, dtype=xp.float64, device=device),
        hi[0],
    )
    t = lo_t[0]
    lo[0] = (lo[0]) + (
        (t) + (xp.full(shape, 9.251858539246562e-18, dtype=xp.float64, device=device))
    )
    d_mul(xp, shape, device, hi, lo, hi[0], lo[0], zh, zl)
    lo_t_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    lo_t_0 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        hi,
        lo_t_0,
        xp.full(shape, 0.5, dtype=xp.float64, device=device),
        hi[0],
    )
    t = lo_t_0[0]
    lo[0] = (lo[0]) + (t)
    d_mul(xp, shape, device, hi, lo, hi[0], lo[0], zh, zl)
    lo_t_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    lo_t_0_1 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        hi,
        lo_t_0_1,
        xp.full(shape, 1.0, dtype=xp.float64, device=device),
        hi[0],
    )
    t = lo_t_0_1[0]
    lo[0] = (lo[0]) + (t)
    d_mul(xp, shape, device, hi, lo, hi[0], lo[0], zh, zl)
    lo_t_0_1_2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    lo_t_0_1_2 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        hi,
        lo_t_0_1_2,
        xp.full(shape, 1.0, dtype=xp.float64, device=device),
        hi[0],
    )
    t = lo_t_0_1_2[0]
    lo[0] = (lo[0]) + (t)


def exp_2[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    hi: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    lo: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> None:
    x = _utils._copy_array(xp, x)
    eh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    el: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    k: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    k = xp.round(
        (x) * (xp.full(shape, 13606.617476658635, dtype=xp.float64, device=device))
    )
    cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = _utils._cast_bool(
        xp, (k) == (xp.full(shape, 4194304.0, dtype=xp.float64, device=device))
    )
    if xp.any(cond):
        k = _utils._apply_where_with_out(
            xp,
            cond,
            lambda shape: xp.full(shape, 4194303.0, dtype=xp.float64, device=device),
            k,
            ...,
            shape=shape,
        )

    yh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    yl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    yh = _utils.mul_add_float64(
        xp,
        -(k),
        xp.full(shape, 7.349365128515166e-5, dtype=xp.float64, device=device),
        x,
    )
    hi_yh: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    hi_yh = [yh]
    lo_yl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    lo_yl = [yl]
    fast_two_sum(
        xp,
        shape,
        device,
        hi_yh,
        lo_yl,
        yh,
        (-(k))
        * (xp.full(shape, -6.84503937318198e-22, dtype=xp.float64, device=device)),
    )
    yh = hi_yh[0]
    yl = lo_yl[0]
    yl = _utils.mul_add_float64(
        xp,
        -(k),
        xp.full(shape, -1.2935335983574488e-31, dtype=xp.float64, device=device),
        yl,
    )
    hi_eh: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    hi_eh = [eh]
    lo_el: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    lo_el = [el]
    s_mul(
        xp,
        shape,
        device,
        hi_eh,
        lo_el,
        yh,
        xp.full(shape, 2.302585092994046, dtype=xp.float64, device=device),
        xp.full(shape, -2.1707562233822494e-16, dtype=xp.float64, device=device),
    )
    eh = hi_eh[0]
    el = lo_el[0]
    yh = eh
    yl = _utils.mul_add_float64(
        xp, yl, xp.full(shape, 2.302585092994046, dtype=xp.float64, device=device), el
    )
    K: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    K = xp.astype(k, xp.int64)
    M: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    M = ((K) >> (xp.full(shape, 12, dtype=xp.int64, device=device))) + (
        xp.full(shape, 1023, dtype=xp.int64, device=device)
    )
    i2: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    i2 = ((K) >> (xp.full(shape, 6, dtype=xp.int64, device=device))) & (
        xp.full(shape, 63, dtype=xp.int64, device=device)
    )
    i1: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    i1 = (K) & (xp.full(shape, 63, dtype=xp.int64, device=device))
    t1h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t1h = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (xp.astype(i2, xp.uint64))
        * (xp.full(shape, 2, dtype=xp.uint64, device=device)),
    )
    t1l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t1l = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (
            (xp.astype(i2, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    t2h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t2h = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (xp.full(shape, 128, dtype=xp.uint64, device=device))
        + (
            (xp.astype(i1, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        ),
    )
    t2l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t2l = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (
            (xp.full(shape, 128, dtype=xp.uint64, device=device))
            + (
                (xp.astype(i1, xp.uint64))
                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
            )
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    d_mul(xp, shape, device, hi, lo, t2h, t2l, t1h, t1l)
    qh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ql: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    hi_qh: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    hi_qh = [qh]
    lo_ql: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    lo_ql = [ql]
    q_2(xp, shape, device, hi_qh, lo_ql, yh, yl)
    qh = hi_qh[0]
    ql = lo_ql[0]
    d_mul(xp, shape, device, hi, lo, hi[0], lo[0], qh, ql)
    _d: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    _d = _utils._view_uint64_as_float64(
        xp,
        xp.astype(
            (M) << (xp.full(shape, 52, dtype=xp.int64, device=device)), xp.uint64
        ),
    )
    cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0 = _utils._cast_bool(
        xp, (M) == (xp.full(shape, 2047, dtype=xp.int64, device=device))
    )
    if xp.any(cond_0):
        hi[0] = _utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, hi: (
                (hi[0]) * (xp.full(shape, 2.0, dtype=xp.float64, device=device))
            ),
            hi[0],
            ...,
            shape=shape,
            hi=hi,
        )
        lo[0] = _utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, lo: (
                (lo[0]) * (xp.full(shape, 2.0, dtype=xp.float64, device=device))
            ),
            lo[0],
            ...,
            shape=shape,
            lo=lo,
        )
        _d = _utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, M: _utils._view_uint64_as_float64(
                xp,
                xp.astype(
                    ((M) - (xp.full(shape, 1, dtype=xp.int64, device=device)))
                    << (xp.full(shape, 52, dtype=xp.int64, device=device)),
                    xp.uint64,
                ),
            ),
            _d,
            ...,
            shape=shape,
            M=M,
        )

    hi[0] = (hi[0]) * (_d)
    lo[0] = (lo[0]) * (_d)


def exp10m1_fast_tiny[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    h: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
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
    x4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    x4 = (x2) * (x2)
    c9: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c9 = _utils.mul_add_float64(
        xp,
        xp.full(shape, 0.0011549970229609366, dtype=xp.float64, device=device),
        x,
        xp.full(shape, 0.005013929368087779, dtype=xp.float64, device=device),
    )
    c7: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c7 = _utils.mul_add_float64(
        xp,
        xp.full(shape, 0.019597692689207545, dtype=xp.float64, device=device),
        x,
        xp.full(shape, 0.0680893650720275, dtype=xp.float64, device=device),
    )
    c5: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c5 = _utils.mul_add_float64(
        xp,
        xp.full(shape, 0.2069958487001662, dtype=xp.float64, device=device),
        x,
        xp.full(shape, 0.5393829291955852, dtype=xp.float64, device=device),
    )
    c9 = _utils.mul_add_float64(
        xp,
        xp.full(shape, 0.00024166483528382377, dtype=xp.float64, device=device),
        x2,
        c9,
    )
    c5 = _utils.mul_add_float64(xp, c7, x2, c5)
    c5 = _utils.mul_add_float64(xp, c9, x4, c5)
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    a_mul(xp, shape, device, h, l, c5, x)
    lo_t: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    lo_t = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        h,
        lo_t,
        xp.full(shape, 1.1712551489122647, dtype=xp.float64, device=device),
        h[0],
    )
    t = lo_t[0]
    l[0] = (l[0]) + (t)
    s_mul(xp, shape, device, h, l, x, h[0], l[0])
    lo_t_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    lo_t_0 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        h,
        lo_t_0,
        xp.full(shape, 2.034678592293476, dtype=xp.float64, device=device),
        h[0],
    )
    t = lo_t_0[0]
    l[0] = (l[0]) + (
        (t) + (xp.full(shape, 1.6554546039940104e-16, dtype=xp.float64, device=device))
    )
    s_mul(xp, shape, device, h, l, x, h[0], l[0])
    lo_t_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    lo_t_0_1 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        h,
        lo_t_0_1,
        xp.full(shape, 2.650949055239199, dtype=xp.float64, device=device),
        h[0],
    )
    t = lo_t_0_1[0]
    l[0] = (l[0]) + (
        (t) + (xp.full(shape, -2.089170730716296e-16, dtype=xp.float64, device=device))
    )
    s_mul(xp, shape, device, h, l, x, h[0], l[0])
    lo_t_0_1_2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    lo_t_0_1_2 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        h,
        lo_t_0_1_2,
        xp.full(shape, 2.302585092994046, dtype=xp.float64, device=device),
        h[0],
    )
    t = lo_t_0_1_2[0]
    l[0] = (l[0]) + (
        (t) + (xp.full(shape, -2.1707546607094228e-16, dtype=xp.float64, device=device))
    )
    s_mul(xp, shape, device, h, l, x, h[0], l[0])
    out = (xp.full(shape, 3.520480687025686e-21, dtype=xp.float64, device=device)) * (
        h[0]
    )
    return out
    return out


def exp10m1_fast[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    h: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
    tiny: _utils.ShapedArray[Shape, Device, _utils.int32],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    tiny = _utils._copy_array(xp, tiny)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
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
            lambda shape, tiny: _utils._cast_bool(
                xp, (tiny) != (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            tiny=tiny,
        )
        if xp.any(cond):
            impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, h, l, x: exp10m1_fast_tiny(xp, shape, device, h, l, x),
                impure,
                ...,
                shape=shape,
                h=h,
                l=l,
                x=x,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, impure: impure,
                out,
                ...,
                shape=shape,
                impure=impure,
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
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l, x: s_mul(
                xp,
                shape,
                device,
                h,
                l,
                x,
                xp.full(shape, 2.302585092994046, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.1707562233822494e-16, dtype=xp.float64, device=device
                ),
            ),
            ...,
            shape=shape,
            h=h,
            l=l,
            x=x,
        )
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l: exp_1(xp, shape, device, h, l, h[0], l[0]),
            ...,
            shape=shape,
            h=h,
            l=l,
        )
        u: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: _utils._cast_bool(
                xp, (x) >= (xp.full(shape, 0.0, dtype=xp.float64, device=device))
            ),
            cond_0,
            ...,
            shape=shape,
            x=x,
        )
        cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0: cond_0,
            cond_0_0,
            ...,
            shape=shape,
            cond_0=cond_0,
        )
        if xp.any(cond_0_0):
            lo_u: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            lo_u = [u]
            _utils._apply_where_unit_with_out(
                xp,
                cond_0_0,
                lambda shape, h, lo_u: fast_two_sum(
                    xp,
                    shape,
                    device,
                    h,
                    lo_u,
                    h[0],
                    xp.full(shape, -1.0, dtype=xp.float64, device=device),
                ),
                ...,
                shape=shape,
                h=h,
                lo_u=lo_u,
            )
            u = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, lo_u: lo_u[0],
                u,
                ...,
                shape=shape,
                lo_u=lo_u,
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
            lambda shape, cond_0: ~(cond_0),
            cond_0_0_1,
            ...,
            shape=shape,
            cond_0=cond_0,
        )
        if xp.any(cond_0_0_1):
            lo_u_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            lo_u_0 = [u]
            _utils._apply_where_unit_with_out(
                xp,
                cond_0_0_1,
                lambda shape, h, lo_u_0: fast_two_sum(
                    xp,
                    shape,
                    device,
                    h,
                    lo_u_0,
                    xp.full(shape, -1.0, dtype=xp.float64, device=device),
                    h[0],
                ),
                ...,
                shape=shape,
                h=h,
                lo_u_0=lo_u_0,
            )
            u = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, lo_u_0: lo_u_0[0],
                u,
                ...,
                shape=shape,
                lo_u_0=lo_u_0,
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
        l[0] = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, u: (l[0]) + (u),
            l[0],
            ...,
            shape=shape,
            l=l,
            u=u,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h: (
                (
                    xp.full(
                        shape, 3.1267427154504446e-22, dtype=xp.float64, device=device
                    )
                )
                * (h[0])
            ),
            out,
            ...,
            shape=shape,
            h=h,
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


def exp10m1_accurate_tiny[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    a: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    b: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    c: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    a = xp.full(shape, 0, dtype=xp.int32, device=device)
    b = xp.full(shape, 145, dtype=xp.int32, device=device)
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
                    ((a) + (xp.full(shape, 1, dtype=xp.int32, device=device))) == (b),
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
            c = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, a, b: (
                    ((a) + (b)) // (xp.full(shape, 2, dtype=xp.int32, device=device))
                ),
                c,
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
                lambda shape, c, x: _utils._cast_bool(
                    xp,
                    (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (xp.full(shape, 256, dtype=xp.uint64, device=device))
                            + (
                                (xp.astype(c, xp.uint64))
                                * (xp.full(shape, 3, dtype=xp.uint64, device=device))
                            ),
                        )
                    )
                    <= (x),
                ),
                cond_0,
                ...,
                shape=shape,
                c=c,
                x=x,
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
                    xp, cond_0_0, lambda shape, c: c, a, ..., shape=shape, c=c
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
                b = _utils._apply_where_with_out(
                    xp, cond_0_0_1, lambda shape, c: c, b, ..., shape=shape, c=c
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
                        (xp.full(shape, 256, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(a, xp.uint64))
                            * (xp.full(shape, 3, dtype=xp.uint64, device=device))
                        ),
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
                                (xp.full(shape, 256, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(a, xp.uint64))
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
                                (xp.full(shape, 256, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(a, xp.uint64))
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
        h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        x2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        x2 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, x: (x) * (x), x2, ..., shape=shape, x=x
        )
        x4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        x4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x2: (x2) * (x2),
            x4,
            ...,
            shape=shape,
            x2=x2,
        )
        c15: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        c15 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: _utils.mul_add_float64(
                xp,
                xp.full(shape, 2.985187602354753e-8, dtype=xp.float64, device=device),
                x,
                xp.full(shape, 2.073455374341197e-7, dtype=xp.float64, device=device),
            ),
            c15,
            ...,
            shape=shape,
            x=x,
        )
        c13: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        c13 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: _utils.mul_add_float64(
                xp,
                xp.full(shape, 1.350862873109336e-6, dtype=xp.float64, device=device),
                x,
                xp.full(shape, 8.213412666103406e-6, dtype=xp.float64, device=device),
            ),
            c13,
            ...,
            shape=shape,
            x=x,
        )
        c15 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x2, c15: _utils.mul_add_float64(
                xp,
                xp.full(shape, 5.246316064884447e-9, dtype=xp.float64, device=device),
                x2,
                c15,
            ),
            c15,
            ...,
            shape=shape,
            x2=x2,
            c15=c15,
        )
        hi_h: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        hi_h = [h]
        lo_l: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_l = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h, lo_l, x, c13, x2, c15, x4: fast_two_sum(
                xp,
                shape,
                device,
                hi_h,
                lo_l,
                xp.full(shape, 0.0002416667255437872, dtype=xp.float64, device=device),
                (
                    (
                        (
                            xp.full(
                                shape,
                                4.637151664288097e-5,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                        * (x)
                    )
                    + ((c13) * (x2))
                )
                + ((c15) * (x4)),
            ),
            ...,
            shape=shape,
            hi_h=hi_h,
            lo_l=lo_l,
            x=x,
            c13=c13,
            x2=x2,
            c15=c15,
            x4=x4,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h: hi_h[0],
            h,
            ...,
            shape=shape,
            hi_h=hi_h,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l: lo_l[0],
            l,
            ...,
            shape=shape,
            lo_l=lo_l,
        )
        hi_h_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        hi_h_0 = [h]
        lo_l_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_l_0 = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0, lo_l_0, x, h, l: s_mul(
                xp, shape, device, hi_h_0, lo_l_0, x, h, l
            ),
            ...,
            shape=shape,
            hi_h_0=hi_h_0,
            lo_l_0=lo_l_0,
            x=x,
            h=h,
            l=l,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0: hi_h_0[0],
            h,
            ...,
            shape=shape,
            hi_h_0=hi_h_0,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0: lo_l_0[0],
            l,
            ...,
            shape=shape,
            lo_l_0=lo_l_0,
        )
        hi_h_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        hi_h_0_1 = [h]
        lo_t: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_t = [t]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1, lo_t, h: fast_two_sum(
                xp,
                shape,
                device,
                hi_h_0_1,
                lo_t,
                xp.full(shape, 0.0011544997789984341, dtype=xp.float64, device=device),
                h,
            ),
            ...,
            shape=shape,
            hi_h_0_1=hi_h_0_1,
            lo_t=lo_t,
            h=h,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1: hi_h_0_1[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1=hi_h_0_1,
        )
        t = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t: lo_t[0],
            t,
            ...,
            shape=shape,
            lo_t=lo_t,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (l) + (t),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        hi_h_0_1_2 = [h]
        lo_l_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_l_0_1 = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2, lo_l_0_1, x, h, l: s_mul(
                xp, shape, device, hi_h_0_1_2, lo_l_0_1, x, h, l
            ),
            ...,
            shape=shape,
            hi_h_0_1_2=hi_h_0_1_2,
            lo_l_0_1=lo_l_0_1,
            x=x,
            h=h,
            l=l,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2: hi_h_0_1_2[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2=hi_h_0_1_2,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1: lo_l_0_1[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1=lo_l_0_1,
        )
        hi_h_0_1_2_3: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        hi_h_0_1_2_3 = [h]
        lo_t_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_t_0 = [t]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3, lo_t_0, h: fast_two_sum(
                xp,
                shape,
                device,
                hi_h_0_1_2_3,
                lo_t_0,
                xp.full(shape, 0.005013928833775441, dtype=xp.float64, device=device),
                h,
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3=hi_h_0_1_2_3,
            lo_t_0=lo_t_0,
            h=h,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3: hi_h_0_1_2_3[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3=hi_h_0_1_2_3,
        )
        t = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0: lo_t_0[0],
            t,
            ...,
            shape=shape,
            lo_t_0=lo_t_0,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (l) + (t),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        hi_h_0_1_2_3_4 = [h]
        lo_l_0_1_2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_l_0_1_2 = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4, lo_l_0_1_2, x, h, l: s_mul(
                xp, shape, device, hi_h_0_1_2_3_4, lo_l_0_1_2, x, h, l
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4=hi_h_0_1_2_3_4,
            lo_l_0_1_2=lo_l_0_1_2,
            x=x,
            h=h,
            l=l,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4: hi_h_0_1_2_3_4[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4=hi_h_0_1_2_3_4,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2: lo_l_0_1_2[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2=lo_l_0_1_2,
        )
        hi_h_0_1_2_3_4_5: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        hi_h_0_1_2_3_4_5 = [h]
        lo_t_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_t_0_1 = [t]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5, lo_t_0_1, h: fast_two_sum(
                xp,
                shape,
                device,
                hi_h_0_1_2_3_4_5,
                lo_t_0_1,
                xp.full(shape, 0.019597694626478524, dtype=xp.float64, device=device),
                h,
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5=hi_h_0_1_2_3_4_5,
            lo_t_0_1=lo_t_0_1,
            h=h,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5: hi_h_0_1_2_3_4_5[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5=hi_h_0_1_2_3_4_5,
        )
        t = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0_1: lo_t_0_1[0],
            t,
            ...,
            shape=shape,
            lo_t_0_1=lo_t_0_1,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (
                (l)
                + (
                    (t)
                    + (
                        xp.full(
                            shape,
                            -4.457634514542615e-19,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4_5_6: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        hi_h_0_1_2_3_4_5_6 = [h]
        lo_l_0_1_2_3: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_l_0_1_2_3 = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6, lo_l_0_1_2_3, x, h, l: s_mul(
                xp, shape, device, hi_h_0_1_2_3_4_5_6, lo_l_0_1_2_3, x, h, l
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6=hi_h_0_1_2_3_4_5_6,
            lo_l_0_1_2_3=lo_l_0_1_2_3,
            x=x,
            h=h,
            l=l,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6: hi_h_0_1_2_3_4_5_6[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6=hi_h_0_1_2_3_4_5_6,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2_3: lo_l_0_1_2_3[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2_3=lo_l_0_1_2_3,
        )
        hi_h_0_1_2_3_4_5_6_7: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        hi_h_0_1_2_3_4_5_6_7 = [h]
        lo_t_0_1_2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_t_0_1_2 = [t]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7, lo_t_0_1_2, h: fast_two_sum(
                xp,
                shape,
                device,
                hi_h_0_1_2_3_4_5_6_7,
                lo_t_0_1_2,
                xp.full(shape, 0.06808936507443707, dtype=xp.float64, device=device),
                h,
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7=hi_h_0_1_2_3_4_5_6_7,
            lo_t_0_1_2=lo_t_0_1_2,
            h=h,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7: hi_h_0_1_2_3_4_5_6_7[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7=hi_h_0_1_2_3_4_5_6_7,
        )
        t = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0_1_2: lo_t_0_1_2[0],
            t,
            ...,
            shape=shape,
            lo_t_0_1_2=lo_t_0_1_2,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (
                (l)
                + (
                    (t)
                    + (
                        xp.full(
                            shape,
                            -4.174027869756555e-18,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4_5_6_7_8: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        hi_h_0_1_2_3_4_5_6_7_8 = [h]
        lo_l_0_1_2_3_4: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_l_0_1_2_3_4 = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8, lo_l_0_1_2_3_4, x, h, l: s_mul(
                xp, shape, device, hi_h_0_1_2_3_4_5_6_7_8, lo_l_0_1_2_3_4, x, h, l
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8=hi_h_0_1_2_3_4_5_6_7_8,
            lo_l_0_1_2_3_4=lo_l_0_1_2_3_4,
            x=x,
            h=h,
            l=l,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8: hi_h_0_1_2_3_4_5_6_7_8[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8=hi_h_0_1_2_3_4_5_6_7_8,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2_3_4: lo_l_0_1_2_3_4[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2_3_4=lo_l_0_1_2_3_4,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9: list[
            _utils.ShapedArray[Shape, Device, _utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9 = [h]
        lo_t_0_1_2_3: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_t_0_1_2_3 = [t]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9, lo_t_0_1_2_3, h: fast_two_sum(
                xp,
                shape,
                device,
                hi_h_0_1_2_3_4_5_6_7_8_9,
                lo_t_0_1_2_3,
                xp.full(shape, 0.2069958486968681, dtype=xp.float64, device=device),
                h,
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9=hi_h_0_1_2_3_4_5_6_7_8_9,
            lo_t_0_1_2_3=lo_t_0_1_2_3,
            h=h,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9: hi_h_0_1_2_3_4_5_6_7_8_9[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9=hi_h_0_1_2_3_4_5_6_7_8_9,
        )
        t = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0_1_2_3: lo_t_0_1_2_3[0],
            t,
            ...,
            shape=shape,
            lo_t_0_1_2_3=lo_t_0_1_2_3,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (
                (l)
                + (
                    (t)
                    + (
                        xp.full(
                            shape,
                            -4.369036863336832e-18,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10: list[
            _utils.ShapedArray[Shape, Device, _utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10 = [h]
        lo_l_0_1_2_3_4_5: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_l_0_1_2_3_4_5 = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10, lo_l_0_1_2_3_4_5, x, h, l: s_mul(
                xp,
                shape,
                device,
                hi_h_0_1_2_3_4_5_6_7_8_9_10,
                lo_l_0_1_2_3_4_5,
                x,
                h,
                l,
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10=hi_h_0_1_2_3_4_5_6_7_8_9_10,
            lo_l_0_1_2_3_4_5=lo_l_0_1_2_3_4_5,
            x=x,
            h=h,
            l=l,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10: hi_h_0_1_2_3_4_5_6_7_8_9_10[0],
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10=hi_h_0_1_2_3_4_5_6_7_8_9_10,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2_3_4_5: lo_l_0_1_2_3_4_5[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2_3_4_5=lo_l_0_1_2_3_4_5,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11: list[
            _utils.ShapedArray[Shape, Device, _utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11 = [h]
        lo_t_0_1_2_3_4: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_t_0_1_2_3_4 = [t]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11, lo_t_0_1_2_3_4, h: (
                fast_two_sum(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11,
                    lo_t_0_1_2_3_4,
                    xp.full(shape, 0.5393829291955814, dtype=xp.float64, device=device),
                    h,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11=hi_h_0_1_2_3_4_5_6_7_8_9_10_11,
            lo_t_0_1_2_3_4=lo_t_0_1_2_3_4,
            h=h,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11=hi_h_0_1_2_3_4_5_6_7_8_9_10_11,
        )
        t = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0_1_2_3_4: lo_t_0_1_2_3_4[0],
            t,
            ...,
            shape=shape,
            lo_t_0_1_2_3_4=lo_t_0_1_2_3_4,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (
                (l)
                + (
                    (t)
                    + (
                        xp.full(
                            shape,
                            1.4823412200626148e-17,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12: list[
            _utils.ShapedArray[Shape, Device, _utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12 = [h]
        lo_l_0_1_2_3_4_5_6: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_l_0_1_2_3_4_5_6 = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12, lo_l_0_1_2_3_4_5_6, x, h, l: (
                s_mul(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lo_l_0_1_2_3_4_5_6,
                    x,
                    h,
                    l,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12,
            lo_l_0_1_2_3_4_5_6=lo_l_0_1_2_3_4_5_6,
            x=x,
            h=h,
            l=l,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2_3_4_5_6: lo_l_0_1_2_3_4_5_6[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2_3_4_5_6=lo_l_0_1_2_3_4_5_6,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13: list[
            _utils.ShapedArray[Shape, Device, _utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = [h]
        lo_t_0_1_2_3_4_5: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_t_0_1_2_3_4_5 = [t]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13, lo_t_0_1_2_3_4_5, h: (
                fast_two_sum(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                    lo_t_0_1_2_3_4_5,
                    xp.full(shape, 1.171255148912267, dtype=xp.float64, device=device),
                    h,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
            lo_t_0_1_2_3_4_5=lo_t_0_1_2_3_4_5,
            h=h,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
        )
        t = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0_1_2_3_4_5: lo_t_0_1_2_3_4_5[0],
            t,
            ...,
            shape=shape,
            lo_t_0_1_2_3_4_5=lo_t_0_1_2_3_4_5,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (
                (l)
                + (
                    (t)
                    + (
                        xp.full(
                            shape,
                            6.633480942232184e-17,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: list[
            _utils.ShapedArray[Shape, Device, _utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = [h]
        lo_l_0_1_2_3_4_5_6_7: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_l_0_1_2_3_4_5_6_7 = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14, lo_l_0_1_2_3_4_5_6_7, x, h, l: (
                s_mul(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                    lo_l_0_1_2_3_4_5_6_7,
                    x,
                    h,
                    l,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
            lo_l_0_1_2_3_4_5_6_7=lo_l_0_1_2_3_4_5_6_7,
            x=x,
            h=h,
            l=l,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2_3_4_5_6_7: lo_l_0_1_2_3_4_5_6_7[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2_3_4_5_6_7=lo_l_0_1_2_3_4_5_6_7,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: list[
            _utils.ShapedArray[Shape, Device, _utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = [h]
        lo_t_0_1_2_3_4_5_6: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_t_0_1_2_3_4_5_6 = [t]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15, lo_t_0_1_2_3_4_5_6, h: (
                fast_two_sum(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                    lo_t_0_1_2_3_4_5_6,
                    xp.full(shape, 2.034678592293476, dtype=xp.float64, device=device),
                    h,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
            lo_t_0_1_2_3_4_5_6=lo_t_0_1_2_3_4_5_6,
            h=h,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
        )
        t = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0_1_2_3_4_5_6: lo_t_0_1_2_3_4_5_6[0],
            t,
            ...,
            shape=shape,
            lo_t_0_1_2_3_4_5_6=lo_t_0_1_2_3_4_5_6,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (
                (l)
                + (
                    (t)
                    + (
                        xp.full(
                            shape,
                            1.674908643488406e-16,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16: list[
            _utils.ShapedArray[Shape, Device, _utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16 = [h]
        lo_l_0_1_2_3_4_5_6_7_8: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_l_0_1_2_3_4_5_6_7_8 = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16, lo_l_0_1_2_3_4_5_6_7_8, x, h, l: (
                s_mul(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
                    lo_l_0_1_2_3_4_5_6_7_8,
                    x,
                    h,
                    l,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
            lo_l_0_1_2_3_4_5_6_7_8=lo_l_0_1_2_3_4_5_6_7_8,
            x=x,
            h=h,
            l=l,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2_3_4_5_6_7_8: lo_l_0_1_2_3_4_5_6_7_8[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2_3_4_5_6_7_8=lo_l_0_1_2_3_4_5_6_7_8,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17: list[
            _utils.ShapedArray[Shape, Device, _utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17 = [h]
        lo_t_0_1_2_3_4_5_6_7: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_t_0_1_2_3_4_5_6_7 = [t]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17, lo_t_0_1_2_3_4_5_6_7, h: (
                fast_two_sum(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
                    lo_t_0_1_2_3_4_5_6_7,
                    xp.full(shape, 2.650949055239199, dtype=xp.float64, device=device),
                    h,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
            lo_t_0_1_2_3_4_5_6_7=lo_t_0_1_2_3_4_5_6_7,
            h=h,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17,
        )
        t = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0_1_2_3_4_5_6_7: lo_t_0_1_2_3_4_5_6_7[0],
            t,
            ...,
            shape=shape,
            lo_t_0_1_2_3_4_5_6_7=lo_t_0_1_2_3_4_5_6_7,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (
                (l)
                + (
                    (t)
                    + (
                        xp.full(
                            shape,
                            -2.093588783050336e-16,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18: list[
            _utils.ShapedArray[Shape, Device, _utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18 = [h]
        lo_l_0_1_2_3_4_5_6_7_8_9: list[
            _utils.ShapedArray[Shape, Device, _utils.float64]
        ]
        lo_l_0_1_2_3_4_5_6_7_8_9 = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18, lo_l_0_1_2_3_4_5_6_7_8_9, x, h, l: (
                s_mul(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18,
                    lo_l_0_1_2_3_4_5_6_7_8_9,
                    x,
                    h,
                    l,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18,
            lo_l_0_1_2_3_4_5_6_7_8_9=lo_l_0_1_2_3_4_5_6_7_8_9,
            x=x,
            h=h,
            l=l,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2_3_4_5_6_7_8_9: lo_l_0_1_2_3_4_5_6_7_8_9[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2_3_4_5_6_7_8_9=lo_l_0_1_2_3_4_5_6_7_8_9,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19: list[
            _utils.ShapedArray[Shape, Device, _utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19 = [h]
        lo_t_0_1_2_3_4_5_6_7_8: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_t_0_1_2_3_4_5_6_7_8 = [t]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19, lo_t_0_1_2_3_4_5_6_7_8, h: (
                fast_two_sum(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19,
                    lo_t_0_1_2_3_4_5_6_7_8,
                    xp.full(shape, 2.302585092994046, dtype=xp.float64, device=device),
                    h,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19,
            lo_t_0_1_2_3_4_5_6_7_8=lo_t_0_1_2_3_4_5_6_7_8,
            h=h,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19,
        )
        t = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_t_0_1_2_3_4_5_6_7_8: lo_t_0_1_2_3_4_5_6_7_8[0],
            t,
            ...,
            shape=shape,
            lo_t_0_1_2_3_4_5_6_7_8=lo_t_0_1_2_3_4_5_6_7_8,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, t: (
                (l)
                + (
                    (t)
                    + (
                        xp.full(
                            shape,
                            -2.1707562233822494e-16,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                )
            ),
            l,
            ...,
            shape=shape,
            l=l,
            t=t,
        )
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20: list[
            _utils.ShapedArray[Shape, Device, _utils.float64]
        ]
        hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20 = [h]
        lo_l_0_1_2_3_4_5_6_7_8_9_10: list[
            _utils.ShapedArray[Shape, Device, _utils.float64]
        ]
        lo_l_0_1_2_3_4_5_6_7_8_9_10 = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20, lo_l_0_1_2_3_4_5_6_7_8_9_10, x, h, l: (
                s_mul(
                    xp,
                    shape,
                    device,
                    hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20,
                    lo_l_0_1_2_3_4_5_6_7_8_9_10,
                    x,
                    h,
                    l,
                )
            ),
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20,
            lo_l_0_1_2_3_4_5_6_7_8_9_10=lo_l_0_1_2_3_4_5_6_7_8_9_10,
            x=x,
            h=h,
            l=l,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20: (
                hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20[0]
            ),
            h,
            ...,
            shape=shape,
            hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20=hi_h_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15_16_17_18_19_20,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l_0_1_2_3_4_5_6_7_8_9_10: lo_l_0_1_2_3_4_5_6_7_8_9_10[0],
            l,
            ...,
            shape=shape,
            lo_l_0_1_2_3_4_5_6_7_8_9_10=lo_l_0_1_2_3_4_5_6_7_8_9_10,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l: (h) + (l),
            out,
            ...,
            shape=shape,
            h=h,
            l=l,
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


def exp10m1_accurate[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = x
    ux: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ux = _utils._view_float64_as_uint64(xp, t)
    ax: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ax = (ux) & (xp.full(shape, 9223372036854775807, dtype=xp.uint64, device=device))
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
                <= (
                    xp.full(shape, 4589168020290535424, dtype=xp.uint64, device=device)
                ),
            ),
            cond,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond):
            impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: exp10m1_accurate_tiny(xp, shape, device, x),
                impure,
                ...,
                shape=shape,
                x=x,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, impure: impure,
                out,
                ...,
                shape=shape,
                impure=impure,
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
        a: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        b: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        c: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        a = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
            a,
            ...,
            shape=shape,
        )
        b = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 81, dtype=xp.int32, device=device),
            b,
            ...,
            shape=shape,
        )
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
                cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, a, b: _utils._cast_bool(
                        xp,
                        ((a) + (xp.full(shape, 1, dtype=xp.int32, device=device)))
                        == (b),
                    ),
                    cond_0,
                    ...,
                    shape=shape,
                    a=a,
                    b=b,
                )
                if xp.any(cond_0):
                    r_break = _utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_break,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_break):
                        break

                    cond_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0,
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
                c = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, a, b: (
                        ((a) + (b))
                        // (xp.full(shape, 2, dtype=xp.int32, device=device))
                    ),
                    c,
                    ...,
                    shape=shape,
                    a=a,
                    b=b,
                )
                cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, c, x: _utils._cast_bool(
                        xp,
                        (
                            _utils._index_array(
                                xp,
                                _utils.Constant.eval(xp, device, clut),
                                (xp.full(shape, 691, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(c, xp.uint64))
                                    * (
                                        xp.full(
                                            shape, 3, dtype=xp.uint64, device=device
                                        )
                                    )
                                ),
                            )
                        )
                        <= (x),
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    c=c,
                    x=x,
                )
                cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak,
                    lambda shape, cond_0_1: cond_0_1,
                    cond_0_0,
                    ...,
                    shape=shape,
                    cond_0_1=cond_0_1,
                )
                if xp.any(cond_0_0):
                    a = _utils._apply_where_with_out(
                        xp, cond_0_0, lambda shape, c: c, a, ..., shape=shape, c=c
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
                    lambda shape, cond_0_1: ~(cond_0_1),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                    cond_0_1=cond_0_1,
                )
                if xp.any(cond_0_0_1):
                    b = _utils._apply_where_with_out(
                        xp, cond_0_0_1, lambda shape, c: c, b, ..., shape=shape, c=c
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

        cond_noreturn = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x, a: _utils._cast_bool(
                xp,
                (x)
                == (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 691, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(a, xp.uint64))
                            * (xp.full(shape, 3, dtype=xp.uint64, device=device))
                        ),
                    )
                ),
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            x=x,
            a=a,
        )
        if xp.any(cond_0_1_2):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, a: (
                    (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut),
                            (
                                (xp.full(shape, 691, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(a, xp.uint64))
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
                                (xp.full(shape, 691, dtype=xp.uint64, device=device))
                                + (
                                    (xp.astype(a, xp.uint64))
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
                ),
                out,
                ...,
                shape=shape,
                a=a,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2,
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
        h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        hi_h: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        hi_h = [h]
        lo_l: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_l = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h, lo_l, x: exp_2(xp, shape, device, hi_h, lo_l, x),
            ...,
            shape=shape,
            hi_h=hi_h,
            lo_l=lo_l,
            x=x,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h: hi_h[0],
            h,
            ...,
            shape=shape,
            hi_h=hi_h,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_l: lo_l[0],
            l,
            ...,
            shape=shape,
            lo_l=lo_l,
        )
        u: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: _utils._cast_bool(
                xp, (x) >= (xp.full(shape, 0.0, dtype=xp.float64, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            x=x,
        )
        cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3: cond_0_1_2_3,
            cond_0_0_1_2,
            ...,
            shape=shape,
            cond_0_1_2_3=cond_0_1_2_3,
        )
        if xp.any(cond_0_0_1_2):
            hi_h_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            hi_h_0 = [h]
            lo_u: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            lo_u = [u]
            _utils._apply_where_unit_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, hi_h_0, lo_u, h: fast_two_sum(
                    xp,
                    shape,
                    device,
                    hi_h_0,
                    lo_u,
                    h,
                    xp.full(shape, -1.0, dtype=xp.float64, device=device),
                ),
                ...,
                shape=shape,
                hi_h_0=hi_h_0,
                lo_u=lo_u,
                h=h,
            )
            h = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, hi_h_0: hi_h_0[0],
                h,
                ...,
                shape=shape,
                hi_h_0=hi_h_0,
            )
            u = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2,
                lambda shape, lo_u: lo_u[0],
                u,
                ...,
                shape=shape,
                lo_u=lo_u,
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
        cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3: ~(cond_0_1_2_3),
            cond_0_0_1_2_3,
            ...,
            shape=shape,
            cond_0_1_2_3=cond_0_1_2_3,
        )
        if xp.any(cond_0_0_1_2_3):
            hi_h_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            hi_h_0_1 = [h]
            lo_u_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
            lo_u_0 = [u]
            _utils._apply_where_unit_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, hi_h_0_1, lo_u_0, h: fast_two_sum(
                    xp,
                    shape,
                    device,
                    hi_h_0_1,
                    lo_u_0,
                    xp.full(shape, -1.0, dtype=xp.float64, device=device),
                    h,
                ),
                ...,
                shape=shape,
                hi_h_0_1=hi_h_0_1,
                lo_u_0=lo_u_0,
                h=h,
            )
            h = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, hi_h_0_1: hi_h_0_1[0],
                h,
                ...,
                shape=shape,
                hi_h_0_1=hi_h_0_1,
            )
            u = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3,
                lambda shape, lo_u_0: lo_u_0[0],
                u,
                ...,
                shape=shape,
                lo_u_0=lo_u_0,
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
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, u: (l) + (u),
            l,
            ...,
            shape=shape,
            l=l,
            u=u,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l: (h) + (l),
            out,
            ...,
            shape=shape,
            h=h,
            l=l,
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


def exp10m1[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    """Correctly-rounded exp10m1 function for binary64 value."""
    xp = _utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = exp10m1_impl(xp, shape, device, x)
    return out


def exp10m1_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = x
    ux: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ux = _utils._view_float64_as_uint64(xp, t)
    ax: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ax = (ux) & (xp.full(shape, 9223372036854775807, dtype=xp.uint64, device=device))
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
            lambda shape, ux: _utils._cast_bool(
                xp,
                (ux)
                >= (
                    xp.full(shape, 13848640804731916016, dtype=xp.uint64, device=device)
                ),
            ),
            cond,
            ...,
            shape=shape,
            ux=ux,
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
                lambda shape, ux: _utils._cast_bool(
                    xp,
                    ((ux) >> (xp.full(shape, 52, dtype=xp.uint64, device=device)))
                    == (xp.full(shape, 4095, dtype=xp.uint64, device=device)),
                ),
                cond_0_1,
                ...,
                shape=shape,
                ux=ux,
            )
            if xp.any(cond_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ux, x: xp.where(
                        _utils._cast_bool(
                            xp,
                            (ux)
                            > (
                                xp.full(
                                    shape,
                                    18442240474082181120,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        (x) + (x),
                        xp.full(shape, -1.0, dtype=xp.float64, device=device),
                    ),
                    out,
                    ...,
                    shape=shape,
                    ux=ux,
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
            out = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, -1.0, dtype=xp.float64, device=device),
                out,
                ...,
                shape=shape,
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
            cond_0_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax)
                    > (
                        xp.full(
                            shape, 4644130490496809470, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_0,
                ...,
                shape=shape,
                ax=ax,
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
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, ux: _utils._cast_bool(
                        xp,
                        ((ux) >> (xp.full(shape, 52, dtype=xp.uint64, device=device)))
                        == (xp.full(shape, 2047, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    ux=ux,
                )
                if xp.any(cond_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, x: (x) + (x),
                        out,
                        ...,
                        shape=shape,
                        x=x,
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
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x: (
                        (
                            xp.full(
                                shape,
                                1.7976931348623157e308,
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
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, ax: _utils._cast_bool(
                        xp,
                        (ax)
                        <= (
                            xp.full(
                                shape,
                                4363988038922010624,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                if xp.any(cond_0_1_2_0):
                    h: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                        shape, dtype=xp.float64, device=device
                    )
                    cond_0_1_2_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_0_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, ax: _utils._cast_bool(
                            xp,
                            (ax)
                            <= (
                                xp.full(
                                    shape,
                                    4138808057553485824,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        cond_0_1_2_0_0,
                        ...,
                        shape=shape,
                        ax=ax,
                    )
                    cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, cond_0_1_2_0_0: cond_0_1_2_0_0,
                        cond_0_1_2_3,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                    )
                    if xp.any(cond_0_1_2_3):
                        cond_0_1_2_3_4: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, x: _utils._cast_bool(
                                xp,
                                (x)
                                == (
                                    xp.full(shape, 0.0, dtype=xp.float64, device=device)
                                ),
                            ),
                            cond_0_1_2_3_4,
                            ...,
                            shape=shape,
                            x=x,
                        )
                        if xp.any(cond_0_1_2_3_4):
                            out = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4,
                                lambda shape, x: x,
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

                        cond_0_1_2_3 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_0: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, x: _utils._cast_bool(
                                xp,
                                (xp.abs(x))
                                == (
                                    xp.full(
                                        shape,
                                        7.3215621538231e-310,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2_3_4_0,
                            ...,
                            shape=shape,
                            x=x,
                        )
                        if xp.any(cond_0_1_2_3_4_0):
                            out = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0,
                                lambda shape, x: _utils.mul_add_float64(
                                    xp,
                                    -(
                                        xp.copysign(
                                            xp.full(
                                                shape,
                                                2.223301415195401e-162,
                                                dtype=xp.float64,
                                                device=device,
                                            ),
                                            x,
                                        )
                                    ),
                                    xp.full(
                                        shape,
                                        1.1113793747425387e-162,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.copysign(
                                        xp.full(
                                            shape,
                                            1.685851987282245e-309,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        x,
                                    ),
                                ),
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

                        cond_0_1_2_3 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_0_1: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0_1 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, x: _utils._cast_bool(
                                xp,
                                (xp.abs(x))
                                == (
                                    xp.full(
                                        shape,
                                        1.70836450255872e-309,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                ),
                            ),
                            cond_0_1_2_3_4_0_1,
                            ...,
                            shape=shape,
                            x=x,
                        )
                        if xp.any(cond_0_1_2_3_4_0_1):
                            out = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1,
                                lambda shape, x: _utils.mul_add_float64(
                                    xp,
                                    xp.copysign(
                                        xp.full(
                                            shape,
                                            2.222216083774754e-162,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        x,
                                    ),
                                    xp.full(
                                        shape,
                                        1.1113793747425387e-162,
                                        dtype=xp.float64,
                                        device=device,
                                    ),
                                    xp.copysign(
                                        xp.full(
                                            shape,
                                            3.933654636991897e-309,
                                            dtype=xp.float64,
                                            device=device,
                                        ),
                                        x,
                                    ),
                                ),
                                out,
                                ...,
                                shape=shape,
                                x=x,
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

                        cond_0_1_2_3 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        sx: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                            xp.zeros(shape, dtype=xp.float64, device=device)
                        )
                        sx = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, x: (
                                (x)
                                * (
                                    xp.full(
                                        shape,
                                        8.112963841460668e31,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            ),
                            sx,
                            ...,
                            shape=shape,
                            x=x,
                        )
                        hi_h: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                        hi_h = [h]
                        lo_l: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                        lo_l = [l]
                        _utils._apply_where_unit_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, hi_h, lo_l, sx: a_mul(
                                xp,
                                shape,
                                device,
                                hi_h,
                                lo_l,
                                xp.full(
                                    shape,
                                    2.302585092994046,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                sx,
                            ),
                            ...,
                            shape=shape,
                            hi_h=hi_h,
                            lo_l=lo_l,
                            sx=sx,
                        )
                        h = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, hi_h: hi_h[0],
                            h,
                            ...,
                            shape=shape,
                            hi_h=hi_h,
                        )
                        l = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, lo_l: lo_l[0],
                            l,
                            ...,
                            shape=shape,
                            lo_l=lo_l,
                        )
                        l = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, sx, l: _utils.mul_add_float64(
                                xp,
                                xp.full(
                                    shape,
                                    -2.1707562233822494e-16,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                sx,
                                l,
                            ),
                            l,
                            ...,
                            shape=shape,
                            sx=sx,
                            l=l,
                        )
                        h2: _utils.ShapedArray[Shape, Device, _utils.float64] = (
                            xp.zeros(shape, dtype=xp.float64, device=device)
                        )
                        h2 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, h, l: (h) + (l),
                            h2,
                            ...,
                            shape=shape,
                            h=h,
                            l=l,
                        )
                        h2 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, h2: (
                                (h2)
                                * (
                                    xp.full(
                                        shape,
                                        1.232595164407831e-32,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                            ),
                            h2,
                            ...,
                            shape=shape,
                            h2=h2,
                        )
                        h = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, h2, h: _utils.mul_add_float64(
                                xp,
                                -(h2),
                                xp.full(
                                    shape,
                                    8.112963841460668e31,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                h,
                            ),
                            h,
                            ...,
                            shape=shape,
                            h2=h2,
                            h=h,
                        )
                        h = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, h, l: (h) + (l),
                            h,
                            ...,
                            shape=shape,
                            h=h,
                            l=l,
                        )
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3,
                            lambda shape, h, h2: _utils.mul_add_float64(
                                xp,
                                h,
                                xp.full(
                                    shape,
                                    1.232595164407831e-32,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                h2,
                            ),
                            out,
                            ...,
                            shape=shape,
                            h=h,
                            h2=h2,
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

                    cond_0_1_2_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, cond_0_1_2_0_0: ~(cond_0_1_2_0_0),
                        cond_0_1_2_3_0,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_0=cond_0_1_2_0_0,
                    )
                    if xp.any(cond_0_1_2_3_0):
                        a: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                            shape, dtype=xp.int32, device=device
                        )
                        b: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                            shape, dtype=xp.int32, device=device
                        )
                        c: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                            shape, dtype=xp.int32, device=device
                        )
                        a = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, 0, dtype=xp.int32, device=device
                            ),
                            a,
                            ...,
                            shape=shape,
                        )
                        b = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, 74, dtype=xp.int32, device=device
                            ),
                            b,
                            ...,
                            shape=shape,
                        )
                        r_break: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                            xp.ones(shape, dtype=xp.bool, device=device)
                        )
                        r_break = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            r_break,
                            ...,
                            shape=shape,
                        )
                        cond_nobreak: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                            xp.zeros(shape, dtype=xp.bool, device=device)
                        )
                        cond_nobreak = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            cond_nobreak,
                            ...,
                            shape=shape,
                        )
                        while True:
                            if xp.any(cond_nobreak):
                                cond_0_1_2_3_4_0_1_2: _utils.ShapedArray[
                                    Shape, Device, _utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_3_4_0_1_2 = _utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak,
                                    lambda shape, a, b: _utils._cast_bool(
                                        xp,
                                        (
                                            (a)
                                            + (
                                                xp.full(
                                                    shape,
                                                    1,
                                                    dtype=xp.int32,
                                                    device=device,
                                                )
                                            )
                                        )
                                        == (b),
                                    ),
                                    cond_0_1_2_3_4_0_1_2,
                                    ...,
                                    shape=shape,
                                    a=a,
                                    b=b,
                                )
                                if xp.any(cond_0_1_2_3_4_0_1_2):
                                    r_break = _utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_0_1_2,
                                        lambda shape: xp.full(
                                            shape, True, dtype=xp.bool, device=device
                                        ),
                                        r_break,
                                        ...,
                                        shape=shape,
                                    )
                                    if xp.all(r_break):
                                        break

                                    cond_0_1_2_3_4_0_1_2 = _utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_0_1_2,
                                        lambda shape: xp.full(
                                            shape, False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_2_3_4_0_1_2,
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
                                c = _utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak,
                                    lambda shape, a, b: (
                                        ((a) + (b))
                                        // (
                                            xp.full(
                                                shape, 2, dtype=xp.int32, device=device
                                            )
                                        )
                                    ),
                                    c,
                                    ...,
                                    shape=shape,
                                    a=a,
                                    b=b,
                                )
                                cond_0_1_2_3_0_0: _utils.ShapedArray[
                                    Shape, Device, _utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_3_0_0 = _utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak,
                                    lambda shape, c, x: _utils._cast_bool(
                                        xp,
                                        (
                                            _utils._index_array(
                                                xp,
                                                _utils.Constant.eval(xp, device, clut),
                                                (
                                                    xp.full(
                                                        shape,
                                                        934,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (xp.astype(c, xp.uint64))
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            3,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    )
                                                ),
                                            )
                                        )
                                        <= (x),
                                    ),
                                    cond_0_1_2_3_0_0,
                                    ...,
                                    shape=shape,
                                    c=c,
                                    x=x,
                                )
                                cond_0_1_2_3_4_0_1_2_3: _utils.ShapedArray[
                                    Shape, Device, _utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_3_4_0_1_2_3 = _utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak,
                                    lambda shape, cond_0_1_2_3_0_0: cond_0_1_2_3_0_0,
                                    cond_0_1_2_3_4_0_1_2_3,
                                    ...,
                                    shape=shape,
                                    cond_0_1_2_3_0_0=cond_0_1_2_3_0_0,
                                )
                                if xp.any(cond_0_1_2_3_4_0_1_2_3):
                                    a = _utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_0_1_2_3,
                                        lambda shape, c: c,
                                        a,
                                        ...,
                                        shape=shape,
                                        c=c,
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
                                cond_0_1_2_3_4_0_1_2_3_4: _utils.ShapedArray[
                                    Shape, Device, _utils.bool
                                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                                cond_0_1_2_3_4_0_1_2_3_4 = _utils._apply_where_with_out(
                                    xp,
                                    cond_nobreak,
                                    lambda shape, cond_0_1_2_3_0_0: ~(cond_0_1_2_3_0_0),
                                    cond_0_1_2_3_4_0_1_2_3_4,
                                    ...,
                                    shape=shape,
                                    cond_0_1_2_3_0_0=cond_0_1_2_3_0_0,
                                )
                                if xp.any(cond_0_1_2_3_4_0_1_2_3_4):
                                    b = _utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_2_3_4_0_1_2_3_4,
                                        lambda shape, c: c,
                                        b,
                                        ...,
                                        shape=shape,
                                        c=c,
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

                        cond_0_1_2_3_0 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, r_return: ~(r_return),
                            cond_0_1_2_3_0,
                            ...,
                            shape=shape,
                            r_return=r_return,
                        )
                        cond_0_1_2_3_4_0_1_2_3_4_5: _utils.ShapedArray[
                            Shape, Device, _utils.bool
                        ] = xp.zeros(shape, dtype=xp.bool, device=device)
                        cond_0_1_2_3_4_0_1_2_3_4_5 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, x, a: _utils._cast_bool(
                                xp,
                                (x)
                                == (
                                    _utils._index_array(
                                        xp,
                                        _utils.Constant.eval(xp, device, clut),
                                        (
                                            xp.full(
                                                shape,
                                                934,
                                                dtype=xp.uint64,
                                                device=device,
                                            )
                                        )
                                        + (
                                            (xp.astype(a, xp.uint64))
                                            * (
                                                xp.full(
                                                    shape,
                                                    3,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            )
                                        ),
                                    )
                                ),
                            ),
                            cond_0_1_2_3_4_0_1_2_3_4_5,
                            ...,
                            shape=shape,
                            x=x,
                            a=a,
                        )
                        if xp.any(cond_0_1_2_3_4_0_1_2_3_4_5):
                            out = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2_3_4_5,
                                lambda shape, a: (
                                    (
                                        _utils._index_array(
                                            xp,
                                            _utils.Constant.eval(xp, device, clut),
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        934,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (xp.astype(a, xp.uint64))
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            3,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                            + (
                                                xp.full(
                                                    shape,
                                                    1,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    )
                                    + (
                                        _utils._index_array(
                                            xp,
                                            _utils.Constant.eval(xp, device, clut),
                                            (
                                                (
                                                    xp.full(
                                                        shape,
                                                        934,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                )
                                                + (
                                                    (xp.astype(a, xp.uint64))
                                                    * (
                                                        xp.full(
                                                            shape,
                                                            3,
                                                            dtype=xp.uint64,
                                                            device=device,
                                                        )
                                                    )
                                                )
                                            )
                                            + (
                                                xp.full(
                                                    shape,
                                                    2,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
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
                                cond_0_1_2_3_4_0_1_2_3_4_5,
                                lambda shape: xp.full(
                                    shape, True, dtype=xp.bool, device=device
                                ),
                                r_return,
                                ...,
                                shape=shape,
                            )
                            if xp.all(r_return):
                                return out

                            cond_0_1_2_3_4_0_1_2_3_4_5 = _utils._apply_where_with_out(
                                xp,
                                cond_0_1_2_3_4_0_1_2_3_4_5,
                                lambda shape: xp.full(
                                    shape, False, dtype=xp.bool, device=device
                                ),
                                cond_0_1_2_3_4_0_1_2_3_4_5,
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
                        hi_h_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                        hi_h_0 = [h]
                        lo_l_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
                        lo_l_0 = [l]
                        _utils._apply_where_unit_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, hi_h_0, lo_l_0, x: a_mul(
                                xp,
                                shape,
                                device,
                                hi_h_0,
                                lo_l_0,
                                xp.full(
                                    shape,
                                    2.302585092994046,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                x,
                            ),
                            ...,
                            shape=shape,
                            hi_h_0=hi_h_0,
                            lo_l_0=lo_l_0,
                            x=x,
                        )
                        h = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, hi_h_0: hi_h_0[0],
                            h,
                            ...,
                            shape=shape,
                            hi_h_0=hi_h_0,
                        )
                        l = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, lo_l_0: lo_l_0[0],
                            l,
                            ...,
                            shape=shape,
                            lo_l_0=lo_l_0,
                        )
                        l = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, x, l: _utils.mul_add_float64(
                                xp,
                                xp.full(
                                    shape,
                                    -2.1707562233822494e-16,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                x,
                                l,
                            ),
                            l,
                            ...,
                            shape=shape,
                            x=x,
                            l=l,
                        )
                        l = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, x, l: _utils.mul_add_float64(
                                xp,
                                (
                                    xp.full(
                                        shape,
                                        2.650949055239199,
                                        dtype=xp.float64,
                                        device=device,
                                    )
                                )
                                * (x),
                                x,
                                l,
                            ),
                            l,
                            ...,
                            shape=shape,
                            x=x,
                            l=l,
                        )
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape, h, l: (h) + (l),
                            out,
                            ...,
                            shape=shape,
                            h=h,
                            l=l,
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

                    cond_0_1_2_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_2_0,
                        ...,
                        shape=shape,
                        r_return=r_return,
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

            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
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
        cond_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ux: _utils._cast_bool(
                xp,
                ((ux) << (xp.full(shape, 15, dtype=xp.uint64, device=device)))
                == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
            ),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            ux=ux,
        )
        if xp.any(cond_0_1_2_3_4_5):
            i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            i = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, x: xp.astype(xp.floor(x), xp.int32),
                i,
                ...,
                shape=shape,
                x=x,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, x, i: (
                    (
                        (_utils._cast_bool(xp, (x) == (xp.astype(i, xp.float64))))
                        & (
                            _utils._cast_bool(
                                xp,
                                (xp.full(shape, 1, dtype=xp.int32, device=device))
                                <= (i),
                            )
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (i) <= (xp.full(shape, 15, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                x=x,
                i=i,
            )
            if xp.any(cond_0_0_1):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, i: _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 1156, dtype=xp.uint64, device=device))
                        + (xp.astype(i, xp.uint64)),
                    ),
                    out,
                    ...,
                    shape=shape,
                    i=i,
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

            cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5,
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
        err: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        l_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        h_h: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        h_h = [h_0]
        l_l: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        l_l = [l_0]
        impure = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h_h, l_l, x, ax: exp10m1_fast(
                xp,
                shape,
                device,
                h_h,
                l_l,
                x,
                xp.astype(
                    _utils._cast_bool(
                        xp,
                        (ax)
                        <= (
                            xp.full(
                                shape,
                                4589168020290535424,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    xp.int32,
                ),
            ),
            impure,
            ...,
            shape=shape,
            h_h=h_h,
            l_l=l_l,
            x=x,
            ax=ax,
        )
        h_0 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, h_h: h_h[0], h_0, ..., shape=shape, h_h=h_h
        )
        l_0 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, l_l: l_l[0], l_0, ..., shape=shape, l_l=l_l
        )
        err = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure: impure,
            err,
            ...,
            shape=shape,
            impure=impure,
        )
        left: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        left = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h_0, l_0, err: (h_0) + ((l_0) - (err)),
            left,
            ...,
            shape=shape,
            h_0=h_0,
            l_0=l_0,
            err=err,
        )
        right: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        right = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h_0, l_0, err: (h_0) + ((l_0) + (err)),
            right,
            ...,
            shape=shape,
            h_0=h_0,
            l_0=l_0,
            err=err,
        )
        cond_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, left, right: _utils._cast_bool(xp, (left) == (right)),
            cond_0_1_2_3_4_5_6,
            ...,
            shape=shape,
            left=left,
            right=right,
        )
        if xp.any(cond_0_1_2_3_4_5_6):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape, left: left,
                out,
                ...,
                shape=shape,
                left=left,
            )
            r_return = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3_4_5_6,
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
        impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: exp10m1_accurate(xp, shape, device, x),
            impure_0,
            ...,
            shape=shape,
            x=x,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0: impure_0,
            out,
            ...,
            shape=shape,
            impure_0=impure_0,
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
