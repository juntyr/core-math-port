# Correctly-rounded compound function for binary32 values.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/9147dc00803ec75171c8365820862e128ea1724e/src/binary32/compound/compoundf.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["compound"]

import typing

from .. import _utils

clut: typing.Final[_utils.Constant[tuple[typing.Literal[415]], _utils.float64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1.4426950408889634, dtype=xp.float64, device=device),
                xp.full(shape, 2.0355273740931317e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.7213475204444817, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.0177636800051583e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.4808983469629878, dtype=xp.float64, device=device),
                xp.full(shape, 2.5288808125554186e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.36067376022224085, dtype=xp.float64, device=device),
                xp.full(shape, -5.096856780843964e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.28853900817779266, dtype=xp.float64, device=device),
                xp.full(shape, 2.6289836446187457e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.24044917348149364, dtype=xp.float64, device=device),
                xp.full(shape, 0.20609929155556583, dtype=xp.float64, device=device),
                xp.full(shape, -0.180336880114796, dtype=xp.float64, device=device),
                xp.full(shape, 0.16029944899207862, dtype=xp.float64, device=device),
                xp.full(shape, -0.14426947904986057, dtype=xp.float64, device=device),
                xp.full(shape, 0.13115406763151405, dtype=xp.float64, device=device),
                xp.full(shape, -0.12030649210107214, dtype=xp.float64, device=device),
                xp.full(shape, 0.11105797113583867, dtype=xp.float64, device=device),
                xp.full(shape, 1.40625, dtype=xp.float64, device=device),
                xp.full(shape, 1.375, dtype=xp.float64, device=device),
                xp.full(shape, 1.34375, dtype=xp.float64, device=device),
                xp.full(shape, 1.3125, dtype=xp.float64, device=device),
                xp.full(shape, 1.296875, dtype=xp.float64, device=device),
                xp.full(shape, 1.265625, dtype=xp.float64, device=device),
                xp.full(shape, 1.25, dtype=xp.float64, device=device),
                xp.full(shape, 1.21875, dtype=xp.float64, device=device),
                xp.full(shape, 1.203125, dtype=xp.float64, device=device),
                xp.full(shape, 1.171875, dtype=xp.float64, device=device),
                xp.full(shape, 1.15625, dtype=xp.float64, device=device),
                xp.full(shape, 1.125, dtype=xp.float64, device=device),
                xp.full(shape, 1.109375, dtype=xp.float64, device=device),
                xp.full(shape, 1.09375, dtype=xp.float64, device=device),
                xp.full(shape, 1.078125, dtype=xp.float64, device=device),
                xp.full(shape, 1.0625, dtype=xp.float64, device=device),
                xp.full(shape, 1.046875, dtype=xp.float64, device=device),
                xp.full(shape, 1.03125, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.9765625, dtype=xp.float64, device=device),
                xp.full(shape, 0.9609375, dtype=xp.float64, device=device),
                xp.full(shape, 0.9453125, dtype=xp.float64, device=device),
                xp.full(shape, 0.9375, dtype=xp.float64, device=device),
                xp.full(shape, 0.921875, dtype=xp.float64, device=device),
                xp.full(shape, 0.90625, dtype=xp.float64, device=device),
                xp.full(shape, 0.89453125, dtype=xp.float64, device=device),
                xp.full(shape, 0.8828125, dtype=xp.float64, device=device),
                xp.full(shape, 0.87109375, dtype=xp.float64, device=device),
                xp.full(shape, 0.859375, dtype=xp.float64, device=device),
                xp.full(shape, 0.84765625, dtype=xp.float64, device=device),
                xp.full(shape, 0.8359375, dtype=xp.float64, device=device),
                xp.full(shape, 0.828125, dtype=xp.float64, device=device),
                xp.full(shape, 0.81640625, dtype=xp.float64, device=device),
                xp.full(shape, 0.8046875, dtype=xp.float64, device=device),
                xp.full(shape, 0.796875, dtype=xp.float64, device=device),
                xp.full(shape, 0.78515625, dtype=xp.float64, device=device),
                xp.full(shape, 0.7734375, dtype=xp.float64, device=device),
                xp.full(shape, 0.765625, dtype=xp.float64, device=device),
                xp.full(shape, 0.7578125, dtype=xp.float64, device=device),
                xp.full(shape, 0.75, dtype=xp.float64, device=device),
                xp.full(shape, 0.7421875, dtype=xp.float64, device=device),
                xp.full(shape, 0.73046875, dtype=xp.float64, device=device),
                xp.full(shape, 0.72265625, dtype=xp.float64, device=device),
                xp.full(shape, 0.71484375, dtype=xp.float64, device=device),
                xp.full(shape, 0.70703125, dtype=xp.float64, device=device),
                xp.full(shape, -0.4918530963296747, dtype=xp.float64, device=device),
                xp.full(shape, 1.0820682119194486e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.45943161863729726, dtype=xp.float64, device=device),
                xp.full(shape, 3.8053583859449705e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.42626475470209796, dtype=xp.float64, device=device),
                xp.full(shape, 1.9932012137193316e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.3923174227787603, dtype=xp.float64, device=device),
                xp.full(shape, 1.6328502208352762e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.37503943134692475, dtype=xp.float64, device=device),
                xp.full(shape, -1.099000777384843e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.33985000288462475, dtype=xp.float64, device=device),
                xp.full(shape, 2.0897960245560436e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.32192809488736235, dtype=xp.float64, device=device),
                xp.full(shape, 3.717019964142682e-19, dtype=xp.float64, device=device),
                xp.full(shape, -0.28540221886224837, dtype=xp.float64, device=device),
                xp.full(shape, 2.726283638197372e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.2667865406949014, dtype=xp.float64, device=device),
                xp.full(shape, 1.148454798555715e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.22881869049588088, dtype=xp.float64, device=device),
                xp.full(shape, 5.967894054218645e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.20945336562894978, dtype=xp.float64, device=device),
                xp.full(shape, 1.747801539116594e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.16992500144231237, dtype=xp.float64, device=device),
                xp.full(shape, 1.0448980122780218e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.14974711950468206, dtype=xp.float64, device=device),
                xp.full(
                    shape, -3.3957331682262494e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.12928301694496647, dtype=xp.float64, device=device),
                xp.full(shape, 1.147571414337692e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.10852445677816905, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.4046572138033075e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, -0.0874628412503394, dtype=xp.float64, device=device),
                xp.full(shape, -6.765321226991275e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.06608919045777244, dtype=xp.float64, device=device),
                xp.full(shape, 4.130247852756734e-18, dtype=xp.float64, device=device),
                xp.full(shape, -0.044394119358453436, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3338680039226223e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.034215715337912955, dtype=xp.float64, device=device),
                xp.full(shape, 1.1151059892428047e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.057485494660760125, dtype=xp.float64, device=device),
                xp.full(shape, 1.1745696149950948e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.08113676272540549, dtype=xp.float64, device=device),
                xp.full(shape, 7.610716771889941e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.09310940439148147, dtype=xp.float64, device=device),
                xp.full(shape, 5.596192057804377e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.11735695063815874, dtype=xp.float64, device=device),
                xp.full(shape, 5.45905252946375e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.14201900487242788, dtype=xp.float64, device=device),
                xp.full(shape, -4.898294009682521e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.16079621190305607, dtype=xp.float64, device=device),
                xp.full(shape, -7.518564749957147e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.1798210375848123, dtype=xp.float64, device=device),
                xp.full(shape, -7.144809625324702e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.19910010007969528, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.3263604826229526e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.2186402864753404, dtype=xp.float64, device=device),
                xp.full(shape, 7.522378350087652e-19, dtype=xp.float64, device=device),
                xp.full(shape, 0.2384487675555207, dtype=xp.float64, device=device),
                xp.full(shape, -7.16757233710703e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.25853301359885306, dtype=xp.float64, device=device),
                xp.full(
                    shape, -4.3007535189465375e-18, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.2720795454368008, dtype=xp.float64, device=device),
                xp.full(shape, 2.476475356878588e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.29264086791911725, dtype=xp.float64, device=device),
                xp.full(shape, -3.485682515565736e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.31349947281678164, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.4630201066282264e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.3275746580285044, dtype=xp.float64, device=device),
                xp.full(shape, 2.6214744450027748e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.34894830882107136, dtype=xp.float64, device=device),
                xp.full(shape, 2.32325257219613e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.37064337992039037, dtype=xp.float64, device=device),
                xp.full(shape, 1.0829515961374715e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.38529015588479176, dtype=xp.float64, device=device),
                xp.full(shape, 2.2208024293925304e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.4000871578128723, dtype=xp.float64, device=device),
                xp.full(shape, 2.4103897311490816e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.4150374992788438, dtype=xp.float64, device=device),
                xp.full(shape, 5.224490061390109e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.43014439166905216, dtype=xp.float64, device=device),
                xp.full(shape, -3.494516357745965e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.4531055401123633, dtype=xp.float64, device=device),
                xp.full(shape, 2.1370790227232135e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.46861853948368787, dtype=xp.float64, device=device),
                xp.full(shape, 2.119503535530862e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.4843001617159575, dtype=xp.float64, device=device),
                xp.full(shape, 1.9794762178834054e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.5001541129167947, dtype=xp.float64, device=device),
                xp.full(shape, -4.028869598543938e-17, dtype=xp.float64, device=device),
                xp.full(shape, -0.5, dtype=xp.float64, device=device),
                xp.full(shape, -0.46875, dtype=xp.float64, device=device),
                xp.full(shape, -0.4375, dtype=xp.float64, device=device),
                xp.full(shape, -0.40625, dtype=xp.float64, device=device),
                xp.full(shape, -0.375, dtype=xp.float64, device=device),
                xp.full(shape, -0.34375, dtype=xp.float64, device=device),
                xp.full(shape, -0.3125, dtype=xp.float64, device=device),
                xp.full(shape, -0.28125, dtype=xp.float64, device=device),
                xp.full(shape, -0.25, dtype=xp.float64, device=device),
                xp.full(shape, -0.21875, dtype=xp.float64, device=device),
                xp.full(shape, -0.1875, dtype=xp.float64, device=device),
                xp.full(shape, -0.15625, dtype=xp.float64, device=device),
                xp.full(shape, -0.125, dtype=xp.float64, device=device),
                xp.full(shape, -0.09375, dtype=xp.float64, device=device),
                xp.full(shape, -0.0625, dtype=xp.float64, device=device),
                xp.full(shape, -0.03125, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.03125, dtype=xp.float64, device=device),
                xp.full(shape, 0.0625, dtype=xp.float64, device=device),
                xp.full(shape, 0.09375, dtype=xp.float64, device=device),
                xp.full(shape, 0.125, dtype=xp.float64, device=device),
                xp.full(shape, 0.15625, dtype=xp.float64, device=device),
                xp.full(shape, 0.1875, dtype=xp.float64, device=device),
                xp.full(shape, 0.21875, dtype=xp.float64, device=device),
                xp.full(shape, 0.25, dtype=xp.float64, device=device),
                xp.full(shape, 0.28125, dtype=xp.float64, device=device),
                xp.full(shape, 0.3125, dtype=xp.float64, device=device),
                xp.full(shape, 0.34375, dtype=xp.float64, device=device),
                xp.full(shape, 0.375, dtype=xp.float64, device=device),
                xp.full(shape, 0.40625, dtype=xp.float64, device=device),
                xp.full(shape, 0.4375, dtype=xp.float64, device=device),
                xp.full(shape, 0.46875, dtype=xp.float64, device=device),
                xp.full(shape, 0.5, dtype=xp.float64, device=device),
                xp.full(shape, 0.7071067811865476, dtype=xp.float64, device=device),
                xp.full(shape, -4.833646656726457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7225904034885233, dtype=xp.float64, device=device),
                xp.full(
                    shape, -1.5118790674969937e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.7384130729697497, dtype=xp.float64, device=device),
                xp.full(shape, -1.741997278446398e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7545822137967114, dtype=xp.float64, device=device),
                xp.full(shape, -5.082276638771475e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7711054127039704, dtype=xp.float64, device=device),
                xp.full(shape, 3.9749174048488104e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.7879904225539432, dtype=xp.float64, device=device),
                xp.full(shape, -5.068458235639152e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.8052451659746271, dtype=xp.float64, device=device),
                xp.full(shape, 1.2353596284898944e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8228777390769825, dtype=xp.float64, device=device),
                xp.full(shape, -5.062839956837386e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8408964152537145, dtype=xp.float64, device=device),
                xp.full(shape, 4.099505010290748e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.859309649061239, dtype=xp.float64, device=device),
                xp.full(shape, -9.256902091315555e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.8781260801866497, dtype=xp.float64, device=device),
                xp.full(shape, 1.4800703477244367e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.8973545375015536, dtype=xp.float64, device=device),
                xp.full(shape, 9.113729213956043e-18, dtype=xp.float64, device=device),
                xp.full(shape, 0.9170040432046712, dtype=xp.float64, device=device),
                xp.full(shape, 1.6415536121228136e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.93708381705515, dtype=xp.float64, device=device),
                xp.full(shape, -3.061381706502071e-17, dtype=xp.float64, device=device),
                xp.full(shape, 0.9576032806985737, dtype=xp.float64, device=device),
                xp.full(
                    shape, -5.3099730280979813e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 0.9785720620877001, dtype=xp.float64, device=device),
                xp.full(shape, 4.480383895518334e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0218971486541166, dtype=xp.float64, device=device),
                xp.full(shape, 5.109225028973444e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0442737824274138, dtype=xp.float64, device=device),
                xp.full(shape, 8.551889705537965e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0671404006768237, dtype=xp.float64, device=device),
                xp.full(shape, -7.899853966841582e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.0905077326652577, dtype=xp.float64, device=device),
                xp.full(shape, -3.046782079812471e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1143867425958924, dtype=xp.float64, device=device),
                xp.full(shape, 1.0410278456845571e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1387886347566916, dtype=xp.float64, device=device),
                xp.full(shape, 8.912812676025408e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.1637248587775775, dtype=xp.float64, device=device),
                xp.full(shape, 3.8292048369240935e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.189207115002721, dtype=xp.float64, device=device),
                xp.full(shape, 3.982015231465646e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.215247359980469, dtype=xp.float64, device=device),
                xp.full(shape, -7.712630692681488e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.241857812073484, dtype=xp.float64, device=device),
                xp.full(shape, 4.658027591836937e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.2690509571917332, dtype=xp.float64, device=device),
                xp.full(shape, 2.667932131342186e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.2968395546510096, dtype=xp.float64, device=device),
                xp.full(shape, 2.5382502794888315e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3252366431597413, dtype=xp.float64, device=device),
                xp.full(
                    shape, -2.8587312100388614e-17, dtype=xp.float64, device=device
                ),
                xp.full(shape, 1.3542555469368927, dtype=xp.float64, device=device),
                xp.full(shape, 7.70094837980299e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.383909881963832, dtype=xp.float64, device=device),
                xp.full(shape, -6.770511658794786e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.4142135623730951, dtype=xp.float64, device=device),
                xp.full(shape, -9.667293313452913e-17, dtype=xp.float64, device=device),
                xp.full(shape, 8.744365362193872e-26, dtype=xp.float64, device=device),
                xp.full(shape, 4.861355328424485e-29, dtype=xp.float64, device=device),
                xp.full(shape, 536870912.0, dtype=xp.float64, device=device),
                xp.full(shape, 268435456.0, dtype=xp.float64, device=device),
                xp.full(shape, 134217728.0, dtype=xp.float64, device=device),
                xp.full(shape, 67108864.0, dtype=xp.float64, device=device),
                xp.full(shape, 33554432.0, dtype=xp.float64, device=device),
                xp.full(shape, 16777216.0, dtype=xp.float64, device=device),
                xp.full(shape, 8388608.0, dtype=xp.float64, device=device),
                xp.full(shape, 4194304.0, dtype=xp.float64, device=device),
                xp.full(shape, 2097152.0, dtype=xp.float64, device=device),
                xp.full(shape, 1048576.0, dtype=xp.float64, device=device),
                xp.full(shape, 524288.0, dtype=xp.float64, device=device),
                xp.full(shape, 262144.0, dtype=xp.float64, device=device),
                xp.full(shape, 131072.0, dtype=xp.float64, device=device),
                xp.full(shape, 65536.0, dtype=xp.float64, device=device),
                xp.full(shape, 32768.0, dtype=xp.float64, device=device),
                xp.full(shape, 16384.0, dtype=xp.float64, device=device),
                xp.full(shape, 8192.0, dtype=xp.float64, device=device),
                xp.full(shape, 4096.0, dtype=xp.float64, device=device),
                xp.full(shape, 2048.0, dtype=xp.float64, device=device),
                xp.full(shape, 1024.0, dtype=xp.float64, device=device),
                xp.full(shape, 512.0, dtype=xp.float64, device=device),
                xp.full(shape, 256.0, dtype=xp.float64, device=device),
                xp.full(shape, 128.0, dtype=xp.float64, device=device),
                xp.full(shape, 64.0, dtype=xp.float64, device=device),
                xp.full(shape, 32.0, dtype=xp.float64, device=device),
                xp.full(shape, 16.0, dtype=xp.float64, device=device),
                xp.full(shape, 8.0, dtype=xp.float64, device=device),
                xp.full(shape, 4.0, dtype=xp.float64, device=device),
                xp.full(shape, 2.0, dtype=xp.float64, device=device),
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
                xp.full(shape, 0.5, dtype=xp.float64, device=device),
                xp.full(shape, 0.25, dtype=xp.float64, device=device),
                xp.full(shape, 0.125, dtype=xp.float64, device=device),
                xp.full(shape, 0.0625, dtype=xp.float64, device=device),
                xp.full(shape, 0.03125, dtype=xp.float64, device=device),
                xp.full(shape, 0.015625, dtype=xp.float64, device=device),
                xp.full(shape, 0.0078125, dtype=xp.float64, device=device),
                xp.full(shape, 0.00390625, dtype=xp.float64, device=device),
                xp.full(shape, 0.001953125, dtype=xp.float64, device=device),
                xp.full(shape, 0.0009765625, dtype=xp.float64, device=device),
                xp.full(shape, 0.00048828125, dtype=xp.float64, device=device),
                xp.full(shape, 0.000244140625, dtype=xp.float64, device=device),
                xp.full(shape, 0.0001220703125, dtype=xp.float64, device=device),
                xp.full(shape, 6.103515625e-5, dtype=xp.float64, device=device),
                xp.full(shape, 3.0517578125e-5, dtype=xp.float64, device=device),
                xp.full(shape, 1.52587890625e-5, dtype=xp.float64, device=device),
                xp.full(shape, 7.62939453125e-6, dtype=xp.float64, device=device),
                xp.full(shape, 3.814697265625e-6, dtype=xp.float64, device=device),
                xp.full(shape, 1.9073486328125e-6, dtype=xp.float64, device=device),
                xp.full(shape, 9.5367431640625e-7, dtype=xp.float64, device=device),
                xp.full(shape, 4.76837158203125e-7, dtype=xp.float64, device=device),
                xp.full(shape, 2.384185791015625e-7, dtype=xp.float64, device=device),
                xp.full(shape, 1.1920928955078125e-7, dtype=xp.float64, device=device),
                xp.full(shape, 5.960464477539063e-8, dtype=xp.float64, device=device),
                xp.full(shape, 2.9802322387695313e-8, dtype=xp.float64, device=device),
                xp.full(shape, 1.4901161193847656e-8, dtype=xp.float64, device=device),
                xp.full(shape, 7.450580596923828e-9, dtype=xp.float64, device=device),
                xp.full(shape, 3.725290298461914e-9, dtype=xp.float64, device=device),
                xp.full(shape, 1.862645149230957e-9, dtype=xp.float64, device=device),
                xp.full(shape, 9.313225746154785e-10, dtype=xp.float64, device=device),
                xp.full(shape, 4.656612873077393e-10, dtype=xp.float64, device=device),
                xp.full(shape, 2.3283064365386963e-10, dtype=xp.float64, device=device),
                xp.full(shape, 1.1641532182693481e-10, dtype=xp.float64, device=device),
                xp.full(shape, 5.820766091346741e-11, dtype=xp.float64, device=device),
                xp.full(shape, 2.9103830456733704e-11, dtype=xp.float64, device=device),
                xp.full(shape, 1.4551915228366852e-11, dtype=xp.float64, device=device),
                xp.full(shape, 7.275957614183426e-12, dtype=xp.float64, device=device),
                xp.full(shape, 3.637978807091713e-12, dtype=xp.float64, device=device),
                xp.full(shape, 1.8189894035458565e-12, dtype=xp.float64, device=device),
                xp.full(shape, 9.094947017729282e-13, dtype=xp.float64, device=device),
                xp.full(shape, 4.547473508864641e-13, dtype=xp.float64, device=device),
                xp.full(shape, 2.2737367544323206e-13, dtype=xp.float64, device=device),
                xp.full(shape, 1.1368683772161603e-13, dtype=xp.float64, device=device),
                xp.full(shape, 5.684341886080802e-14, dtype=xp.float64, device=device),
                xp.full(shape, 2.842170943040401e-14, dtype=xp.float64, device=device),
                xp.full(shape, 1.4210854715202004e-14, dtype=xp.float64, device=device),
                xp.full(shape, 7.105427357601002e-15, dtype=xp.float64, device=device),
                xp.full(shape, 3.552713678800501e-15, dtype=xp.float64, device=device),
                xp.full(shape, 1.7763568394002505e-15, dtype=xp.float64, device=device),
                xp.full(shape, 8.881784197001252e-16, dtype=xp.float64, device=device),
                xp.full(shape, 4.440892098500626e-16, dtype=xp.float64, device=device),
                xp.full(shape, 2.220446049250313e-16, dtype=xp.float64, device=device),
                xp.full(shape, 1.1102230246251565e-16, dtype=xp.float64, device=device),
                xp.full(shape, 5.551115123125783e-17, dtype=xp.float64, device=device),
                xp.full(shape, 2.7755575615628914e-17, dtype=xp.float64, device=device),
                xp.full(shape, 1.3877787807814457e-17, dtype=xp.float64, device=device),
                xp.full(shape, 6.938893903907228e-18, dtype=xp.float64, device=device),
                xp.full(shape, 3.469446951953614e-18, dtype=xp.float64, device=device),
                xp.full(shape, 1.734723475976807e-18, dtype=xp.float64, device=device),
                xp.full(shape, 8.673617379884035e-19, dtype=xp.float64, device=device),
                xp.full(shape, 4.336808689942018e-19, dtype=xp.float64, device=device),
                xp.full(shape, 2.168404344971009e-19, dtype=xp.float64, device=device),
                xp.full(shape, 1.0842021724855044e-19, dtype=xp.float64, device=device),
                xp.full(shape, 5.421010862427522e-20, dtype=xp.float64, device=device),
                xp.full(shape, 2.710505431213761e-20, dtype=xp.float64, device=device),
                xp.full(shape, 1.3552527156068805e-20, dtype=xp.float64, device=device),
                xp.full(shape, 6.776263578034403e-21, dtype=xp.float64, device=device),
                xp.full(shape, 3.3881317890172014e-21, dtype=xp.float64, device=device),
                xp.full(shape, 1.6940658945086007e-21, dtype=xp.float64, device=device),
                xp.full(shape, 8.470329472543003e-22, dtype=xp.float64, device=device),
                xp.full(shape, 4.235164736271502e-22, dtype=xp.float64, device=device),
                xp.full(shape, 2.117582368135751e-22, dtype=xp.float64, device=device),
                xp.full(shape, 1.0587911840678754e-22, dtype=xp.float64, device=device),
                xp.full(shape, 5.293955920339377e-23, dtype=xp.float64, device=device),
                xp.full(shape, 2.6469779601696886e-23, dtype=xp.float64, device=device),
                xp.full(shape, 1.3234889800848443e-23, dtype=xp.float64, device=device),
                xp.full(shape, 6.617444900424222e-24, dtype=xp.float64, device=device),
                xp.full(shape, 3.308722450212111e-24, dtype=xp.float64, device=device),
                xp.full(shape, 1.6543612251060553e-24, dtype=xp.float64, device=device),
                xp.full(shape, 8.271806125530277e-25, dtype=xp.float64, device=device),
                xp.full(shape, 4.1359030627651384e-25, dtype=xp.float64, device=device),
                xp.full(shape, 2.0679515313825692e-25, dtype=xp.float64, device=device),
                xp.full(shape, 1.0339757656912846e-25, dtype=xp.float64, device=device),
                xp.full(shape, 5.169878828456423e-26, dtype=xp.float64, device=device),
                xp.full(shape, 2.5849394142282115e-26, dtype=xp.float64, device=device),
                xp.full(shape, 1.2924697071141057e-26, dtype=xp.float64, device=device),
                xp.full(shape, 6.462348535570529e-27, dtype=xp.float64, device=device),
                xp.full(shape, 3.2311742677852644e-27, dtype=xp.float64, device=device),
                xp.full(shape, 1.6155871338926322e-27, dtype=xp.float64, device=device),
                xp.full(shape, 8.077935669463161e-28, dtype=xp.float64, device=device),
                xp.full(shape, 4.0389678347315804e-28, dtype=xp.float64, device=device),
                xp.full(shape, 2.0194839173657902e-28, dtype=xp.float64, device=device),
                xp.full(shape, 1.0097419586828951e-28, dtype=xp.float64, device=device),
                xp.full(shape, 5.048709793414476e-29, dtype=xp.float64, device=device),
                xp.full(shape, 2.524354896707238e-29, dtype=xp.float64, device=device),
                xp.full(shape, 1.262177448353619e-29, dtype=xp.float64, device=device),
                xp.full(shape, 6.310887241768095e-30, dtype=xp.float64, device=device),
                xp.full(shape, 3.1554436208840472e-30, dtype=xp.float64, device=device),
                xp.full(shape, 1.5777218104420236e-30, dtype=xp.float64, device=device),
                xp.full(shape, 7.888609052210118e-31, dtype=xp.float64, device=device),
                xp.full(shape, 3.944304526105059e-31, dtype=xp.float64, device=device),
                xp.full(shape, 1.9721522630525295e-31, dtype=xp.float64, device=device),
                xp.full(shape, 9.860761315262648e-32, dtype=xp.float64, device=device),
                xp.full(shape, 4.930380657631324e-32, dtype=xp.float64, device=device),
                xp.full(shape, 2.465190328815662e-32, dtype=xp.float64, device=device),
                xp.full(shape, 1.232595164407831e-32, dtype=xp.float64, device=device),
                xp.full(shape, 6.162975822039155e-33, dtype=xp.float64, device=device),
                xp.full(shape, 3.0814879110195774e-33, dtype=xp.float64, device=device),
                xp.full(shape, 1.5407439555097887e-33, dtype=xp.float64, device=device),
                xp.full(shape, 7.703719777548943e-34, dtype=xp.float64, device=device),
                xp.full(shape, 3.851859888774472e-34, dtype=xp.float64, device=device),
                xp.full(shape, 1.925929944387236e-34, dtype=xp.float64, device=device),
                xp.full(shape, 9.62964972193618e-35, dtype=xp.float64, device=device),
                xp.full(shape, 4.81482486096809e-35, dtype=xp.float64, device=device),
                xp.full(shape, 2.407412430484045e-35, dtype=xp.float64, device=device),
                xp.full(shape, 1.2037062152420224e-35, dtype=xp.float64, device=device),
                xp.full(shape, 6.018531076210112e-36, dtype=xp.float64, device=device),
                xp.full(shape, 3.009265538105056e-36, dtype=xp.float64, device=device),
                xp.full(shape, 1.504632769052528e-36, dtype=xp.float64, device=device),
                xp.full(shape, 7.52316384526264e-37, dtype=xp.float64, device=device),
                xp.full(shape, 3.76158192263132e-37, dtype=xp.float64, device=device),
                xp.full(shape, 1.88079096131566e-37, dtype=xp.float64, device=device),
                xp.full(shape, 9.4039548065783e-38, dtype=xp.float64, device=device),
                xp.full(shape, 4.70197740328915e-38, dtype=xp.float64, device=device),
                xp.full(shape, 2.350988701644575e-38, dtype=xp.float64, device=device),
                xp.full(shape, 1.1754943508222875e-38, dtype=xp.float64, device=device),
                xp.full(shape, 5.877471754111438e-39, dtype=xp.float64, device=device),
                xp.full(shape, 2.938735877055719e-39, dtype=xp.float64, device=device),
            ],
            axis=0,
        )
    )
)
clut_0: typing.Final[_utils.Constant[tuple[typing.Literal[16]], _utils.uint64]] = (
    _utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 0, dtype=xp.uint64, device=device),
                xp.full(shape, 16777215, dtype=xp.uint64, device=device),
                xp.full(shape, 5791, dtype=xp.uint64, device=device),
                xp.full(shape, 321, dtype=xp.uint64, device=device),
                xp.full(shape, 75, dtype=xp.uint64, device=device),
                xp.full(shape, 31, dtype=xp.uint64, device=device),
                xp.full(shape, 17, dtype=xp.uint64, device=device),
                xp.full(shape, 11, dtype=xp.uint64, device=device),
                xp.full(shape, 7, dtype=xp.uint64, device=device),
                xp.full(shape, 5, dtype=xp.uint64, device=device),
                xp.full(shape, 5, dtype=xp.uint64, device=device),
                xp.full(shape, 3, dtype=xp.uint64, device=device),
                xp.full(shape, 3, dtype=xp.uint64, device=device),
                xp.full(shape, 3, dtype=xp.uint64, device=device),
                xp.full(shape, 3, dtype=xp.uint64, device=device),
                xp.full(shape, 3, dtype=xp.uint64, device=device),
            ],
            axis=0,
        )
    )
)


