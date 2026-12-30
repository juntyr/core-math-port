# Correctly-rounded cosine function for binary64 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/1fdc53360d9e1d72bb1d3126c5faff6d6a1944df/src/binary64/cos/cos.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["cos"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[20]], utils.uint64]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0, dtype=xp.uint64, device=device),
                xp.full(shape, 2935890503282001226, dtype=xp.uint64, device=device),
                xp.full(shape, 9154082963658192752, dtype=xp.uint64, device=device),
                xp.full(shape, 3952090531849364496, dtype=xp.uint64, device=device),
                xp.full(shape, 9193070505571053912, dtype=xp.uint64, device=device),
                xp.full(shape, 7910884519577875640, dtype=xp.uint64, device=device),
                xp.full(shape, 113236205062349959, dtype=xp.uint64, device=device),
                xp.full(shape, 4577762542105553359, dtype=xp.uint64, device=device),
                xp.full(shape, 13411875259589513505, dtype=xp.uint64, device=device),
                xp.full(shape, 4208363204685324176, dtype=xp.uint64, device=device),
                xp.full(shape, 5648769086999809661, dtype=xp.uint64, device=device),
                xp.full(shape, 2819561105158720014, dtype=xp.uint64, device=device),
                xp.full(shape, 14410997638931506691, dtype=xp.uint64, device=device),
                xp.full(shape, 18143811452576897863, dtype=xp.uint64, device=device),
                xp.full(shape, 15802462262049030765, dtype=xp.uint64, device=device),
                xp.full(shape, 15263138777117751947, dtype=xp.uint64, device=device),
                xp.full(shape, 6722166367014452318, dtype=xp.uint64, device=device),
                xp.full(shape, 14934444879404901562, dtype=xp.uint64, device=device),
                xp.full(shape, 11168601535743743810, dtype=xp.uint64, device=device),
                xp.full(shape, 1549462648408431338, dtype=xp.uint64, device=device),
            ],
            axis=0,
        )
    )
)
clut_0: typing.Final[utils.Constant[tuple[typing.Literal[1030]], utils.float64]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.1102230246251565e-16, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1102230246251565e-16, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.375, dtype=xp.float64, device=device),
                xp.full(shape, 0.75, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.024541228522912288, dtype=xp.float64, device=device),
                xp.full(shape, -9.186849012577878e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9996988186962042, dtype=xp.float64, device=device),
                xp.full(shape, -2.985148640379975e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.049067674327418015, dtype=xp.float64, device=device),
                xp.full(shape, -6.79610372051828e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9987954562051724, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2291693337075465e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.07356456359966743, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.7784941506273593e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9972904566786902, dtype=xp.float64, device=device),
                xp.full(shape, 9.164769537110173e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.0980171403295606, dtype=xp.float64, device=device),
                xp.full(shape, -1.634582362244256e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9951847266721969, dtype=xp.float64, device=device),
                xp.full(shape, -4.248691367830441e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1224106751992162, dtype=xp.float64, device=device),
                xp.full(shape, 2.8354501489965335e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.99247953459871, dtype=xp.float64, device=device),
                xp.full(shape, 3.1093055095428906e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.14673047445536175, dtype=xp.float64, device=device),
                xp.full(shape, 3.726947147046568e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.989176509964781, dtype=xp.float64, device=device),
                xp.full(shape, -4.098730993704711e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.17096188876030122, dtype=xp.float64, device=device),
                xp.full(shape, 9.19199801817591e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9852776423889412, dtype=xp.float64, device=device),
                xp.full(shape, 2.3155637027900207e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.19509032201612828, dtype=xp.float64, device=device),
                xp.full(shape, -7.991079068461731e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9807852804032304, dtype=xp.float64, device=device),
                xp.full(shape, 1.8546939997825006e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.2191012401568698, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6513812299150776e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9757021300385286, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5572556081259686e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.2429801799032639, dtype=xp.float64, device=device),
                xp.full(shape, -8.751431529719663e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.970031253194544, dtype=xp.float64, device=device),
                xp.full(shape, 1.8365300348428844e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.26671275747489837, dtype=xp.float64, device=device),
                xp.full(shape, 2.0941222578826688e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9637760657954398, dtype=xp.float64, device=device),
                xp.full(shape, 2.646395056122003e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.2902846772544624, dtype=xp.float64, device=device),
                xp.full(shape, -1.892797870777425e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9569403357322088, dtype=xp.float64, device=device),
                xp.full(shape, 4.05538698618757e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.31368174039889146, dtype=xp.float64, device=device),
                xp.full(shape, 1.4560447299968912e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9495281805930367, dtype=xp.float64, device=device),
                xp.full(shape, -7.55441519280433e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.33688985339222005, dtype=xp.float64, device=device),
                xp.full(shape, -4.200094003347509e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9415440651830208, dtype=xp.float64, device=device),
                xp.full(shape, -2.789637954769834e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.35989503653498817, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7601687123839282e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9329927988347388, dtype=xp.float64, device=device),
                xp.full(shape, 4.2041415555384355e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.3826834323650898, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0050772696461588e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9238795325112867, dtype=xp.float64, device=device),
                xp.full(shape, 1.7645047084336677e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.40524131400498986, dtype=xp.float64, device=device),
                xp.full(shape, 9.911140194289988e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9142097557035307, dtype=xp.float64, device=device),
                xp.full(shape, -3.631618252781442e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.4275550934302821, dtype=xp.float64, device=device),
                xp.full(shape, 9.411189816295473e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9039892931234433, dtype=xp.float64, device=device),
                xp.full(shape, -6.609754468748431e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.4496113296546066, dtype=xp.float64, device=device),
                xp.full(shape, 4.883192423203524e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.8932243011955153, dtype=xp.float64, device=device),
                xp.full(shape, -4.116123915190891e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.47139673682599764, dtype=xp.float64, device=device),
                xp.full(shape, 6.516678136069013e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.881921264348355, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9843248405890562e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.49289819222978404, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0257831676562186e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.8700869911087115, dtype=xp.float64, device=device),
                xp.full(shape, -4.188851086854997e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5141027441932218, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.5712707523615624e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.8577286100002721, dtype=xp.float64, device=device),
                xp.full(shape, -4.818344793633662e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5349976198870973, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.3683132708358134e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.8448535652497071, dtype=xp.float64, device=device),
                xp.full(shape, -4.363136029687964e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5555702330196022, dtype=xp.float64, device=device),
                xp.full(shape, 4.709410940561677e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8314696123025452, dtype=xp.float64, device=device),
                xp.full(shape, 1.4073856984728024e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.5758081914178453, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.7909495458942734e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.8175848131515837, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4883149812426772e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.5956993044924334, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3438641936579467e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.8032075314806449, dtype=xp.float64, device=device),
                xp.full(shape, -3.306060980481491e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6152315905806268, dtype=xp.float64, device=device),
                xp.full(shape, 2.623141776726695e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7883464276266062, dtype=xp.float64, device=device),
                xp.full(shape, 3.439699315405971e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6343932841636455, dtype=xp.float64, device=device),
                xp.full(shape, 1.0420901929280035e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.773010453362737, dtype=xp.float64, device=device),
                xp.full(shape, -3.256590703364977e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6531728429537768, dtype=xp.float64, device=device),
                xp.full(shape, 8.569564206002624e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.7572088465064846, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9909098777335502e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.6715589548470184, dtype=xp.float64, device=device),
                xp.full(shape, -4.048903774929669e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7409511253549591, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4708616952297345e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.6895405447370669, dtype=xp.float64, device=device),
                xp.full(shape, -1.588932329480679e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7242470829514669, dtype=xp.float64, device=device),
                xp.full(shape, 2.9198471334403004e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7071067811865476, dtype=xp.float64, device=device),
                xp.full(shape, -4.833646656726457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7071067811865476, dtype=xp.float64, device=device),
                xp.full(shape, -4.833646656726457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7242470829514669, dtype=xp.float64, device=device),
                xp.full(shape, 2.9198471334403004e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6895405447370669, dtype=xp.float64, device=device),
                xp.full(shape, -1.588932329480679e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7409511253549591, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4708616952297345e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.6715589548470184, dtype=xp.float64, device=device),
                xp.full(shape, -4.048903774929669e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7572088465064846, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9909098777335502e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.6531728429537768, dtype=xp.float64, device=device),
                xp.full(shape, 8.569564206002624e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.773010453362737, dtype=xp.float64, device=device),
                xp.full(shape, -3.256590703364977e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6343932841636455, dtype=xp.float64, device=device),
                xp.full(shape, 1.0420901929280035e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7883464276266062, dtype=xp.float64, device=device),
                xp.full(shape, 3.439699315405971e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6152315905806268, dtype=xp.float64, device=device),
                xp.full(shape, 2.623141776726695e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8032075314806449, dtype=xp.float64, device=device),
                xp.full(shape, -3.306060980481491e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5956993044924334, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3438641936579467e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.8175848131515837, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4883149812426772e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.5758081914178453, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.7909495458942734e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.8314696123025452, dtype=xp.float64, device=device),
                xp.full(shape, 1.4073856984728024e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.5555702330196022, dtype=xp.float64, device=device),
                xp.full(shape, 4.709410940561677e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8448535652497071, dtype=xp.float64, device=device),
                xp.full(shape, -4.363136029687964e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5349976198870973, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.3683132708358134e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.8577286100002721, dtype=xp.float64, device=device),
                xp.full(shape, -4.818344793633662e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5141027441932218, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.5712707523615624e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.8700869911087115, dtype=xp.float64, device=device),
                xp.full(shape, -4.188851086854997e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.49289819222978404, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0257831676562186e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.881921264348355, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9843248405890562e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.47139673682599764, dtype=xp.float64, device=device),
                xp.full(shape, 6.516678136069013e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.8932243011955153, dtype=xp.float64, device=device),
                xp.full(shape, -4.116123915190891e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.4496113296546066, dtype=xp.float64, device=device),
                xp.full(shape, 4.883192423203524e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9039892931234433, dtype=xp.float64, device=device),
                xp.full(shape, -6.609754468748431e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.4275550934302821, dtype=xp.float64, device=device),
                xp.full(shape, 9.411189816295473e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9142097557035307, dtype=xp.float64, device=device),
                xp.full(shape, -3.631618252781442e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.40524131400498986, dtype=xp.float64, device=device),
                xp.full(shape, 9.911140194289988e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9238795325112867, dtype=xp.float64, device=device),
                xp.full(shape, 1.7645047084336677e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.3826834323650898, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0050772696461588e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9329927988347388, dtype=xp.float64, device=device),
                xp.full(shape, 4.2041415555384355e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.35989503653498817, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7601687123839282e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9415440651830208, dtype=xp.float64, device=device),
                xp.full(shape, -2.789637954769834e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.33688985339222005, dtype=xp.float64, device=device),
                xp.full(shape, -4.200094003347509e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9495281805930367, dtype=xp.float64, device=device),
                xp.full(shape, -7.55441519280433e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.31368174039889146, dtype=xp.float64, device=device),
                xp.full(shape, 1.4560447299968912e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9569403357322088, dtype=xp.float64, device=device),
                xp.full(shape, 4.05538698618757e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.2902846772544624, dtype=xp.float64, device=device),
                xp.full(shape, -1.892797870777425e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9637760657954398, dtype=xp.float64, device=device),
                xp.full(shape, 2.646395056122003e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.26671275747489837, dtype=xp.float64, device=device),
                xp.full(shape, 2.0941222578826688e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.970031253194544, dtype=xp.float64, device=device),
                xp.full(shape, 1.8365300348428844e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.2429801799032639, dtype=xp.float64, device=device),
                xp.full(shape, -8.751431529719663e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9757021300385286, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5572556081259686e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.2191012401568698, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6513812299150776e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9807852804032304, dtype=xp.float64, device=device),
                xp.full(shape, 1.8546939997825006e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.19509032201612828, dtype=xp.float64, device=device),
                xp.full(shape, -7.991079068461731e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9852776423889412, dtype=xp.float64, device=device),
                xp.full(shape, 2.3155637027900207e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.17096188876030122, dtype=xp.float64, device=device),
                xp.full(shape, 9.19199801817591e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.989176509964781, dtype=xp.float64, device=device),
                xp.full(shape, -4.098730993704711e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.14673047445536175, dtype=xp.float64, device=device),
                xp.full(shape, 3.726947147046568e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.99247953459871, dtype=xp.float64, device=device),
                xp.full(shape, 3.1093055095428906e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1224106751992162, dtype=xp.float64, device=device),
                xp.full(shape, 2.8354501489965335e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9951847266721969, dtype=xp.float64, device=device),
                xp.full(shape, -4.248691367830441e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0980171403295606, dtype=xp.float64, device=device),
                xp.full(shape, -1.634582362244256e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9972904566786902, dtype=xp.float64, device=device),
                xp.full(shape, 9.164769537110173e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.07356456359966743, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.7784941506273593e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9987954562051724, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2291693337075465e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.049067674327418015, dtype=xp.float64, device=device),
                xp.full(shape, -6.79610372051828e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9996988186962042, dtype=xp.float64, device=device),
                xp.full(shape, -2.985148640379975e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.024541228522912288, dtype=xp.float64, device=device),
                xp.full(shape, -9.186849012577878e-20, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.9996988186962042, dtype=xp.float64, device=device),
                xp.full(shape, -2.985148640379975e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.024541228522912288, dtype=xp.float64, device=device),
                xp.full(shape, 9.186849012577878e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9987954562051724, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2291693337075465e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.049067674327418015, dtype=xp.float64, device=device),
                xp.full(shape, 6.79610372051828e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9972904566786902, dtype=xp.float64, device=device),
                xp.full(shape, 9.164769537110173e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.07356456359966743, dtype=xp.float64, device=device),
                xp.full(shape, 2.7784941506273593e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9951847266721969, dtype=xp.float64, device=device),
                xp.full(shape, -4.248691367830441e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.0980171403295606, dtype=xp.float64, device=device),
                xp.full(shape, 1.634582362244256e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.99247953459871, dtype=xp.float64, device=device),
                xp.full(shape, 3.1093055095428906e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.1224106751992162, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8354501489965335e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.989176509964781, dtype=xp.float64, device=device),
                xp.full(shape, -4.098730993704711e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.14673047445536175, dtype=xp.float64, device=device),
                xp.full(shape, -3.726947147046568e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9852776423889412, dtype=xp.float64, device=device),
                xp.full(shape, 2.3155637027900207e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.17096188876030122, dtype=xp.float64, device=device),
                xp.full(shape, -9.19199801817591e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9807852804032304, dtype=xp.float64, device=device),
                xp.full(shape, 1.8546939997825006e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.19509032201612828, dtype=xp.float64, device=device),
                xp.full(shape, 7.991079068461731e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9757021300385286, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5572556081259686e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.2191012401568698, dtype=xp.float64, device=device),
                xp.full(shape, 3.6513812299150776e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.970031253194544, dtype=xp.float64, device=device),
                xp.full(shape, 1.8365300348428844e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.2429801799032639, dtype=xp.float64, device=device),
                xp.full(shape, 8.751431529719663e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9637760657954398, dtype=xp.float64, device=device),
                xp.full(shape, 2.646395056122003e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.26671275747489837, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0941222578826688e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9569403357322088, dtype=xp.float64, device=device),
                xp.full(shape, 4.05538698618757e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.2902846772544624, dtype=xp.float64, device=device),
                xp.full(shape, 1.892797870777425e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9495281805930367, dtype=xp.float64, device=device),
                xp.full(shape, -7.55441519280433e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.31368174039889146, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4560447299968912e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9415440651830208, dtype=xp.float64, device=device),
                xp.full(shape, -2.789637954769834e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.33688985339222005, dtype=xp.float64, device=device),
                xp.full(shape, 4.200094003347509e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9329927988347388, dtype=xp.float64, device=device),
                xp.full(shape, 4.2041415555384355e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.35989503653498817, dtype=xp.float64, device=device),
                xp.full(shape, 1.7601687123839282e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9238795325112867, dtype=xp.float64, device=device),
                xp.full(shape, 1.7645047084336677e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.3826834323650898, dtype=xp.float64, device=device),
                xp.full(shape, 1.0050772696461588e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9142097557035307, dtype=xp.float64, device=device),
                xp.full(shape, -3.631618252781442e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.40524131400498986, dtype=xp.float64, device=device),
                xp.full(shape, -9.911140194289988e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9039892931234433, dtype=xp.float64, device=device),
                xp.full(shape, -6.609754468748431e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.4275550934302821, dtype=xp.float64, device=device),
                xp.full(shape, -9.411189816295473e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.8932243011955153, dtype=xp.float64, device=device),
                xp.full(shape, -4.116123915190891e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.4496113296546066, dtype=xp.float64, device=device),
                xp.full(shape, -4.883192423203524e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.881921264348355, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9843248405890562e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.47139673682599764, dtype=xp.float64, device=device),
                xp.full(shape, -6.516678136069013e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.8700869911087115, dtype=xp.float64, device=device),
                xp.full(shape, -4.188851086854997e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.49289819222978404, dtype=xp.float64, device=device),
                xp.full(shape, 1.0257831676562186e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.8577286100002721, dtype=xp.float64, device=device),
                xp.full(shape, -4.818344793633662e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.5141027441932218, dtype=xp.float64, device=device),
                xp.full(shape, 4.5712707523615624e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8448535652497071, dtype=xp.float64, device=device),
                xp.full(shape, -4.363136029687964e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.5349976198870973, dtype=xp.float64, device=device),
                xp.full(shape, 5.3683132708358134e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8314696123025452, dtype=xp.float64, device=device),
                xp.full(shape, 1.4073856984728024e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.5555702330196022, dtype=xp.float64, device=device),
                xp.full(shape, -4.709410940561677e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8175848131515837, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4883149812426772e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.5758081914178453, dtype=xp.float64, device=device),
                xp.full(shape, 3.7909495458942734e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8032075314806449, dtype=xp.float64, device=device),
                xp.full(shape, -3.306060980481491e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.5956993044924334, dtype=xp.float64, device=device),
                xp.full(shape, 1.3438641936579467e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7883464276266062, dtype=xp.float64, device=device),
                xp.full(shape, 3.439699315405971e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.6152315905806268, dtype=xp.float64, device=device),
                xp.full(shape, -2.623141776726695e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.773010453362737, dtype=xp.float64, device=device),
                xp.full(shape, -3.256590703364977e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.6343932841636455, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0420901929280035e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.7572088465064846, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9909098777335502e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.6531728429537768, dtype=xp.float64, device=device),
                xp.full(shape, -8.569564206002624e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.7409511253549591, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4708616952297345e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.6715589548470184, dtype=xp.float64, device=device),
                xp.full(shape, 4.048903774929669e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7242470829514669, dtype=xp.float64, device=device),
                xp.full(shape, 2.9198471334403004e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.6895405447370669, dtype=xp.float64, device=device),
                xp.full(shape, 1.588932329480679e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7071067811865476, dtype=xp.float64, device=device),
                xp.full(shape, -4.833646656726457e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.7071067811865476, dtype=xp.float64, device=device),
                xp.full(shape, 4.833646656726457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6895405447370669, dtype=xp.float64, device=device),
                xp.full(shape, -1.588932329480679e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.7242470829514669, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.9198471334403004e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.6715589548470184, dtype=xp.float64, device=device),
                xp.full(shape, -4.048903774929669e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.7409511253549591, dtype=xp.float64, device=device),
                xp.full(shape, 1.4708616952297345e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6531728429537768, dtype=xp.float64, device=device),
                xp.full(shape, 8.569564206002624e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.7572088465064846, dtype=xp.float64, device=device),
                xp.full(shape, 1.9909098777335502e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6343932841636455, dtype=xp.float64, device=device),
                xp.full(shape, 1.0420901929280035e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.773010453362737, dtype=xp.float64, device=device),
                xp.full(shape, 3.256590703364977e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.6152315905806268, dtype=xp.float64, device=device),
                xp.full(shape, 2.623141776726695e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.7883464276266062, dtype=xp.float64, device=device),
                xp.full(shape, -3.439699315405971e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5956993044924334, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3438641936579467e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.8032075314806449, dtype=xp.float64, device=device),
                xp.full(shape, 3.306060980481491e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5758081914178453, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.7909495458942734e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.8175848131515837, dtype=xp.float64, device=device),
                xp.full(shape, 1.4883149812426772e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5555702330196022, dtype=xp.float64, device=device),
                xp.full(shape, 4.709410940561677e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.8314696123025452, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4073856984728024e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.5349976198870973, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.3683132708358134e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.8448535652497071, dtype=xp.float64, device=device),
                xp.full(shape, 4.363136029687964e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5141027441932218, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.5712707523615624e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.8577286100002721, dtype=xp.float64, device=device),
                xp.full(shape, 4.818344793633662e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.49289819222978404, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0257831676562186e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.8700869911087115, dtype=xp.float64, device=device),
                xp.full(shape, 4.188851086854997e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.47139673682599764, dtype=xp.float64, device=device),
                xp.full(shape, 6.516678136069013e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.881921264348355, dtype=xp.float64, device=device),
                xp.full(shape, 1.9843248405890562e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.4496113296546066, dtype=xp.float64, device=device),
                xp.full(shape, 4.883192423203524e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.8932243011955153, dtype=xp.float64, device=device),
                xp.full(shape, 4.116123915190891e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.4275550934302821, dtype=xp.float64, device=device),
                xp.full(shape, 9.411189816295473e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.9039892931234433, dtype=xp.float64, device=device),
                xp.full(shape, 6.609754468748431e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.40524131400498986, dtype=xp.float64, device=device),
                xp.full(shape, 9.911140194289988e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.9142097557035307, dtype=xp.float64, device=device),
                xp.full(shape, 3.631618252781442e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.3826834323650898, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0050772696461588e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.9238795325112867, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7645047084336677e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.35989503653498817, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7601687123839282e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.9329927988347388, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.2041415555384355e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.33688985339222005, dtype=xp.float64, device=device),
                xp.full(shape, -4.200094003347509e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.9415440651830208, dtype=xp.float64, device=device),
                xp.full(shape, 2.789637954769834e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.31368174039889146, dtype=xp.float64, device=device),
                xp.full(shape, 1.4560447299968912e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.9495281805930367, dtype=xp.float64, device=device),
                xp.full(shape, 7.55441519280433e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.2902846772544624, dtype=xp.float64, device=device),
                xp.full(shape, -1.892797870777425e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.9569403357322088, dtype=xp.float64, device=device),
                xp.full(shape, -4.05538698618757e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.26671275747489837, dtype=xp.float64, device=device),
                xp.full(shape, 2.0941222578826688e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.9637760657954398, dtype=xp.float64, device=device),
                xp.full(shape, -2.646395056122003e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.2429801799032639, dtype=xp.float64, device=device),
                xp.full(shape, -8.751431529719663e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.970031253194544, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8365300348428844e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.2191012401568698, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.6513812299150776e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.9757021300385286, dtype=xp.float64, device=device),
                xp.full(shape, 2.5572556081259686e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.19509032201612828, dtype=xp.float64, device=device),
                xp.full(shape, -7.991079068461731e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.9807852804032304, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8546939997825006e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.17096188876030122, dtype=xp.float64, device=device),
                xp.full(shape, 9.19199801817591e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.9852776423889412, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3155637027900207e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.14673047445536175, dtype=xp.float64, device=device),
                xp.full(shape, 3.726947147046568e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.989176509964781, dtype=xp.float64, device=device),
                xp.full(shape, 4.098730993704711e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.1224106751992162, dtype=xp.float64, device=device),
                xp.full(shape, 2.8354501489965335e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.99247953459871, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.1093055095428906e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0980171403295606, dtype=xp.float64, device=device),
                xp.full(shape, -1.634582362244256e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.9951847266721969, dtype=xp.float64, device=device),
                xp.full(shape, 4.248691367830441e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.07356456359966743, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.7784941506273593e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.9972904566786902, dtype=xp.float64, device=device),
                xp.full(shape, -9.164769537110173e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.049067674327418015, dtype=xp.float64, device=device),
                xp.full(shape, -6.79610372051828e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.9987954562051724, dtype=xp.float64, device=device),
                xp.full(shape, 1.2291693337075465e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.024541228522912288, dtype=xp.float64, device=device),
                xp.full(shape, -9.186849012577878e-20, dtype=xp.float64, device=device),
                xp.full(shape, -0.9996988186962042, dtype=xp.float64, device=device),
                xp.full(shape, 2.985148640379975e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.00019174759731070332, dtype=xp.float64, device=device),
                xp.full(shape, -1.119359730219912e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999816164293, dtype=xp.float64, device=device),
                xp.full(shape, -4.044406916806987e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.00038349518757139556, dtype=xp.float64, device=device),
                xp.full(shape, 2.5865284466133177e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999999264657179, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.0976445165762006e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0005752427637320661, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5042992273952864e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999998345478677, dtype=xp.float64, device=device),
                xp.full(shape, 2.773543428760111e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0007669903187427045, dtype=xp.float64, device=device),
                xp.full(shape, 4.143899556056848e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999997058628822, dtype=xp.float64, device=device),
                xp.full(shape, -7.465514769641597e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.0009587378455533015, dtype=xp.float64, device=device),
                xp.full(shape, -4.43274997686292e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999995404107661, dtype=xp.float64, device=device),
                xp.full(shape, 3.288536551445325e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0011504853371138485, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7247398167388522e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999993381915255, dtype=xp.float64, device=device),
                xp.full(shape, 1.4740486071056625e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0013422327863743383, dtype=xp.float64, device=device),
                xp.full(shape, 4.7514692846504566e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999990992051678, dtype=xp.float64, device=device),
                xp.full(shape, 4.565129956122113e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0015339801862847657, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0467712971596958e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999988234517019, dtype=xp.float64, device=device),
                xp.full(shape, 3.067881716126108e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0017257275297951264, dtype=xp.float64, device=device),
                xp.full(shape, 1.79979138332162e-21, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999985109311378, dtype=xp.float64, device=device),
                xp.full(shape, 5.460192883119103e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.001917474809855419, dtype=xp.float64, device=device),
                xp.full(shape, 9.73116831274047e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.999998161643487, dtype=xp.float64, device=device),
                xp.full(shape, 2.518604834205904e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0021092220194156444, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4014237950993854e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999977755887623, dtype=xp.float64, device=device),
                xp.full(shape, 5.3577747821761324e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0023009691514258054, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7520084659445056e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999973527669782, dtype=xp.float64, device=device),
                xp.full(shape, -3.711307390064785e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.002492716198835908, dtype=xp.float64, device=device),
                xp.full(shape, -9.065494103337795e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999968931781499, dtype=xp.float64, device=device),
                xp.full(shape, -2.201582358206929e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0026844631545959617, dtype=xp.float64, device=device),
                xp.full(shape, 1.0544033375962113e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999963968222944, dtype=xp.float64, device=device),
                xp.full(shape, 1.0224664131394512e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0028762100116559793, dtype=xp.float64, device=device),
                xp.full(shape, -1.283875351473137e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999958636994299, dtype=xp.float64, device=device),
                xp.full(shape, -9.48558719061876e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.003067956762965976, dtype=xp.float64, device=device),
                xp.full(shape, 1.2690279085455925e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999952938095762, dtype=xp.float64, device=device),
                xp.full(shape, -1.966806428532219e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.003259703401475973, dtype=xp.float64, device=device),
                xp.full(shape, 4.0627301618018584e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999946871527541, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.0317089809394365e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0034514499201359944, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0633053909313758e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999940437289858, dtype=xp.float64, device=device),
                xp.full(shape, -8.559878039818628e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.003643196311896068, dtype=xp.float64, device=device),
                xp.full(shape, 3.664505562947611e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999933635382952, dtype=xp.float64, device=device),
                xp.full(shape, 2.6795188825298042e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.003834942569706228, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5193311694351685e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999926465807072, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.9736606561458984e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.004026688686516512, dtype=xp.float64, device=device),
                xp.full(shape, 1.6195621844578252e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.999991892856248, dtype=xp.float64, device=device),
                xp.full(shape, 3.978857355189512e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.004218434655276964, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.7607806432777145e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999911023649456, dtype=xp.float64, device=device),
                xp.full(shape, 3.0044281937901997e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0044101804689376314, dtype=xp.float64, device=device),
                xp.full(shape, 1.5453768612871683e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999902751068289, dtype=xp.float64, device=device),
                xp.full(shape, 8.31507742379806e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.0046019261204485705, dtype=xp.float64, device=device),
                xp.full(shape, 2.6965454565249836e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999894110819284, dtype=xp.float64, device=device),
                xp.full(shape, -2.95937535626251e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.004793671602759841, dtype=xp.float64, device=device),
                xp.full(shape, 1.1009691462753513e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999885102902757, dtype=xp.float64, device=device),
                xp.full(shape, 4.2687289625719894e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.0049854169088215106, dtype=xp.float64, device=device),
                xp.full(shape, -3.385483602385284e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999875727319041, dtype=xp.float64, device=device),
                xp.full(shape, 3.8001543996690333e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.005177162031583651, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.3062020958888796e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.999986598406848, dtype=xp.float64, device=device),
                xp.full(shape, 1.0776477520898826e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.005368906963996343, dtype=xp.float64, device=device),
                xp.full(shape, -2.807511905936385e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999855873151432, dtype=xp.float64, device=device),
                xp.full(shape, 3.497781679400427e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.005560651699009674, dtype=xp.float64, device=device),
                xp.full(shape, -1.924503135859936e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.999984539456827, dtype=xp.float64, device=device),
                xp.full(shape, -1.793637500303546e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.005752396229573737, dtype=xp.float64, device=device),
                xp.full(shape, -5.500377527213146e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999834548319377, dtype=xp.float64, device=device),
                xp.full(shape, -3.492785507060668e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.005944140548638634, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4693828947872935e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999823334405153, dtype=xp.float64, device=device),
                xp.full(shape, 5.553475103367759e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.006135884649154475, dtype=xp.float64, device=device),
                xp.full(shape, 9.054525748247493e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999811752826011, dtype=xp.float64, device=device),
                xp.full(shape, 3.3568103522895585e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.006327628524071378, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8930908641286304e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999799803582377, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2923057759356727e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.006519372166339468, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0161361649987945e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999787486674688, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8884175886587334e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.006711115568908879, dtype=xp.float64, device=device),
                xp.full(shape, 3.4981933321126623e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999774802103399, dtype=xp.float64, device=device),
                xp.full(shape, -3.055823728296546e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.006902858724729756, dtype=xp.float64, device=device),
                xp.full(shape, 3.5188172334166856e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999761749868976, dtype=xp.float64, device=device),
                xp.full(shape, -2.813889038443065e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.00709460162675225, dtype=xp.float64, device=device),
                xp.full(shape, -4.410456055913498e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999748329971898, dtype=xp.float64, device=device),
                xp.full(shape, 1.6074079715076766e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.007286344267926522, dtype=xp.float64, device=device),
                xp.full(shape, -2.204462340246159e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999734542412659, dtype=xp.float64, device=device),
                xp.full(shape, 3.8281436353859365e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.007478086641202745, dtype=xp.float64, device=device),
                xp.full(shape, -3.771474296505765e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999720387191767, dtype=xp.float64, device=device),
                xp.full(shape, -5.795020367155283e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.007669828739531098, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.0534590657969605e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999705864309741, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.9892014955437535e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.007861570555861773, dtype=xp.float64, device=device),
                xp.full(shape, -4.954730981135466e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999690973767116, dtype=xp.float64, device=device),
                xp.full(shape, -3.925131498676209e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.008053312083144972, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0691055028568329e-20, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999675715564438, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9599391878833586e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.008245053314330907, dtype=xp.float64, device=device),
                xp.full(shape, -6.971384600449217e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999660089702269, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.8171736291137565e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0084367942423698, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.5319791516383735e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999644096181183, dtype=xp.float64, device=device),
                xp.full(shape, 3.9351986624151286e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.008628534860211886, dtype=xp.float64, device=device),
                xp.full(shape, 4.908103008979821e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999627735001769, dtype=xp.float64, device=device),
                xp.full(shape, -1.728798989242421e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.008820275160807411, dtype=xp.float64, device=device),
                xp.full(shape, 5.665514453569473e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999611006164628, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.4755276547944313e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.009012015137106633, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3840089531991405e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999593909670375, dtype=xp.float64, device=device),
                xp.full(shape, 4.7746645486440834e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.00920375478205982, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2136591693535934e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999576445519639, dtype=xp.float64, device=device),
                xp.full(shape, -3.152783686664729e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.009395494088617251, dtype=xp.float64, device=device),
                xp.full(shape, 4.25195900572951e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999558613713061, dtype=xp.float64, device=device),
                xp.full(shape, 9.265035041397317e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.009587233049729225, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2711920470013776e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999540414251298, dtype=xp.float64, device=device),
                xp.full(shape, 7.377611041521339e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.009778971658346043, dtype=xp.float64, device=device),
                xp.full(shape, 6.20709696019498e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999521847135018, dtype=xp.float64, device=device),
                xp.full(shape, 4.1602236378036795e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.009970709907418029, dtype=xp.float64, device=device),
                xp.full(shape, 6.807079200365669e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999502912364905, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1820418385973025e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.010162447789895515, dtype=xp.float64, device=device),
                xp.full(shape, -8.587277976588204e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999483609941654, dtype=xp.float64, device=device),
                xp.full(shape, -3.511465746349404e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.010354185298728844, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0418623725400424e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999463939865975, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.0392268763107976e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.010545922426868378, dtype=xp.float64, device=device),
                xp.full(shape, -2.411104063386565e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999443902138591, dtype=xp.float64, device=device),
                xp.full(shape, 2.2110076199625822e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.010737659167264492, dtype=xp.float64, device=device),
                xp.full(shape, -8.662615695318155e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999423496760239, dtype=xp.float64, device=device),
                xp.full(shape, -8.479953148742818e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.010929395512867571, dtype=xp.float64, device=device),
                xp.full(shape, 5.367518754229206e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.999940272373167, dtype=xp.float64, device=device),
                xp.full(shape, -9.120333854516053e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.011121131456628021, dtype=xp.float64, device=device),
                xp.full(shape, 1.8305109349461893e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999381583053646, dtype=xp.float64, device=device),
                xp.full(shape, 1.3332737758794198e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.011312866991496258, dtype=xp.float64, device=device),
                xp.full(shape, 3.887446862337419e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999360074726946, dtype=xp.float64, device=device),
                xp.full(shape, -3.952492016786769e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.011504602110422715, dtype=xp.float64, device=device),
                xp.full(shape, -5.782191652775988e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.999933819875236, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.4581425486372508e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.011696336806357838, dtype=xp.float64, device=device),
                xp.full(shape, 4.347571255197199e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999315955130692, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3009494358694794e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.011888071072252093, dtype=xp.float64, device=device),
                xp.full(shape, -4.189518973940274e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999293343862761, dtype=xp.float64, device=device),
                xp.full(shape, -9.682068961630918e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.012079804901055957, dtype=xp.float64, device=device),
                xp.full(shape, 1.517843871695532e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999270364949396, dtype=xp.float64, device=device),
                xp.full(shape, 4.0761528804220867e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.012271538285719925, dtype=xp.float64, device=device),
                xp.full(shape, 6.919790764028317e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999247018391445, dtype=xp.float64, device=device),
                xp.full(shape, 3.793108251266801e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.012463271219194511, dtype=xp.float64, device=device),
                xp.full(shape, 4.638883111973758e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999223304189765, dtype=xp.float64, device=device),
                xp.full(shape, 2.0655764370180044e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.012655003694430242, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.9379918448963504e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999199222345228, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.4578811996864666e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.012846735704377662, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0677317419704059e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999174772858718, dtype=xp.float64, device=device),
                xp.full(shape, -9.141730016981581e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.013038467241987333, dtype=xp.float64, device=device),
                xp.full(shape, 5.246394490673735e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999149955731135, dtype=xp.float64, device=device),
                xp.full(shape, 4.222560466074131e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.013230198300209836, dtype=xp.float64, device=device),
                xp.full(shape, -6.153376561797304e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999124770963392, dtype=xp.float64, device=device),
                xp.full(
                    shape, -6.3478073380217856e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.013421928871995767, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.5984933351350486e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9999099218556415, dtype=xp.float64, device=device),
                xp.full(shape, -3.924821328737653e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.01361365895029574, dtype=xp.float64, device=device),
                xp.full(shape, 1.9143660996829865e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999073298511143, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.2447420282797203e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.01380538852806039, dtype=xp.float64, device=device),
                xp.full(shape, 1.3568556842981468e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999047010828529, dtype=xp.float64, device=device),
                xp.full(shape, -5.350624947347424e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.013997117598240369, dtype=xp.float64, device=device),
                xp.full(shape, 2.6081207045615827e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9999020355509539, dtype=xp.float64, device=device),
                xp.full(shape, -3.953343506780932e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.014188846153786345, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0371362086254954e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9998993332555154, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.9233782887023024e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.014380574187649008, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.8037316687668803e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9998965941966367, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.8894712291347778e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.014572301692779066, dtype=xp.float64, device=device),
                xp.full(shape, -8.31725776227412e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998938183744185, dtype=xp.float64, device=device),
                xp.full(shape, 2.2636296106754623e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.014764028662127246, dtype=xp.float64, device=device),
                xp.full(shape, 6.071518942146785e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.999891005788963, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.7126715363987616e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.014955755088644298, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.2050091266595937e-19, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9998881564403733, dtype=xp.float64, device=device),
                xp.full(shape, 8.807384156569313e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.015147480965280987, dtype=xp.float64, device=device),
                xp.full(shape, -5.616037941837151e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998852703287545, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.3234705680488246e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.015339206284988102, dtype=xp.float64, device=device),
                xp.full(shape, -8.44625788654017e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998823474542126, dtype=xp.float64, device=device),
                xp.full(shape, -3.547781487240854e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.015530931040716449, dtype=xp.float64, device=device),
                xp.full(shape, -6.649927734112778e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998793878168549, dtype=xp.float64, device=device),
                xp.full(shape, -3.176911196348676e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.015722655225416857, dtype=xp.float64, device=device),
                xp.full(shape, 1.347375420286018e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998763914167904, dtype=xp.float64, device=device),
                xp.full(shape, 3.4402472093316454e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.01591437883204018, dtype=xp.float64, device=device),
                xp.full(shape, 9.098143232793742e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998733582541293, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.9311838509919055e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.016106101853537287, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6940827414223089e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.999870288328983, dtype=xp.float64, device=device),
                xp.full(shape, -5.554587978146216e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.016297824282859065, dtype=xp.float64, device=device),
                xp.full(shape, 8.564146101261611e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998671816414644, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.2739589565602276e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.016489546112956437, dtype=xp.float64, device=device),
                xp.full(shape, -5.092858145965481e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998640381916877, dtype=xp.float64, device=device),
                xp.full(shape, 5.6062003639559056e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.016681267336780332, dtype=xp.float64, device=device),
                xp.full(shape, 2.31098512690526e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998608579797685, dtype=xp.float64, device=device),
                xp.full(shape, -9.392291958669977e-20, dtype=xp.float64, device=device),
                xp.full(shape, 0.016872987947281714, dtype=xp.float64, device=device),
                xp.full(shape, 1.6577009703648142e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998576410058239, dtype=xp.float64, device=device),
                xp.full(shape, -2.902309985295473e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.01706470793741156, dtype=xp.float64, device=device),
                xp.full(shape, 1.5858123281399114e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998543872699719, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.0997508124621864e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.01725642730012088, dtype=xp.float64, device=device),
                xp.full(shape, -1.63342605650194e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998510967723322, dtype=xp.float64, device=device),
                xp.full(shape, 2.3529288546825147e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.017448146028360693, dtype=xp.float64, device=device),
                xp.full(shape, 5.129691244134192e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998477695130259, dtype=xp.float64, device=device),
                xp.full(shape, 2.1417337013710923e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.017639864115082057, dtype=xp.float64, device=device),
                xp.full(shape, -2.758214393724215e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998444054921752, dtype=xp.float64, device=device),
                xp.full(shape, 5.092505637997117e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.01783158155323604, dtype=xp.float64, device=device),
                xp.full(shape, 8.778417443834747e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.999841004709904, dtype=xp.float64, device=device),
                xp.full(shape, 7.615530286472155e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.018023298335773742, dtype=xp.float64, device=device),
                xp.full(shape, 1.4725441179642308e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998375671663371, dtype=xp.float64, device=device),
                xp.full(shape, 2.844116920136577e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.01821501445564629, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1741210398871885e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.999834092861601, dtype=xp.float64, device=device),
                xp.full(shape, 4.7649903315396874e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.01840672990580482, dtype=xp.float64, device=device),
                xp.full(shape, 7.419553381283316e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998305817958234, dtype=xp.float64, device=device),
                xp.full(shape, 1.882514051755112e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.01859844467920051, dtype=xp.float64, device=device),
                xp.full(shape, 1.4844356446204249e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998270339691334, dtype=xp.float64, device=device),
                xp.full(shape, 2.5903372213604593e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.018790158768784558, dtype=xp.float64, device=device),
                xp.full(shape, -6.170643476276119e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998234493816616, dtype=xp.float64, device=device),
                xp.full(shape, -4.989748039979909e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.018981872167508178, dtype=xp.float64, device=device),
                xp.full(shape, 5.61635846526506e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998198280335394, dtype=xp.float64, device=device),
                xp.full(shape, 2.5028649944818147e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.019173584868322623, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.6182368312980211e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9998161699249004, dtype=xp.float64, device=device),
                xp.full(shape, -5.150728884102675e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.019365296864179156, dtype=xp.float64, device=device),
                xp.full(shape, 1.4563291545426533e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998124750558788, dtype=xp.float64, device=device),
                xp.full(shape, -7.271338997172686e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.019557008148029086, dtype=xp.float64, device=device),
                xp.full(shape, -7.851780073497625e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998087434266105, dtype=xp.float64, device=device),
                xp.full(shape, 5.1877998082925415e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.01974871871282373, dtype=xp.float64, device=device),
                xp.full(shape, 3.2628362156532133e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998049750372329, dtype=xp.float64, device=device),
                xp.full(shape, -3.635471201616073e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.019940428551514438, dtype=xp.float64, device=device),
                xp.full(shape, 1.7334468251694271e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9998011698878843, dtype=xp.float64, device=device),
                xp.full(shape, -2.380489848661066e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.020132137657052594, dtype=xp.float64, device=device),
                xp.full(shape, -6.797652205048171e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997973279787047, dtype=xp.float64, device=device),
                xp.full(shape, -5.182196962548756e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.020323846022389597, dtype=xp.float64, device=device),
                xp.full(shape, -1.420740382027274e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997934493098353, dtype=xp.float64, device=device),
                xp.full(shape, 2.6265744501269525e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.020515553640476875, dtype=xp.float64, device=device),
                xp.full(shape, 9.931913419085461e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997895338814188, dtype=xp.float64, device=device),
                xp.full(shape, 4.3344087891641635e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.020707260504265895, dtype=xp.float64, device=device),
                xp.full(shape, 8.244665862044622e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997855816935992, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.7402954814982855e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.02089896660670814, dtype=xp.float64, device=device),
                xp.full(shape, -7.477688653044579e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997815927465217, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1476248840257783e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.02109067194075512, dtype=xp.float64, device=device),
                xp.full(shape, 1.1620466560424503e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997775670403329, dtype=xp.float64, device=device),
                xp.full(shape, 1.1821635763382099e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.021282376499358387, dtype=xp.float64, device=device),
                xp.full(shape, 1.5272555545571069e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.999773504575181, dtype=xp.float64, device=device),
                xp.full(shape, 5.347024161362458e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.021474080275469508, dtype=xp.float64, device=device),
                xp.full(shape, -4.540796020768857e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997694053512153, dtype=xp.float64, device=device),
                xp.full(shape, 4.268117703228901e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.02166578326204008, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.1000255111606816e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9997652693685865, dtype=xp.float64, device=device),
                xp.full(shape, 3.893722923779755e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.021857485452021735, dtype=xp.float64, device=device),
                xp.full(shape, 1.0754774749655017e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997610966274466, dtype=xp.float64, device=device),
                xp.full(shape, 9.942217996185247e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.022049186838366135, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3171301084507434e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9997568871279491, dtype=xp.float64, device=device),
                xp.full(shape, 5.366000943097804e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.02224088741402496, dtype=xp.float64, device=device),
                xp.full(shape, 2.2491947884128646e-21, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997526408702488, dtype=xp.float64, device=device),
                xp.full(shape, -4.578033463301238e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.022432587171949934, dtype=xp.float64, device=device),
                xp.full(shape, 1.4869404295141763e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997483578545018, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.0934129929003316e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.022624286105092806, dtype=xp.float64, device=device),
                xp.full(shape, -1.569017727539126e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997440380808654, dtype=xp.float64, device=device),
                xp.full(shape, 1.7970728266525288e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.02281598420640535, dtype=xp.float64, device=device),
                xp.full(shape, -8.939410779418586e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997396815494987, dtype=xp.float64, device=device),
                xp.full(shape, 3.522660544415558e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.023007681468839372, dtype=xp.float64, device=device),
                xp.full(shape, 7.345144017741901e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997352882605617, dtype=xp.float64, device=device),
                xp.full(shape, 3.137684269225239e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.02319937788534672, dtype=xp.float64, device=device),
                xp.full(shape, 1.5683525850811149e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.999730858214216, dtype=xp.float64, device=device),
                xp.full(shape, -1.852668695970532e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.02339107344887926, dtype=xp.float64, device=device),
                xp.full(shape, 1.0296851750135518e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997263914106245, dtype=xp.float64, device=device),
                xp.full(shape, 6.961062173096628e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.023582768152388894, dtype=xp.float64, device=device),
                xp.full(shape, 2.0725672705782766e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997218878499513, dtype=xp.float64, device=device),
                xp.full(shape, 2.6431756966230512e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.023774461988827558, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5912493488143557e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9997173475323622, dtype=xp.float64, device=device),
                xp.full(shape, -2.233774791537826e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.023966154951147213, dtype=xp.float64, device=device),
                xp.full(shape, 4.775130940234958e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.9997127704580239, dtype=xp.float64, device=device),
                xp.full(shape, 3.965310689208705e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.024157847032299864, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.7070630703102177e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9997081566271049, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.3511367028085517e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.024349538225237534, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.2148277290519903e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9997035060397746, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.4490873565944873e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, -1.0, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)
