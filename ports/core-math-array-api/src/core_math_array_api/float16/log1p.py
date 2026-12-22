# Correctly-rounded biased logarithm function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/log1p/log1pf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing

from .. import utils

R: typing.Final[
    utils.Constant[
        utils.ShapedArray[
            tuple[typing.Literal[224], typing.Literal[2]], utils.Device, utils.float32
        ]
    ]
] = utils.Constant(
    lambda xp, device: xp.stack(
        [
            xp.stack(
                [
                    xp.full((), 1928.375, dtype=xp.float32, device=device),
                    xp.full((), -7.5644326, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1725.375, dtype=xp.float32, device=device),
                    xp.full((), -7.4531994, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1561, dtype=xp.float32, device=device),
                    xp.full((), -7.3530817, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1425.125, dtype=xp.float32, device=device),
                    xp.full((), -7.2620144, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1311.125, dtype=xp.float32, device=device),
                    xp.full((), -7.1786404, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1214, dtype=xp.float32, device=device),
                    xp.full((), -7.1016755, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1130.25, dtype=xp.float32, device=device),
                    xp.full((), -7.030194, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1057.25, dtype=xp.float32, device=device),
                    xp.full((), -6.963426, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 964.1875, dtype=xp.float32, device=device),
                    xp.full((), -6.8712854, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 862.6875, dtype=xp.float32, device=device),
                    xp.full((), -6.760052, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 780.5, dtype=xp.float32, device=device),
                    xp.full((), -6.6599345, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 712.5625, dtype=xp.float32, device=device),
                    xp.full((), -6.568867, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 655.5625, dtype=xp.float32, device=device),
                    xp.full((), -6.485493, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 607, dtype=xp.float32, device=device),
                    xp.full((), -6.4085283, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 565.125, dtype=xp.float32, device=device),
                    xp.full((), -6.3370466, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 528.625, dtype=xp.float32, device=device),
                    xp.full((), -6.270279, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 482.09375, dtype=xp.float32, device=device),
                    xp.full((), -6.1781383, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 431.34375, dtype=xp.float32, device=device),
                    xp.full((), -6.066905, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 390.25, dtype=xp.float32, device=device),
                    xp.full((), -5.9667873, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 356.28125, dtype=xp.float32, device=device),
                    xp.full((), -5.87572, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 327.78125, dtype=xp.float32, device=device),
                    xp.full((), -5.792346, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 303.5, dtype=xp.float32, device=device),
                    xp.full((), -5.715381, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 282.5625, dtype=xp.float32, device=device),
                    xp.full((), -5.6438994, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 264.3125, dtype=xp.float32, device=device),
                    xp.full((), -5.5771317, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 241.04688, dtype=xp.float32, device=device),
                    xp.full((), -5.484991, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 215.67188, dtype=xp.float32, device=device),
                    xp.full((), -5.373758, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 195.125, dtype=xp.float32, device=device),
                    xp.full((), -5.27364, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 178.14063, dtype=xp.float32, device=device),
                    xp.full((), -5.182573, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 163.89063, dtype=xp.float32, device=device),
                    xp.full((), -5.099199, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 151.75, dtype=xp.float32, device=device),
                    xp.full((), -5.022234, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 141.28125, dtype=xp.float32, device=device),
                    xp.full((), -4.9507523, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 132.15625, dtype=xp.float32, device=device),
                    xp.full((), -4.8839846, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 120.52344, dtype=xp.float32, device=device),
                    xp.full((), -4.791844, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 107.83594, dtype=xp.float32, device=device),
                    xp.full((), -4.6806107, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 97.5625, dtype=xp.float32, device=device),
                    xp.full((), -4.580493, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 89.07031, dtype=xp.float32, device=device),
                    xp.full((), -4.4894257, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 81.94531, dtype=xp.float32, device=device),
                    xp.full((), -4.4060516, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 75.875, dtype=xp.float32, device=device),
                    xp.full((), -4.329087, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 70.640625, dtype=xp.float32, device=device),
                    xp.full((), -4.257605, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 66.078125, dtype=xp.float32, device=device),
                    xp.full((), -4.1908374, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 60.26172, dtype=xp.float32, device=device),
                    xp.full((), -4.0986967, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 53.91797, dtype=xp.float32, device=device),
                    xp.full((), -3.9874637, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 48.78125, dtype=xp.float32, device=device),
                    xp.full((), -3.8873458, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 44.535156, dtype=xp.float32, device=device),
                    xp.full((), -3.7962787, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 40.972656, dtype=xp.float32, device=device),
                    xp.full((), -3.7129047, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 37.9375, dtype=xp.float32, device=device),
                    xp.full((), -3.6359398, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 35.320313, dtype=xp.float32, device=device),
                    xp.full((), -3.5644581, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 33.039063, dtype=xp.float32, device=device),
                    xp.full((), -3.4976904, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 30.13086, dtype=xp.float32, device=device),
                    xp.full((), -3.4055498, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 26.958984, dtype=xp.float32, device=device),
                    xp.full((), -3.2943165, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 24.390625, dtype=xp.float32, device=device),
                    xp.full((), -3.1941986, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 22.267578, dtype=xp.float32, device=device),
                    xp.full((), -3.1031315, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 20.486328, dtype=xp.float32, device=device),
                    xp.full((), -3.0197575, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 18.96875, dtype=xp.float32, device=device),
                    xp.full((), -2.9427927, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 17.660156, dtype=xp.float32, device=device),
                    xp.full((), -2.871311, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 16.519531, dtype=xp.float32, device=device),
                    xp.full((), -2.8045433, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 15.06543, dtype=xp.float32, device=device),
                    xp.full((), -2.7124026, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 13.479492, dtype=xp.float32, device=device),
                    xp.full((), -2.6011693, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 12.1953125, dtype=xp.float32, device=device),
                    xp.full((), -2.5010514, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 11.133789, dtype=xp.float32, device=device),
                    xp.full((), -2.4099844, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 10.243164, dtype=xp.float32, device=device),
                    xp.full((), -2.3266103, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 9.484375, dtype=xp.float32, device=device),
                    xp.full((), -2.2496455, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 8.830078, dtype=xp.float32, device=device),
                    xp.full((), -2.1781638, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 8.259766, dtype=xp.float32, device=device),
                    xp.full((), -2.111396, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 7.532715, dtype=xp.float32, device=device),
                    xp.full((), -2.0192554, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 6.739746, dtype=xp.float32, device=device),
                    xp.full((), -1.9080222, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 6.0976563, dtype=xp.float32, device=device),
                    xp.full((), -1.8079044, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 5.5668945, dtype=xp.float32, device=device),
                    xp.full((), -1.7168373, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 5.121582, dtype=xp.float32, device=device),
                    xp.full((), -1.6334633, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.7421875, dtype=xp.float32, device=device),
                    xp.full((), -1.5564984, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.415039, dtype=xp.float32, device=device),
                    xp.full((), -1.4850166, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.129883, dtype=xp.float32, device=device),
                    xp.full((), -1.418249, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.7663574, dtype=xp.float32, device=device),
                    xp.full((), -1.3261082, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.369873, dtype=xp.float32, device=device),
                    xp.full((), -1.214875, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.0488281, dtype=xp.float32, device=device),
                    xp.full((), -1.1147572, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.7834473, dtype=xp.float32, device=device),
                    xp.full((), -1.0236901, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.560791, dtype=xp.float32, device=device),
                    xp.full((), -0.9403162, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.3710938, dtype=xp.float32, device=device),
                    xp.full((), -0.86335135, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.2075195, dtype=xp.float32, device=device),
                    xp.full((), -0.79186946, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.0649414, dtype=xp.float32, device=device),
                    xp.full((), -0.7251018, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.8831787, dtype=xp.float32, device=device),
                    xp.full((), -0.6329611, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.6849365, dtype=xp.float32, device=device),
                    xp.full((), -0.52172786, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.5244141, dtype=xp.float32, device=device),
                    xp.full((), -0.4216101, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.3917236, dtype=xp.float32, device=device),
                    xp.full((), -0.33054298, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.2803955, dtype=xp.float32, device=device),
                    xp.full((), -0.24716902, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.1855469, dtype=xp.float32, device=device),
                    xp.full((), -0.17020416, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.1037598, dtype=xp.float32, device=device),
                    xp.full((), -0.09872232, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0324707, dtype=xp.float32, device=device),
                    xp.full((), -0.03195467, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.94158936, dtype=xp.float32, device=device),
                    xp.full((), 0.060186043, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.84246826, dtype=xp.float32, device=device),
                    xp.full((), 0.1714193, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.76220703, dtype=xp.float32, device=device),
                    xp.full((), 0.2715371, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6958618, dtype=xp.float32, device=device),
                    xp.full((), 0.3626042, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.64019775, dtype=xp.float32, device=device),
                    xp.full((), 0.44597816, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.59277344, dtype=xp.float32, device=device),
                    xp.full((), 0.522943, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5518799, dtype=xp.float32, device=device),
                    xp.full((), 0.5944249, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.51623535, dtype=xp.float32, device=device),
                    xp.full((), 0.66119254, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.47079468, dtype=xp.float32, device=device),
                    xp.full((), 0.7533332, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.42123413, dtype=xp.float32, device=device),
                    xp.full((), 0.8645665, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.38110352, dtype=xp.float32, device=device),
                    xp.full((), 0.96468425, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3479309, dtype=xp.float32, device=device),
                    xp.full((), 1.0557514, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.32009888, dtype=xp.float32, device=device),
                    xp.full((), 1.1391253, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.29638672, dtype=xp.float32, device=device),
                    xp.full((), 1.2160902, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.27593994, dtype=xp.float32, device=device),
                    xp.full((), 1.2875721, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.25811768, dtype=xp.float32, device=device),
                    xp.full((), 1.3543397, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.23539734, dtype=xp.float32, device=device),
                    xp.full((), 1.4464804, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.21061707, dtype=xp.float32, device=device),
                    xp.full((), 1.5577137, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.19055176, dtype=xp.float32, device=device),
                    xp.full((), 1.6578314, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.17396545, dtype=xp.float32, device=device),
                    xp.full((), 1.7488986, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.16004944, dtype=xp.float32, device=device),
                    xp.full((), 1.8322725, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.14819336, dtype=xp.float32, device=device),
                    xp.full((), 1.9092374, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.13796997, dtype=xp.float32, device=device),
                    xp.full((), 1.9807193, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.12905884, dtype=xp.float32, device=device),
                    xp.full((), 2.047487, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.11769867, dtype=xp.float32, device=device),
                    xp.full((), 2.1396277, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.10530853, dtype=xp.float32, device=device),
                    xp.full((), 2.250861, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.09527588, dtype=xp.float32, device=device),
                    xp.full((), 2.3509786, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.08698273, dtype=xp.float32, device=device),
                    xp.full((), 2.442046, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.08002472, dtype=xp.float32, device=device),
                    xp.full((), 2.5254197, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.07409668, dtype=xp.float32, device=device),
                    xp.full((), 2.6023846, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.068984985, dtype=xp.float32, device=device),
                    xp.full((), 2.6738665, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.06452942, dtype=xp.float32, device=device),
                    xp.full((), 2.7406342, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.058849335, dtype=xp.float32, device=device),
                    xp.full((), 2.8327749, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.052654266, dtype=xp.float32, device=device),
                    xp.full((), 2.944008, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.04763794, dtype=xp.float32, device=device),
                    xp.full((), 3.0441258, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.043491364, dtype=xp.float32, device=device),
                    xp.full((), 3.135193, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.04001236, dtype=xp.float32, device=device),
                    xp.full((), 3.218567, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.03704834, dtype=xp.float32, device=device),
                    xp.full((), 3.2955317, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.034492493, dtype=xp.float32, device=device),
                    xp.full((), 3.3670137, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.03226471, dtype=xp.float32, device=device),
                    xp.full((), 3.4337814, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.029424667, dtype=xp.float32, device=device),
                    xp.full((), 3.525922, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.026327133, dtype=xp.float32, device=device),
                    xp.full((), 3.6371553, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.02381897, dtype=xp.float32, device=device),
                    xp.full((), 3.737273, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.021745682, dtype=xp.float32, device=device),
                    xp.full((), 3.8283403, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.02000618, dtype=xp.float32, device=device),
                    xp.full((), 3.911714, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01852417, dtype=xp.float32, device=device),
                    xp.full((), 3.988679, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.017246246, dtype=xp.float32, device=device),
                    xp.full((), 4.060161, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.016132355, dtype=xp.float32, device=device),
                    xp.full((), 4.126929, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.014712334, dtype=xp.float32, device=device),
                    xp.full((), 4.2190695, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.013163567, dtype=xp.float32, device=device),
                    xp.full((), 4.3303027, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.011909485, dtype=xp.float32, device=device),
                    xp.full((), 4.4304204, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.010872841, dtype=xp.float32, device=device),
                    xp.full((), 4.5214877, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01000309, dtype=xp.float32, device=device),
                    xp.full((), 4.6048613, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.009262085, dtype=xp.float32, device=device),
                    xp.full((), 4.681826, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.008623123, dtype=xp.float32, device=device),
                    xp.full((), 4.7533083, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.008066177, dtype=xp.float32, device=device),
                    xp.full((), 4.820076, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.007356167, dtype=xp.float32, device=device),
                    xp.full((), 4.9122167, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0065817833, dtype=xp.float32, device=device),
                    xp.full((), 5.02345, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0059547424, dtype=xp.float32, device=device),
                    xp.full((), 5.1235676, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0054364204, dtype=xp.float32, device=device),
                    xp.full((), 5.214635, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.005001545, dtype=xp.float32, device=device),
                    xp.full((), 5.2980084, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0046310425, dtype=xp.float32, device=device),
                    xp.full((), 5.3749733, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0043115616, dtype=xp.float32, device=device),
                    xp.full((), 5.4464555, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0040330887, dtype=xp.float32, device=device),
                    xp.full((), 5.513223, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0036780834, dtype=xp.float32, device=device),
                    xp.full((), 5.605364, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0032908916, dtype=xp.float32, device=device),
                    xp.full((), 5.716597, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0029773712, dtype=xp.float32, device=device),
                    xp.full((), 5.816715, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0027182102, dtype=xp.float32, device=device),
                    xp.full((), 5.907782, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0025007725, dtype=xp.float32, device=device),
                    xp.full((), 5.9911556, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0023155212, dtype=xp.float32, device=device),
                    xp.full((), 6.0681205, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0021557808, dtype=xp.float32, device=device),
                    xp.full((), 6.1396027, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0020165443, dtype=xp.float32, device=device),
                    xp.full((), 6.2063704, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0018390417, dtype=xp.float32, device=device),
                    xp.full((), 6.298511, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0016454458, dtype=xp.float32, device=device),
                    xp.full((), 6.4097443, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0014886856, dtype=xp.float32, device=device),
                    xp.full((), 6.509862, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0013591051, dtype=xp.float32, device=device),
                    xp.full((), 6.6009293, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0012503862, dtype=xp.float32, device=device),
                    xp.full((), 6.684303, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0011577606, dtype=xp.float32, device=device),
                    xp.full((), 6.7612677, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0010778904, dtype=xp.float32, device=device),
                    xp.full((), 6.8327494, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0010082722, dtype=xp.float32, device=device),
                    xp.full((), 6.8995175, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00091952085, dtype=xp.float32, device=device),
                    xp.full((), 6.991658, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0008227229, dtype=xp.float32, device=device),
                    xp.full((), 7.1028914, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0007443428, dtype=xp.float32, device=device),
                    xp.full((), 7.203009, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00067955256, dtype=xp.float32, device=device),
                    xp.full((), 7.2940764, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0006251931, dtype=xp.float32, device=device),
                    xp.full((), 7.37745, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0005788803, dtype=xp.float32, device=device),
                    xp.full((), 7.454415, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0005389452, dtype=xp.float32, device=device),
                    xp.full((), 7.525897, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0005041361, dtype=xp.float32, device=device),
                    xp.full((), 7.5926647, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00045976043, dtype=xp.float32, device=device),
                    xp.full((), 7.6848054, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00041136146, dtype=xp.float32, device=device),
                    xp.full((), 7.7960386, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0003721714, dtype=xp.float32, device=device),
                    xp.full((), 7.8961563, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00033977628, dtype=xp.float32, device=device),
                    xp.full((), 7.9872236, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00031259656, dtype=xp.float32, device=device),
                    xp.full((), 8.070598, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00028944016, dtype=xp.float32, device=device),
                    xp.full((), 8.147562, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0002694726, dtype=xp.float32, device=device),
                    xp.full((), 8.219045, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00025206804, dtype=xp.float32, device=device),
                    xp.full((), 8.285812, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00022988021, dtype=xp.float32, device=device),
                    xp.full((), 8.377953, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00020568073, dtype=xp.float32, device=device),
                    xp.full((), 8.489186, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0001860857, dtype=xp.float32, device=device),
                    xp.full((), 8.589304, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00016988814, dtype=xp.float32, device=device),
                    xp.full((), 8.680371, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00015629828, dtype=xp.float32, device=device),
                    xp.full((), 8.763744, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00014472008, dtype=xp.float32, device=device),
                    xp.full((), 8.84071, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0001347363, dtype=xp.float32, device=device),
                    xp.full((), 8.912191, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00012603402, dtype=xp.float32, device=device),
                    xp.full((), 8.978959, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00011494011, dtype=xp.float32, device=device),
                    xp.full((), 9.0711, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000102840364, dtype=xp.float32, device=device),
                    xp.full((), 9.182333, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00009304285, dtype=xp.float32, device=device),
                    xp.full((), 9.282451, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00008494407, dtype=xp.float32, device=device),
                    xp.full((), 9.373518, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00007814914, dtype=xp.float32, device=device),
                    xp.full((), 9.456892, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00007236004, dtype=xp.float32, device=device),
                    xp.full((), 9.533856, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00006736815, dtype=xp.float32, device=device),
                    xp.full((), 9.605339, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00006301701, dtype=xp.float32, device=device),
                    xp.full((), 9.672107, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000057470053, dtype=xp.float32, device=device),
                    xp.full((), 9.764247, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000051420182, dtype=xp.float32, device=device),
                    xp.full((), 9.875481, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000046521425, dtype=xp.float32, device=device),
                    xp.full((), 9.975598, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000042472035, dtype=xp.float32, device=device),
                    xp.full((), 10.066665, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00003907457, dtype=xp.float32, device=device),
                    xp.full((), 10.150039, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00003618002, dtype=xp.float32, device=device),
                    xp.full((), 10.227004, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000033684075, dtype=xp.float32, device=device),
                    xp.full((), 10.298486, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000031508505, dtype=xp.float32, device=device),
                    xp.full((), 10.365253, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000028735027, dtype=xp.float32, device=device),
                    xp.full((), 10.457395, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000025710091, dtype=xp.float32, device=device),
                    xp.full((), 10.568627, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000023260713, dtype=xp.float32, device=device),
                    xp.full((), 10.668745, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000021236017, dtype=xp.float32, device=device),
                    xp.full((), 10.759812, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000019537285, dtype=xp.float32, device=device),
                    xp.full((), 10.843186, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00001809001, dtype=xp.float32, device=device),
                    xp.full((), 10.920151, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000016842037, dtype=xp.float32, device=device),
                    xp.full((), 10.991633, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000015754253, dtype=xp.float32, device=device),
                    xp.full((), 11.058401, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000014367513, dtype=xp.float32, device=device),
                    xp.full((), 11.150541, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0000128550455, dtype=xp.float32, device=device),
                    xp.full((), 11.261775, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000011630356, dtype=xp.float32, device=device),
                    xp.full((), 11.361893, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000010618009, dtype=xp.float32, device=device),
                    xp.full((), 11.45296, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0000097686425, dtype=xp.float32, device=device),
                    xp.full((), 11.536333, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000009045005, dtype=xp.float32, device=device),
                    xp.full((), 11.613298, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000008421019, dtype=xp.float32, device=device),
                    xp.full((), 11.68478, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000007877126, dtype=xp.float32, device=device),
                    xp.full((), 11.751548, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
)


def log1p_small[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    c3: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    c3 = utils.mul_add_float32(
        xp,
        x,
        xp.full((), -0.25, dtype=xp.float32, device=device),
        xp.full((), 0.33333334, dtype=xp.float32, device=device),
    )
    c2: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    c2 = utils.mul_add_float32(
        xp, x, c3, xp.full((), -0.5, dtype=xp.float32, device=device)
    )
    res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    res = utils.mul_add_float32(xp, x, (x) * (c2), x)
    if True:  # scope
        out = res
        return out

    return out


def log1p[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded biased logarithm function for binary16 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = log1p_impl(xp, device, x)
    return out


def log1p_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    x = xp.asarray(x, copy=True)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        (), dtype=utils._float16(xp), device=device
    )
    v: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        (), dtype=xp.float32, device=device
    )
    v = xp.astype(x, xp.float32)
    u: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    u = utils._view_float32_as_uint32(xp, v)
    au: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        (), dtype=xp.uint32, device=device
    )
    au = (u) & (xp.full((), 2147483647, dtype=xp.uint32, device=device))
    r_return: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    r_return = xp.full((), False, dtype=xp.bool, device=device)
    cond: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
        (), dtype=xp.bool, device=device
    )
    cond = xp.full((), True, dtype=xp.bool, device=device)
    if xp.any(cond):
        if True:  # scope
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda u: utils._cast_bool(
                    xp, (u) >= (xp.full((), 3212836864, dtype=xp.uint32, device=device))
                ),
                cond_0,
                ...,
                u=u,
            )
            if xp.any(cond_0):
                if True:  # scope
                    cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda u: utils._cast_bool(
                            xp,
                            (u)
                            == (
                                xp.full((), 3212836864, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1,
                        ...,
                        u=u,
                    )
                    if xp.any(cond_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1,
                                lambda: xp.full(
                                    (),
                                    float("-inf"),
                                    dtype=utils._float16(xp),
                                    device=device,
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1,
                                    ...,
                                )

                    cond_0 = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda cond_0, r_return: (cond_0) & (~(r_return)),
                        cond_0,
                        ...,
                        cond_0=cond_0,
                        r_return=r_return,
                    )

                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0,
                        lambda: xp.full(
                            (), float("nan"), dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0 = utils._apply_where_with_out(
                            xp,
                            cond_0,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0,
                            ...,
                        )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        if True:  # scope
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda au: utils._cast_bool(
                    xp,
                    ((au) >> (xp.full((), 23, dtype=xp.uint32, device=device)))
                    == (xp.full((), 255, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                au=au,
            )
            if xp.any(cond_0_0):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp, cond_0_0, lambda x: (x) + (x), out, ..., x=x
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0 = utils._apply_where_with_out(
                            xp,
                            cond_0_0,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0,
                            ...,
                        )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        if True:  # scope
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond,
                lambda au: utils._cast_bool(
                    xp, (au) < (xp.full((), 1023410176, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1,
                ...,
                au=au,
            )
            if xp.any(cond_0_0_1):
                res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                    (), dtype=xp.float32, device=device
                )
                if True:  # scope
                    tmp: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                        (), dtype=xp.float32, device=device
                    )
                    tmp = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda v: log1p_small(xp, device, v),
                        tmp,
                        ...,
                        v=v,
                    )
                    res = utils._apply_where_with_out(
                        xp, cond_0_0_1, lambda tmp: tmp, res, ..., tmp=tmp
                    )

                if True:  # scope
                    cond_0_1_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                        (), dtype=xp.bool, device=device
                    )
                    cond_0_1_0 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda u: utils._cast_bool(
                            xp,
                            (u)
                            == (
                                xp.full((), 3149897728, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0,
                        ...,
                        u=u,
                    )
                    if xp.any(cond_0_1_0):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0,
                                lambda: xp.full(
                                    (),
                                    -0.005863,
                                    dtype=utils._float16(xp),
                                    device=device,
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0,
                                    ...,
                                )

                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda cond_0_0_1, r_return: (cond_0_0_1) & (~(r_return)),
                        cond_0_0_1,
                        ...,
                        cond_0_0_1=cond_0_0_1,
                        r_return=r_return,
                    )

                if True:  # scope
                    cond_0_1_0_1: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda u: utils._cast_bool(
                            xp,
                            (u)
                            == (
                                xp.full((), 3170590720, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0_1,
                        ...,
                        u=u,
                    )
                    if xp.any(cond_0_1_0_1):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1,
                                lambda: xp.full(
                                    (),
                                    -0.03117,
                                    dtype=utils._float16(xp),
                                    device=device,
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1,
                                    ...,
                                )

                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda cond_0_0_1, r_return: (cond_0_0_1) & (~(r_return)),
                        cond_0_0_1,
                        ...,
                        cond_0_0_1=cond_0_0_1,
                        r_return=r_return,
                    )

                if True:  # scope
                    cond_0_1_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda u: utils._cast_bool(
                            xp,
                            (u)
                            == (
                                xp.full((), 1002463232, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0_1_2,
                        ...,
                        u=u,
                    )
                    if xp.any(cond_0_1_0_1_2):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2,
                                lambda: xp.full(
                                    (),
                                    0.005856,
                                    dtype=utils._float16(xp),
                                    device=device,
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1_2 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2,
                                    ...,
                                )

                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda cond_0_0_1, r_return: (cond_0_0_1) & (~(r_return)),
                        cond_0_0_1,
                        ...,
                        cond_0_0_1=cond_0_0_1,
                        r_return=r_return,
                    )

                if True:  # scope
                    cond_0_1_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda au: utils._cast_bool(
                            xp,
                            (au)
                            <= (xp.full((), 872415232, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1_2_3,
                        ...,
                        au=au,
                    )
                    if xp.any(cond_0_1_0_1_2_3):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda au, x: xp.astype(
                                    xp.where(
                                        utils._cast_bool(
                                            xp,
                                            (au)
                                            == (
                                                xp.full(
                                                    (),
                                                    0,
                                                    dtype=xp.uint32,
                                                    device=device,
                                                )
                                            ),
                                        ),
                                        xp.astype(x, xp.float32),
                                        (xp.astype(x, xp.float32))
                                        - (
                                            xp.full(
                                                (),
                                                0.00000000000002842171,
                                                dtype=xp.float32,
                                                device=device,
                                            )
                                        ),
                                    ),
                                    utils._float16(xp),
                                ),
                                out,
                                ...,
                                au=au,
                                x=x,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1_2_3 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2_3,
                                    ...,
                                )

                    cond_0_0_1 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda cond_0_0_1, r_return: (cond_0_0_1) & (~(r_return)),
                        cond_0_0_1,
                        ...,
                        cond_0_0_1=cond_0_0_1,
                        r_return=r_return,
                    )

                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda res: xp.astype(res, utils._float16(xp)),
                        out,
                        ...,
                        res=res,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0_1 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1,
                            ...,
                        )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1038909440, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1_2,
                ...,
                u=u,
            )
            if xp.any(cond_0_0_1_2):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2,
                        lambda: xp.full(
                            (), 0.1093, dtype=utils._float16(xp), device=device
                        ),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0_1_2 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2,
                            ...,
                        )

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda cond, r_return: (cond) & (~(r_return)),
                cond,
                ...,
                cond=cond,
                r_return=r_return,
            )

        v = utils._apply_where_with_out(
            xp,
            cond,
            lambda v: (v) + (xp.full((), 1, dtype=xp.float32, device=device)),
            v,
            ...,
            v=v,
        )
        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            (), dtype=xp.int32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond,
            lambda v: xp.astype(
                (utils._view_float32_as_uint32(xp, v))
                >> (xp.full((), 20, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            i,
            ...,
            v=v,
        )
        i = utils._apply_where_with_out(
            xp,
            cond,
            lambda i: (i) - (xp.full((), 928, dtype=xp.int32, device=device)),
            i,
            ...,
            i=i,
        )
        z: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            (), dtype=xp.float32, device=device
        )
        z = utils._apply_where_with_out(
            xp,
            cond,
            lambda i, v: utils.mul_add_float32(
                xp,
                utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp, utils.Constant.eval(xp, device, R), xp.astype(i, xp.uint64)
                    ),
                    0,
                ),
                v,
                xp.full((), -1, dtype=xp.float32, device=device),
            ),
            z,
            ...,
            i=i,
            v=v,
        )
        if True:  # scope
            tmp_0: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            tmp_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda i: utils._index_flat(
                    xp,
                    utils._index_flat(
                        xp, utils.Constant.eval(xp, device, R), xp.astype(i, xp.uint64)
                    ),
                    1,
                ),
                tmp_0,
                ...,
                i=i,
            )
            tmp_0_0: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                (), dtype=xp.float32, device=device
            )
            tmp_0_0 = utils._apply_where_with_out(
                xp, cond, lambda z: log1p_small(xp, device, z), tmp_0_0, ..., z=z
            )
            if True:  # scope
                out = utils._apply_where_with_out(
                    xp,
                    cond,
                    lambda tmp_0, tmp_0_0: xp.astype(
                        (tmp_0) + (tmp_0_0), utils._float16(xp)
                    ),
                    out,
                    ...,
                    tmp_0=tmp_0,
                    tmp_0_0=tmp_0_0,
                )
                if True:  # scope
                    r_return = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda: xp.full((), True, dtype=xp.bool, device=device),
                        r_return,
                        ...,
                    )
                    if xp.all(r_return):
                        return out

                    cond = utils._apply_where_with_out(
                        xp,
                        cond,
                        lambda: xp.full((), False, dtype=xp.bool, device=device),
                        cond,
                        ...,
                    )

        if True:  # scope
            r_return = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), True, dtype=xp.bool, device=device),
                r_return,
                ...,
            )
            if xp.all(r_return):
                return out

            cond = utils._apply_where_with_out(
                xp,
                cond,
                lambda: xp.full((), False, dtype=xp.bool, device=device),
                cond,
                ...,
            )