def get_flag[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
) -> _utils.ShapedArray[Shape, Device, _utils.floating_exception]:
    out: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = xp.zeros(
        shape, dtype=xp.uint8, device=device
    )
    flag: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = xp.zeros(
        shape, dtype=xp.uint8, device=device
    )
    out = flag
    return out
    return out


def set_flag[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    flag: _utils.floating_exception,
) -> None:
    return None


def is_signalingf[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.int32]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    u: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    u = x
    u = _utils._view_uint32_as_float32(
        xp,
        (_utils._view_float32_as_uint32(xp, u))
        ^ (xp.full(shape, 4194304, dtype=xp.uint32, device=device)),
    )
    out = xp.astype(
        _utils._cast_bool(
            xp,
            (
                (_utils._view_float32_as_uint32(xp, u))
                & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
            )
            > (xp.full(shape, 2143289344, dtype=xp.uint32, device=device)),
        ),
        xp.int32,
    )
    return out
    return out


def isint[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    y: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.int32]:
    y = _utils._copy_array(xp, y)
    out: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    wy: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    wy = y
    ey: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    ey = xp.astype(
        (
            (
                (_utils._view_float32_as_uint32(xp, wy))
                >> (xp.full(shape, 23, dtype=xp.uint32, device=device))
            )
            & (xp.full(shape, 255, dtype=xp.uint32, device=device))
        )
        - (xp.full(shape, 127, dtype=xp.uint32, device=device)),
        xp.int32,
    )
    s: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    s = (ey) + (xp.full(shape, 9, dtype=xp.int32, device=device))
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
            lambda shape, ey: _utils._cast_bool(
                xp, (ey) >= (xp.full(shape, 0, dtype=xp.int32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            ey=ey,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, s: _utils._cast_bool(
                    xp, (s) >= (xp.full(shape, 32, dtype=xp.int32, device=device))
                ),
                cond_0,
                ...,
                shape=shape,
                s=s,
            )
            if xp.any(cond_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(shape, 1, dtype=xp.int32, device=device),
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

            cond = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, r_return: ~(r_return),
                cond,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, wy, s: xp.astype(
                    _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float32_as_uint32(xp, wy))
                            << (xp.astype(s, xp.uint32))
                        )
                        == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    xp.int32,
                ),
                out,
                ...,
                shape=shape,
                wy=wy,
                s=s,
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
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, wy: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float32_as_uint32(xp, wy))
                    << (xp.full(shape, 1, dtype=xp.uint32, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
            ),
            cond_0_1,
            ...,
            shape=shape,
            wy=wy,
        )
        if xp.any(cond_0_1):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, 1, dtype=xp.int32, device=device),
                out,
                ...,
                shape=shape,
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
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
            out,
            ...,
            shape=shape,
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