clut_0_1: typing.Final[utils.Constant[tuple[typing.Literal[161]], utils.uint128]] = (
    utils.Constant(
        lambda xp, device, shape: utils.uint128_stack(  # type: ignore[arg-type,return-value]
            xp,
            [
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xC8FB2F886EC09F3, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x76A17954B2B7C517, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x1917A6BC29B42BE1, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xD8E72D912977EE71, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x259020DD1CC27444, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xC002A2684781F080, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x31F17078D34C156C, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x9732300393F33614, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x3E33F2F642BE355E, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x90887712E9DC9663, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x4A5018BB567C16A2, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xD725D3B9ED35FBAA, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x563E69D6AC7F73F8, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x408FCA9CC277FC1F, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x61F78A9ABAA58B46, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x98916152CF7EEE1C, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x6D744027857300AD, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x9B165CBA0C171818, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x78AD74E01BD8EC78, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x362474F1A105878F, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x839C3CC917FF6CB4, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xBFD79717F2880ABF, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x8E39D9CD73464364, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xBBA4CFECBFF54867, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x987FBFE70B81A708, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x19CEC845AC87A5C6, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xA267992848EEB0C0, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x3B5167EE359A234E, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xABEB49A46764FD15, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x1BECDA8089C1A94C, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xB504F333F9DE6484, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x597D89B3754ABE9F, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xBDAEF913557D76F0, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xAC85320F528D6D5D, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xC5E40358A8BA05A7, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x43DA25D99267326B, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xCD9F023F9C3A059E, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x23AF31DB7179A4AA, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xD4DB3148750D1819, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xF630E8B6DAC83E69, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xDB941A28CB71EC87, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x2C19B63253DA43FC, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xE1C5978C05ED8691, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xF4E8A8372F8C5810, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xE76BD7A1E63B9786, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x125129529D48A92F, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xEC835E79946A3145, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x7E610231AC1D6181, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xF1090827B43725FD, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x67127DB35B287316, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xF4FA0AB6316ED2EC, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x163C5C7F03B718C5, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xF853F7DC9186B952, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xC7ADC6B4988891BB, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFB14BE7FBAE58156, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x2172A361FD2A722F, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFD3AABF84528B50B, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xEAE6BD951C1DABBE, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFEC46D1E89292CF0, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x41390EFDC726E9EF, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFB10F1BCB6BEF1D, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x421E8EDAAF59453E, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFFFB10B0D19F76, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x491A703231E0A12E, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFFEC42C3773235, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xEC9E2E75CB525F2C, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFFD3963882D553, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x6276B75B91DE105E, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFFB10B10E80E95, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x3031437D7ECCB9DF, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFF84A14DFBCC6A, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x858425D8B397DEE6, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFF4E58F17465DE, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x177338053FD93920, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFF0E31FD699A85, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x3A11D60588D8B96E, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFEC42C7454926B, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x38E310779EDFEC68, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFE7048590FDDF8, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xEDD8E1034213F22B, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFE1285AED775D8, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x96F351EFC65556CF, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFDAAE47948BAD5, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xEA80AEDD6A19710F, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFD3964BC6275BA, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x69FFF9AE0DEDB047, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFCBE067C84D725, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xF3A703B987ECA44A, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFC38C9BE717763, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x928DB07A0E70BA36, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFBA9AE874B563A, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x8D800BED6653DCBA, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFB10B4DC96DABB, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xB47903F7A19F8EE2, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFFA6DDCC439D30A, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xECC7B9244A48EB19, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFF9C126447B7424, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xFBE18032D0016082, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFF90A91640459A1, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x90E2D2EAF6DA4D1E, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFF84A1E29DE8571, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x8CC193C5D508E13F, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFF77FCC9D755F99, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x89332D07A713477E, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFF6AB9CC695B5E8, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x9E4938F661AA140C, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFF5CD8EAD6DBBAB, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x66C785E86DFBB75F, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFF4E5A25A8D095B, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x43366DF666FD54FF, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFF3F3D7D6E49C49, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xDBB49F29FA872A83, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFF2F82F2BC6D648, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xE08B96133ECCE0BD, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFF1F2A862E77D4E, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x98A31BCDA3DEF20, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFF0E343865BBB13, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x5428ED0647C9E5D1, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFEFCA00A09A1CB3, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x807B6E7A4A723DAE, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFEEA6DFBC7A9242, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xCCF344C647917821, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFED79E0E5366E63, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xF0F7CB05BDE024F1, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFEC4304266865D9, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x5657552366961732, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFEB02498C0C8F12, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x9195E99FBCA2F10A, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFE9B7B1228061B6, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x191DF31AAA6F7F45, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFE8633AF682B627, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x3B57790BF77B6B2D, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFE704E71533C508, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x53AA9423BB0ADC21, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFE59CB58C1526B9, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x3E71F7D99688082A, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFE42AA66909D2D2, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xBE28FBEC7CFB8A6, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFE2AEB9BA561F99, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xF1ED54343FE7BE24, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFE128EF8E9FC17A, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x7D209F32D42D864E, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFDF9947F4EDCA6F, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x8E6EE05573D420, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFDDFFC2FCA8A970, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x44BD28B8D85B530A, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFDC5C60B59A29DC, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x75A8951FC304B914, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFDAAF212FED72DB, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x4FD8F038449EC436, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFD8F8047C2F06BE, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x8C9611F0B1D8F023, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFD7370AAB4CC25E, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x8D3CD437DC7FA9D2, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFD56C33CE95DC73, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x45BD035EDB0A65F5, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFD3977FF7BAE4E9, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x664649B4D541B9C5, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFD1B8EF38CDC433, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xC42AAC754BEDCFDE, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFCFD081A441BA99, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x1FD552BF146B4A6, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFCDDE374CEB5F7D, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x76F487BB853A6989, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFCBE2104600A0A9, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x5595CA3F421AE09C, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFC9DC0CA318C18B, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x11B369083A7A62E5, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFC7CC2C782C5A76, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x5C2A6019679E41F, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFC5B26FD99557DD, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x579207CFE424DCB7, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFC38ED6DC0EF98B, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x1C676208AA3BE545, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFC1616194B5D1D3, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xBC8D54E81D94F831, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFBF2A101907C4C5, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x965827F33D906C7C, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFBCE8E27EE40754, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xE0AA07FCB29EEF39, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFBA9DD8DC8B1E83, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xCCFED60A91097C48, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFB848F3489EDE86, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xE907D9A298AB1FEB, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFB5EA31DA2269E5, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xBFDFCE09AEA7AC02, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFFB38194A87A3097, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xBADFE70A1EF51116, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x3243F655D966C0, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xC3B0ABF2B35A62F8, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x6487EABB991CB6, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x11AD1D7B5620834A, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x96CBDB41258434, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xC4A32C4560D01E70, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xC90FC5F66525D2, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x57480F7956B64707, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xFB53A8EB3EC385, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x328421CF8014D698, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x12D97822F996BC4, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xF96857B5AA8F6208, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x15FDB4FD35C8CAA, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xD230A30592F25049, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x1921F0FE6700711, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xAB967FE6B7A9B037, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x1C462C078BC41B6, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x7DB6E69AB68F0D10, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x1F6A65F9A2A3C58, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x85CEDE1F0314607B, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x228E9EB5AA3A2D9, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x7C11EBC1B33CAFB5, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x25B2D61CA12E05D, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xC2DD9C015A46E767, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x28D70C0F863326C, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x8E8D6151676AE94D, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x2BFB406F580BC10, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x53205A54588F0AB, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x2F1F731D15898F5, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x556FEBF4862DA970, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x3243A3F9BD8F08C, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xC3C75F41B6CE7AA8, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x3567D2E64F10929, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xAD8A2D0C1A9E3A8C, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x388BFFC3C915B22, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x80C1C97A65CF2291, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x3BB02A732ABA3F0, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xA8493BF9C07F7765, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x3ED452D5732F950, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x6B5E1380C7E6BDDB, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x41F878CBA1BDC60, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xBFEBA221FB9D05BE, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x451C9C36B5C4CC3, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xED3C01C030008BB, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x4840BCF7AEBDBBA, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xE97857207BC589DA, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x4B64DAEF8C3BF4D, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xAFC8F71B8EB233EE, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x4E88F5FF4DEE562, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x2617B65F5A2A8F5A, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x51AD0E07F3A06DF, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xF9F89FB65BE2A455, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x54D122EA7D3BACF, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x356EF187634A531D, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x57F53487EAC8977, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x9FAB71E43D71E2B7, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x5B1942C13C6FF80, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xA9F1C1238FD05D5, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x5E3D4D77727C10D, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x8CA56CD8D54B97F0, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x6161548B8D59CE2, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xA58993A76B3F4FFE, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x648557DE8D99F7E, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x4E29CF6E5FED0679, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x67A9575173F263A, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xF1FC3EDB7A0F1757, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x6ACD52C5413F26D, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x51B86C83422CBAB4, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x6DF14A1AF683C83, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x4E68E062EB177E2D, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x71153D3394EC722, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x9C28010F1C93A252, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x74392BF01DCF247, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x5BCB8FD41CB1096F, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x775D163192ACE62, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x9AC20C033D7F5CC3, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x7A80FBD8F532F78, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xB8654AA824578975, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x7DA4DCC7473C03F, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xB00590E675E4E556, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x80C8B8DD8AD153D, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x46F0804DAE5F13BA, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x83EC8FFCC22BFE5, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x1DB725856FF8C284, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x87106205EFB61B6, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xA3F67AD05A5BE69E, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x8A342EDA160BF5A, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xEDE5B1068D174BEA, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x8D57F65A37FD3C2, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x6AED92D34C17DF54, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x907BB867588E342, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x7C8C5732D89E910B, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x939F74E27AF8EB2, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xECC93966728E412D, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x96C32BACA2AE68B, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x437B2DD49D5FCA3C, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x99E6DCA6D357DFF, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xF9A60C93317892C4, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x9D0A87B210D7E1F, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x8A318BA775FD7B04, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xA02E2CAF5F4B8EF, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x5F3D645E787B94F2, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xA351CB7FC30BC88, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x9B56007D16D4AD5A, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xA675640440AE634, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xBDCD0D6BB4B9CD3E, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xA998F61DDD0758A, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x217954ED6093C44C, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xACBC81AD9D29F88, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x55213C653BFB79B7, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xAFE00694866A1B4, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x4CD34D2751C2E1DA, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xB30384B39E5D534, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x6B7029D39EFD7682, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xB626FBEBEADC1EC, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x63A95642F565102F, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xB94A6C1E7203198, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xEFB8391D83D6DA18, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xBC6DD52C3A342EB, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x5F10BFCA3D646401, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xBF9136F64A17CA4, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xF9530F050886D756, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xC2B4915DA89E0B2, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x35BFAC0F965612E2, dtype=xp.uint64, device=device),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0xC5D7E4435CFFF45, dtype=xp.uint64, device=device),
                    xp.full(shape, 0xC6718C1DFD2AA612, dtype=xp.uint64, device=device),
                ),
            ],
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


