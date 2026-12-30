# Correctly-rounded arc cosine of binary64 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/ac1993d82a2f83eadc045cb587fa8428c9ebaa16/src/binary64/acos/acos.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["acos"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[344]], utils.float64]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, -6.79610372051828e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.049067674327418015, dtype=xp.float64, device=device),
                xp.full(shape, -1.634582362244256e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.0980171403295606, dtype=xp.float64, device=device),
                xp.full(shape, 3.726947147046568e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.14673047445536175, dtype=xp.float64, device=device),
                xp.full(shape, -7.991079068461731e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.19509032201612828, dtype=xp.float64, device=device),
                xp.full(shape, -8.751431529719663e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.2429801799032639, dtype=xp.float64, device=device),
                xp.full(shape, -1.892797870777425e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.2902846772544624, dtype=xp.float64, device=device),
                xp.full(shape, -4.200094003347509e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.33688985339222005, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0050772696461588e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.3826834323650898, dtype=xp.float64, device=device),
                xp.full(shape, 9.411189816295473e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.4275550934302821, dtype=xp.float64, device=device),
                xp.full(shape, 6.516678136069013e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.47139673682599764, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.5712707523615624e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.5141027441932218, dtype=xp.float64, device=device),
                xp.full(shape, 4.709410940561677e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5555702330196022, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3438641936579467e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.5956993044924334, dtype=xp.float64, device=device),
                xp.full(shape, 1.0420901929280035e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6343932841636455, dtype=xp.float64, device=device),
                xp.full(shape, -4.048903774929669e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6715589548470184, dtype=xp.float64, device=device),
                xp.full(shape, -4.833646656726457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7071067811865476, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4708616952297345e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.7409511253549591, dtype=xp.float64, device=device),
                xp.full(shape, -3.256590703364977e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.773010453362737, dtype=xp.float64, device=device),
                xp.full(shape, -3.306060980481491e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8032075314806449, dtype=xp.float64, device=device),
                xp.full(shape, 1.4073856984728024e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.8314696123025452, dtype=xp.float64, device=device),
                xp.full(shape, -4.818344793633662e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8577286100002721, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9843248405890562e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.881921264348355, dtype=xp.float64, device=device),
                xp.full(shape, -6.609754468748431e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9039892931234433, dtype=xp.float64, device=device),
                xp.full(shape, 1.7645047084336677e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9238795325112867, dtype=xp.float64, device=device),
                xp.full(shape, -2.789637954769834e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9415440651830208, dtype=xp.float64, device=device),
                xp.full(shape, 4.05538698618757e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9569403357322088, dtype=xp.float64, device=device),
                xp.full(shape, 1.8365300348428844e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.970031253194544, dtype=xp.float64, device=device),
                xp.full(shape, 1.8546939997825006e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9807852804032304, dtype=xp.float64, device=device),
                xp.full(shape, -4.098730993704711e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.989176509964781, dtype=xp.float64, device=device),
                xp.full(shape, -4.248691367830441e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9951847266721969, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2291693337075465e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9987954562051724, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, -6.116918166452386e-33, dtype=xp.float64, device=device),
                xp.full(shape, 0.16666666666666666, dtype=xp.float64, device=device),
                xp.full(shape, 9.251858539842912e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.075, dtype=xp.float64, device=device),
                xp.full(shape, 2.7755122382264164e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.044642857142857144, dtype=xp.float64, device=device),
                xp.full(shape, -3.892844186564838e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.030381944444440517, dtype=xp.float64, device=device),
                xp.full(shape, 1.4675605165000499e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 3.141592653589793, dtype=xp.float64, device=device),
                xp.full(shape, 1.2246467991473532e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.16666666666666666, dtype=xp.float64, device=device),
                xp.full(shape, 0.07500000000000245, dtype=xp.float64, device=device),
                xp.full(shape, 0.04464285713908024, dtype=xp.float64, device=device),
                xp.full(shape, 0.030381947204790895, dtype=xp.float64, device=device),
                xp.full(shape, 0.022371123953315995, dtype=xp.float64, device=device),
                xp.full(shape, 0.017545030634765875, dtype=xp.float64, device=device),
                xp.full(shape, 1.001306682371262, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0272312753221834e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.16784677438667686, dtype=xp.float64, device=device),
                xp.full(shape, 0.07605755082168193, dtype=xp.float64, device=device),
                xp.full(shape, 0.04560611511468846, dtype=xp.float64, device=device),
                xp.full(shape, 0.03127197994665597, dtype=xp.float64, device=device),
                xp.full(shape, 0.023204175080719345, dtype=xp.float64, device=device),
                xp.full(shape, 0.01813702727720864, dtype=xp.float64, device=device),
                xp.full(shape, 1.0026226493445232, dtype=xp.float64, device=device),
                xp.full(shape, 1.0324808391048493e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.16904358442931514, dtype=xp.float64, device=device),
                xp.full(shape, 0.07713800795263458, dtype=xp.float64, device=device),
                xp.full(shape, 0.04659770185494099, dtype=xp.float64, device=device),
                xp.full(shape, 0.032195230967127425, dtype=xp.float64, device=device),
                xp.full(shape, 0.02407353478002872, dtype=xp.float64, device=device),
                xp.full(shape, 0.018962819849856524, dtype=xp.float64, device=device),
                xp.full(shape, 1.0039480328184027, dtype=xp.float64, device=device),
                xp.full(shape, -4.880658832674078e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.17025745995687916, dtype=xp.float64, device=device),
                xp.full(shape, 0.07824204769439795, dtype=xp.float64, device=device),
                xp.full(shape, 0.04761867877111798, dtype=xp.float64, device=device),
                xp.full(shape, 0.033153209921377505, dtype=xp.float64, device=device),
                xp.full(shape, 0.02498263659298405, dtype=xp.float64, device=device),
                xp.full(shape, 0.019833136635432416, dtype=xp.float64, device=device),
                xp.full(shape, 1.0052829675705146, dtype=xp.float64, device=device),
                xp.full(shape, -5.363981194877168e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1714887748961512, dtype=xp.float64, device=device),
                xp.full(shape, 0.07937037178898688, dtype=xp.float64, device=device),
                xp.full(shape, 0.04867015579810387, dtype=xp.float64, device=device),
                xp.full(shape, 0.03414751078016791, dtype=xp.float64, device=device),
                xp.full(shape, 0.025933632038683794, dtype=xp.float64, device=device),
                xp.full(shape, 0.02075075895904277, dtype=xp.float64, device=device),
                xp.full(shape, 1.0066275913431422, dtype=xp.float64, device=device),
                xp.full(shape, 2.5043560802184795e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.1727379143449484, dtype=xp.float64, device=device),
                xp.full(shape, 0.08052370858666096, dtype=xp.float64, device=device),
                xp.full(shape, 0.049753294022480216, dtype=xp.float64, device=device),
                xp.full(shape, 0.03517981415984476, dtype=xp.float64, device=device),
                xp.full(shape, 0.026928807591782303, dtype=xp.float64, device=device),
                xp.full(shape, 0.02171866611847143, dtype=xp.float64, device=device),
                xp.full(shape, 1.0079820449321606, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.1752227787916015e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.17400527499741067, dtype=xp.float64, device=device),
                xp.full(shape, 0.08170281427717771, dtype=xp.float64, device=device),
                xp.full(shape, 0.050869308474490754, dtype=xp.float64, device=device),
                xp.full(shape, 0.03625189277972148, dtype=xp.float64, device=device),
                xp.full(shape, 0.02797059432865489, dtype=xp.float64, device=device),
                xp.full(shape, 0.02274005123199257, dtype=xp.float64, device=device),
                xp.full(shape, 1.009346472279358, dtype=xp.float64, device=device),
                xp.full(shape, -7.629540267778587e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.17529126558904862, dtype=xp.float64, device=device),
                xp.full(shape, 0.08290847418852791, dtype=xp.float64, device=device),
                xp.full(shape, 0.05201947109659118, dtype=xp.float64, device=device),
                xp.full(shape, 0.03736561731116814, dtype=xp.float64, device=device),
                xp.full(shape, 0.02906157834900464, dtype=xp.float64, device=device),
                xp.full(shape, 0.02381833849793686, dtype=xp.float64, device=device),
                xp.full(shape, 1.0107210205683146, dtype=xp.float64, device=device),
                xp.full(shape, 2.633607878967623e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.17659630736263912, dtype=xp.float64, device=device),
                xp.full(shape, 0.08414150415743897, dtype=xp.float64, device=device),
                xp.full(shape, 0.053205113901311565, dtype=xp.float64, device=device),
                xp.full(shape, 0.03852296265002882, dtype=xp.float64, device=device),
                xp.full(shape, 0.030204512042283655, dtype=xp.float64, device=device),
                xp.full(shape, 0.024957202004750934, dtype=xp.float64, device=device),
                xp.full(shape, 1.012105840324008, dtype=xp.float64, device=device),
                xp.full(shape, -7.582727232984953e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1779208345561254, dtype=xp.float64, device=device),
                xp.full(shape, 0.08540275197624252, dtype=xp.float64, device=device),
                xp.full(shape, 0.054427632332191146, dtype=xp.float64, device=device),
                xp.full(shape, 0.03972601464683018, dtype=xp.float64, device=device),
                xp.full(shape, 0.031402326275148516, dtype=xp.float64, device=device),
                xp.full(shape, 0.02616058624522311, dtype=xp.float64, device=device),
                xp.full(shape, 1.0135010855163171, dtype=xp.float64, device=device),
                xp.full(shape, -8.705804407322068e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.17926529491375298, dtype=xp.float64, device=device),
                xp.full(shape, 0.08669309892103778, dtype=xp.float64, device=device),
                xp.full(shape, 0.05568848884267018, dtype=xp.float64, device=device),
                xp.full(shape, 0.04097697733236641, dtype=xp.float64, device=device),
                xp.full(shape, 0.032658143583756905, dtype=xp.float64, device=device),
                xp.full(shape, 0.027432728505230583, dtype=xp.float64, device=device),
                xp.full(shape, 1.0149069136676179, dtype=xp.float64, device=device),
                xp.full(shape, -5.584635415072094e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.18063015022175238, dtype=xp.float64, device=device),
                xp.full(shape, 0.08801346136644568, dtype=xp.float64, device=device),
                xp.full(shape, 0.05698921670905097, dtype=xp.float64, device=device),
                xp.full(shape, 0.04227818067968124, dtype=xp.float64, device=device),
                xp.full(shape, 0.03397529246312682, dtype=xp.float64, device=device),
                xp.full(shape, 0.028778183316017197, dtype=xp.float64, device=device),
                xp.full(shape, 1.016323485964662, dtype=xp.float64, device=device),
                xp.full(shape, -4.943036930497581e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.18201587686996573, dtype=xp.float64, device=device),
                xp.full(shape, 0.08936479249264101, dtype=xp.float64, device=device),
                xp.full(shape, 0.05833142409498014, dtype=xp.float64, device=device),
                xp.full(shape, 0.043632088947248356, dtype=xp.float64, device=device),
                xp.full(shape, 0.03535732285511971, dtype=xp.float64, device=device),
                xp.full(shape, 0.030201849179888156, dtype=xp.float64, device=device),
                xp.full(shape, 1.01775096737495, dtype=xp.float64, device=device),
                xp.full(shape, 7.704611664224385e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1834229664409061, dtype=xp.float64, device=device),
                xp.full(shape, 0.0907480840907769, dtype=xp.float64, device=device),
                xp.full(shape, 0.05971679838636836, dtype=xp.float64, device=device),
                xp.full(shape, 0.04504130965231789, dtype=xp.float64, device=device),
                xp.full(shape, 0.03680802294698516, dtype=xp.float64, device=device),
                xp.full(shape, 0.03170899780259637, dtype=xp.float64, device=device),
                xp.full(shape, 1.0191895267678206, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0613869097246791e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.18485192632783798, dtype=xp.float64, device=device),
                xp.full(shape, 0.09216436847337668, dtype=xp.float64, device=device),
                xp.full(shape, 0.06114711081726455, dtype=xp.float64, device=device),
                xp.full(shape, 0.04650860322798978, dtype=xp.float64, device=device),
                xp.full(shape, 0.03833143740394233, dtype=xp.float64, device=device),
                xp.full(shape, 0.03330530609192075, dtype=xp.float64, device=device),
                xp.full(shape, 1.020639337040483, dtype=xp.float64, device=device),
                xp.full(shape, 5.046596408196905e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.18630328038357294, dtype=xp.float64, device=device),
                xp.full(shape, 0.09361472049676994, dtype=xp.float64, device=device),
                xp.full(shape, 0.06262422140895323, dtype=xp.float64, device=device),
                xp.full(shape, 0.04803689342264397, dtype=xp.float64, device=device),
                xp.full(shape, 0.0399318871721141, dtype=xp.float64, device=device),
                xp.full(shape, 0.034996891211373504, dtype=xp.float64, device=device),
                xp.full(shape, 1.0221005752492498, dtype=xp.float64, device=device),
                xp.full(shape, -2.632985627554085e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.18777756960179107, dtype=xp.float64, device=device),
                xp.full(shape, 0.09510025970319369, dtype=xp.float64, device=device),
                xp.full(shape, 0.06415008424646194, dtype=xp.float64, device=device),
                xp.full(shape, 0.04962927850595579, dtype=xp.float64, device=device),
                xp.full(shape, 0.041613991002434146, dtype=xp.float64, device=device),
                xp.full(shape, 0.03679034901104606, dtype=xp.float64, device=device),
                xp.full(shape, 1.023573422746221, dtype=xp.float64, device=device),
                xp.full(shape, 4.986625487259925e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1892753528328202, dtype=xp.float64, device=device),
                xp.full(shape, 0.09662215259076998, dtype=xp.float64, device=device),
                xp.full(shape, 0.06572675311876787, dtype=xp.float64, device=device),
                xp.full(shape, 0.05128904335191378, dtype=xp.float64, device=device),
                xp.full(shape, 0.04338268886209552, dtype=xp.float64, device=device),
                xp.full(shape, 0.03869279619479937, dtype=xp.float64, device=device),
                xp.full(shape, 1.0250580653217043, dtype=xp.float64, device=device),
                xp.full(shape, -7.113659424223031e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.19079720753593998, dtype=xp.float64, device=device),
                xp.full(shape, 0.098181615020215, dtype=xp.float64, device=device),
                xp.full(shape, 0.06735638755129844, dtype=xp.float64, device=device),
                xp.full(shape, 0.05301967247610405, dtype=xp.float64, device=device),
                xp.full(shape, 0.045243267417909905, dtype=xp.float64, device=device),
                xp.full(shape, 0.040711916624879975, dtype=xp.float64, device=device),
                xp.full(shape, 1.0265546933526606, dtype=xp.float64, device=device),
                xp.full(shape, -4.741503323356409e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.19234373057042067, dtype=xp.float64, device=device),
                xp.full(shape, 0.09977991476783336, dtype=xp.float64, device=device),
                xp.full(shape, 0.06904125926185173, dtype=xp.float64, device=device),
                xp.full(shape, 0.05482486411210767, dtype=xp.float64, device=device),
                xp.full(shape, 0.047201387795830774, dtype=xp.float64, device=device),
                xp.full(shape, 0.04285601221223663, dtype=xp.float64, device=device),
                xp.full(shape, 1.0280635019574904, dtype=xp.float64, device=device),
                xp.full(shape, -6.544150189403774e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.19391553902766198, dtype=xp.float64, device=device),
                xp.full(shape, 0.10141837423511331, dtype=xp.float64, device=device),
                xp.full(shape, 0.07078375907384295, dtype=xp.float64, device=device),
                xp.full(shape, 0.05670854542026126, dtype=xp.float64, device=device),
                xp.full(shape, 0.04926311584312992, dtype=xp.float64, device=device),
                xp.full(shape, 0.04513405889405559, dtype=xp.float64, device=device),
                xp.full(shape, 1.0295846911574884, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8862205210991434e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.19551327110696476, dtype=xp.float64, device=device),
                xp.full(shape, 0.10309837332606804, dtype=xp.float64, device=device),
                xp.full(shape, 0.07258640432384057, dtype=xp.float64, device=device),
                xp.full(shape, 0.058674888931353975, dtype=xp.float64, device=device),
                xp.full(shape, 0.051434955144605846, dtype=xp.float64, device=device),
                xp.full(shape, 0.047555768260165374, dtype=xp.float64, device=device),
                xp.full(shape, 1.03111846604532, dtype=xp.float64, device=device),
                xp.full(shape, 1.0973504492523829e-16, dtype=xp.float64, device=device),
                xp.full(shape, 0.19713758703764944, dtype=xp.float64, device=device),
                xp.full(shape, 0.10482135250437417, dtype=xp.float64, device=device),
                xp.full(shape, 0.07445184680371966, dtype=xp.float64, device=device),
                xp.full(shape, 0.060728330338186684, dtype=xp.float64, device=device),
                xp.full(shape, 0.05372388307209112, dtype=xp.float64, device=device),
                xp.full(shape, 0.0501316554579512, dtype=xp.float64, device=device),
                xp.full(shape, 1.032665036960893, dtype=xp.float64, device=device),
                xp.full(shape, 5.777325521136841e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.19878917005043129, dtype=xp.float64, device=device),
                xp.full(shape, 0.1065888160433455, dtype=xp.float64, device=device),
                xp.full(shape, 0.07638288128146625, dtype=xp.float64, device=device),
                xp.full(shape, 0.06287358775942568, dtype=xp.float64, device=device),
                xp.full(shape, 0.05613739017780643, dtype=xp.float64, device=device),
                xp.full(shape, 0.05287311408237694, dtype=xp.float64, device=device),
                xp.full(shape, 1.034224619675018, dtype=xp.float64, device=device),
                xp.full(shape, 2.3661883234451118e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.20046872740117394, dtype=xp.float64, device=device),
                xp.full(shape, 0.10840233548285985, dtype=xp.float64, device=device),
                xp.full(shape, 0.07838245464875056, dtype=xp.float64, device=device),
                xp.full(shape, 0.06511568261298507, dtype=xp.float64, device=device),
                xp.full(shape, 0.05868352327723228, dtype=xp.float64, device=device),
                xp.full(shape, 0.05579249884492122, dtype=xp.float64, device=device),
                xp.full(shape, 1.0357974355812862, dtype=xp.float64, device=device),
                xp.full(shape, -6.5788579651732e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.20217699145037338, dtype=xp.float64, device=device),
                xp.full(shape, 0.11026355330853643, dtype=xp.float64, device=device),
                xp.full(shape, 0.08045367574789515, dtype=xp.float64, device=device),
                xp.full(shape, 0.06745996225042895, dtype=xp.float64, device=device),
                xp.full(shape, 0.061370932606649074, dtype=xp.float64, device=device),
                xp.full(shape, 0.058903216914174855, dtype=xp.float64, device=device),
                xp.full(shape, 1.0373837118966067, dtype=xp.float64, device=device),
                xp.full(shape, -6.207970775472474e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.20391472080197204, dtype=xp.float64, device=device),
                xp.full(shape, 0.11217418686975172, dtype=xp.float64, device=device),
                xp.full(shape, 0.08259982593584134, dtype=xp.float64, device=device),
                xp.full(shape, 0.06991212451977759, dtype=xp.float64, device=device),
                xp.full(shape, 0.06420892348492202, dtype=xp.float64, device=device),
                xp.full(shape, 0.06221982893322902, dtype=xp.float64, device=device),
                xp.full(shape, 1.038983681870887, dtype=xp.float64, device=device),
                xp.full(shape, 2.310007649575221e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.20568270150537454, dtype=xp.float64, device=device),
                xp.full(shape, 0.11413603255449556, dtype=xp.float64, device=device),
                xp.full(shape, 0.08482437044822028, dtype=xp.float64, device=device),
                xp.full(shape, 0.07247824444183808, dtype=xp.float64, device=device),
                xp.full(shape, 0.06720751295915377, dtype=xp.float64, device=device),
                xp.full(shape, 0.06575816084678915, dtype=xp.float64, device=device),
                xp.full(shape, 1.0405975850063638, dtype=xp.float64, device=device),
                xp.full(shape, 4.0405187993459635e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.20748174832482794, dtype=xp.float64, device=device),
                xp.full(shape, 0.11615097024061834, dtype=xp.float64, device=device),
                xp.full(shape, 0.08713097063272394, dtype=xp.float64, device=device),
                xp.full(shape, 0.07516480320499243, dtype=xp.float64, device=device),
                xp.full(shape, 0.07037749197027102, dtype=xp.float64, device=device),
                xp.full(shape, 0.06953542781647264, dtype=xp.float64, device=device),
                xp.full(shape, 1.042225667287128, dtype=xp.float64, device=device),
                xp.full(shape, 1.0289845986206202e-16, dtype=xp.float64, device=device),
                xp.full(shape, 0.20931270608064942, dtype=xp.float64, device=device),
                xp.full(shape, 0.11822096804471938, dtype=xp.float64, device=device),
                xp.full(shape, 0.08952349712771514, dtype=xp.float64, device=device),
                xp.full(shape, 0.07797871970553213, dtype=xp.float64, device=device),
                xp.full(shape, 0.07373049363834269, dtype=xp.float64, device=device),
                xp.full(shape, 0.07357037166865335, dtype=xp.float64, device=device),
                xp.full(shape, 1.0438681814194257, dtype=xp.float64, device=device),
                xp.full(shape, 2.7122202983822705e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.21117645106712987, dtype=xp.float64, device=device),
                xp.full(shape, 0.12034808739179302, dtype=xp.float64, device=device),
                xp.full(shape, 0.09200604406949214, dtype=xp.float64, device=device),
                xp.full(shape, 0.08092738488543313, dtype=xp.float64, device=device),
                xp.full(shape, 0.07727906833947219, dtype=xp.float64, device=device),
                xp.full(shape, 0.0778834135085991, dtype=xp.float64, device=device),
                xp.full(shape, 1.0455253870833516, dtype=xp.float64, device=device),
                xp.full(shape, -7.452575137576243e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.21307389255231884, dtype=xp.float64, device=device),
                xp.full(shape, 0.1225344884307988, dtype=xp.float64, device=device),
                xp.full(shape, 0.09458294441992197, dtype=xp.float64, device=device),
                xp.full(shape, 0.08401869914726391, dtype=xp.float64, device=device),
                xp.full(shape, 0.08103676632764859, dtype=xp.float64, device=device),
                xp.full(shape, 0.08249682335111362, dtype=xp.float64, device=device),
                xp.full(shape, 1.0471975511965979, dtype=xp.float64, device=device),
                xp.full(shape, -1.072081766451091e-16, dtype=xp.float64, device=device),
                xp.full(shape, 0.2150059743653076, dtype=xp.float64, device=device),
                xp.full(shape, 0.12478243582357847, dtype=xp.float64, device=device),
                xp.full(shape, 0.09725878651537391, dtype=xp.float64, device=device),
                xp.full(shape, 0.08726111315711081, dtype=xp.float64, device=device),
                xp.full(shape, 0.08501822874734656, dtype=xp.float64, device=device),
                xp.full(shape, 0.08743490886564396, dtype=xp.float64, device=device),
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