def fast_two_sum[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    s: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    t: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    a: _utils.ShapedArray[Shape, Device, _utils.float64],
    b: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> None:
    a = _utils._copy_array(xp, a)
    b = _utils._copy_array(xp, b)
    s[0] = (a) + (b)
    e: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    e = (s[0]) - (a)
    t[0] = (b) - (e)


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
    s: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    lo_s: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    lo_s = [s]
    a_mul(xp, shape, device, hi, lo_s, ah, bh)
    s = lo_s[0]
    t = _utils.mul_add_float64(xp, al, bh, s)
    lo[0] = _utils.mul_add_float64(xp, ah, bl, t)


def p1[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    z: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    z = _utils._copy_array(xp, z)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z2 = (z) * (z)
    c5: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c5 = _utils.mul_add_float64(
        xp,
        xp.full(shape, -0.24052620964966426, dtype=xp.float64, device=device),
        z,
        xp.full(shape, 0.28853899226737745, dtype=xp.float64, device=device),
    )
    c3: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c3 = _utils.mul_add_float64(
        xp,
        xp.full(shape, -0.36067375082452474, dtype=xp.float64, device=device),
        z,
        xp.full(shape, 0.4808983469640691, dtype=xp.float64, device=device),
    )
    c1: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c1 = _utils.mul_add_float64(
        xp,
        xp.full(shape, -0.721347520444768, dtype=xp.float64, device=device),
        z,
        xp.full(shape, 1.4426950408889634, dtype=xp.float64, device=device),
    )
    z4: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z4 = (z2) * (z2)
    c5 = _utils.mul_add_float64(
        xp, xp.full(shape, 0.2061866781489112, dtype=xp.float64, device=device), z2, c5
    )
    c1 = _utils.mul_add_float64(xp, c3, z2, c1)
    c1 = _utils.mul_add_float64(xp, c5, z4, c1)
    out = (z) * (c1)
    return out
    return out


def p2[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    h: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    zh: _utils.ShapedArray[Shape, Device, _utils.float64],
    zl: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> None:
    zh = _utils._copy_array(xp, zh)
    zl = _utils._copy_array(xp, zl)
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    h[0] = xp.full(shape, 0.11105797113583867, dtype=xp.float64, device=device)
    i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = xp.full(shape, 12, dtype=xp.int32, device=device)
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
                lambda shape, i: _utils._cast_bool(
                    xp, (i) < (xp.full(shape, 7, dtype=xp.int32, device=device))
                ),
                cond,
                ...,
                shape=shape,
                i=i,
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
            h[0] = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, h, zh, i: _utils.mul_add_float64(
                    xp,
                    h[0],
                    zh,
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        xp.astype(
                            (xp.full(shape, 4, dtype=xp.int32, device=device)) + (i),
                            xp.uint64,
                        ),
                    ),
                ),
                h[0],
                ...,
                shape=shape,
                h=h,
                zh=zh,
                i=i,
            )
            i = _utils._apply_where_with_out(
                xp,
                cond_nobreak,
                lambda shape, i: (
                    (i) - (xp.full(shape, 1, dtype=xp.int32, device=device))
                ),
                i,
                ...,
                shape=shape,
                i=i,
            )

        if xp.all(r_break):
            break

    s_mul(xp, shape, device, h, l, h[0], zh, zl)
    t_t: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    t_t = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        h,
        t_t,
        xp.full(shape, -0.24044917348149364, dtype=xp.float64, device=device),
        h[0],
    )
    t = t_t[0]
    l[0] = (l[0]) + (t)
    d_mul(xp, shape, device, h, l, h[0], l[0], zh, zl)
    t_t_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    t_t_0 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        h,
        t_t_0,
        xp.full(shape, 0.28853900817779266, dtype=xp.float64, device=device),
        h[0],
    )
    t = t_t_0[0]
    l[0] = (l[0]) + (
        (t) + (xp.full(shape, 2.6289836446187457e-17, dtype=xp.float64, device=device))
    )
    d_mul(xp, shape, device, h, l, h[0], l[0], zh, zl)
    t_t_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    t_t_0_1 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        h,
        t_t_0_1,
        xp.full(shape, -0.36067376022224085, dtype=xp.float64, device=device),
        h[0],
    )
    t = t_t_0_1[0]
    l[0] = (l[0]) + (
        (t) + (xp.full(shape, -5.096856780843964e-18, dtype=xp.float64, device=device))
    )
    d_mul(xp, shape, device, h, l, h[0], l[0], zh, zl)
    t_t_0_1_2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    t_t_0_1_2 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        h,
        t_t_0_1_2,
        xp.full(shape, 0.4808983469629878, dtype=xp.float64, device=device),
        h[0],
    )
    t = t_t_0_1_2[0]
    l[0] = (l[0]) + (
        (t) + (xp.full(shape, 2.5288808125554186e-17, dtype=xp.float64, device=device))
    )
    d_mul(xp, shape, device, h, l, h[0], l[0], zh, zl)
    t_t_0_1_2_3: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    t_t_0_1_2_3 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        h,
        t_t_0_1_2_3,
        xp.full(shape, -0.7213475204444817, dtype=xp.float64, device=device),
        h[0],
    )
    t = t_t_0_1_2_3[0]
    l[0] = (l[0]) + (
        (t) + (xp.full(shape, -1.0177636800051583e-17, dtype=xp.float64, device=device))
    )
    d_mul(xp, shape, device, h, l, h[0], l[0], zh, zl)
    t_t_0_1_2_3_4: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    t_t_0_1_2_3_4 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        h,
        t_t_0_1_2_3_4,
        xp.full(shape, 1.4426950408889634, dtype=xp.float64, device=device),
        h[0],
    )
    t = t_t_0_1_2_3_4[0]
    l[0] = (l[0]) + (
        (t) + (xp.full(shape, 2.0355273740931317e-17, dtype=xp.float64, device=device))
    )
    d_mul(xp, shape, device, h, l, h[0], l[0], zh, zl)


def q1[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    z: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    z = _utils._copy_array(xp, z)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z2 = (z) * (z)
    c3: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c3 = _utils.mul_add_float64(
        xp,
        xp.full(shape, 0.009618187397453178, dtype=xp.float64, device=device),
        z,
        xp.full(shape, 0.055504515574106836, dtype=xp.float64, device=device),
    )
    c0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c0 = _utils.mul_add_float64(
        xp,
        xp.full(shape, 0.6931471805351095, dtype=xp.float64, device=device),
        z,
        xp.full(shape, 1.0, dtype=xp.float64, device=device),
    )
    c2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c2 = _utils.mul_add_float64(
        xp, c3, z, xp.full(shape, 0.24022650695393627, dtype=xp.float64, device=device)
    )
    out = _utils.mul_add_float64(xp, c2, z2, c0)
    return out
    return out


def q2[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    qh: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    ql: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    h: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> None:
    h = _utils._copy_array(xp, h)
    l = _utils._copy_array(xp, l)
    h2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    h2 = (h) * (h)
    c7: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c7 = _utils.mul_add_float64(
        xp,
        xp.full(shape, 1.321548082021043e-6, dtype=xp.float64, device=device),
        h,
        xp.full(shape, 1.5252789714172188e-5, dtype=xp.float64, device=device),
    )
    c5: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    c5 = _utils.mul_add_float64(
        xp,
        xp.full(shape, 0.00015403530393530196, dtype=xp.float64, device=device),
        h,
        xp.full(shape, 0.0013333558146326069, dtype=xp.float64, device=device),
    )
    c5 = _utils.mul_add_float64(xp, c7, h2, c5)
    qh[0] = (c5) * (h)
    fast_two_sum(
        xp,
        shape,
        device,
        qh,
        ql,
        xp.full(shape, 0.009618129107628477, dtype=xp.float64, device=device),
        qh[0],
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    d_mul(xp, shape, device, qh, ql, qh[0], ql[0], h, l)
    t_t: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    t_t = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        qh,
        t_t,
        xp.full(shape, 0.05550410866482158, dtype=xp.float64, device=device),
        qh[0],
    )
    t = t_t[0]
    ql[0] = (ql[0]) + (
        (t) + (xp.full(shape, -2.4715450854778426e-18, dtype=xp.float64, device=device))
    )
    d_mul(xp, shape, device, qh, ql, qh[0], ql[0], h, l)
    t_t_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    t_t_0 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        qh,
        t_t_0,
        xp.full(shape, 0.24022650695910072, dtype=xp.float64, device=device),
        qh[0],
    )
    t = t_t_0[0]
    ql[0] = (ql[0]) + (
        (t) + (xp.full(shape, -9.493917425934395e-18, dtype=xp.float64, device=device))
    )
    d_mul(xp, shape, device, qh, ql, qh[0], ql[0], h, l)
    t_t_0_1: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    t_t_0_1 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        qh,
        t_t_0_1,
        xp.full(shape, 0.6931471805599453, dtype=xp.float64, device=device),
        qh[0],
    )
    t = t_t_0_1[0]
    ql[0] = (ql[0]) + (
        (t) + (xp.full(shape, 2.3190455425771328e-17, dtype=xp.float64, device=device))
    )
    d_mul(xp, shape, device, qh, ql, qh[0], ql[0], h, l)
    t_t_0_1_2: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    t_t_0_1_2 = [t]
    fast_two_sum(
        xp,
        shape,
        device,
        qh,
        t_t_0_1_2,
        xp.full(shape, 1.0, dtype=xp.float64, device=device),
        qh[0],
    )
    t = t_t_0_1_2[0]
    ql[0] = (ql[0]) + (t)


def _log2p1[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    u: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    u = (xp.full(shape, 1.0, dtype=xp.float64, device=device)) + (x)
    v: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    v = u
    m: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    m = (_utils._view_float64_as_uint64(xp, v)) & (
        xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device)
    )
    e: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    e = xp.astype(
        (
            (
                (_utils._view_float64_as_uint64(xp, v))
                >> (xp.full(shape, 52, dtype=xp.uint64, device=device))
            )
            - (xp.full(shape, 1023, dtype=xp.uint64, device=device))
        )
        + (
            xp.astype(
                _utils._cast_bool(
                    xp,
                    (m)
                    >= (
                        xp.full(shape, 1865452045155277, dtype=xp.uint64, device=device)
                    ),
                ),
                xp.uint64,
            )
        ),
        xp.int64,
    )
    v = _utils._view_uint64_as_float64(
        xp,
        (_utils._view_float64_as_uint64(xp, v))
        - (
            xp.astype(
                (e) * (xp.full(shape, 4503599627370496, dtype=xp.int64, device=device)),
                xp.uint64,
            )
        ),
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t = v
    v = (v) + (xp.full(shape, 2.0, dtype=xp.float64, device=device))
    i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = xp.astype(
        (
            (_utils._view_float64_as_uint64(xp, v))
            >> (xp.full(shape, 45, dtype=xp.uint64, device=device))
        )
        - (xp.full(shape, 131117, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (xp.full(shape, 18, dtype=xp.uint64, device=device))
        + (xp.astype(i, xp.uint64)),
    )
    z: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    z = _utils.mul_add_float64(
        xp, r, t, xp.full(shape, -1.0, dtype=xp.float64, device=device)
    )
    p: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure = p1(xp, shape, device, z)
    p = impure
    out = (xp.astype(e, xp.float64)) + (
        (
            _utils._index_array(
                xp,
                _utils.Constant.eval(xp, device, clut),
                (xp.full(shape, 64, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i, xp.uint64))
                    * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                ),
            )
        )
        + (p)
    )
    return out
    return out


def exp2_1[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    t: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    t = _utils._copy_array(xp, t)
    out: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    k: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    k = xp.round(t)
    r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r = (t) - (k)
    v: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    v = (xp.full(shape, 3.015625, dtype=xp.float64, device=device)) + (r)
    i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = xp.astype(
        (
            (_utils._view_float64_as_uint64(xp, v))
            >> (xp.full(shape, 46, dtype=xp.uint64, device=device))
        )
        - (xp.full(shape, 65552, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    r = (r) - (
        _utils._index_array(
            xp,
            _utils.Constant.eval(xp, device, clut),
            (xp.full(shape, 156, dtype=xp.uint64, device=device))
            + (xp.astype(i, xp.uint64)),
        )
    )
    impure: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (xp.full(shape, 189, dtype=xp.uint64, device=device))
        + (
            (xp.astype(i, xp.uint64))
            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
        ),
    )
    impure_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    impure_0 = q1(xp, shape, device, r)
    v = (impure) * (impure_0)
    err: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    err = xp.full(shape, 5.062616992290714e-13, dtype=xp.float64, device=device)
    v = _utils._view_uint64_as_float64(
        xp,
        (_utils._view_float64_as_uint64(xp, v))
        + (
            xp.astype(
                (xp.astype(k, xp.int64))
                * (xp.full(shape, 4503599627370496, dtype=xp.int64, device=device)),
                xp.uint64,
            )
        ),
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
            lambda shape, v: _utils._cast_bool(
                xp,
                (v)
                < (
                    xp.full(
                        shape, 1.175494350822881e-38, dtype=xp.float64, device=device
                    )
                ),
            ),
            cond,
            ...,
            shape=shape,
            v=v,
        )
        if xp.any(cond):
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, -1.0, dtype=xp.float32, device=device),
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
        err = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, k: _utils._view_uint64_as_float64(
                xp,
                (xp.full(shape, 4423045007473115136, dtype=xp.uint64, device=device))
                + (
                    xp.astype(
                        (xp.astype(k, xp.int64))
                        * (
                            xp.full(
                                shape, 4503599627370496, dtype=xp.int64, device=device
                            )
                        ),
                        xp.uint64,
                    )
                ),
            ),
            err,
            ...,
            shape=shape,
            k=k,
        )
        lb: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        lb = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v, err: xp.astype((v) - (err), xp.float32),
            lb,
            ...,
            shape=shape,
            v=v,
            err=err,
        )
        rb: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        rb = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v, err: xp.astype((v) + (err), xp.float32),
            rb,
            ...,
            shape=shape,
            v=v,
            err=err,
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lb, rb: _utils._cast_bool(xp, (lb) != (rb)),
            cond_0,
            ...,
            shape=shape,
            lb=lb,
            rb=rb,
        )
        if xp.any(cond_0):
            out = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, -1.0, dtype=xp.float32, device=device),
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