def mhUU[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    a: utils.ShapedArray[Shape, Device, utils.uint128],
    b: utils.ShapedArray[Shape, Device, utils.uint128],
) -> utils.ShapedArray[Shape, Device, utils.uint128]:
    a = utils._copy_array(xp, a)
    b = utils._copy_array(xp, b)
    out: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    ah: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    ah = utils.uint128_as_uint64(
        xp,
        utils.uint128_shift_right(
            xp,
            a,
            utils.uint128_from_high_low(
                xp,
                xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full(shape, 0x00000000000040, dtype=xp.uint64, device=device),
            ),
        ),
    )
    al: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    al = utils.uint128_as_uint64(xp, a)
    bh: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    bh = utils.uint128_as_uint64(
        xp,
        utils.uint128_shift_right(
            xp,
            b,
            utils.uint128_from_high_low(
                xp,
                xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full(shape, 0x00000000000040, dtype=xp.uint64, device=device),
            ),
        ),
    )
    bl: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    bl = utils.uint128_as_uint64(xp, b)
    ahbh: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    ahbh = utils.uint128_multiply(
        xp, utils.uint128_from_uint64(xp, ah), utils.uint128_from_uint64(xp, bh)
    )
    ahbl: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    ahbl = utils.uint128_multiply(
        xp, utils.uint128_from_uint64(xp, ah), utils.uint128_from_uint64(xp, bl)
    )
    albh: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    albh = utils.uint128_multiply(
        xp, utils.uint128_from_uint64(xp, al), utils.uint128_from_uint64(xp, bh)
    )
    ahbh = utils.uint128_add(
        xp,
        ahbh,
        utils.uint128_add(
            xp,
            utils.uint128_shift_right(
                xp,
                ahbl,
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x00000000000040, dtype=xp.uint64, device=device),
                ),
            ),
            utils.uint128_shift_right(
                xp,
                albh,
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x00000000000040, dtype=xp.uint64, device=device),
                ),
            ),
        ),
    )
    out = ahbh
    return out
    return out