def twosum[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    a: utils.ShapedArray[Shape, Device, utils.float64],
    b: utils.ShapedArray[Shape, Device, utils.float64],
    t: list[utils.ShapedArray[Shape, Device, utils.float64]],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    a = utils._copy_array(xp, a)
    b = utils._copy_array(xp, b)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s = (a) + (b)
    a_prime: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    a_prime = (s) - (b)
    b_prime: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    b_prime = (s) - (a_prime)
    delta_a: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    delta_a = (a) - (a_prime)
    delta_b: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    delta_b = (b) - (b_prime)
    t[0] = (delta_a) + (delta_b)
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


def sum[Shape: tuple[int, ...], Device: utils.Device](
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
    sl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t_sl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    t_sl = [sl]
    impure = twosum(xp, shape, device, xh, ch, t_sl)
    sl = t_sl[0]
    sh = impure
    l[0] = ((xl) + (cl)) + (sl)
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
    ahhh = (xh) * (ch)
    l[0] = (((xh) * (cl)) + ((xl) * (ch))) + (
        utils.mul_add_float64(xp, xh, ch, -(ahhh))
    )
    out = ahhh
    return out
    return out


def polydd[Shape: tuple[int, ...], Device: utils.Device](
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


def as_acos_refine[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    phi: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    phi = utils._copy_array(xp, phi)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    s2 = (x) * (x)
    dx2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dx2 = utils.mul_add_float64(xp, x, x, -(s2))
    c2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_c2l: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_c2l = [c2l]
    impure = fasttwosum(
        xp,
        shape,
        device,
        xp.full(shape, 1.0, dtype=xp.float64, device=device),
        -(s2),
        e_c2l,
    )
    c2l = e_c2l[0]
    c2h = impure
    c2l = (c2l) - (dx2)
    impure_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_c2l_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_c2l_0 = [c2l]
    impure_0 = fasttwosum(xp, shape, device, c2h, c2l, e_c2l_0)
    c2l = e_c2l_0[0]
    c2h = impure_0
    ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ch = xp.sqrt(c2h)
    cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    cl = ((c2l) - (utils.mul_add_float64(xp, ch, ch, -(c2h)))) * (
        (xp.full(shape, 0.5, dtype=xp.float64, device=device)) / (ch)
    )
    jf: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    jf = xp.astype(
        xp.round(
            (
                xp.abs(
                    (phi)
                    - (
                        xp.full(
                            shape, 1.5707963267948966, dtype=xp.float64, device=device
                        )
                    )
                )
            )
            * (xp.full(shape, 20.371832715762604, dtype=xp.float64, device=device))
        ),
        xp.int32,
    )
    Ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Ch = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (
            (
                xp.astype(
                    (xp.full(shape, 32, dtype=xp.int32, device=device)) - (jf),
                    xp.uint64,
                )
            )
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    Cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Cl = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (
            xp.astype(
                (xp.full(shape, 32, dtype=xp.int32, device=device)) - (jf), xp.uint64
            )
        )
        * (xp.full(shape, 2, dtype=xp.uint64, device=device)),
    )
    Sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Sh = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (
            (xp.astype(jf, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        )
        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
    )
    Sl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Sl = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        (xp.astype(jf, xp.uint64))
        * (xp.full(shape, 2, dtype=xp.uint64, device=device)),
    )
    ax: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
    dsh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dsh = (ax) - (Sh)
    dsl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dsl = -(Sl)
    dch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dch = (ch) - (Ch)
    dcl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dcl = (cl) - (Cl)
    Sc: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Sc = (
        utils.mul_add_float64(
            xp, Sh, dch, xp.full(shape, 0.09375, dtype=xp.float64, device=device)
        )
    ) - (xp.full(shape, 0.09375, dtype=xp.float64, device=device))
    dSc: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dSc = utils.mul_add_float64(xp, Sh, dch, -(Sc))
    Cs: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Cs = (
        utils.mul_add_float64(
            xp, Ch, dsh, xp.full(shape, 0.09375, dtype=xp.float64, device=device)
        )
    ) - (xp.full(shape, 0.09375, dtype=xp.float64, device=device))
    dCs: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dCs = utils.mul_add_float64(xp, Ch, dsh, -(Cs))
    v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    v = (Cs) - (Sc)
    dv: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    dv = ((((Ch) * (dsl)) + ((Cl) * (dsh))) - (((Sh) * (dcl)) + ((Sl) * (dch)))) - (
        (dSc) - (dCs)
    )
    impure_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_dv: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_dv = [dv]
    impure_0_1 = fasttwosum(xp, shape, device, v, dv, e_dv)
    dv = e_dv[0]
    v = impure_0_1
    sgn: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sgn = xp.copysign(xp.full(shape, 1.0, dtype=xp.float64, device=device), x)
    jt: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    jt = (xp.full(shape, 32.0, dtype=xp.float64, device=device)) - (
        (xp.astype(jf, xp.float64)) * (sgn)
    )
    dv2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    v2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_dv2: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_dv2 = [dv2]
    impure_0_1_2 = muldd(xp, shape, device, v, dv, v, dv, l_dv2)
    dv2 = l_dv2[0]
    v2 = impure_0_1_2
    v = (v) * (-(sgn))
    dv = (dv) * (-(sgn))
    fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    fl = (v2) * (
        (xp.full(shape, 0.022372159104814857, dtype=xp.float64, device=device))
        + (
            (v2)
            * (
                (xp.full(shape, 0.017352737142070387, dtype=xp.float64, device=device))
                + (
                    (v2)
                    * (
                        xp.full(
                            shape, 0.013992707164303743, dtype=xp.float64, device=device
                        )
                    )
                )
            )
        )
    )
    fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_fl = [fl]
    impure_0_1_2_3 = polydd(
        xp,
        shape,
        device,
        v2,
        dv2,
        xp.full(shape, 5, dtype=xp.int32, device=device),
        xp.full(shape, 66, dtype=xp.uint64, device=device),
        l_fl,
    )
    fl = l_fl[0]
    fh = impure_0_1_2_3
    impure_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_fl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_fl_0 = [fl]
    impure_0_1_2_3_4 = muldd(xp, shape, device, v, dv, fh, fl, l_fl_0)
    fl = l_fl_0[0]
    fh = impure_0_1_2_3_4
    ph: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ph = (jt) * (xp.full(shape, 0.04908738521234035, dtype=xp.float64, device=device))
    pl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    pl = (xp.full(shape, 1.684469643174416e-16, dtype=xp.float64, device=device)) * (jt)
    ps: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ps = (xp.full(shape, -3.917809439666406e-31, dtype=xp.float64, device=device)) * (
        jt
    )
    impure_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_ps: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_ps = [ps]
    impure_0_1_2_3_4_5 = sum(xp, shape, device, fh, fl, pl, ps, l_ps)
    ps = l_ps[0]
    pl = impure_0_1_2_3_4_5
    impure_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_pl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_pl = [pl]
    impure_0_1_2_3_4_5_6 = fasttwosum(xp, shape, device, ph, pl, e_pl)
    pl = e_pl[0]
    ph = impure_0_1_2_3_4_5_6
    impure_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_ps: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_ps = [ps]
    impure_0_1_2_3_4_5_6_7 = fasttwosum(xp, shape, device, pl, ps, e_ps)
    ps = e_ps[0]
    pl = impure_0_1_2_3_4_5_6_7
    impure_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.float64] = (
        xp.zeros(shape, dtype=xp.float64, device=device)
    )
    e_pl_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_pl_0 = [pl]
    impure_0_1_2_3_4_5_6_7_8 = fasttwosum(xp, shape, device, ph, pl, e_pl_0)
    pl = e_pl_0[0]
    ph = impure_0_1_2_3_4_5_6_7_8
    impure_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[Shape, Device, utils.float64] = (
        xp.zeros(shape, dtype=xp.float64, device=device)
    )
    e_ps_0: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_ps_0 = [ps]
    impure_0_1_2_3_4_5_6_7_8_9 = fasttwosum(xp, shape, device, pl, ps, e_ps_0)
    ps = e_ps_0[0]
    pl = impure_0_1_2_3_4_5_6_7_8_9
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = pl
    e: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    e = xp.astype(
        (
            (
                (utils._view_float64_as_uint64(xp, t))
                >> (xp.full(shape, 52, dtype=xp.uint64, device=device))
            )
            & (xp.full(shape, 2047, dtype=xp.uint64, device=device))
        )
        - (xp.full(shape, 1023, dtype=xp.uint64, device=device)),
        xp.int64,
    )
    e = (xp.full(shape, 52, dtype=xp.int64, device=device)) - (
        (xp.full(shape, 107, dtype=xp.int64, device=device)) + (e)
    )
    e = xp.where(
        utils._cast_bool(xp, (e) < (xp.full(shape, 0, dtype=xp.int64, device=device))),
        xp.full(shape, 0, dtype=xp.int64, device=device),
        e,
    )
    e = xp.where(
        utils._cast_bool(xp, (e) > (xp.full(shape, 52, dtype=xp.int64, device=device))),
        xp.full(shape, 52, dtype=xp.int64, device=device),
        e,
    )
    m: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    m = (xp.full(shape, 4503599627370496, dtype=xp.uint64, device=device)) - (
        (xp.full(shape, 1, dtype=xp.uint64, device=device)) << (xp.astype(e, xp.uint64))
    )
    e = xp.where(
        utils._cast_bool(xp, (e) == (xp.full(shape, 0, dtype=xp.int64, device=device))),
        xp.full(shape, 64, dtype=xp.int64, device=device),
        e,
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
            lambda shape, t, e, m: utils._cast_bool(
                xp,
                (
                    (
                        (utils._view_float64_as_uint64(xp, t))
                        + (
                            (xp.full(shape, 1, dtype=xp.uint64, device=device))
                            << (
                                xp.astype(
                                    (e)
                                    - (
                                        xp.full(shape, 1, dtype=xp.int64, device=device)
                                    ),
                                    xp.uint64,
                                )
                            )
                        )
                    )
                    & (m)
                )
                == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            t=t,
            e=e,
            m=m,
        )
        if xp.any(cond):
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: utils._cast_bool(
                    xp,
                    (x)
                    == (
                        xp.full(
                            shape, 0.999999999999936, dtype=xp.float64, device=device
                        )
                    ),
                ),
                cond_0,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(
                        shape, 3.5762786865234566e-7, dtype=xp.float64, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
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

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: utils._cast_bool(
                    xp,
                    (x)
                    == (
                        xp.full(
                            shape, 0.08298723566019295, dtype=xp.float64, device=device
                        )
                    ),
                ),
                cond_0_0,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(
                        shape, 1.4877135408445967, dtype=xp.float64, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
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

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: utils._cast_bool(
                    xp,
                    (x)
                    == (
                        xp.full(
                            shape,
                            0.0009717008771394217,
                            dtype=xp.float64,
                            device=device,
                        )
                    ),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(
                        shape, 1.5698246257648434, dtype=xp.float64, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1,
                    ...,
                    shape=shape,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: utils._cast_bool(
                    xp,
                    (x)
                    == (
                        xp.full(
                            shape, 0.999999999999984, dtype=xp.float64, device=device
                        )
                    ),
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(
                        shape, 1.788139343261721e-7, dtype=xp.float64, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2,
                    ...,
                    shape=shape,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: utils._cast_bool(
                    xp,
                    (x)
                    == (
                        xp.full(
                            shape, 0.038214879531014476, dtype=xp.float64, device=device
                        )
                    ),
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                x=x,
            )
            if xp.any(cond_0_0_1_2_3):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(
                        shape, 1.5325721397906955, dtype=xp.float64, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3 = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3,
                    ...,
                    shape=shape,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            w = utils._apply_where_with_out(
                xp, cond, lambda shape, ps: ps, w, ..., shape=shape, ps=ps
            )
            cond_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, w, t: utils._cast_bool(
                    xp,
                    (
                        (
                            (utils._view_float64_as_uint64(xp, w))
                            ^ (utils._view_float64_as_uint64(xp, t))
                        )
                        >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
                    )
                    != (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                ),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                w=w,
                t=t,
            )
            cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, cond_0_0_1_2_3_4: cond_0_0_1_2_3_4,
                cond_0_1,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4=cond_0_0_1_2_3_4,
            )
            if xp.any(cond_0_1):
                t = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, t: utils._view_uint64_as_float64(
                        xp,
                        (utils._view_float64_as_uint64(xp, t))
                        - (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    t,
                    ...,
                    shape=shape,
                    t=t,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, cond_0_0_1_2_3_4: ~(cond_0_0_1_2_3_4),
                cond_0_1_0,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4=cond_0_0_1_2_3_4,
            )
            if xp.any(cond_0_1_0):
                t = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, t: utils._view_uint64_as_float64(
                        xp,
                        (utils._view_float64_as_uint64(xp, t))
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    ),
                    t,
                    ...,
                    shape=shape,
                    t=t,
                )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            pl = utils._apply_where_with_out(
                xp, cond, lambda shape, t: t, pl, ..., shape=shape, t=t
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
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ph, pl: (ph) + (pl),
            out,
            ...,
            shape=shape,
            ph=ph,
            pl=pl,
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
    print("not all control flow returned in as_acos_refine\n", end="")
    raise RuntimeError()


def acos[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly-rounded arc cosine of binary64 value."""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = acos_impl(xp, shape, device, x)
    return out


def acos_impl[Shape: tuple[int, ...], Device: utils.Device](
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
    ax: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ax = (utils._view_float64_as_uint64(xp, ix)) << (
        xp.full(shape, 1, dtype=xp.uint64, device=device)
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    zl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    jd: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    f0h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    f0l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    eps: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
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
            lambda shape, ax: utils._cast_bool(
                xp,
                (ax)
                > (xp.full(shape, 9205357638345293824, dtype=xp.uint64, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            ax=ax,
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
            k: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
                shape, dtype=xp.int64, device=device
            )
            k = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ix: xp.astype(
                    (utils._view_float64_as_uint64(xp, ix))
                    >> (xp.full(shape, 63, dtype=xp.uint64, device=device)),
                    xp.int64,
                ),
                k,
                ...,
                shape=shape,
                ix=ix,
            )
            f0h = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, k: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 76, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(k, xp.uint64))
                        * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    ),
                ),
                f0h,
                ...,
                shape=shape,
                k=k,
            )
            f0l = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, k: utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full(shape, 76, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(k, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                ),
                f0l,
                ...,
                shape=shape,
                k=k,
            )
            cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, ax: utils._cast_bool(
                    xp,
                    (ax)
                    >= (
                        xp.full(
                            shape, 9214364837600034816, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1):
                cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ax: utils._cast_bool(
                        xp,
                        (ax)
                        == (
                            xp.full(
                                shape,
                                9214364837600034816,
                                dtype=xp.uint64,
                                device=device,
                            )
                        ),
                    ),
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    ax=ax,
                )
                if xp.any(cond_0_1_2):
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, f0h, f0l: (f0h) + (f0l),
                        out,
                        ...,
                        shape=shape,
                        f0h=f0h,
                        f0l=f0l,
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
                cond_0_1_2_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, ax: utils._cast_bool(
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
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    ax=ax,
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

                cond_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_1,
                    lambda shape: xp.full(
                        shape, float("nan"), dtype=xp.float64, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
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
            t = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x: (
                    (xp.full(shape, 2.0, dtype=xp.float64, device=device))
                    - (
                        (xp.full(shape, 2.0, dtype=xp.float64, device=device))
                        * (xp.abs(x))
                    )
                ),
                t,
                ...,
                shape=shape,
                x=x,
            )
            jd = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, t: xp.round(
                    (t) * (xp.full(shape, 32.0, dtype=xp.float64, device=device))
                ),
                jd,
                ...,
                shape=shape,
                t=t,
            )
            z = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, t, x: xp.copysign(xp.sqrt(t), x),
                z,
                ...,
                shape=shape,
                t=t,
                x=x,
            )
            zl = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z, t: (
                    (utils.mul_add_float64(xp, z, z, -(t)))
                    * (
                        ((xp.full(shape, -0.5, dtype=xp.float64, device=device)) / (t))
                        * (z)
                    )
                ),
                zl,
                ...,
                shape=shape,
                z=z,
                t=t,
            )
            t = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, t, jd: (
                    ((xp.full(shape, 0.25, dtype=xp.float64, device=device)) * (t))
                    - (
                        (jd)
                        * (xp.full(shape, 0.0078125, dtype=xp.float64, device=device))
                    )
                ),
                t,
                ...,
                shape=shape,
                t=t,
                jd=jd,
            )
            eps = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z, t: (
                    (
                        (xp.abs((z) * (t)))
                        * (
                            xp.full(
                                shape,
                                3.434752482434078e-16,
                                dtype=xp.float64,
                                device=device,
                            )
                        )
                    )
                    + (
                        xp.full(
                            shape,
                            2.465190328815662e-32,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
                eps,
                ...,
                shape=shape,
                z=z,
                t=t,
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
            f0h = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape: xp.full(
                    shape, 1.5707963267948966, dtype=xp.float64, device=device
                ),
                f0h,
                ...,
                shape=shape,
            )
            f0l = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape: xp.full(
                    shape, 6.123233995736766e-17, dtype=xp.float64, device=device
                ),
                f0l,
                ...,
                shape=shape,
            )
            cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, ax: utils._cast_bool(
                    xp,
                    (ax)
                    <= (
                        xp.full(
                            shape, 9079256848778919936, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_1_0,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_1_0):
                v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                v = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, ax, x: xp.where(
                        utils._cast_bool(
                            xp,
                            (ax)
                            <= (
                                xp.full(
                                    shape,
                                    8726119445307494376,
                                    dtype=xp.uint64,
                                    device=device,
                                )
                            ),
                        ),
                        xp.full(shape, 0.0, dtype=xp.float64, device=device),
                        ((x) * (x))
                        * (
                            (
                                xp.full(
                                    shape,
                                    -0.16666666666666666,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                            * (x)
                        ),
                    ),
                    v,
                    ...,
                    shape=shape,
                    ax=ax,
                    x=x,
                )
                h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                w: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                e_w: list[utils.ShapedArray[Shape, Device, utils.float64]]
                e_w = [w]
                impure = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, x, e_w: fasttwosum(
                        xp,
                        shape,
                        device,
                        xp.full(
                            shape, 1.5707963267948966, dtype=xp.float64, device=device
                        ),
                        -(x),
                        e_w,
                    ),
                    impure,
                    ...,
                    shape=shape,
                    x=x,
                    e_w=e_w,
                )
                w = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, e_w: e_w[0],
                    w,
                    ...,
                    shape=shape,
                    e_w=e_w,
                )
                h = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, impure: impure,
                    h,
                    ...,
                    shape=shape,
                    impure=impure,
                )
                l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                l = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, v, w: (
                        (v)
                        + (
                            (w)
                            + (
                                xp.full(
                                    shape,
                                    6.123233995736766e-17,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    ),
                    l,
                    ...,
                    shape=shape,
                    v=v,
                    w=w,
                )
                lb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                lb = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, h, l: (
                        (h)
                        + (
                            (l)
                            - (
                                xp.full(
                                    shape,
                                    1.990403348955723e-24,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    ),
                    lb,
                    ...,
                    shape=shape,
                    h=h,
                    l=l,
                )
                ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                ub = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, h, l: (
                        (h)
                        + (
                            (l)
                            + (
                                xp.full(
                                    shape,
                                    1.990403348955723e-24,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            )
                        )
                    ),
                    ub,
                    ...,
                    shape=shape,
                    h=h,
                    l=l,
                )
                cond_0_1_2_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0_1 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, lb, ub: utils._cast_bool(xp, (lb) != (ub)),
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    lb=lb,
                    ub=ub,
                )
                if xp.any(cond_0_1_2_0_1):
                    impure_0: utils.ShapedArray[Shape, Device, utils.float64] = (
                        xp.zeros(shape, dtype=xp.float64, device=device)
                    )
                    impure_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, x, lb: as_acos_refine(xp, shape, device, x, lb),
                        impure_0,
                        ...,
                        shape=shape,
                        x=x,
                        lb=lb,
                    )
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape, impure_0: impure_0,
                        out,
                        ...,
                        shape=shape,
                        impure_0=impure_0,
                    )
                    r_return = utils._apply_where_with_out(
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

                    cond_0_1_2_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1,
                        ...,
                        shape=shape,
                    )

                cond_0_1_0 = utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                out = utils._apply_where_with_out(
                    xp, cond_0_1_0, lambda shape, lb: lb, out, ..., shape=shape, lb=lb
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

            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, r_return: ~(r_return),
                cond_0_0,
                ...,
                shape=shape,
                r_return=r_return,
            )
            t = utils._apply_where_with_out(
                xp, cond_0_0, lambda shape, x: (x) * (x), t, ..., shape=shape, x=x
            )
            jd = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, t: xp.round(
                    (t) * (xp.full(shape, 128.0, dtype=xp.float64, device=device))
                ),
                jd,
                ...,
                shape=shape,
                t=t,
            )
            t = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, x, jd: utils.mul_add_float64(
                    xp,
                    x,
                    x,
                    (xp.full(shape, -0.0078125, dtype=xp.float64, device=device))
                    * (jd),
                ),
                t,
                ...,
                shape=shape,
                x=x,
                jd=jd,
            )
            z = utils._apply_where_with_out(
                xp, cond_0_0, lambda shape, x: -(x), z, ..., shape=shape, x=x
            )
            zl = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape: xp.full(shape, 0.0, dtype=xp.float64, device=device),
                zl,
                ...,
                shape=shape,
            )
            eps = utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, z, t: (
                    ((z) * (t))
                    * (
                        xp.full(
                            shape,
                            3.3393426912553537e-16,
                            dtype=xp.float64,
                            device=device,
                        )
                    )
                ),
                eps,
                ...,
                shape=shape,
                z=z,
                t=t,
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
        j: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
            shape, dtype=xp.int64, device=device
        )
        j = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, jd: xp.astype(jd, xp.int64),
            j,
            ...,
            shape=shape,
            jd=jd,
        )
        c_0: utils.ShapedArray[Shape, Device, utils.usize] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        c_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, j: (
                (xp.full(shape, 80, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(j, xp.uint64))
                    * (xp.full(shape, 8, dtype=xp.uint64, device=device))
                )
            ),
            c_0,
            ...,
            shape=shape,
            j=j,
        )
        t2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t2 = utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, t: (t) * (t), t2, ..., shape=shape, t=t
        )
        d: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        d = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t, c_0, t2: (
                (t)
                * (
                    (
                        (
                            utils._index_array(
                                xp,
                                utils.Constant.eval(xp, device, clut),
                                (c_0)
                                + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                            )
                        )
                        + (
                            (t)
                            * (
                                utils._index_array(
                                    xp,
                                    utils.Constant.eval(xp, device, clut),
                                    (c_0)
                                    + (
                                        xp.full(
                                            shape, 3, dtype=xp.uint64, device=device
                                        )
                                    ),
                                )
                            )
                        )
                    )
                    + (
                        (t2)
                        * (
                            (
                                (
                                    utils._index_array(
                                        xp,
                                        utils.Constant.eval(xp, device, clut),
                                        (c_0)
                                        + (
                                            xp.full(
                                                shape, 4, dtype=xp.uint64, device=device
                                            )
                                        ),
                                    )
                                )
                                + (
                                    (t)
                                    * (
                                        utils._index_array(
                                            xp,
                                            utils.Constant.eval(xp, device, clut),
                                            (c_0)
                                            + (
                                                xp.full(
                                                    shape,
                                                    5,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    )
                                )
                            )
                            + (
                                (t2)
                                * (
                                    (
                                        utils._index_array(
                                            xp,
                                            utils.Constant.eval(xp, device, clut),
                                            (c_0)
                                            + (
                                                xp.full(
                                                    shape,
                                                    6,
                                                    dtype=xp.uint64,
                                                    device=device,
                                                )
                                            ),
                                        )
                                    )
                                    + (
                                        (t)
                                        * (
                                            utils._index_array(
                                                xp,
                                                utils.Constant.eval(xp, device, clut),
                                                (c_0)
                                                + (
                                                    xp.full(
                                                        shape,
                                                        7,
                                                        dtype=xp.uint64,
                                                        device=device,
                                                    )
                                                ),
                                            )
                                        )
                                    )
                                )
                            )
                        )
                    )
                )
            ),
            d,
            ...,
            shape=shape,
            t=t,
            c_0=c_0,
            t2=t2,
        )
        fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        fh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c_0: utils._index_array(
                xp, utils.Constant.eval(xp, device, clut), c_0
            ),
            fh,
            ...,
            shape=shape,
            c_0=c_0,
        )
        fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        fl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, c_0, d: (
                (
                    utils._index_array(
                        xp,
                        utils.Constant.eval(xp, device, clut),
                        (c_0) + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                    )
                )
                + (d)
            ),
            fl,
            ...,
            shape=shape,
            c_0=c_0,
            d=d,
        )
        impure_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        l_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
        l_fl = [fl]
        impure_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z, zl, fh, fl, l_fl: muldd(
                xp, shape, device, z, zl, fh, fl, l_fl
            ),
            impure_0_1,
            ...,
            shape=shape,
            z=z,
            zl=zl,
            fh=fh,
            fl=fl,
            l_fl=l_fl,
        )
        fl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l_fl: l_fl[0],
            fl,
            ...,
            shape=shape,
            l_fl=l_fl,
        )
        fh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1: impure_0_1,
            fh,
            ...,
            shape=shape,
            impure_0_1=impure_0_1,
        )
        impure_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        e_fl: list[utils.ShapedArray[Shape, Device, utils.float64]]
        e_fl = [fl]
        impure_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f0h, f0l, fh, fl, e_fl: fastsum(
                xp, shape, device, f0h, f0l, fh, fl, e_fl
            ),
            impure_0_1_2,
            ...,
            shape=shape,
            f0h=f0h,
            f0l=f0l,
            fh=fh,
            fl=fl,
            e_fl=e_fl,
        )
        fl = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e_fl: e_fl[0],
            fl,
            ...,
            shape=shape,
            e_fl=e_fl,
        )
        fh = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2: impure_0_1_2,
            fh,
            ...,
            shape=shape,
            impure_0_1_2=impure_0_1_2,
        )
        lb_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        lb_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, fh, fl, eps: (fh) + ((fl) - (eps)),
            lb_0,
            ...,
            shape=shape,
            fh=fh,
            fl=fl,
            eps=eps,
        )
        ub_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ub_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, fh, fl, eps: (fh) + ((fl) + (eps)),
            ub_0,
            ...,
            shape=shape,
            fh=fh,
            fl=fl,
            eps=eps,
        )
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lb_0, ub_0: utils._cast_bool(xp, (lb_0) != (ub_0)),
            cond_0_1_2_3,
            ...,
            shape=shape,
            lb_0=lb_0,
            ub_0=ub_0,
        )
        if xp.any(cond_0_1_2_3):
            impure_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, x, lb_0: as_acos_refine(xp, shape, device, x, lb_0),
                impure_0_1_2_3,
                ...,
                shape=shape,
                x=x,
                lb_0=lb_0,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, impure_0_1_2_3: impure_0_1_2_3,
                out,
                ...,
                shape=shape,
                impure_0_1_2_3=impure_0_1_2_3,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2_3,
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
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lb_0: lb_0,
            out,
            ...,
            shape=shape,
            lb_0=lb_0,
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
    print("not all control flow returned in cr_acos\n", end="")
    raise RuntimeError()