def is_exact_or_midpoint[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
    y: _utils.ShapedArray[Shape, Device, _utils.float32],
    midpoint: list[_utils.ShapedArray[Shape, Device, _utils.int32]],
) -> _utils.ShapedArray[Shape, Device, _utils.int32]:
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    out: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    v: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    v = x
    w: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    w = y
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
            lambda shape, v, w: (
                (
                    _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float32_as_uint32(xp, v))
                            << (xp.full(shape, 1, dtype=xp.uint32, device=device))
                        )
                        != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float32_as_uint32(xp, w))
                            << (xp.full(shape, 16, dtype=xp.uint32, device=device))
                        )
                        != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond,
            ...,
            shape=shape,
            v=v,
            w=w,
        )
        if xp.any(cond):
            out = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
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
            lambda shape, v: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float32_as_uint32(xp, v))
                    << (xp.full(shape, 1, dtype=xp.uint32, device=device))
                )
                == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
            ),
            cond_0,
            ...,
            shape=shape,
            v=v,
        )
        if xp.any(cond_0):
            out = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape: xp.full(shape, 1, dtype=xp.int32, device=device),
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
        e: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        e = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v: xp.astype(
                (
                    (
                        (_utils._view_float32_as_uint32(xp, v))
                        << (xp.full(shape, 1, dtype=xp.uint32, device=device))
                    )
                    >> (xp.full(shape, 24, dtype=xp.uint32, device=device))
                )
                - (xp.full(shape, 150, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            e,
            ...,
            shape=shape,
            v=v,
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e, x: (
                (
                    (
                        (
                            _utils._cast_bool(
                                xp,
                                (e)
                                < (xp.full(shape, -76, dtype=xp.int32, device=device)),
                            )
                        )
                        | (
                            _utils._cast_bool(
                                xp,
                                (xp.full(shape, 30, dtype=xp.int32, device=device))
                                <= (e),
                            )
                        )
                    )
                    | (
                        _utils._cast_bool(
                            xp,
                            (x)
                            == (
                                xp.full(
                                    shape, 1.110223e-16, dtype=xp.float32, device=device
                                )
                            ),
                        )
                    )
                )
                | (
                    _utils._cast_bool(
                        xp,
                        (x)
                        == (
                            xp.full(
                                shape, -1.110223e-16, dtype=xp.float32, device=device
                            )
                        ),
                    )
                )
            ),
            cond_0_1,
            ...,
            shape=shape,
            e=e,
            x=x,
        )
        if xp.any(cond_0_1):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                out,
                ...,
                shape=shape,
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
        vd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        vd = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: (
                (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                + (xp.astype(x, xp.float64))
            ),
            vd,
            ...,
            shape=shape,
            x=x,
        )
        e = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vd: xp.astype(
                (
                    (
                        (_utils._view_float64_as_uint64(xp, vd))
                        << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                    )
                    >> (xp.full(shape, 53, dtype=xp.uint64, device=device))
                )
                - (xp.full(shape, 1075, dtype=xp.uint64, device=device)),
                xp.int32,
            ),
            e,
            ...,
            shape=shape,
            vd=vd,
        )
        impure: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        impure = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y: _utils._cast_bool(
                xp, (y) >= (xp.full(shape, 0.0, dtype=xp.float32, device=device))
            ),
            impure,
            ...,
            shape=shape,
            y=y,
        )
        impure_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        impure_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y: isint(xp, shape, device, y),
            impure_0,
            ...,
            shape=shape,
            y=y,
        )
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure, impure_0: (
                (impure)
                & (
                    _utils._cast_bool(
                        xp,
                        (impure_0)
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    )
                )
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            impure=impure,
            impure_0=impure_0,
        )
        if xp.any(cond_0_1_2):
            m: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                shape, dtype=xp.uint64, device=device
            )
            m = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, vd: (
                    (_utils._view_float64_as_uint64(xp, vd))
                    & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device))
                ),
                m,
                ...,
                shape=shape,
                vd=vd,
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, e: _utils._cast_bool(
                    xp, (e) >= (xp.full(shape, -1074, dtype=xp.int32, device=device))
                ),
                cond_0_0,
                ...,
                shape=shape,
                e=e,
            )
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, cond_0_0: cond_0_0,
                cond_0_1_0,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_0):
                m = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape, m: (
                        (m)
                        | (
                            xp.full(
                                shape, 4503599627370496, dtype=xp.uint64, device=device
                            )
                        )
                    ),
                    m,
                    ...,
                    shape=shape,
                    m=m,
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
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, cond_0_0: ~(cond_0_0),
                cond_0_1_0_1,
                ...,
                shape=shape,
                cond_0_0=cond_0_0,
            )
            if xp.any(cond_0_1_0_1):
                e = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, e: (
                        (e) + (xp.full(shape, 1, dtype=xp.int32, device=device))
                    ),
                    e,
                    ...,
                    shape=shape,
                    e=e,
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
            t: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            t = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, m: xp.astype(
                    _utils.count_trailing_zeros_uint64(xp, m), xp.int32
                ),
                t,
                ...,
                shape=shape,
                m=m,
            )
            m = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, m, t: (m) >> (xp.astype(t, xp.uint64)),
                m,
                ...,
                shape=shape,
                m=m,
                t=t,
            )
            e = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, e, t: (e) + (t),
                e,
                ...,
                shape=shape,
                e=e,
                t=t,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, y: (
                    (
                        _utils._cast_bool(
                            xp,
                            (y)
                            == (xp.full(shape, 0.0, dtype=xp.float32, device=device)),
                        )
                    )
                    | (
                        _utils._cast_bool(
                            xp,
                            (y)
                            == (xp.full(shape, 1.0, dtype=xp.float32, device=device)),
                        )
                    )
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1):
                midpoint[0] = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape, m: xp.astype(
                        _utils._cast_bool(
                            xp,
                            (m)
                            > (
                                xp.full(shape, 16777216, dtype=xp.uint64, device=device)
                            ),
                        ),
                        xp.int32,
                    ),
                    midpoint[0],
                    ...,
                    shape=shape,
                    m=m,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(shape, 1, dtype=xp.int32, device=device),
                    out,
                    ...,
                    shape=shape,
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

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, m: _utils._cast_bool(
                    xp, (m) == (xp.full(shape, 1, dtype=xp.uint64, device=device))
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                m=m,
            )
            if xp.any(cond_0_0_1_2):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, y, e: xp.astype(
                        (
                            _utils._cast_bool(
                                xp,
                                (
                                    xp.full(
                                        shape, -149.0, dtype=xp.float32, device=device
                                    )
                                )
                                <= ((y) * (xp.astype(e, xp.float32))),
                            )
                        )
                        & (
                            _utils._cast_bool(
                                xp,
                                ((y) * (xp.astype(e, xp.float32)))
                                < (
                                    xp.full(
                                        shape, 128.0, dtype=xp.float32, device=device
                                    )
                                ),
                            )
                        ),
                        xp.int32,
                    ),
                    out,
                    ...,
                    shape=shape,
                    y=y,
                    e=e,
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

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, y: (
                    (
                        _utils._cast_bool(
                            xp,
                            (y)
                            < (xp.full(shape, 0.0, dtype=xp.float32, device=device)),
                        )
                    )
                    | (
                        _utils._cast_bool(
                            xp,
                            (xp.full(shape, 15.0, dtype=xp.float32, device=device))
                            < (y),
                        )
                    )
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                y=y,
            )
            if xp.any(cond_0_0_1_2_3):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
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

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            y_int: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            y_int = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, y: xp.astype(y, xp.int32),
                y_int,
                ...,
                shape=shape,
                y=y,
            )
            cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, m, y_int: _utils._cast_bool(
                    xp,
                    (m)
                    > (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut_0),
                            xp.astype(y_int, xp.uint64),
                        )
                    ),
                ),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                m=m,
                y_int=y_int,
            )
            if xp.any(cond_0_0_1_2_3_4):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4,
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
            my: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
                shape, dtype=xp.uint64, device=device
            )
            my = _utils._apply_where_with_out(
                xp, cond_0_1_2, lambda shape, m: (m) * (m), my, ..., shape=shape, m=m
            )
            i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            i = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape: xp.full(shape, 2, dtype=xp.int32, device=device),
                i,
                ...,
                shape=shape,
            )
            r_break: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
                shape, dtype=xp.bool, device=device
            )
            r_break = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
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
                cond_0_1_2,
                lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                cond_nobreak,
                ...,
                shape=shape,
            )
            while True:
                if xp.any(cond_nobreak):
                    cond_0_0_1_2_3_4_5: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, i, y_int: _utils._cast_bool(xp, (i) >= (y_int)),
                        cond_0_0_1_2_3_4_5,
                        ...,
                        shape=shape,
                        i=i,
                        y_int=y_int,
                    )
                    if xp.any(cond_0_0_1_2_3_4_5):
                        r_break = _utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_break,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_break):
                            break

                        cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4_5,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_0_1_2_3_4_5,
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
                    my = _utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, my, m: (my) * (m),
                        my,
                        ...,
                        shape=shape,
                        my=my,
                        m=m,
                    )
                    i = _utils._apply_where_with_out(
                        xp,
                        cond_nobreak,
                        lambda shape, i: (
                            (i) + (xp.full(shape, 1, dtype=xp.int32, device=device))
                        ),
                        i,
                        ...,
                        shape=shape,
                        i=i,
                    )

                if xp.all(r_break):
                    break

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            t = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, my: (
                    (xp.full(shape, 64, dtype=xp.int32, device=device))
                    - (xp.astype(_utils.count_leading_zeros_uint64(xp, my), xp.int32))
                ),
                t,
                ...,
                shape=shape,
                my=my,
            )
            ez: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            ez = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, e, y_int, t: ((e) * (y_int)) + (t),
                ez,
                ...,
                shape=shape,
                e=e,
                y_int=y_int,
                t=t,
            )
            cond_0_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, ez: (
                    (
                        _utils._cast_bool(
                            xp,
                            (ez)
                            <= (xp.full(shape, -149, dtype=xp.int32, device=device)),
                        )
                    )
                    | (
                        _utils._cast_bool(
                            xp,
                            (xp.full(shape, 128, dtype=xp.int32, device=device)) < (ez),
                        )
                    )
                ),
                cond_0_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                ez=ez,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6,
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
            midpoint[0] = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, my: xp.astype(
                    _utils._cast_bool(
                        xp,
                        (my)
                        > (xp.full(shape, 16777216, dtype=xp.uint64, device=device)),
                    ),
                    xp.int32,
                ),
                midpoint[0],
                ...,
                shape=shape,
                my=my,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, e, y_int: xp.astype(
                    _utils._cast_bool(
                        xp,
                        ((e) * (y_int))
                        >= (xp.full(shape, -149, dtype=xp.int32, device=device)),
                    ),
                    xp.int32,
                ),
                out,
                ...,
                shape=shape,
                e=e,
                y_int=y_int,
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
        n: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        n = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, w: (
                (_utils._view_float32_as_uint32(xp, w))
                & (xp.full(shape, 8388607, dtype=xp.uint32, device=device))
            ),
            n,
            ...,
            shape=shape,
            w=w,
        )
        f: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        f = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, w: xp.astype(
                (
                    (
                        (_utils._view_float32_as_uint32(xp, w))
                        << (xp.full(shape, 1, dtype=xp.uint32, device=device))
                    )
                    >> (xp.full(shape, 24, dtype=xp.uint32, device=device))
                )
                - (xp.full(shape, 150, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            f,
            ...,
            shape=shape,
            w=w,
        )
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f: _utils._cast_bool(
                xp, (f) >= (xp.full(shape, -149, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            f=f,
        )
        cond_0_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3: cond_0_1_2_3,
            cond_0_0_1_2_3_4_5_6_7,
            ...,
            shape=shape,
            cond_0_1_2_3=cond_0_1_2_3,
        )
        if xp.any(cond_0_0_1_2_3_4_5_6_7):
            n = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6_7,
                lambda shape, n: (
                    (n) | (xp.full(shape, 8388608, dtype=xp.uint32, device=device))
                ),
                n,
                ...,
                shape=shape,
                n=n,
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
        cond_0_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3: ~(cond_0_1_2_3),
            cond_0_0_1_2_3_4_5_6_7_8,
            ...,
            shape=shape,
            cond_0_1_2_3=cond_0_1_2_3,
        )
        if xp.any(cond_0_0_1_2_3_4_5_6_7_8):
            f = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6_7_8,
                lambda shape, f: (
                    (f) + (xp.full(shape, 1, dtype=xp.int32, device=device))
                ),
                f,
                ...,
                shape=shape,
                f=f,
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
        t_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        t_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, n: xp.astype(
                _utils.count_trailing_zeros_uint32(xp, n), xp.int32
            ),
            t_0,
            ...,
            shape=shape,
            n=n,
        )
        n = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, n, t_0: (n) >> (xp.astype(t_0, xp.uint32)),
            n,
            ...,
            shape=shape,
            n=n,
            t_0=t_0,
        )
        f = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, f, t_0: (f) + (t_0),
            f,
            ...,
            shape=shape,
            f=f,
            t_0=t_0,
        )
        m_0: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
            shape, dtype=xp.uint64, device=device
        )
        m_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, vd: (
                (_utils._view_float64_as_uint64(xp, vd))
                & (xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device))
            ),
            m_0,
            ...,
            shape=shape,
            vd=vd,
        )
        cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e: _utils._cast_bool(
                xp, (e) >= (xp.full(shape, -1074, dtype=xp.int32, device=device))
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            e=e,
        )
        cond_0_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3_4: cond_0_1_2_3_4,
            cond_0_0_1_2_3_4_5_6_7_8_9,
            ...,
            shape=shape,
            cond_0_1_2_3_4=cond_0_1_2_3_4,
        )
        if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9):
            m_0 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6_7_8_9,
                lambda shape, m_0: (
                    (m_0)
                    | (xp.full(shape, 4503599627370496, dtype=xp.uint64, device=device))
                ),
                m_0,
                ...,
                shape=shape,
                m_0=m_0,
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
        cond_0_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[
            Shape, Device, _utils.bool
        ] = xp.zeros(shape, dtype=xp.bool, device=device)
        cond_0_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1_2_3_4: ~(cond_0_1_2_3_4),
            cond_0_0_1_2_3_4_5_6_7_8_9_10,
            ...,
            shape=shape,
            cond_0_1_2_3_4=cond_0_1_2_3_4,
        )
        if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10):
            e = _utils._apply_where_with_out(
                xp,
                cond_0_0_1_2_3_4_5_6_7_8_9_10,
                lambda shape, e: (
                    (e) + (xp.full(shape, 1, dtype=xp.int32, device=device))
                ),
                e,
                ...,
                shape=shape,
                e=e,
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
        t_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m_0: xp.astype(
                _utils.count_trailing_zeros_uint64(xp, m_0), xp.int32
            ),
            t_0,
            ...,
            shape=shape,
            m_0=m_0,
        )
        m_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m_0, t_0: (m_0) >> (xp.astype(t_0, xp.uint64)),
            m_0,
            ...,
            shape=shape,
            m_0=m_0,
            t_0=t_0,
        )
        e = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e, t_0: (e) + (t_0),
            e,
            ...,
            shape=shape,
            e=e,
            t_0=t_0,
        )
        cond_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y: _utils._cast_bool(
                xp, (y) < (xp.full(shape, 0.0, dtype=xp.float32, device=device))
            ),
            cond_0_1_2_3_4_5,
            ...,
            shape=shape,
            y=y,
        )
        if xp.any(cond_0_1_2_3_4_5):
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, m_0: _utils._cast_bool(
                    xp, (m_0) != (xp.full(shape, 1, dtype=xp.uint64, device=device))
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                ...,
                shape=shape,
                m_0=m_0,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8_9_10_11 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11,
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
            t_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, e: xp.astype(
                    _utils.count_trailing_zeros_uint32(xp, xp.astype(e, xp.uint32)),
                    xp.int32,
                ),
                t_0,
                ...,
                shape=shape,
                e=e,
            )
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, f, t_0: _utils._cast_bool(xp, (-(f)) > (t_0)),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                ...,
                shape=shape,
                f=f,
                t_0=t_0,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12,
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
            ez_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, e: _utils._cast_bool(
                    xp, (e) >= (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
                ...,
                shape=shape,
                e=e,
            )
            cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13: (
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13
                ),
                cond_0_1_0_1_2,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13=cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
            )
            if xp.any(cond_0_1_0_1_2):
                ez_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2,
                    lambda shape, f, e, n: xp.astype(
                        (
                            xp.astype(
                                xp.where(
                                    _utils._cast_bool(
                                        xp,
                                        (f)
                                        >= (
                                            xp.full(
                                                shape, 0, dtype=xp.int32, device=device
                                            )
                                        ),
                                    ),
                                    -((e) << (f)),
                                    -((e) >> (-(f))),
                                ),
                                xp.uint32,
                            )
                        )
                        * (n),
                        xp.int32,
                    ),
                    ez_0,
                    ...,
                    shape=shape,
                    f=f,
                    e=e,
                    n=n,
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
            cond_0_1_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13: (
                    ~(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13)
                ),
                cond_0_1_0_1_2_3,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13=cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13,
            )
            if xp.any(cond_0_1_0_1_2_3):
                ez_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3,
                    lambda shape, f, e, n: xp.astype(
                        (
                            xp.astype(
                                xp.where(
                                    _utils._cast_bool(
                                        xp,
                                        (f)
                                        >= (
                                            xp.full(
                                                shape, 0, dtype=xp.int32, device=device
                                            )
                                        ),
                                    ),
                                    (-(e)) << (f),
                                    (-(e)) >> (-(f)),
                                ),
                                xp.uint32,
                            )
                        )
                        * (n),
                        xp.int32,
                    ),
                    ez_0,
                    ...,
                    shape=shape,
                    f=f,
                    e=e,
                    n=n,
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
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5,
                lambda shape, ez_0: xp.astype(
                    (
                        _utils._cast_bool(
                            xp,
                            (xp.full(shape, -149, dtype=xp.int32, device=device))
                            <= (ez_0),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (ez_0)
                            < (xp.full(shape, 128, dtype=xp.int32, device=device)),
                        )
                    ),
                    xp.int32,
                ),
                out,
                ...,
                shape=shape,
                ez_0=ez_0,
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
        break_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
            shape, dtype=xp.bool, device=device
        )
        break_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            break_0,
            ...,
            shape=shape,
        )
        cond_nobreak_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_nobreak_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_nobreak_0,
            ...,
            shape=shape,
        )
        while True:
            if xp.any(cond_nobreak_0):
                impure_0_1: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                impure_0_1 = _utils._apply_where_else(
                    xp,
                    cond_nobreak_0,
                    lambda f: f - 1,
                    lambda f: f,
                    ...,
                    f=(f := _utils._assign_pre_increment(xp, f, cond_nobreak_0)),
                )
                cond_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, impure_0_1: _utils._cast_bool(
                        xp,
                        (impure_0_1)
                        == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                    impure_0_1=impure_0_1,
                )
                if xp.any(cond_0_1_2_3_4_5_6):
                    break_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        break_0,
                        ...,
                        shape=shape,
                    )
                    if xp.all(break_0):
                        break

                    cond_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4_5_6,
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
                cond_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, e: _utils._cast_bool(
                        xp,
                        ((e) & (xp.full(shape, 1, dtype=xp.int32, device=device)))
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                    e=e,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7,
                        lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                        out,
                        ...,
                        shape=shape,
                    )
                    break_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        break_0,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4_5_6_7,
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
                e = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, e: (
                        (e) // (xp.full(shape, 2, dtype=xp.int32, device=device))
                    ),
                    e,
                    ...,
                    shape=shape,
                    e=e,
                )
                dm: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                dm = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, m_0: xp.astype(m_0, xp.float64),
                    dm,
                    ...,
                    shape=shape,
                    m_0=m_0,
                )
                s: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                s = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, dm: _utils.round_ties_away_from_zero_float64(
                        xp, xp.sqrt(dm)
                    ),
                    s,
                    ...,
                    shape=shape,
                    dm=dm,
                )
                cond_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, s, dm: _utils._cast_bool(xp, ((s) * (s)) != (dm)),
                    cond_0_1_2_3_4_5_6_7_8,
                    ...,
                    shape=shape,
                    s=s,
                    dm=dm,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8,
                        lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                        out,
                        ...,
                        shape=shape,
                    )
                    break_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        break_0,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4_5_6_7_8,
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
                m_0 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0,
                    lambda shape, s: xp.astype(s, xp.uint64),
                    m_0,
                    ...,
                    shape=shape,
                    s=s,
                )

            if xp.all(break_0):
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
        cond_0_1_2_3_4_5_6_7_8_9: _utils.ShapedArray[Shape, Device, _utils.bool] = (
            xp.zeros(shape, dtype=xp.bool, device=device)
        )
        cond_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m_0: _utils._cast_bool(
                xp, (m_0) > (xp.full(shape, 1, dtype=xp.uint64, device=device))
            ),
            cond_0_1_2_3_4_5_6_7_8_9,
            ...,
            shape=shape,
            m_0=m_0,
        )
        if xp.any(cond_0_1_2_3_4_5_6_7_8_9):
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape, n: _utils._cast_bool(
                    xp, (xp.full(shape, 15, dtype=xp.uint32, device=device)) < (n)
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                ...,
                shape=shape,
                n=n,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                    lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14 = (
                    _utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14,
                        ...,
                        shape=shape,
                    )
                )

            cond_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape, m_0, n: _utils._cast_bool(
                    xp,
                    (m_0)
                    > (
                        _utils._index_array(
                            xp,
                            _utils.Constant.eval(xp, device, clut_0),
                            xp.astype(n, xp.uint64),
                        )
                    ),
                ),
                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                ...,
                shape=shape,
                m_0=m_0,
                n=n,
            )
            if xp.any(cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                    lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15 = (
                    _utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_0_1_2_3_4_5_6_7_8_9_10_11_12_13_14_15,
                        ...,
                        shape=shape,
                    )
                )

            cond_0_1_2_3_4_5_6_7_8_9 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4_5_6_7_8_9,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4_5_6_7_8_9,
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
        my_0: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        my_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, m_0: xp.astype(m_0, xp.uint32),
            my_0,
            ...,
            shape=shape,
            m_0=m_0,
        )
        n0: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        n0 = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, n: n, n0, ..., shape=shape, n=n
        )
        break_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.ones(
            shape, dtype=xp.bool, device=device
        )
        break_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
            break_0_1,
            ...,
            shape=shape,
        )
        cond_nobreak_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_nobreak_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
            cond_nobreak_0_1,
            ...,
            shape=shape,
        )
        while True:
            if xp.any(cond_nobreak_0_1):
                impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.uint32] = (
                    xp.zeros(shape, dtype=xp.uint32, device=device)
                )
                impure_0_1_2 = _utils._apply_where_else(
                    xp,
                    cond_nobreak_0_1,
                    lambda n0: n0 + 1,
                    lambda n0: n0,
                    ...,
                    n0=(n0 := _utils._assign_pre_decrement(xp, n0, cond_nobreak_0_1)),
                )
                cond_0_1_2_3_4_5_6_7_8_9_10: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, impure_0_1_2: _utils._cast_bool(
                        xp,
                        (impure_0_1_2)
                        <= (xp.full(shape, 1, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_2_3_4_5_6_7_8_9_10,
                    ...,
                    shape=shape,
                    impure_0_1_2=impure_0_1_2,
                )
                if xp.any(cond_0_1_2_3_4_5_6_7_8_9_10):
                    break_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        break_0_1,
                        ...,
                        shape=shape,
                    )
                    if xp.all(break_0_1):
                        break

                    cond_0_1_2_3_4_5_6_7_8_9_10 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_3_4_5_6_7_8_9_10,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_3_4_5_6_7_8_9_10,
                        ...,
                        shape=shape,
                    )

                cond_nobreak_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, break_0_1: ~(break_0_1),
                    cond_nobreak_0_1,
                    ...,
                    shape=shape,
                    break_0_1=break_0_1,
                )
                my_0 = _utils._apply_where_with_out(
                    xp,
                    cond_nobreak_0_1,
                    lambda shape, my_0, m_0: xp.astype(
                        (xp.astype(my_0, xp.uint64)) * (m_0), xp.uint32
                    ),
                    my_0,
                    ...,
                    shape=shape,
                    my_0=my_0,
                    m_0=m_0,
                )

            if xp.all(break_0_1):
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
        t_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, my_0: (
                (xp.full(shape, 32, dtype=xp.int32, device=device))
                - (xp.astype(_utils.count_leading_zeros_uint32(xp, my_0), xp.int32))
            ),
            t_0,
            ...,
            shape=shape,
            my_0=my_0,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, e, n, t_0: xp.astype(
                (
                    _utils._cast_bool(
                        xp,
                        (xp.full(shape, -149, dtype=xp.int32, device=device))
                        <= ((e) * (xp.astype(n, xp.int32))),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (((e) * (xp.astype(n, xp.int32))) + (t_0))
                        <= (xp.full(shape, 128, dtype=xp.int32, device=device)),
                    )
                ),
                xp.int32,
            ),
            out,
            ...,
            shape=shape,
            e=e,
            n=n,
            t_0=t_0,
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