def evalPS[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    u: utils.ShapedArray[Shape, Device, utils.uint128],
    u2: utils.ShapedArray[Shape, Device, utils.uint128],
    u2h: utils.ShapedArray[Shape, Device, utils.uint128],
    u4: utils.ShapedArray[Shape, Device, utils.uint128],
) -> utils.ShapedArray[Shape, Device, utils.uint128]:
    u = utils._copy_array(xp, u)
    u2 = utils._copy_array(xp, u2)
    u2h = utils._copy_array(xp, u2h)
    u4 = utils._copy_array(xp, u4)
    out: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    s: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    sh: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    sh = utils.uint128_subtract(
        xp,
        utils.uint128_from_high_low(
            xp,
            xp.full(shape, 0xA335E33BAD570E, dtype=xp.uint64, device=device),
            xp.full(shape, 0x44C54995BB97635, dtype=xp.uint64, device=device),
        ),
        utils.uint128_multiply(
            xp,
            utils.uint128_from_high_low(
                xp,
                xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full(shape, 0x0265A5999D06C4, dtype=xp.uint64, device=device),
            ),
            u2h,
        ),
    )
    impure: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    impure = mhUU(xp, shape, device, sh, u4)
    sh = impure
    impure_0: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    impure_0 = mhUU(
        xp,
        shape,
        device,
        utils.uint128_from_high_low(
            xp,
            xp.full(shape, 0x14ABBCE625BE52BE, dtype=xp.uint64, device=device),
            xp.full(shape, 0xABB8E5506CA45B03, dtype=xp.uint64, device=device),
        ),
        u2,
    )
    s = impure_0
    s = utils.uint128_subtract(
        xp,
        utils.uint128_from_high_low(
            xp,
            xp.full(shape, 0xC90FDAA22168C234, dtype=xp.uint64, device=device),
            xp.full(shape, 0xC4C6628B80DBED80, dtype=xp.uint64, device=device),
        ),
        s,
    )
    s = utils.uint128_add(xp, s, sh)
    impure_0_1: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    impure_0_1 = mhUU(xp, shape, device, s, u)
    out = impure_0_1
    return out
    return out