def exp2_2[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    h: _utils.ShapedArray[Shape, Device, _utils.float64],
    l: _utils.ShapedArray[Shape, Device, _utils.float64],
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
    y: _utils.ShapedArray[Shape, Device, _utils.float32],
    exact: _utils.ShapedArray[Shape, Device, _utils.int32],
    flag: _utils.floating_exception,
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    h = _utils._copy_array(xp, h)
    l = _utils._copy_array(xp, l)
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    exact = _utils._copy_array(xp, exact)
    out: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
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
            lambda shape, y: _utils._cast_bool(
                xp, (y) == (xp.full(shape, 1.0, dtype=xp.float32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            y=y,
        )
        if xp.any(cond):
            _utils._apply_where_unit_with_out(
                xp,
                cond,
                lambda shape, flag: set_flag(xp, shape, device, flag),
                ...,
                shape=shape,
                flag=flag,
            )
            res: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            res = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x: (
                    (xp.full(shape, 1.0, dtype=xp.float32, device=device)) + (x)
                ),
                res,
                ...,
                shape=shape,
                x=x,
            )
            out = _utils._apply_where_with_out(
                xp, cond, lambda shape, res: res, out, ..., shape=shape, res=res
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
        k: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        k = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, h: xp.round(h), k, ..., shape=shape, h=h
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, k, h: (
                (
                    _utils._cast_bool(
                        xp,
                        (k) == (xp.full(shape, 0.0, dtype=xp.float64, device=device)),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (xp.abs(h))
                        <= (
                            xp.full(
                                shape,
                                4.299566335638736e-8,
                                dtype=xp.float64,
                                device=device,
                            )
                        ),
                    )
                )
            ),
            cond_0,
            ...,
            shape=shape,
            k=k,
            h=h,
        )
        if xp.any(cond_0):
            out = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, h: xp.astype(
                    (xp.full(shape, 1.0, dtype=xp.float64, device=device))
                    + ((h) * (xp.full(shape, 0.5, dtype=xp.float64, device=device))),
                    xp.float32,
                ),
                out,
                ...,
                shape=shape,
                h=h,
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
        r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        r = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, k: (h) - (k),
            r,
            ...,
            shape=shape,
            h=h,
            k=k,
        )
        s_h: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        s_h = [h]
        t_l: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        t_l = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, s_h, t_l, r, l: fast_two_sum(
                xp, shape, device, s_h, t_l, r, l
            ),
            ...,
            shape=shape,
            s_h=s_h,
            t_l=t_l,
            r=r,
            l=l,
        )
        h = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, s_h: s_h[0], h, ..., shape=shape, s_h=s_h
        )
        l = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, t_l: t_l[0], l, ..., shape=shape, t_l=t_l
        )
        v: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        v = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h: (
                (xp.full(shape, 3.015625, dtype=xp.float64, device=device)) + (h)
            ),
            v,
            ...,
            shape=shape,
            h=h,
        )
        i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        i = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v: xp.astype(
                (
                    (_utils._view_float64_as_uint64(xp, v))
                    >> (xp.full(shape, 46, dtype=xp.uint64, device=device))
                )
                - (xp.full(shape, 65552, dtype=xp.uint64, device=device)),
                xp.int32,
            ),
            i,
            ...,
            shape=shape,
            v=v,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, i: (
                (h)
                - (
                    _utils._index_array(
                        xp,
                        _utils.Constant.eval(xp, device, clut),
                        (xp.full(shape, 156, dtype=xp.uint64, device=device))
                        + (xp.astype(i, xp.uint64)),
                    )
                )
            ),
            h,
            ...,
            shape=shape,
            h=h,
            i=i,
        )
        s_h_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        s_h_0 = [h]
        t_l_0: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        t_l_0 = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, s_h_0, t_l_0, h, l: fast_two_sum(
                xp, shape, device, s_h_0, t_l_0, h, l
            ),
            ...,
            shape=shape,
            s_h_0=s_h_0,
            t_l_0=t_l_0,
            h=h,
            l=l,
        )
        h = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, s_h_0: s_h_0[0],
            h,
            ...,
            shape=shape,
            s_h_0=s_h_0,
        )
        l = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t_l_0: t_l_0[0],
            l,
            ...,
            shape=shape,
            t_l_0=t_l_0,
        )
        qh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ql: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        qh_qh: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        qh_qh = [qh]
        ql_ql: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        ql_ql = [ql]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, qh_qh, ql_ql, h, l: q2(xp, shape, device, qh_qh, ql_ql, h, l),
            ...,
            shape=shape,
            qh_qh=qh_qh,
            ql_ql=ql_ql,
            h=h,
            l=l,
        )
        qh = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, qh_qh: qh_qh[0],
            qh,
            ...,
            shape=shape,
            qh_qh=qh_qh,
        )
        ql = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ql_ql: ql_ql[0],
            ql,
            ...,
            shape=shape,
            ql_ql=ql_ql,
        )
        hi_qh: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        hi_qh = [qh]
        lo_ql: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_ql = [ql]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_qh, lo_ql, i, qh, ql: d_mul(
                xp,
                shape,
                device,
                hi_qh,
                lo_ql,
                _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 189, dtype=xp.uint64, device=device))
                    + (
                        (xp.astype(i, xp.uint64))
                        * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                    ),
                ),
                _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (
                        (xp.full(shape, 189, dtype=xp.uint64, device=device))
                        + (
                            (xp.astype(i, xp.uint64))
                            * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                        )
                    )
                    + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
                ),
                qh,
                ql,
            ),
            ...,
            shape=shape,
            hi_qh=hi_qh,
            lo_ql=lo_ql,
            i=i,
            qh=qh,
            ql=ql,
        )
        qh = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_qh: hi_qh[0],
            qh,
            ...,
            shape=shape,
            hi_qh=hi_qh,
        )
        ql = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, lo_ql: lo_ql[0],
            ql,
            ...,
            shape=shape,
            lo_ql=lo_ql,
        )
        s_qh: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        s_qh = [qh]
        t_ql: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        t_ql = [ql]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, s_qh, t_ql, qh, ql: fast_two_sum(
                xp, shape, device, s_qh, t_ql, qh, ql
            ),
            ...,
            shape=shape,
            s_qh=s_qh,
            t_ql=t_ql,
            qh=qh,
            ql=ql,
        )
        qh = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, s_qh: s_qh[0],
            qh,
            ...,
            shape=shape,
            s_qh=s_qh,
        )
        ql = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t_ql: t_ql[0],
            ql,
            ...,
            shape=shape,
            t_ql=t_ql,
        )
        w: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        w = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, qh: qh, w, ..., shape=shape, qh=qh
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, w: _utils._cast_bool(
                xp,
                (
                    (
                        (_utils._view_float64_as_uint64(xp, w))
                        + (xp.full(shape, 1, dtype=xp.uint64, device=device))
                    )
                    & (xp.full(shape, 268435455, dtype=xp.uint64, device=device))
                )
                <= (xp.full(shape, 2, dtype=xp.uint64, device=device)),
            ),
            cond_0_1,
            ...,
            shape=shape,
            w=w,
        )
        if xp.any(cond_0_1):
            small: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            small = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, k, i, h: xp.astype(
                    (
                        (
                            _utils._cast_bool(
                                xp,
                                (k)
                                == (
                                    xp.full(shape, 0.0, dtype=xp.float64, device=device)
                                ),
                            )
                        )
                        & (
                            _utils._cast_bool(
                                xp,
                                (i)
                                == (xp.full(shape, 16, dtype=xp.int32, device=device)),
                            )
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (xp.abs(h))
                            <= (
                                xp.full(
                                    shape,
                                    3.814697265625e-6,
                                    dtype=xp.float64,
                                    device=device,
                                )
                            ),
                        )
                    ),
                    xp.int32,
                ),
                small,
                ...,
                shape=shape,
                k=k,
                i=i,
                h=h,
            )
            err: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            err = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, small: _utils._index_array(
                    xp,
                    _utils.Constant.eval(xp, device, clut),
                    (xp.full(shape, 255, dtype=xp.uint64, device=device))
                    + (xp.astype(small, xp.uint64)),
                ),
                err,
                ...,
                shape=shape,
                small=small,
            )
            v = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, qh, ql, err: (qh) + ((ql) - (err)),
                v,
                ...,
                shape=shape,
                qh=qh,
                ql=ql,
                err=err,
            )
            v = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, v, k: _utils._view_uint64_as_float64(
                    xp,
                    (_utils._view_float64_as_uint64(xp, v))
                    + (
                        xp.astype(
                            (xp.astype(k, xp.int64))
                            * (
                                xp.full(
                                    shape,
                                    4503599627370496,
                                    dtype=xp.int64,
                                    device=device,
                                )
                            ),
                            xp.uint64,
                        )
                    ),
                ),
                v,
                ...,
                shape=shape,
                v=v,
                k=k,
            )
            w = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, qh, ql, err: (qh) + ((ql) + (err)),
                w,
                ...,
                shape=shape,
                qh=qh,
                ql=ql,
                err=err,
            )
            w = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, w, k: _utils._view_uint64_as_float64(
                    xp,
                    (_utils._view_float64_as_uint64(xp, w))
                    + (
                        xp.astype(
                            (xp.astype(k, xp.int64))
                            * (
                                xp.full(
                                    shape,
                                    4503599627370496,
                                    dtype=xp.int64,
                                    device=device,
                                )
                            ),
                            xp.uint64,
                        )
                    ),
                ),
                w,
                ...,
                shape=shape,
                w=w,
                k=k,
            )
            left: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            right: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, exact: _utils._cast_bool(
                    xp, (exact) != (xp.full(shape, 0, dtype=xp.int32, device=device))
                ),
                cond_0_0,
                ...,
                shape=shape,
                exact=exact,
            )
            if xp.any(cond_0_0):
                vtz: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                vtz = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, v: xp.astype(
                        _utils.count_trailing_zeros_uint64(
                            xp, _utils._view_float64_as_uint64(xp, v)
                        ),
                        xp.int32,
                    ),
                    vtz,
                    ...,
                    shape=shape,
                    v=v,
                )
                wtz: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                wtz = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, w: xp.astype(
                        _utils.count_trailing_zeros_uint64(
                            xp, _utils._view_float64_as_uint64(xp, w)
                        ),
                        xp.int32,
                    ),
                    wtz,
                    ...,
                    shape=shape,
                    w=w,
                )
                _utils._apply_where_unit_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, flag: set_flag(xp, shape, device, flag),
                    ...,
                    shape=shape,
                    flag=flag,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, vtz, wtz, v, w: xp.astype(
                        xp.where(_utils._cast_bool(xp, (vtz) >= (wtz)), v, w),
                        xp.float32,
                    ),
                    out,
                    ...,
                    shape=shape,
                    vtz=vtz,
                    wtz=wtz,
                    v=v,
                    w=w,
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

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
                ...,
                shape=shape,
                r_return=r_return,
            )
            left = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, v: xp.astype(v, xp.float32),
                left,
                ...,
                shape=shape,
                v=v,
            )
            right = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, w: xp.astype(w, xp.float32),
                right,
                ...,
                shape=shape,
                w=w,
            )
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, left, right: _utils._cast_bool(xp, (left) != (right)),
                cond_0_0_1,
                ...,
                shape=shape,
                left=left,
                right=right,
            )
            if xp.any(cond_0_0_1):
                print(
                    "Rounding test of accurate path failed for compound(%a,%a)\n"
                    % (xp.astype(x, xp.float64), xp.astype(y, xp.float64)),
                    end="",
                )
                print("Please report the above to core-math@inria.fr\n", end="")
                raise RuntimeError()

            cond_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1,
                lambda shape, r_return: ~(r_return),
                cond_0_1,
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
        v = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, qh, ql: (qh) + (ql),
            v,
            ...,
            shape=shape,
            qh=qh,
            ql=ql,
        )
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, w, v, qh, ql: (
                (
                    (
                        _utils._cast_bool(
                            xp,
                            (
                                (_utils._view_float64_as_uint64(xp, w))
                                << (xp.full(shape, 36, dtype=xp.uint64, device=device))
                            )
                            == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                        )
                    )
                    & (_utils._cast_bool(xp, (v) == (qh)))
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (ql) != (xp.full(shape, 0.0, dtype=xp.float64, device=device)),
                    )
                )
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            w=w,
            v=v,
            qh=qh,
            ql=ql,
        )
        if xp.any(cond_0_1_2):
            v = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, v, ql: _utils._view_uint64_as_float64(
                    xp,
                    (_utils._view_float64_as_uint64(xp, v))
                    + (
                        xp.astype(
                            xp.where(
                                _utils._cast_bool(
                                    xp,
                                    (ql)
                                    > (
                                        xp.full(
                                            shape, 0.0, dtype=xp.float64, device=device
                                        )
                                    ),
                                ),
                                xp.full(shape, 1, dtype=xp.int32, device=device),
                                xp.full(shape, -1, dtype=xp.int32, device=device),
                            ),
                            xp.uint64,
                        )
                    ),
                ),
                v,
                ...,
                shape=shape,
                v=v,
                ql=ql,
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
        v = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v, k: _utils._view_uint64_as_float64(
                xp,
                (_utils._view_float64_as_uint64(xp, v))
                + (
                    xp.astype(
                        (xp.astype(k, xp.int64))
                        * (
                            xp.full(
                                shape, 4503599627370496, dtype=xp.int64, device=device
                            )
                        ),
                        xp.uint64,
                    )
                ),
            ),
            v,
            ...,
            shape=shape,
            v=v,
            k=k,
        )
        res_0: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        res_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v: xp.astype(v, xp.float32),
            res_0,
            ...,
            shape=shape,
            v=v,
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


def log2p1_accurate[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    h: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    l: list[_utils.ShapedArray[Shape, Device, _utils.float64]],
    x: _utils.ShapedArray[Shape, Device, _utils.float64],
) -> None:
    x = _utils._copy_array(xp, x)
    cond: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond = _utils._cast_bool(
        xp, (xp.full(shape, 1.0, dtype=xp.float64, device=device)) >= (x)
    )
    cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0 = cond
    if xp.any(cond_0):
        cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = _utils._apply_where_with_out(
            xp,
            cond_0,
            lambda shape, x: _utils._cast_bool(
                xp,
                (xp.abs(x))
                >= (
                    xp.full(
                        shape, 1.1102230246251565e-16, dtype=xp.float64, device=device
                    )
                ),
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
            _utils._apply_where_unit_with_out(
                xp,
                cond_0_1,
                lambda shape, h, l, x: fast_two_sum(
                    xp,
                    shape,
                    device,
                    h,
                    l,
                    xp.full(shape, 1.0, dtype=xp.float64, device=device),
                    x,
                ),
                ...,
                shape=shape,
                h=h,
                l=l,
                x=x,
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
            h[0] = _utils._apply_where_with_out(
                xp,
                cond_0_1_0,
                lambda shape: xp.full(shape, 1.0, dtype=xp.float64, device=device),
                h[0],
                ...,
                shape=shape,
            )
            l[0] = _utils._apply_where_with_out(
                xp, cond_0_1_0, lambda shape, x: x, l[0], ..., shape=shape, x=x
            )

    cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
        shape, dtype=xp.bool, device=device
    )
    cond_0_0_1 = ~(cond)
    if xp.any(cond_0_0_1):
        _utils._apply_where_unit_with_out(
            xp,
            cond_0_0_1,
            lambda shape, h, l, x: fast_two_sum(
                xp,
                shape,
                device,
                h,
                l,
                x,
                xp.full(shape, 1.0, dtype=xp.float64, device=device),
            ),
            ...,
            shape=shape,
            h=h,
            l=l,
            x=x,
        )

    v: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    v = h[0]
    m: _utils.ShapedArray[Shape, Device, _utils.uint64] = xp.zeros(
        shape, dtype=xp.uint64, device=device
    )
    m = (_utils._view_float64_as_uint64(xp, v)) & (
        xp.full(shape, 4503599627370495, dtype=xp.uint64, device=device)
    )
    e: _utils.ShapedArray[Shape, Device, _utils.int64] = xp.zeros(
        shape, dtype=xp.int64, device=device
    )
    e = xp.astype(
        (
            (
                (_utils._view_float64_as_uint64(xp, v))
                >> (xp.full(shape, 52, dtype=xp.uint64, device=device))
            )
            - (xp.full(shape, 1023, dtype=xp.uint64, device=device))
        )
        + (
            xp.astype(
                _utils._cast_bool(
                    xp,
                    (m)
                    >= (
                        xp.full(shape, 1865452045155277, dtype=xp.uint64, device=device)
                    ),
                ),
                xp.uint64,
            )
        ),
        xp.int64,
    )
    h[0] = (h[0]) * (
        _utils._index_array(
            xp,
            _utils.Constant.eval(xp, device, clut),
            (xp.full(shape, 257, dtype=xp.uint64, device=device))
            + (
                xp.astype(
                    (e) + (xp.full(shape, 29, dtype=xp.int64, device=device)), xp.uint64
                )
            ),
        )
    )
    l[0] = (l[0]) * (
        _utils._index_array(
            xp,
            _utils.Constant.eval(xp, device, clut),
            (xp.full(shape, 257, dtype=xp.uint64, device=device))
            + (
                xp.astype(
                    (e) + (xp.full(shape, 29, dtype=xp.int64, device=device)), xp.uint64
                )
            ),
        )
    )
    v = (xp.full(shape, 2.0, dtype=xp.float64, device=device)) + (h[0])
    i: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
        shape, dtype=xp.int32, device=device
    )
    i = xp.astype(
        (
            (_utils._view_float64_as_uint64(xp, v))
            >> (xp.full(shape, 45, dtype=xp.uint64, device=device))
        )
        - (xp.full(shape, 131117, dtype=xp.uint64, device=device)),
        xp.int32,
    )
    r: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    r = _utils._index_array(
        xp,
        _utils.Constant.eval(xp, device, clut),
        (xp.full(shape, 18, dtype=xp.uint64, device=device))
        + (xp.astype(i, xp.uint64)),
    )
    zh: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    zh = _utils.mul_add_float64(
        xp, r, h[0], xp.full(shape, -1.0, dtype=xp.float64, device=device)
    )
    zl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    zl = (r) * (l[0])
    s_zh: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    s_zh = [zh]
    t_zl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    t_zl = [zl]
    fast_two_sum(xp, shape, device, s_zh, t_zl, zh, zl)
    zh = s_zh[0]
    zl = t_zl[0]
    ph: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    pl: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    h_ph: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    h_ph = [ph]
    l_pl: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    l_pl = [pl]
    p2(xp, shape, device, h_ph, l_pl, zh, zl)
    ph = h_ph[0]
    pl = l_pl[0]
    fast_two_sum(
        xp,
        shape,
        device,
        h,
        l,
        xp.astype(e, xp.float64),
        _utils._index_array(
            xp,
            _utils.Constant.eval(xp, device, clut),
            (xp.full(shape, 64, dtype=xp.uint64, device=device))
            + (
                (xp.astype(i, xp.uint64))
                * (xp.full(shape, 2, dtype=xp.uint64, device=device))
            ),
        ),
    )
    l[0] = (l[0]) + (
        _utils._index_array(
            xp,
            _utils.Constant.eval(xp, device, clut),
            (
                (xp.full(shape, 64, dtype=xp.uint64, device=device))
                + (
                    (xp.astype(i, xp.uint64))
                    * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                )
            )
            + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
        )
    )
    t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    t_t: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
    t_t = [t]
    fast_two_sum(xp, shape, device, h, t_t, h[0], ph)
    t = t_t[0]
    l[0] = (l[0]) + ((t) + (pl))


def accurate_path[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
    y: _utils.ShapedArray[Shape, Device, _utils.float32],
    exact: _utils.ShapedArray[Shape, Device, _utils.int32],
    flag: _utils.floating_exception,
) -> _utils.ShapedArray[Shape, Device, _utils.float64]:
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    exact = _utils._copy_array(xp, exact)
    out: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
        shape, dtype=xp.float64, device=device
    )
    ax: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ax = x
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
            lambda shape, x, ax: (
                (
                    _utils._cast_bool(
                        xp,
                        (x)
                        >= (
                            xp.full(
                                shape, 1.2089258e24, dtype=xp.float32, device=device
                            )
                        ),
                    )
                )
                & (
                    _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float32_as_uint32(xp, ax))
                            & (xp.full(shape, 8388607, dtype=xp.uint32, device=device))
                        )
                        == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond,
            ...,
            shape=shape,
            x=x,
            ax=ax,
        )
        if xp.any(cond):
            e: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            e = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ax: xp.astype(
                    (
                        (_utils._view_float32_as_uint32(xp, ax))
                        >> (xp.full(shape, 23, dtype=xp.uint32, device=device))
                    )
                    - (xp.full(shape, 127, dtype=xp.uint32, device=device)),
                    xp.int32,
                ),
                e,
                ...,
                shape=shape,
                ax=ax,
            )
            f: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                shape, dtype=xp.int32, device=device
            )
            f = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, e, y: xp.astype(
                    (xp.astype(e, xp.float32)) * (y), xp.int32
                ),
                f,
                ...,
                shape=shape,
                e=e,
                y=y,
            )
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, f, e, y: (
                    (
                        (
                            _utils._cast_bool(
                                xp,
                                (xp.astype(f, xp.float64))
                                == (
                                    (xp.astype(e, xp.float64))
                                    * (xp.astype(y, xp.float64))
                                ),
                            )
                        )
                        & (
                            _utils._cast_bool(
                                xp,
                                (xp.full(shape, -149, dtype=xp.int32, device=device))
                                <= (f),
                            )
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (f) <= (xp.full(shape, 127, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0,
                ...,
                shape=shape,
                f=f,
                e=e,
                y=y,
            )
            if xp.any(cond_0):
                ret: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                    shape, dtype=xp.float64, device=device
                )
                ret = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, f: _utils._view_uint64_as_float64(
                        xp,
                        (
                            xp.astype(
                                (f)
                                + (xp.full(shape, 1023, dtype=xp.int32, device=device)),
                                xp.uint64,
                            )
                        )
                        << (xp.full(shape, 52, dtype=xp.uint64, device=device)),
                    ),
                    ret,
                    ...,
                    shape=shape,
                    f=f,
                )
                retf: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                retf = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, ret, y: xp.astype(
                        (ret)
                        * (
                            xp.where(
                                _utils._cast_bool(
                                    xp,
                                    (y)
                                    > (
                                        xp.full(
                                            shape, 0.0, dtype=xp.float32, device=device
                                        )
                                    ),
                                ),
                                xp.full(
                                    shape,
                                    1.0000000149011612,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                                xp.full(
                                    shape,
                                    0.9999999850988388,
                                    dtype=xp.float64,
                                    device=device,
                                ),
                            )
                        ),
                        xp.float32,
                    ),
                    retf,
                    ...,
                    shape=shape,
                    ret=ret,
                    y=y,
                )
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, retf: xp.astype(retf, xp.float64),
                    out,
                    ...,
                    shape=shape,
                    retf=retf,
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
        h_h: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        h_h = [h]
        l_l: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        l_l = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, h_h, l_l, x: log2p1_accurate(
                xp, shape, device, h_h, l_l, xp.astype(x, xp.float64)
            ),
            ...,
            shape=shape,
            h_h=h_h,
            l_l=l_l,
            x=x,
        )
        h = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, h_h: h_h[0], h, ..., shape=shape, h_h=h_h
        )
        l = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, l_l: l_l[0], l, ..., shape=shape, l_l=l_l
        )
        hi_h: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        hi_h = [h]
        lo_l: list[_utils.ShapedArray[Shape, Device, _utils.float64]]
        lo_l = [l]
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, hi_h, lo_l, y, h, l: s_mul(
                xp, shape, device, hi_h, lo_l, xp.astype(y, xp.float64), h, l
            ),
            ...,
            shape=shape,
            hi_h=hi_h,
            lo_l=lo_l,
            y=y,
            h=h,
            l=l,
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
        impure: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        impure = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, h, l, x, y, exact, flag: exp2_2(
                xp, shape, device, h, l, x, y, exact, flag
            ),
            impure,
            ...,
            shape=shape,
            h=h,
            l=l,
            x=x,
            y=y,
            exact=exact,
            flag=flag,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure: xp.astype(impure, xp.float64),
            out,
            ...,
            shape=shape,
            impure=impure,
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