def evalPC[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    u2: utils.ShapedArray[Shape, Device, utils.uint128],
    u2h: utils.ShapedArray[Shape, Device, utils.uint128],
    u4: utils.ShapedArray[Shape, Device, utils.uint128],
) -> utils.ShapedArray[Shape, Device, utils.uint128]:
    u2 = utils._copy_array(xp, u2)
    u2h = utils._copy_array(xp, u2h)
    u4 = utils._copy_array(xp, u4)
    out: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    sh: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    sh = utils.uint128_subtract(
        xp,
        utils.uint128_from_high_low(
            xp,
            xp.full(shape, 0x155D3C7E3CBEF9, dtype=xp.uint64, device=device),
            xp.full(shape, 0xEEC6962368FB7C41, dtype=xp.uint64, device=device),
        ),
        utils.uint128_multiply(
            xp,
            u2h,
            utils.uint128_from_high_low(
                xp,
                xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full(shape, 0x003C3E845B5510, dtype=xp.uint64, device=device),
            ),
        ),
    )
    impure_0: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    impure_0 = mhUU(xp, shape, device, sh, u2)
    sh = utils.uint128_subtract(
        xp,
        utils.uint128_from_high_low(
            xp,
            xp.full(shape, 0x40F07C206D6B0EC, dtype=xp.uint64, device=device),
            xp.full(shape, 0xD4C9076E3DB78FED, dtype=xp.uint64, device=device),
        ),
        impure_0,
    )
    s: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    impure_0_1: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    impure_0_1 = mhUU(
        xp,
        shape,
        device,
        utils.uint128_from_high_low(
            xp,
            xp.full(shape, 0x4EF4F326F9177969, dtype=xp.uint64, device=device),
            xp.full(shape, 0x2B71366CBCF0B096, dtype=xp.uint64, device=device),
        ),
        u2,
    )
    s = impure_0_1
    s = utils.uint128_subtract(
        xp,
        utils.uint128_from_high_low(
            xp,
            xp.full(shape, 0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=device),
            xp.full(shape, 0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=device),
        ),
        s,
    )
    impure_0_1_2: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    impure_0_1_2 = s
    impure_0_0: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    impure_0_0 = mhUU(xp, shape, device, sh, u4)
    out = utils.uint128_add(xp, impure_0_1_2, impure_0_0)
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
    ahhh = (xh) * (ch)
    l[0] = (((xh) * (cl)) + ((xl) * (ch))) + (
        utils.mul_add_float64(xp, xh, ch, -(ahhh))
    )
    out = ahhh
    return out
    return out