def as_compoundf_special[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
    y: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    out: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    nx: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    nx = x
    ny: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ny = y
    ax: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ax = (_utils._view_float32_as_uint32(xp, nx)) << (
        xp.full(shape, 1, dtype=xp.uint32, device=device)
    )
    ay: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    ay = (_utils._view_float32_as_uint32(xp, ny)) << (
        xp.full(shape, 1, dtype=xp.uint32, device=device)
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
            lambda shape, ax, ay: (
                (
                    _utils._cast_bool(
                        xp, (ax) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                    )
                )
                | (
                    _utils._cast_bool(
                        xp, (ay) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                    )
                )
            ),
            cond,
            ...,
            shape=shape,
            ax=ax,
            ay=ay,
        )
        if xp.any(cond):
            cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ax: _utils._cast_bool(
                    xp, (ax) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                ),
                cond_0,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0):
                impure: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                    shape, dtype=xp.float32, device=device
                )
                impure_0: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                impure_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, y: is_signalingf(xp, shape, device, y),
                    impure_0,
                    ...,
                    shape=shape,
                    y=y,
                )
                cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, impure_0: _utils._cast_bool(
                        xp,
                        (impure_0)
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1,
                    ...,
                    shape=shape,
                    impure_0=impure_0,
                )
                cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, cond_0_1: cond_0_1,
                    cond_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1=cond_0_1,
                )
                if xp.any(cond_0_1_2):
                    impure = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2,
                        lambda shape, x, y: (x) + (y),
                        impure,
                        ...,
                        shape=shape,
                        x=x,
                        y=y,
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
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape, cond_0_1: ~(cond_0_1),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    cond_0_1=cond_0_1,
                )
                if xp.any(cond_0_1_2_0):
                    impure = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, 1.0, dtype=xp.float32, device=device
                        ),
                        impure,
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
                    lambda shape, impure: impure,
                    out,
                    ...,
                    shape=shape,
                    impure=impure,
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
            cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, ay: _utils._cast_bool(
                    xp, (ay) == (xp.full(shape, 0, dtype=xp.uint32, device=device))
                ),
                cond_0_0,
                ...,
                shape=shape,
                ay=ay,
            )
            if xp.any(cond_0_0):
                impure_0_1: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                impure_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, x: is_signalingf(xp, shape, device, x),
                    impure_0_1,
                    ...,
                    shape=shape,
                    x=x,
                )
                cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, impure_0_1: _utils._cast_bool(
                        xp,
                        (impure_0_1)
                        != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                    ),
                    cond_0_1_0,
                    ...,
                    shape=shape,
                    impure_0_1=impure_0_1,
                )
                if xp.any(cond_0_1_0):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape, x, y: (x) + (y),
                        out,
                        ...,
                        shape=shape,
                        x=x,
                        y=y,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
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
                    lambda shape, x: _utils._cast_bool(
                        xp,
                        (x) < (xp.full(shape, -1.0, dtype=xp.float32, device=device)),
                    ),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    x=x,
                )
                cond_0_1_2_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, cond_0_1_0_1: cond_0_1_0_1,
                    cond_0_1_2_0_1,
                    ...,
                    shape=shape,
                    cond_0_1_0_1=cond_0_1_0_1,
                )
                if xp.any(cond_0_1_2_0_1):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1,
                        lambda shape: xp.full(
                            shape, float("nan"), dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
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

                cond_0_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_2_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape, cond_0_1_0_1: ~(cond_0_1_0_1),
                    cond_0_1_2_0_1_2,
                    ...,
                    shape=shape,
                    cond_0_1_0_1=cond_0_1_0_1,
                )
                if xp.any(cond_0_1_2_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, 1.0, dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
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

                    cond_0_1_2_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_2_0_1_2,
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
        cond_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ay: _utils._cast_bool(
                xp, (ay) >= (xp.full(shape, 4278190080, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            ay=ay,
        )
        if xp.any(cond_0_1_2_3):
            cond_0_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax) > (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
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
                    lambda shape, x, y: (x) + (y),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                    y=y,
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

            cond_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, ay: _utils._cast_bool(
                    xp,
                    (ay)
                    == (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                ay=ay,
            )
            if xp.any(cond_0_0_1_2):
                cond_0_1_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, nx: _utils._cast_bool(
                        xp,
                        (_utils._view_float32_as_uint32(xp, nx))
                        > (xp.full(shape, 3212836864, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_0_1_2,
                    ...,
                    shape=shape,
                    nx=nx,
                )
                if xp.any(cond_0_1_0_1_2):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda shape: xp.full(
                            shape, float("nan"), dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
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
                sy: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
                    shape, dtype=xp.int32, device=device
                )
                sy = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, ny: xp.astype(
                        (_utils._view_float32_as_uint32(xp, ny))
                        >> (xp.full(shape, 31, dtype=xp.uint32, device=device)),
                        xp.int32,
                    ),
                    sy,
                    ...,
                    shape=shape,
                    ny=ny,
                )
                cond_0_1_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, nx: _utils._cast_bool(
                        xp,
                        (_utils._view_float32_as_uint32(xp, nx))
                        == (xp.full(shape, 3212836864, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_0_1_2_3,
                    ...,
                    shape=shape,
                    nx=nx,
                )
                if xp.any(cond_0_1_0_1_2_3):
                    cond_0_1_2_0_1_2_3: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda shape, sy: _utils._cast_bool(
                            xp,
                            (sy) == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_2_0_1_2_3,
                        ...,
                        shape=shape,
                        sy=sy,
                    )
                    cond_0_1_2_3_0: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda shape, cond_0_1_2_0_1_2_3: cond_0_1_2_0_1_2_3,
                        cond_0_1_2_3_0,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_1_2_3=cond_0_1_2_0_1_2_3,
                    )
                    if xp.any(cond_0_1_2_3_0):
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0,
                            lambda shape: xp.full(
                                shape, 0.0, dtype=xp.float32, device=device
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

                    cond_0_1_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_0_1_2_3,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                        xp.zeros(shape, dtype=xp.bool, device=device)
                    )
                    cond_0_1_2_3_0_1 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3,
                        lambda shape, cond_0_1_2_0_1_2_3: ~(cond_0_1_2_0_1_2_3),
                        cond_0_1_2_3_0_1,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_1_2_3=cond_0_1_2_0_1_2_3,
                    )
                    if xp.any(cond_0_1_2_3_0_1):
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1,
                            lambda shape, y: -(y),
                            out,
                            ...,
                            shape=shape,
                            y=y,
                        )
                        r_return = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_0_1 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3_0_1,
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

                cond_0_0_1_2 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, r_return: ~(r_return),
                    cond_0_0_1_2,
                    ...,
                    shape=shape,
                    r_return=r_return,
                )
                cond_0_1_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, x: _utils._cast_bool(
                        xp, (x) < (xp.full(shape, 0.0, dtype=xp.float32, device=device))
                    ),
                    cond_0_1_0_1_2_3_4,
                    ...,
                    shape=shape,
                    x=x,
                )
                if xp.any(cond_0_1_0_1_2_3_4):
                    cond_0_1_2_0_1_2_3_4: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_0_1_2_3_4 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4,
                        lambda shape, sy: _utils._cast_bool(
                            xp,
                            (sy) == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_2_0_1_2_3_4,
                        ...,
                        shape=shape,
                        sy=sy,
                    )
                    cond_0_1_2_3_0_1_2: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_0_1_2 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4,
                        lambda shape, cond_0_1_2_0_1_2_3_4: cond_0_1_2_0_1_2_3_4,
                        cond_0_1_2_3_0_1_2,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_1_2_3_4=cond_0_1_2_0_1_2_3_4,
                    )
                    if xp.any(cond_0_1_2_3_0_1_2):
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2,
                            lambda shape: xp.full(
                                shape, 0.0, dtype=xp.float32, device=device
                            ),
                            out,
                            ...,
                            shape=shape,
                        )
                        r_return = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_0_1_2 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3_0_1_2,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_0_1_2_3_4,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0_1_2_3: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_0_1_2_3 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4,
                        lambda shape, cond_0_1_2_0_1_2_3_4: ~(cond_0_1_2_0_1_2_3_4),
                        cond_0_1_2_3_0_1_2_3,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_1_2_3_4=cond_0_1_2_0_1_2_3_4,
                    )
                    if xp.any(cond_0_1_2_3_0_1_2_3):
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3,
                            lambda shape, y: -(y),
                            out,
                            ...,
                            shape=shape,
                            y=y,
                        )
                        r_return = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_0_1_2_3 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3_0_1_2_3,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_0_1_2_3_4 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_0_1_2_3_4,
                        ...,
                        shape=shape,
                        r_return=r_return,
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
                cond_0_1_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                    xp.zeros(shape, dtype=xp.bool, device=device)
                )
                cond_0_1_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape, x: _utils._cast_bool(
                        xp, (x) > (xp.full(shape, 0.0, dtype=xp.float32, device=device))
                    ),
                    cond_0_1_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                    x=x,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5):
                    cond_0_1_2_0_1_2_3_4_5: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_0_1_2_3_4_5 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5,
                        lambda shape, sy: _utils._cast_bool(
                            xp,
                            (sy) != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        ),
                        cond_0_1_2_0_1_2_3_4_5,
                        ...,
                        shape=shape,
                        sy=sy,
                    )
                    cond_0_1_2_3_0_1_2_3_4: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_0_1_2_3_4 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5,
                        lambda shape, cond_0_1_2_0_1_2_3_4_5: cond_0_1_2_0_1_2_3_4_5,
                        cond_0_1_2_3_0_1_2_3_4,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_1_2_3_4_5=cond_0_1_2_0_1_2_3_4_5,
                    )
                    if xp.any(cond_0_1_2_3_0_1_2_3_4):
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4,
                            lambda shape: xp.full(
                                shape, 0.0, dtype=xp.float32, device=device
                            ),
                            out,
                            ...,
                            shape=shape,
                        )
                        r_return = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_0_1_2_3_4 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3_0_1_2_3_4,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_0_1_2_3_4_5 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_0_1_2_3_4_5,
                        ...,
                        shape=shape,
                        r_return=r_return,
                    )
                    cond_0_1_2_3_0_1_2_3_4_5: _utils.ShapedArray[
                        Shape, Device, _utils.bool
                    ] = xp.zeros(shape, dtype=xp.bool, device=device)
                    cond_0_1_2_3_0_1_2_3_4_5 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5,
                        lambda shape, cond_0_1_2_0_1_2_3_4_5: ~(cond_0_1_2_0_1_2_3_4_5),
                        cond_0_1_2_3_0_1_2_3_4_5,
                        ...,
                        shape=shape,
                        cond_0_1_2_0_1_2_3_4_5=cond_0_1_2_0_1_2_3_4_5,
                    )
                    if xp.any(cond_0_1_2_3_0_1_2_3_4_5):
                        out = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5,
                            lambda shape, y: y,
                            out,
                            ...,
                            shape=shape,
                            y=y,
                        )
                        r_return = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5,
                            lambda shape: xp.full(
                                shape, True, dtype=xp.bool, device=device
                            ),
                            r_return,
                            ...,
                            shape=shape,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_1_2_3_0_1_2_3_4_5 = _utils._apply_where_with_out(
                            xp,
                            cond_0_1_2_3_0_1_2_3_4_5,
                            lambda shape: xp.full(
                                shape, False, dtype=xp.bool, device=device
                            ),
                            cond_0_1_2_3_0_1_2_3_4_5,
                            ...,
                            shape=shape,
                        )

                    cond_0_1_0_1_2_3_4_5 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5,
                        lambda shape, r_return: ~(r_return),
                        cond_0_1_0_1_2_3_4_5,
                        ...,
                        shape=shape,
                        r_return=r_return,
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
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(shape, 1.0, dtype=xp.float32, device=device),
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

            cond_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape, x, y: (x) + (y),
                out,
                ...,
                shape=shape,
                x=x,
                y=y,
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
        cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, nx: _utils._cast_bool(
                xp,
                (_utils._view_float32_as_uint32(xp, nx))
                >= (xp.full(shape, 2139095040, dtype=xp.uint32, device=device)),
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            nx=nx,
        )
        if xp.any(cond_0_1_2_3_4):
            cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax)
                    == (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_0_1_2_3):
                cond_0_1_0_1_2_3_4_5_6: _utils.ShapedArray[
                    Shape, Device, _utils.bool
                ] = xp.zeros(shape, dtype=xp.bool, device=device)
                cond_0_1_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape, nx: _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float32_as_uint32(xp, nx))
                            >> (xp.full(shape, 31, dtype=xp.uint32, device=device))
                        )
                        != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                    ),
                    cond_0_1_0_1_2_3_4_5_6,
                    ...,
                    shape=shape,
                    nx=nx,
                )
                if xp.any(cond_0_1_0_1_2_3_4_5_6):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda shape: xp.full(
                            shape, float("nan"), dtype=xp.float32, device=device
                        ),
                        out,
                        ...,
                        shape=shape,
                    )
                    r_return = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda shape: xp.full(
                            shape, True, dtype=xp.bool, device=device
                        ),
                        r_return,
                        ...,
                        shape=shape,
                    )
                    if xp.all(r_return):
                        return out

                    cond_0_1_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_0_1_2_3_4_5_6,
                        lambda shape: xp.full(
                            shape, False, dtype=xp.bool, device=device
                        ),
                        cond_0_1_0_1_2_3_4_5_6,
                        ...,
                        shape=shape,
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
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape, ny, x: xp.where(
                        _utils._cast_bool(
                            xp,
                            (
                                (_utils._view_float32_as_uint32(xp, ny))
                                >> (xp.full(shape, 31, dtype=xp.uint32, device=device))
                            )
                            != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                        ),
                        (xp.full(shape, 1.0, dtype=xp.float32, device=device)) / (x),
                        x,
                    ),
                    out,
                    ...,
                    shape=shape,
                    ny=ny,
                    x=x,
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

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, ax: _utils._cast_bool(
                    xp,
                    (ax) > (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4,
                ...,
                shape=shape,
                ax=ax,
            )
            if xp.any(cond_0_0_1_2_3_4):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape, x, y: (x) + (y),
                    out,
                    ...,
                    shape=shape,
                    x=x,
                    y=y,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, nx: _utils._cast_bool(
                    xp,
                    (_utils._view_float32_as_uint32(xp, nx))
                    > (xp.full(shape, 3212836864, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5,
                ...,
                shape=shape,
                nx=nx,
            )
            if xp.any(cond_0_0_1_2_3_4_5):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape: xp.full(
                        shape, float("nan"), dtype=xp.float32, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_0_1_2_3_4_5 = _utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3_4_5,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_0_1_2_3_4_5,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3_4_5_6: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_0_1_2_3_4_5_6 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, ny: _utils._cast_bool(
                    xp,
                    (
                        (_utils._view_float32_as_uint32(xp, ny))
                        >> (xp.full(shape, 31, dtype=xp.uint32, device=device))
                    )
                    != (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3_4_5_6,
                ...,
                shape=shape,
                ny=ny,
            )
            cond_0_1_0_1_2_3_4_5_6_7: _utils.ShapedArray[Shape, Device, _utils.bool] = (
                xp.zeros(shape, dtype=xp.bool, device=device)
            )
            cond_0_1_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, cond_0_0_1_2_3_4_5_6: cond_0_0_1_2_3_4_5_6,
                cond_0_1_0_1_2_3_4_5_6_7,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5_6=cond_0_0_1_2_3_4_5_6,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape: xp.full(
                        shape, float("inf"), dtype=xp.float32, device=device
                    ),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3_4_5_6_7 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2_3_4_5_6_7,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1_2_3_4_5_6_7_8: _utils.ShapedArray[
                Shape, Device, _utils.bool
            ] = xp.zeros(shape, dtype=xp.bool, device=device)
            cond_0_1_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, cond_0_0_1_2_3_4_5_6: ~(cond_0_0_1_2_3_4_5_6),
                cond_0_1_0_1_2_3_4_5_6_7_8,
                ...,
                shape=shape,
                cond_0_0_1_2_3_4_5_6=cond_0_0_1_2_3_4_5_6,
            )
            if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape: xp.full(shape, 0.0, dtype=xp.float32, device=device),
                    out,
                    ...,
                    shape=shape,
                )
                r_return = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape: xp.full(shape, True, dtype=xp.bool, device=device),
                    r_return,
                    ...,
                    shape=shape,
                )
                if xp.all(r_return):
                    return out

                cond_0_1_0_1_2_3_4_5_6_7_8 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    lambda shape: xp.full(shape, False, dtype=xp.bool, device=device),
                    cond_0_1_0_1_2_3_4_5_6_7_8,
                    ...,
                    shape=shape,
                )

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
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
            lambda shape: xp.full(shape, 0.0, dtype=xp.float32, device=device),
            out,
            ...,
            shape=shape,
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


def compound[Shape: tuple[int, ...], Device: _utils.Device](
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
    y: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    """Correctly-rounded compound function for binary32 values."""
    xp = _utils.array_namespace(x, y)
    (
        x,
        y,
    ) = xp.broadcast_arrays(x, y)
    shape = x.shape
    device = x.device
    out = compound_impl(xp, shape, device, x, y)
    return out


def compound_impl[Shape: tuple[int, ...], Device: _utils.Device](
    xp: _utils.ArrayNamespace[_utils.ShapedArray, _utils.DType, Device],
    shape: Shape,
    device: Device,
    x: _utils.ShapedArray[Shape, Device, _utils.float32],
    y: _utils.ShapedArray[Shape, Device, _utils.float32],
) -> _utils.ShapedArray[Shape, Device, _utils.float32]:
    x = _utils._copy_array(xp, x)
    y = _utils._copy_array(xp, y)
    out: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    nx: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    nx = x
    ny: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    ny = y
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
            lambda shape, nx: _utils._cast_bool(
                xp,
                (_utils._view_float32_as_uint32(xp, nx))
                >= (xp.full(shape, 3212836864, dtype=xp.uint32, device=device)),
            ),
            cond,
            ...,
            shape=shape,
            nx=nx,
        )
        if xp.any(cond):
            impure: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            impure = _utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, x, y: as_compoundf_special(xp, shape, device, x, y),
                impure,
                ...,
                shape=shape,
                x=x,
                y=y,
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
        ax: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        ax = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, nx: (
                (_utils._view_float32_as_uint32(xp, nx))
                << (xp.full(shape, 1, dtype=xp.uint32, device=device))
            ),
            ax,
            ...,
            shape=shape,
            nx=nx,
        )
        ay: _utils.ShapedArray[Shape, Device, _utils.uint32] = xp.zeros(
            shape, dtype=xp.uint32, device=device
        )
        ay = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ny: (
                (_utils._view_float32_as_uint32(xp, ny))
                << (xp.full(shape, 1, dtype=xp.uint32, device=device))
            ),
            ay,
            ...,
            shape=shape,
            ny=ny,
        )
        cond_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax, ay: (
                (
                    (
                        (
                            _utils._cast_bool(
                                xp,
                                (ax)
                                == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                            )
                        )
                        | (
                            _utils._cast_bool(
                                xp,
                                (ax)
                                >= (
                                    xp.full(
                                        shape,
                                        4278190080,
                                        dtype=xp.uint32,
                                        device=device,
                                    )
                                ),
                            )
                        )
                    )
                    | (
                        _utils._cast_bool(
                            xp,
                            (ay) == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                        )
                    )
                )
                | (
                    _utils._cast_bool(
                        xp,
                        (ay)
                        >= (xp.full(shape, 4278190080, dtype=xp.uint32, device=device)),
                    )
                )
            ),
            cond_0,
            ...,
            shape=shape,
            ax=ax,
            ay=ay,
        )
        if xp.any(cond_0):
            impure_0: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            impure_0 = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, x, y: as_compoundf_special(xp, shape, device, x, y),
                impure_0,
                ...,
                shape=shape,
                x=x,
                y=y,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0,
                lambda shape, impure_0: impure_0,
                out,
                ...,
                shape=shape,
                impure_0=impure_0,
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
        xd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        xd = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x: xp.astype(x, xp.float64),
            xd,
            ...,
            shape=shape,
            x=x,
        )
        yd: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        yd = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, y: xp.astype(y, xp.float64),
            yd,
            ...,
            shape=shape,
            y=y,
        )
        tx: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        tx = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, xd: xd, tx, ..., shape=shape, xd=xd
        )
        ty: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        ty = _utils._apply_where_with_out(
            xp, cond_noreturn, lambda shape, yd: yd, ty, ..., shape=shape, yd=yd
        )
        flag: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = xp.zeros(
            shape, dtype=xp.uint8, device=device
        )
        impure_0_1: _utils.ShapedArray[Shape, Device, _utils.floating_exception] = (
            xp.zeros(shape, dtype=xp.uint8, device=device)
        )
        impure_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: get_flag(xp, shape, device),
            impure_0_1,
            ...,
            shape=shape,
        )
        flag = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1: impure_0_1,
            flag,
            ...,
            shape=shape,
            impure_0_1=impure_0_1,
        )
        l: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        cond_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, ax: _utils._cast_bool(
                xp, (ax) < (xp.full(shape, 1644167168, dtype=xp.uint32, device=device))
            ),
            cond_0_1,
            ...,
            shape=shape,
            ax=ax,
        )
        cond_0_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, cond_0_1: cond_0_1,
            cond_0_0,
            ...,
            shape=shape,
            cond_0_1=cond_0_1,
        )
        if xp.any(cond_0_0):
            t: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            t = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, xd: (
                    (xd)
                    - (
                        ((xd) * (xd))
                        * (xp.full(shape, 0.5, dtype=xp.float64, device=device))
                    )
                ),
                t,
                ...,
                shape=shape,
                xd=xd,
            )
            l = _utils._apply_where_with_out(
                xp,
                cond_0_0,
                lambda shape, t: (
                    (
                        xp.full(
                            shape, 1.4426950408889634, dtype=xp.float64, device=device
                        )
                    )
                    * (t)
                ),
                l,
                ...,
                shape=shape,
                t=t,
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
            lambda shape, cond_0_1: ~(cond_0_1),
            cond_0_0_1,
            ...,
            shape=shape,
            cond_0_1=cond_0_1,
        )
        if xp.any(cond_0_0_1):
            impure_0_1_2: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
                shape, dtype=xp.float64, device=device
            )
            impure_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, tx: _log2p1(xp, shape, device, tx),
                impure_0_1_2,
                ...,
                shape=shape,
                tx=tx,
            )
            l = _utils._apply_where_with_out(
                xp,
                cond_0_0_1,
                lambda shape, impure_0_1_2: impure_0_1_2,
                l,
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
        t_0: _utils.ShapedArray[Shape, Device, _utils.float64] = xp.zeros(
            shape, dtype=xp.float64, device=device
        )
        t_0 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, l, ty: (l) * (ty),
            t_0,
            ...,
            shape=shape,
            l=l,
            ty=ty,
        )
        cond_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t_0: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float64_as_uint64(xp, t_0))
                    << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                )
                >= (
                    xp.full(shape, 9277415232383221760, dtype=xp.uint64, device=device)
                ),
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            t_0=t_0,
        )
        if xp.any(cond_0_1_2):
            cond_0_0_1_2: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, t_0: _utils._cast_bool(
                    xp,
                    (_utils._view_float64_as_uint64(xp, t_0))
                    >= (
                        xp.full(
                            shape, 13862853709232340992, dtype=xp.uint64, device=device
                        )
                    ),
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                t_0=t_0,
            )
            cond_0_1_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, cond_0_0_1_2: cond_0_0_1_2,
                cond_0_1_0,
                ...,
                shape=shape,
                cond_0_0_1_2=cond_0_0_1_2,
            )
            if xp.any(cond_0_1_0):
                out = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0,
                    lambda shape: xp.full(shape, 0.0, dtype=xp.float32, device=device),
                    out,
                    ...,
                    shape=shape,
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

            cond_0_1_2 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_1_0_1: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_1_0_1 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, cond_0_0_1_2: ~(cond_0_0_1_2),
                cond_0_1_0_1,
                ...,
                shape=shape,
                cond_0_0_1_2=cond_0_0_1_2,
            )
            if xp.any(cond_0_1_0_1):
                cond_0_1_2_0: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                    shape, dtype=xp.bool, device=device
                )
                cond_0_1_2_0 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, t_0: _utils._cast_bool(
                        xp,
                        (
                            (_utils._view_float64_as_uint64(xp, t_0))
                            >> (xp.full(shape, 63, dtype=xp.uint64, device=device))
                        )
                        == (xp.full(shape, 0, dtype=xp.uint64, device=device)),
                    ),
                    cond_0_1_2_0,
                    ...,
                    shape=shape,
                    t_0=t_0,
                )
                if xp.any(cond_0_1_2_0):
                    out = _utils._apply_where_with_out(
                        xp,
                        cond_0_1_2_0,
                        lambda shape: xp.full(
                            shape, float("inf"), dtype=xp.float32, device=device
                        ),
                        out,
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

                cond_0_1_0_1 = _utils._apply_where_with_out(
                    xp,
                    cond_0_1_0_1,
                    lambda shape, r_return: ~(r_return),
                    cond_0_1_0_1,
                    ...,
                    shape=shape,
                    r_return=r_return,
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
            lambda shape, t_0: _utils._cast_bool(
                xp,
                (
                    (_utils._view_float64_as_uint64(xp, t_0))
                    << (xp.full(shape, 1, dtype=xp.uint64, device=device))
                )
                <= (
                    xp.full(shape, 8993172298867517874, dtype=xp.uint64, device=device)
                ),
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            t_0=t_0,
        )
        if xp.any(cond_0_1_2_3):
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(shape, 1.0, dtype=xp.float32, device=device),
                out,
                ...,
                shape=shape,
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
        midpoint: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        midpoint = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape: xp.full(shape, 0, dtype=xp.int32, device=device),
            midpoint,
            ...,
            shape=shape,
        )
        exact: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        impure_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        midpoint_midpoint: list[_utils.ShapedArray[Shape, Device, _utils.int32]]
        midpoint_midpoint = [midpoint]
        impure_0_1_2_3 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x, y, midpoint_midpoint: is_exact_or_midpoint(
                xp, shape, device, x, y, midpoint_midpoint
            ),
            impure_0_1_2_3,
            ...,
            shape=shape,
            x=x,
            y=y,
            midpoint_midpoint=midpoint_midpoint,
        )
        midpoint = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, midpoint_midpoint: midpoint_midpoint[0],
            midpoint,
            ...,
            shape=shape,
            midpoint_midpoint=midpoint_midpoint,
        )
        exact = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2_3: impure_0_1_2_3,
            exact,
            ...,
            shape=shape,
            impure_0_1_2_3=impure_0_1_2_3,
        )
        res: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        impure_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        impure_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, t_0: exp2_1(xp, shape, device, t_0),
            impure_0_1_2_3_4,
            ...,
            shape=shape,
            t_0=t_0,
        )
        res = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2_3_4: impure_0_1_2_3_4,
            res,
            ...,
            shape=shape,
            impure_0_1_2_3_4=impure_0_1_2_3_4,
        )
        cond_0_1_2_3_4: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3_4 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, res: _utils._cast_bool(
                xp, (res) != (xp.full(shape, -1.0, dtype=xp.float32, device=device))
            ),
            cond_0_1_2_3_4,
            ...,
            shape=shape,
            res=res,
        )
        if xp.any(cond_0_1_2_3_4):
            cond_0_0_1_2_3: _utils.ShapedArray[Shape, Device, _utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, exact, midpoint: (
                    (
                        _utils._cast_bool(
                            xp,
                            (exact)
                            != (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        )
                    )
                    & (
                        _utils._cast_bool(
                            xp,
                            (midpoint)
                            == (xp.full(shape, 0, dtype=xp.int32, device=device)),
                        )
                    )
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                exact=exact,
                midpoint=midpoint,
            )
            if xp.any(cond_0_0_1_2_3):
                _utils._apply_where_unit_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape, flag: set_flag(xp, shape, device, flag),
                    ...,
                    shape=shape,
                    flag=flag,
                )

            cond_0_1_2_3_4 = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2_3_4,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = _utils._apply_where_with_out(
                xp,
                cond_0_1_2_3_4,
                lambda shape, res: res,
                out,
                ...,
                shape=shape,
                res=res,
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
        _utils._apply_where_unit_with_out(
            xp,
            cond_noreturn,
            lambda shape, flag: set_flag(xp, shape, device, flag),
            ...,
            shape=shape,
            flag=flag,
        )
        impure_0_1_2_3_4_5: _utils.ShapedArray[Shape, Device, _utils.float64] = (
            xp.zeros(shape, dtype=xp.float64, device=device)
        )
        impure_0_1_2_3_4_5 = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, x, y, exact, flag: accurate_path(
                xp, shape, device, x, y, exact, flag
            ),
            impure_0_1_2_3_4_5,
            ...,
            shape=shape,
            x=x,
            y=y,
            exact=exact,
            flag=flag,
        )
        out = _utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0_1_2_3_4_5: xp.astype(impure_0_1_2_3_4_5, xp.float32),
            out,
            ...,
            shape=shape,
            impure_0_1_2_3_4_5=impure_0_1_2_3_4_5,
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