def reduce_large_acc[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    r: list[utils.ShapedArray[Shape, Device, utils.uint128]],
    neg: list[utils.ShapedArray[Shape, Device, utils.int32]],
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.uint64]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = x
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    e = xp.astype(
        (utils._view_float64_as_uint64(xp, t))
        >> (xp.full(shape, 52, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    m: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    m = (xp.full(shape, 4503599627370496, dtype=xp.uint64, device=device)) | (
        (utils._view_float64_as_uint64(xp, t))
        & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device))
    )
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = (xp.full(shape, -1, dtype=xp.int32, device=device)) + (
        ((e) - (xp.full(shape, 947, dtype=xp.int32, device=device)))
        // (xp.full(shape, 64, dtype=xp.int32, device=device))
    )
    f: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    f = ((e) - (xp.full(shape, 1011, dtype=xp.int32, device=device))) & (
        xp.full(shape, 63, dtype=xp.int32, device=device)
    )
    V0: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    V0 = xp.where(
        utils._cast_bool(xp, (i) >= (xp.full(shape, 0, dtype=xp.int32, device=device))),
        utils._index_array(
            xp, utils.Constant.eval(xp, device, clut), xp.astype(i, xp.uint64)
        ),
        xp.full(shape, 0, dtype=xp.uint64, device=device),
    )
    V1: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    V1 = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        xp.astype((i) + (xp.full(shape, 1, dtype=xp.int32, device=device)), xp.uint64),
    )
    V2: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    V2 = utils._index_array(
        xp,
        utils.Constant.eval(xp, device, clut),
        xp.astype((i) + (xp.full(shape, 2, dtype=xp.int32, device=device)), xp.uint64),
    )
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = utils._cast_bool(
        xp, (f) != (xp.full(shape, 0, dtype=xp.int32, device=device))
    )
    if xp.any(cond):
        V0 = utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, V0, f, V1: (
                ((V0) << (xp.astype(f, xp.uint64)))
                | (
                    (V1)
                    >> (
                        xp.astype(
                            (xp.full(shape, 64, dtype=xp.int32, device=device)) - (f),
                            xp.uint64,
                        )
                    )
                )
            ),
            V0,
            ...,
            shape=shape,
            V0=V0,
            f=f,
            V1=V1,
        )
        V1 = utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, V1, f, V2: (
                ((V1) << (xp.astype(f, xp.uint64)))
                | (
                    (V2)
                    >> (
                        xp.astype(
                            (xp.full(shape, 64, dtype=xp.int32, device=device)) - (f),
                            xp.uint64,
                        )
                    )
                )
            ),
            V1,
            ...,
            shape=shape,
            V1=V1,
            f=f,
            V2=V2,
        )
        V2 = utils._apply_where_with_out(
            xp,
            cond,
            lambda shape, V2, f, i: (
                ((V2) << (xp.astype(f, xp.uint64)))
                | (
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            xp.astype(
                                (i)
                                + (xp.full(shape, 3, dtype=xp.int32, device=device)),
                                xp.uint64,
                            ),
                        )
                    )
                    >> (
                        xp.astype(
                            (xp.full(shape, 64, dtype=xp.int32, device=device)) - (f),
                            xp.uint64,
                        )
                    )
                )
            ),
            V2,
            ...,
            shape=shape,
            V2=V2,
            f=f,
            i=i,
        )

    u: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    u = utils.uint128_bitwise_or(
        xp,
        utils.uint128_from_uint64(xp, V1),
        utils.uint128_shift_left(
            xp,
            utils.uint128_from_uint64(xp, V0),
            utils.uint128_from_high_low(
                xp,
                xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full(shape, 0x00000000000040, dtype=xp.uint64, device=device),
            ),
        ),
    )
    u = utils.uint128_multiply(xp, utils.uint128_from_uint64(xp, m), u)
    v: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    v = utils.uint128_multiply(
        xp, utils.uint128_from_uint64(xp, m), utils.uint128_from_uint64(xp, V2)
    )
    u = utils.uint128_add(
        xp,
        u,
        utils.uint128_shift_right(
            xp,
            v,
            utils.uint128_from_high_low(
                xp,
                xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full(shape, 0x00000000000040, dtype=xp.uint64, device=device),
            ),
        ),
    )
    k: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    k = utils.uint128_as_uint64(
        xp,
        utils.uint128_shift_right(
            xp,
            u,
            utils.uint128_from_high_low(
                xp,
                xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full(shape, 0x00000000000073, dtype=xp.uint64, device=device),
            ),
        ),
    )
    u = utils.uint128_bitwise_and(
        xp,
        u,
        utils.uint128_from_high_low(
            xp,
            xp.full(shape, 0x07FFFFFFFFFFFF, dtype=xp.uint64, device=device),
            xp.full(shape, 0xFFFFFFFFFFFFFFFF, dtype=xp.uint64, device=device),
        ),
    )
    neg[0] = utils.uint128_as_int32(
        xp,
        utils.uint128_shift_right(
            xp,
            u,
            utils.uint128_from_high_low(
                xp,
                xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full(shape, 0x00000000000072, dtype=xp.uint64, device=device),
            ),
        ),
    )
    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0 = utils._cast_bool(
        xp, (neg[0]) != (xp.full(shape, 0, dtype=xp.int32, device=device))
    )
    if xp.any(cond_0):
        k = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, k: (
                ((k) + (xp.full(shape, 1, dtype=xp.uint64, device=device)))
                & (xp.full(shape, 8191, dtype=xp.uint64, device=device))
            ),
            k,
            ...,
            shape=shape,
            k=k,
        )
        u = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, u: utils.uint128_subtract(
                xp,
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x08000000000000, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                ),
                u,
            ),
            u,
            ...,
            shape=shape,
            u=u,
        )

    r[0] = u
    out = k
    return out
    return out


def u128_tod[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    r: utils.ShapedArray[Shape, Device, utils.uint128],
    s: utils.ShapedArray[Shape, Device, utils.int32],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    r = utils._copy_array(xp, r)
    s = utils._copy_array(xp, s)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sh: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    sh = xp.astype(
        xp.astype(
            utils.count_leading_zeros_uint64(
                xp,
                utils.uint128_as_uint64(
                    xp,
                    utils.uint128_shift_right(
                        xp,
                        r,
                        utils.uint128_from_high_low(
                            xp,
                            xp.full(
                                shape, 0x00000000000000, dtype=xp.uint64, device=device
                            ),
                            xp.full(
                                shape, 0x00000000000040, dtype=xp.uint64, device=device
                            ),
                        ),
                    ),
                ),
            ),
            xp.int32,
        ),
        xp.uint64,
    )
    h: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    h = utils.uint128_as_uint64(
        xp,
        utils.uint128_shift_right(
            xp,
            r,
            utils.uint128_from_uint64(
                xp, (xp.full(shape, 75, dtype=xp.uint64, device=device)) - (sh)
            ),
        ),
    )
    rbit: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    rbit = utils.uint128_as_int32(
        xp,
        utils.uint128_bitwise_and(
            xp,
            utils.uint128_shift_right(
                xp,
                r,
                utils.uint128_from_uint64(
                    xp, (xp.full(shape, 74, dtype=xp.uint64, device=device)) - (sh)
                ),
            ),
            utils.uint128_from_high_low(
                xp,
                xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full(shape, 0x00000000000001, dtype=xp.uint64, device=device),
            ),
        ),
    )
    v: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    v = utils._index_array(
        xp, utils.Constant.eval(xp, device, clut_0), xp.astype(s, xp.uint64)
    )
    v = utils._view_uint64_as_float64(
        xp,
        (utils._view_float64_as_uint64(xp, v))
        - ((sh) << (xp.full(shape, 52, dtype=xp.uint64, device=device))),
    )
    a: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    a = (xp.astype(h, xp.float64)) * (v)
    b: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    b = (
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (xp.full(shape, 2, dtype=xp.uint64, device=device))
            + (xp.astype(rbit, xp.uint64)),
        )
    ) * (v)
    out = (a) + (b)
    return out
    return out


def exceptions[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
    ret: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    ret = utils._copy_array(xp, ret)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ax: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ax = xp.abs(x)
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
                == (
                    xp.full(
                        shape, 1.788139343261721e-7, dtype=xp.float64, device=device
                    )
                ),
            ),
            cond,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond):
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(
                    shape, 0.999999999999984, dtype=xp.float64, device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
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
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: utils._cast_bool(
                xp,
                (ax)
                == (
                    xp.full(
                        shape, 3.5762786865234566e-7, dtype=xp.float64, device=device
                    )
                ),
            ),
            cond_0,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0):
            out = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(
                    shape, 0.999999999999936, dtype=xp.float64, device=device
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

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: utils._cast_bool(
                xp,
                (ax)
                == (
                    xp.full(
                        shape, 7.152557373047027e-7, dtype=xp.float64, device=device
                    )
                ),
            ),
            cond_0_1,
            ...,
            shape=shape,
            ax=ax,
        )
        if xp.any(cond_0_1):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(
                    shape, 0.9999999999997442, dtype=xp.float64, device=device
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

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: utils._cast_bool(
                xp,
                (ax)
                == (
                    xp.full(
                        shape, 1.0728836059570827e-6, dtype=xp.float64, device=device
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
                lambda shape: xp.full(
                    shape, 0.9999999999994245, dtype=xp.float64, device=device
                ),
                out,
                ...,
                shape=shape,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2,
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
            xp, cond_noreturn, lambda shape, ret: ret, out, ..., shape=shape, ret=ret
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
    print("not all control flow returned in exceptions\n", end="")
    raise RuntimeError()


def cos_large_accurate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    neg: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    k: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    impure: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    r_r: list[utils.ShapedArray[Shape, Device, utils.uint128]]
    r_r = [r]
    neg_neg: list[utils.ShapedArray[Shape, Device, utils.int32]]
    neg_neg = [neg]
    impure = reduce_large_acc(xp, shape, device, r_r, neg_neg, x)
    r = r_r[0]
    neg = neg_neg[0]
    k = impure
    r = utils.uint128_shift_left(
        xp,
        r,
        utils.uint128_from_high_low(
            xp,
            xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
            xp.full(shape, 0x00000000000003, dtype=xp.uint64, device=device),
        ),
    )
    u2: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    impure_0: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    impure_0 = mhUU(xp, shape, device, r, r)
    u2 = impure_0
    u4: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    impure_0_1: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    impure_0_1 = mhUU(xp, shape, device, u2, u2)
    u4 = impure_0_1
    u2h: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    u2h = utils.uint128_shift_right(
        xp,
        u2,
        utils.uint128_from_high_low(
            xp,
            xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
            xp.full(shape, 0x00000000000040, dtype=xp.uint64, device=device),
        ),
    )
    sbit: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    sbit = xp.astype(
        ((k) >> (xp.full(shape, 12, dtype=xp.uint64, device=device)))
        & (xp.full(shape, 1, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    i1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i1 = xp.astype(
        ((k) >> (xp.full(shape, 6, dtype=xp.uint64, device=device)))
        & (xp.full(shape, 63, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    i2: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i2 = xp.astype((k) & (xp.full(shape, 63, dtype=xp.uint64, device=device)), xp.int32)
    s1u: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    c1u: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    t: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    s1: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    s1 = utils.uint128_where(
        xp,
        utils._cast_bool(
            xp, (i1) <= (xp.full(shape, 32, dtype=xp.int32, device=device))
        ),
        utils._index_array_uint128(
            xp, utils.Constant.eval(xp, device, clut_0_1), xp.astype(i1, xp.uint64)
        ),
        utils._index_array_uint128(
            xp,
            utils.Constant.eval(xp, device, clut_0_1),
            xp.astype(
                (xp.full(shape, 64, dtype=xp.int32, device=device)) - (i1), xp.uint64
            ),
        ),
    )
    c1: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    c1 = utils.uint128_where(
        xp,
        utils._cast_bool(
            xp, (i1) <= (xp.full(shape, 32, dtype=xp.int32, device=device))
        ),
        utils._index_array_uint128(
            xp,
            utils.Constant.eval(xp, device, clut_0_1),
            xp.astype(
                (xp.full(shape, 32, dtype=xp.int32, device=device)) - (i1), xp.uint64
            ),
        ),
        utils._index_array_uint128(
            xp,
            utils.Constant.eval(xp, device, clut_0_1),
            xp.astype(
                (i1) - (xp.full(shape, 32, dtype=xp.int32, device=device)), xp.uint64
            ),
        ),
    )
    impure_0_1_2: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    impure_0_1_2 = mhUU(
        xp,
        shape,
        device,
        s1,
        utils._index_array_uint128(
            xp,
            utils.Constant.eval(xp, device, clut_0_1),
            (xp.full(shape, 33, dtype=xp.uint64, device=device))
            + (xp.astype(i2, xp.uint64)),
        ),
    )
    s1u = impure_0_1_2
    impure_0_1_2_3: utils.ShapedArray[Shape, Device, utils.uint128] = (
        utils.uint128_zero(xp, shape, device)
    )
    impure_0_1_2_3 = mhUU(
        xp,
        shape,
        device,
        c1,
        utils._index_array_uint128(
            xp,
            utils.Constant.eval(xp, device, clut_0_1),
            (xp.full(shape, 97, dtype=xp.uint64, device=device))
            + (xp.astype(i2, xp.uint64)),
        ),
    )
    t = impure_0_1_2_3
    s1u = utils.uint128_where(
        xp,
        utils._cast_bool(
            xp, (i1) < (xp.full(shape, 32, dtype=xp.int32, device=device))
        ),
        utils.uint128_add(xp, s1u, t),
        utils.uint128_subtract(xp, s1u, t),
    )
    impure_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.uint128] = (
        utils.uint128_zero(xp, shape, device)
    )
    impure_0_1_2_3_4 = mhUU(
        xp,
        shape,
        device,
        c1,
        utils._index_array_uint128(
            xp,
            utils.Constant.eval(xp, device, clut_0_1),
            (xp.full(shape, 33, dtype=xp.uint64, device=device))
            + (xp.astype(i2, xp.uint64)),
        ),
    )
    c1u = impure_0_1_2_3_4
    impure_0_1_2_3_4_5: utils.ShapedArray[Shape, Device, utils.uint128] = (
        utils.uint128_zero(xp, shape, device)
    )
    impure_0_1_2_3_4_5 = mhUU(
        xp,
        shape,
        device,
        s1,
        utils._index_array_uint128(
            xp,
            utils.Constant.eval(xp, device, clut_0_1),
            (xp.full(shape, 97, dtype=xp.uint64, device=device))
            + (xp.astype(i2, xp.uint64)),
        ),
    )
    t = impure_0_1_2_3_4_5
    c1u = utils.uint128_where(
        xp,
        utils._cast_bool(
            xp, (i1) < (xp.full(shape, 32, dtype=xp.int32, device=device))
        ),
        utils.uint128_subtract(xp, c1u, t),
        utils.uint128_add(xp, c1u, t),
    )
    Sr: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    impure_0_1_2_3_4_5_6: utils.ShapedArray[Shape, Device, utils.uint128] = (
        utils.uint128_zero(xp, shape, device)
    )
    impure_0_1_2_3_4_5_6 = evalPS(xp, shape, device, r, u2, u2h, u4)
    Sr = impure_0_1_2_3_4_5_6
    Cr: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    impure_0_1_2_3_4_5_6_7: utils.ShapedArray[Shape, Device, utils.uint128] = (
        utils.uint128_zero(xp, shape, device)
    )
    impure_0_1_2_3_4_5_6_7 = evalPC(xp, shape, device, u2, u2h, u4)
    Cr = impure_0_1_2_3_4_5_6_7
    impure_0_1_2_3_4_5_6_7_8: utils.ShapedArray[Shape, Device, utils.uint128] = (
        utils.uint128_zero(xp, shape, device)
    )
    impure_0_1_2_3_4_5_6_7_8 = mhUU(xp, shape, device, c1u, Cr)
    c1u = impure_0_1_2_3_4_5_6_7_8
    impure_0_1_2_3_4_5_6_7_8_9: utils.ShapedArray[Shape, Device, utils.uint128] = (
        utils.uint128_zero(xp, shape, device)
    )
    impure_0_1_2_3_4_5_6_7_8_9 = mhUU(xp, shape, device, s1u, Sr)
    s1u = impure_0_1_2_3_4_5_6_7_8_9
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = utils._cast_bool(
        xp,
        (
            (
                xp.astype(
                    utils._cast_bool(
                        xp, (i1) >= (xp.full(shape, 32, dtype=xp.int32, device=device))
                    ),
                    xp.int32,
                )
            )
            ^ (neg)
        )
        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
    )
    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0 = cond
    if xp.any(cond_0):
        c1u = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, c1u, s1u: utils.uint128_add(xp, c1u, s1u),
            c1u,
            ...,
            shape=shape,
            c1u=c1u,
            s1u=s1u,
        )

    cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_0 = ~(cond)
    if xp.any(cond_0_0):
        cond_0_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0_0 = utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, c1u, s1u: utils.uint128_less_equal(xp, c1u, s1u),
            cond_0_0_0,
            ...,
            shape=shape,
            c1u=c1u,
            s1u=s1u,
        )
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, cond_0_0_0: cond_0_0_0,
            cond_0_1,
            ...,
            shape=shape,
            cond_0_0_0=cond_0_0_0,
        )
        if xp.any(cond_0_1):
            c1u = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, s1u, c1u: utils.uint128_subtract(xp, s1u, c1u),
                c1u,
                ...,
                shape=shape,
                s1u=s1u,
                c1u=c1u,
            )
            sbit = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, sbit: (
                    (sbit) ^ (xp.full(shape, 1, dtype=xp.int32, device=device))
                ),
                sbit,
                ...,
                shape=shape,
                sbit=sbit,
            )

        cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_0 = utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, cond_0_0_0: ~(cond_0_0_0),
            cond_0_1_0,
            ...,
            shape=shape,
            cond_0_0_0=cond_0_0_0,
        )
        if xp.any(cond_0_1_0):
            c1u = utils._apply_where_with_out(
                xp,
                cond_0_1_0,
                lambda shape, c1u, s1u: utils.uint128_subtract(xp, c1u, s1u),
                c1u,
                ...,
                shape=shape,
                c1u=c1u,
                s1u=s1u,
            )

    ret: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0_1_2_3_4_5_6_7_8_9_10: utils.ShapedArray[Shape, Device, utils.float64] = (
        xp.zeros(shape, dtype=xp.float64, device=device)
    )
    impure_0_1_2_3_4_5_6_7_8_9_10 = u128_tod(
        xp,
        shape,
        device,
        c1u,
        (sbit)
        ^ (
            xp.astype(
                utils._cast_bool(
                    xp, (i1) >= (xp.full(shape, 32, dtype=xp.int32, device=device))
                ),
                xp.int32,
            )
        ),
    )
    ret = impure_0_1_2_3_4_5_6_7_8_9_10
    d: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    d = (utils.uint128_as_uint64(xp, c1u)) + (
        xp.full(shape, 5, dtype=xp.uint64, device=device)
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
        cond_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, d: utils._cast_bool(
                xp, (d) <= (xp.full(shape, 3, dtype=xp.uint64, device=device))
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            d=d,
        )
        if xp.any(cond_0_1_2):
            impure_0_1_2_3_4_5_6_7_8_9_10_11: utils.ShapedArray[
                Shape, Device, utils.float64
            ] = xp.zeros(shape, dtype=xp.float64, device=device)
            impure_0_1_2_3_4_5_6_7_8_9_10_11 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, x, ret: exceptions(xp, shape, device, x, ret),
                impure_0_1_2_3_4_5_6_7_8_9_10_11,
                ...,
                shape=shape,
                x=x,
                ret=ret,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, impure_0_1_2_3_4_5_6_7_8_9_10_11: (
                    impure_0_1_2_3_4_5_6_7_8_9_10_11
                ),
                out,
                ...,
                shape=shape,
                impure_0_1_2_3_4_5_6_7_8_9_10_11=impure_0_1_2_3_4_5_6_7_8_9_10_11,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond_0_1_2,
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
            xp, cond_noreturn, lambda shape, ret: ret, out, ..., shape=shape, ret=ret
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
    print("not all control flow returned in cos_large_accurate\n", end="")
    raise RuntimeError()


def cr_cos_moderate[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sbit: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    k: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    k = xp.round(
        (xp.full(shape, 5215.189175235227, dtype=xp.float64, device=device)) * (x)
    )
    rh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    rh = utils.mul_add_float64(
        xp,
        k,
        xp.full(shape, -0.00019174759848570515, dtype=xp.float64, device=device),
        x,
    )
    rl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    rl = (k) * (xp.full(shape, -7.474650873702107e-21, dtype=xp.float64, device=device))
    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r = (rh) + (rl)
    r2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r2 = (r) * (r)
    j: utils.ShapedArray[Shape, Device, utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    j = xp.astype(k, xp.int64)
    sbit = xp.astype(
        ((j) >> (xp.full(shape, 14, dtype=xp.int64, device=device)))
        & (xp.full(shape, 1, dtype=xp.int64, device=device)),
        xp.int32,
    )
    i1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i1 = xp.astype(
        ((j) >> (xp.full(shape, 7, dtype=xp.int64, device=device)))
        & (xp.full(shape, 127, dtype=xp.int64, device=device)),
        xp.int32,
    )
    i2: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i2 = xp.astype((j) & (xp.full(shape, 127, dtype=xp.int64, device=device)), xp.int32)
    c1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_c1l: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_c1l = [c1l]
    impure = muldd(
        xp,
        shape,
        device,
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (
                (xp.full(shape, 4, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i1, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
        ),
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (
                (xp.full(shape, 4, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i1, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 3, dtype=xp.uint64, device=device)),
        ),
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (
                (xp.full(shape, 516, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i2, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
        ),
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (
                (xp.full(shape, 516, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i2, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 3, dtype=xp.uint64, device=device)),
        ),
        l_c1l,
    )
    c1l = l_c1l[0]
    c1h = impure
    impure_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_c2l: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_c2l = [c2l]
    impure_0 = muldd(
        xp,
        shape,
        device,
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (xp.full(shape, 516, dtype=xp.uint64, device=device))
            + (
                (xp.astype(i2, xp.uint64))
                * (xp.full(shape, 4, dtype=xp.uint64, device=device))
            ),
        ),
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (
                (xp.full(shape, 516, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i2, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
        ),
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (xp.full(shape, 4, dtype=xp.uint64, device=device))
            + (
                (xp.astype(i1, xp.uint64))
                * (xp.full(shape, 4, dtype=xp.uint64, device=device))
            ),
        ),
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (
                (xp.full(shape, 4, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i1, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
        ),
        l_c2l,
    )
    c2l = l_c2l[0]
    c2h = impure_0
    Ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_Cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_Cl = [Cl]
    impure_0_1 = fastsum(xp, shape, device, c1h, c1l, -(c2h), -(c2l), e_Cl)
    Cl = e_Cl[0]
    Ch = impure_0_1
    Sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Sh = (
        (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut_0),
                (xp.full(shape, 4, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i1, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                ),
            )
        )
        * (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut_0),
                (
                    (xp.full(shape, 516, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i2, xp.uint64))
                        * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                    )
                )
                + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
            )
        )
    ) + (
        (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut_0),
                (
                    (xp.full(shape, 4, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i1, xp.uint64))
                        * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                    )
                )
                + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
            )
        )
        * (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut_0),
                (xp.full(shape, 516, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i2, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                ),
            )
        )
    )
    sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sh = (r) * (
        (xp.full(shape, 1.0, dtype=xp.float64, device=device))
        - (
            (xp.full(shape, 0.16666666659950335, dtype=xp.float64, device=device))
            * (r2)
        )
    )
    ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ch = (r2) * (
        (xp.full(shape, -0.5, dtype=xp.float64, device=device))
        + (
            (xp.full(shape, 0.041666666655141404, dtype=xp.float64, device=device))
            * (r2)
        )
    )
    fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    fh = Ch
    fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    fl = ((Cl) + ((Ch) * (ch))) - ((Sh) * (sh))
    fh = (
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (xp.full(shape, 1028, dtype=xp.uint64, device=device))
            + (xp.astype(sbit, xp.uint64)),
        )
    ) * (fh)
    fl = (
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (xp.full(shape, 1028, dtype=xp.uint64, device=device))
            + (xp.astype(sbit, xp.uint64)),
        )
    ) * (fl)
    lb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    lb = (fh) + (
        (fl) - (xp.full(shape, 1.0122043719688889e-19, dtype=xp.float64, device=device))
    )
    ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ub = (fh) + (
        (fl) + (xp.full(shape, 1.0122043719688889e-19, dtype=xp.float64, device=device))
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
            lambda shape, ub, lb: utils._cast_bool(xp, (ub) == (lb)),
            cond,
            ...,
            shape=shape,
            ub=ub,
            lb=lb,
        )
        if xp.any(cond):
            out = utils._apply_where_with_out(
                xp, cond, lambda shape, lb: lb, out, ..., shape=shape, lb=lb
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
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
        impure_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure_0_1_2 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: cos_large_accurate(xp, shape, device, x),
            impure_0_1_2,
            ...,
            shape=shape,
            x=x,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2: impure_0_1_2,
            out,
            ...,
            shape=shape,
            impure_0_1_2=impure_0_1_2,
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
    print("not all control flow returned in cr_cos_moderate\n", end="")
    raise RuntimeError()


def reduce_large[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    r: list[utils.ShapedArray[Shape, Device, utils.float64]],
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.uint64]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = x
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    e = xp.astype(
        (
            (utils._view_float64_as_uint64(xp, t))
            >> (xp.full(shape, 52, dtype=xp.uint64, device=device))
        )
        & (xp.full(shape, 2047, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    m: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    m = (xp.full(shape, 4503599627370496, dtype=xp.uint64, device=device)) | (
        (utils._view_float64_as_uint64(xp, t))
        & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device))
    )
    i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = ((e) - (xp.full(shape, 1011, dtype=xp.int32, device=device))) // (
        xp.full(shape, 64, dtype=xp.int32, device=device)
    )
    f: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    f = ((e) - (xp.full(shape, 1011, dtype=xp.int32, device=device))) & (
        xp.full(shape, 63, dtype=xp.int32, device=device)
    )
    V0: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    V1: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = utils._cast_bool(
        xp, (f) == (xp.full(shape, 0, dtype=xp.int32, device=device))
    )
    cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0 = cond
    if xp.any(cond_0):
        V0 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, i: utils._index_array(
                xp, utils.Constant.eval(xp, device, clut), xp.astype(i, xp.uint64)
            ),
            V0,
            ...,
            shape=shape,
            i=i,
        )
        V1 = utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, i: utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                xp.astype(
                    (i) + (xp.full(shape, 1, dtype=xp.int32, device=device)), xp.uint64
                ),
            ),
            V1,
            ...,
            shape=shape,
            i=i,
        )

    cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_0 = ~(cond)
    if xp.any(cond_0_0):
        V0 = utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, i, f: (
                (
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            xp.astype(i, xp.uint64),
                        )
                    )
                    << (xp.astype(f, xp.uint64))
                )
                | (
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            xp.astype(
                                (i)
                                + (xp.full(shape, 1, dtype=xp.int32, device=device)),
                                xp.uint64,
                            ),
                        )
                    )
                    >> (
                        xp.astype(
                            (xp.full(shape, 64, dtype=xp.int32, device=device)) - (f),
                            xp.uint64,
                        )
                    )
                )
            ),
            V0,
            ...,
            shape=shape,
            i=i,
            f=f,
        )
        V1 = utils._apply_where_with_out(
            xp,
            cond_0_0,
            lambda shape, i, f: (
                (
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            xp.astype(
                                (i)
                                + (xp.full(shape, 1, dtype=xp.int32, device=device)),
                                xp.uint64,
                            ),
                        )
                    )
                    << (xp.astype(f, xp.uint64))
                )
                | (
                    (
                        utils._index_array(
                            xp,
                            utils.Constant.eval(xp, device, clut),
                            xp.astype(
                                (i)
                                + (xp.full(shape, 2, dtype=xp.int32, device=device)),
                                xp.uint64,
                            ),
                        )
                    )
                    >> (
                        xp.astype(
                            (xp.full(shape, 64, dtype=xp.int32, device=device)) - (f),
                            xp.uint64,
                        )
                    )
                )
            ),
            V1,
            ...,
            shape=shape,
            i=i,
            f=f,
        )

    u: utils.ShapedArray[Shape, Device, utils.uint128] = utils.uint128_zero(
        xp, shape, device
    )
    u = utils.uint128_bitwise_or(
        xp,
        utils.uint128_from_uint64(xp, V1),
        utils.uint128_shift_left(
            xp,
            utils.uint128_from_uint64(xp, V0),
            utils.uint128_from_high_low(
                xp,
                xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full(shape, 0x00000000000040, dtype=xp.uint64, device=device),
            ),
        ),
    )
    u = utils.uint128_multiply(xp, utils.uint128_from_uint64(xp, m), u)
    u = utils.uint128_add(
        xp,
        u,
        utils.uint128_from_high_low(
            xp,
            xp.full(shape, 0x01000000000000, dtype=xp.uint64, device=device),
            xp.full(shape, 0x810000000000000, dtype=xp.uint64, device=device),
        ),
    )
    t = xp.astype(
        utils.uint128_as_uint64(
            xp,
            utils.uint128_shift_right(
                xp,
                utils.uint128_shift_left(
                    xp,
                    u,
                    utils.uint128_from_high_low(
                        xp,
                        xp.full(
                            shape, 0x00000000000000, dtype=xp.uint64, device=device
                        ),
                        xp.full(
                            shape, 0x0000000000000F, dtype=xp.uint64, device=device
                        ),
                    ),
                ),
                utils.uint128_from_high_low(
                    xp,
                    xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                    xp.full(shape, 0x0000000000004B, dtype=xp.uint64, device=device),
                ),
            ),
        ),
        xp.float64,
    )
    r[0] = (
        (t) * (xp.full(shape, 3.3881317890172014e-21, dtype=xp.float64, device=device))
    ) - (xp.full(shape, 1.52587890625e-5, dtype=xp.float64, device=device))
    out = utils.uint128_as_uint64(
        xp,
        utils.uint128_shift_right(
            xp,
            u,
            utils.uint128_from_high_low(
                xp,
                xp.full(shape, 0x00000000000000, dtype=xp.uint64, device=device),
                xp.full(shape, 0x00000000000071, dtype=xp.uint64, device=device),
            ),
        ),
    )
    return out
    return out


def cr_cos_large[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    j: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    impure: utils.ShapedArray[Shape, Device, utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    r_r: list[utils.ShapedArray[Shape, Device, utils.float64]]
    r_r = [r]
    impure = reduce_large(xp, shape, device, r_r, x)
    r = r_r[0]
    j = impure
    r2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r2 = (r) * (r)
    sbit: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    sbit = xp.astype(
        (j) >> (xp.full(shape, 14, dtype=xp.uint64, device=device)), xp.int32
    )
    i1: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i1 = xp.astype(
        ((j) >> (xp.full(shape, 7, dtype=xp.uint64, device=device)))
        & (xp.full(shape, 127, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    i2: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i2 = xp.astype(
        (j) & (xp.full(shape, 127, dtype=xp.uint64, device=device)), xp.int32
    )
    c1h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c1l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c2h: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c2l: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_c1l: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_c1l = [c1l]
    impure_0 = muldd(
        xp,
        shape,
        device,
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (
                (xp.full(shape, 4, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i1, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
        ),
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (
                (xp.full(shape, 4, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i1, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 3, dtype=xp.uint64, device=device)),
        ),
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (
                (xp.full(shape, 516, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i2, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
        ),
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (
                (xp.full(shape, 516, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i2, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 3, dtype=xp.uint64, device=device)),
        ),
        l_c1l,
    )
    c1l = l_c1l[0]
    c1h = impure_0
    impure_0_1: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    l_c2l: list[utils.ShapedArray[Shape, Device, utils.float64]]
    l_c2l = [c2l]
    impure_0_1 = muldd(
        xp,
        shape,
        device,
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (xp.full(shape, 516, dtype=xp.uint64, device=device))
            + (
                (xp.astype(i2, xp.uint64))
                * (xp.full(shape, 4, dtype=xp.uint64, device=device))
            ),
        ),
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (
                (xp.full(shape, 516, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i2, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
        ),
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (xp.full(shape, 4, dtype=xp.uint64, device=device))
            + (
                (xp.astype(i1, xp.uint64))
                * (xp.full(shape, 4, dtype=xp.uint64, device=device))
            ),
        ),
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (
                (xp.full(shape, 4, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i1, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
        ),
        l_c2l,
    )
    c2l = l_c2l[0]
    c2h = impure_0_1
    Ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Cl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0_1_2: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e_Cl: list[utils.ShapedArray[Shape, Device, utils.float64]]
    e_Cl = [Cl]
    impure_0_1_2 = fastsum(xp, shape, device, c1h, c1l, -(c2h), -(c2l), e_Cl)
    Cl = e_Cl[0]
    Ch = impure_0_1_2
    Sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    Sh = (
        (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut_0),
                (xp.full(shape, 4, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i1, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                ),
            )
        )
        * (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut_0),
                (
                    (xp.full(shape, 516, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i2, xp.uint64))
                        * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                    )
                )
                + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
            )
        )
    ) + (
        (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut_0),
                (
                    (xp.full(shape, 4, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i1, xp.uint64))
                        * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                    )
                )
                + (xp.full(shape, 2, dtype=xp.uint64, device=device)),
            )
        )
        * (
            utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut_0),
                (xp.full(shape, 516, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i2, xp.uint64))
                    * (xp.full(shape, 4, dtype=xp.uint64, device=device))
                ),
            )
        )
    )
    sh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    sh = (r) * (
        (xp.full(shape, 6.283185307179586, dtype=xp.float64, device=device))
        - ((xp.full(shape, 41.341700961418276, dtype=xp.float64, device=device)) * (r2))
    )
    ch: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ch = (r2) * (
        (xp.full(shape, -19.739208802178716, dtype=xp.float64, device=device))
        + ((xp.full(shape, 64.93938786554104, dtype=xp.float64, device=device)) * (r2))
    )
    fh: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    fh = Ch
    fl: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    fl = ((Cl) + ((Ch) * (ch))) - ((Sh) * (sh))
    fh = (
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (xp.full(shape, 1028, dtype=xp.uint64, device=device))
            + (xp.astype(sbit, xp.uint64)),
        )
    ) * (fh)
    fl = (
        utils._index_array(
            xp,
            utils.Constant.eval(xp, device, clut_0),
            (xp.full(shape, 1028, dtype=xp.uint64, device=device))
            + (xp.astype(sbit, xp.uint64)),
        )
    ) * (fl)
    lb: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    lb = (fh) + (
        (fl) - (xp.full(shape, 1.088437337221776e-19, dtype=xp.float64, device=device))
    )
    ub: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ub = (fh) + (
        (fl) + (xp.full(shape, 1.088437337221776e-19, dtype=xp.float64, device=device))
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
            lambda shape, lb, ub: utils._cast_bool(xp, (lb) == (ub)),
            cond,
            ...,
            shape=shape,
            lb=lb,
            ub=ub,
        )
        if xp.any(cond):
            out = utils._apply_where_with_out(
                xp, cond, lambda shape, lb: lb, out, ..., shape=shape, lb=lb
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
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
        impure_0_1_2_3: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: cos_large_accurate(xp, shape, device, x),
            impure_0_1_2_3,
            ...,
            shape=shape,
            x=x,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2_3: impure_0_1_2_3,
            out,
            ...,
            shape=shape,
            impure_0_1_2_3=impure_0_1_2_3,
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
    print("not all control flow returned in cr_cos_large\n", end="")
    raise RuntimeError()


def cos[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    """Correctly-rounded cosine function for binary64 value."""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = cos_impl(xp, shape, device, x)
    return out


def cos_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float64],
) -> utils.ShapedArray[Shape, Device, utils.float64]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = xp.abs(x)
    t: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = z
    e: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    e = xp.astype(
        (utils._view_float64_as_uint64(xp, t))
        >> (xp.full(shape, 52, dtype=xp.uint64, device=device)),
        xp.int32,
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
            lambda shape, e: utils._cast_bool(
                xp, (e) < (xp.full(shape, 996, dtype=xp.int32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            e=e,
        )
        if xp.any(cond):
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: utils.mul_add_float64(
                    xp, x, -(x), xp.full(shape, 1.0, dtype=xp.float64, device=device)
                ),
                out,
                ...,
                shape=shape,
                x=x,
            )
            r_return = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                r_return,
                ...,
                shape=shape,
            )
            if xp.all(r_return):
                return out

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                cond,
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
        cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: utils._cast_bool(
                xp, (e) < (xp.full(shape, 1054, dtype=xp.int32, device=device))
            ),
            cond_0,
            ...,
            shape=shape,
            e=e,
        )
        if xp.any(cond_0):
            impure: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, z: cr_cos_moderate(xp, shape, device, z),
                impure,
                ...,
                shape=shape,
                z=z,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure: impure,
                out,
                ...,
                shape=shape,
                impure=impure,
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
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: utils._cast_bool(
                xp, (e) == (xp.full(shape, 2047, dtype=xp.int32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            e=e,
        )
        if xp.any(cond_0_1):
            cond_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            t = utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, x: x, t, ..., shape=shape, x=x
            )
            t = utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, t: utils._view_uint64_as_float64(
                    xp,
                    (utils._view_float64_as_uint64(xp, t))
                    | (
                        xp.full(shape, 2251799813685248, dtype=xp.uint64, device=device)
                    ),
                ),
                t,
                ...,
                shape=shape,
                t=t,
            )
            out = utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, t: t, out, ..., shape=shape, t=t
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

        cond_noreturn = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, r_return: ~(r_return),
            cond_noreturn,
            ...,
            shape=shape,
            r_return=r_return,
        )
        impure_0: utils.ShapedArray[Shape, Device, utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        impure_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: cr_cos_large(xp, shape, device, z),
            impure_0,
            ...,
            shape=shape,
            z=z,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0: impure_0,
            out,
            ...,
            shape=shape,
            impure_0=impure_0,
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
    print("not all control flow returned in cr_cos\n", end="")
    raise RuntimeError()
