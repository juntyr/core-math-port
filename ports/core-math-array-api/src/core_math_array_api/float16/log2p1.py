# Correctly-rounded base-2 biased logarithm function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/log2p1/log2p1f16.c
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
                    xp.full((), -10.91317, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1725.375, dtype=xp.float32, device=device),
                    xp.full((), -10.752694, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1561, dtype=xp.float32, device=device),
                    xp.full((), -10.608254, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1425.125, dtype=xp.float32, device=device),
                    xp.full((), -10.476872, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1311.125, dtype=xp.float32, device=device),
                    xp.full((), -10.356589, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1214, dtype=xp.float32, device=device),
                    xp.full((), -10.245553, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1130.25, dtype=xp.float32, device=device),
                    xp.full((), -10.1424265, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1057.25, dtype=xp.float32, device=device),
                    xp.full((), -10.046101, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 964.1875, dtype=xp.float32, device=device),
                    xp.full((), -9.91317, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 862.6875, dtype=xp.float32, device=device),
                    xp.full((), -9.752694, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 780.5, dtype=xp.float32, device=device),
                    xp.full((), -9.608254, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 712.5625, dtype=xp.float32, device=device),
                    xp.full((), -9.476872, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 655.5625, dtype=xp.float32, device=device),
                    xp.full((), -9.356589, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 607, dtype=xp.float32, device=device),
                    xp.full((), -9.245553, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 565.125, dtype=xp.float32, device=device),
                    xp.full((), -9.1424265, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 528.625, dtype=xp.float32, device=device),
                    xp.full((), -9.046101, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 482.09375, dtype=xp.float32, device=device),
                    xp.full((), -8.91317, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 431.34375, dtype=xp.float32, device=device),
                    xp.full((), -8.752694, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 390.25, dtype=xp.float32, device=device),
                    xp.full((), -8.608254, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 356.28125, dtype=xp.float32, device=device),
                    xp.full((), -8.476872, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 327.78125, dtype=xp.float32, device=device),
                    xp.full((), -8.356589, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 303.5, dtype=xp.float32, device=device),
                    xp.full((), -8.245553, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 282.5625, dtype=xp.float32, device=device),
                    xp.full((), -8.1424265, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 264.3125, dtype=xp.float32, device=device),
                    xp.full((), -8.046101, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 241.04688, dtype=xp.float32, device=device),
                    xp.full((), -7.91317, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 215.67188, dtype=xp.float32, device=device),
                    xp.full((), -7.752694, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 195.125, dtype=xp.float32, device=device),
                    xp.full((), -7.608255, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 178.14063, dtype=xp.float32, device=device),
                    xp.full((), -7.476873, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 163.89063, dtype=xp.float32, device=device),
                    xp.full((), -7.3565893, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 151.75, dtype=xp.float32, device=device),
                    xp.full((), -7.2455525, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 141.28125, dtype=xp.float32, device=device),
                    xp.full((), -7.142426, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 132.15625, dtype=xp.float32, device=device),
                    xp.full((), -7.0461006, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 120.52344, dtype=xp.float32, device=device),
                    xp.full((), -6.91317, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 107.83594, dtype=xp.float32, device=device),
                    xp.full((), -6.752694, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 97.5625, dtype=xp.float32, device=device),
                    xp.full((), -6.608255, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 89.07031, dtype=xp.float32, device=device),
                    xp.full((), -6.476873, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 81.94531, dtype=xp.float32, device=device),
                    xp.full((), -6.3565893, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 75.875, dtype=xp.float32, device=device),
                    xp.full((), -6.2455525, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 70.640625, dtype=xp.float32, device=device),
                    xp.full((), -6.142426, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 66.078125, dtype=xp.float32, device=device),
                    xp.full((), -6.0461006, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 60.26172, dtype=xp.float32, device=device),
                    xp.full((), -5.91317, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 53.91797, dtype=xp.float32, device=device),
                    xp.full((), -5.752694, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 48.78125, dtype=xp.float32, device=device),
                    xp.full((), -5.608255, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 44.535156, dtype=xp.float32, device=device),
                    xp.full((), -5.476873, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 40.972656, dtype=xp.float32, device=device),
                    xp.full((), -5.3565893, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 37.9375, dtype=xp.float32, device=device),
                    xp.full((), -5.2455525, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 35.320313, dtype=xp.float32, device=device),
                    xp.full((), -5.142426, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 33.039063, dtype=xp.float32, device=device),
                    xp.full((), -5.0461006, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 30.13086, dtype=xp.float32, device=device),
                    xp.full((), -4.91317, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 26.958984, dtype=xp.float32, device=device),
                    xp.full((), -4.752694, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 24.390625, dtype=xp.float32, device=device),
                    xp.full((), -4.608255, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 22.267578, dtype=xp.float32, device=device),
                    xp.full((), -4.476873, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 20.486328, dtype=xp.float32, device=device),
                    xp.full((), -4.3565893, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 18.96875, dtype=xp.float32, device=device),
                    xp.full((), -4.2455525, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 17.660156, dtype=xp.float32, device=device),
                    xp.full((), -4.142426, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 16.519531, dtype=xp.float32, device=device),
                    xp.full((), -4.0461006, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 15.06543, dtype=xp.float32, device=device),
                    xp.full((), -3.9131699, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 13.479492, dtype=xp.float32, device=device),
                    xp.full((), -3.7526941, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 12.1953125, dtype=xp.float32, device=device),
                    xp.full((), -3.608255, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 11.133789, dtype=xp.float32, device=device),
                    xp.full((), -3.4768727, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 10.243164, dtype=xp.float32, device=device),
                    xp.full((), -3.3565896, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 9.484375, dtype=xp.float32, device=device),
                    xp.full((), -3.2455528, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 8.830078, dtype=xp.float32, device=device),
                    xp.full((), -3.1424263, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 8.259766, dtype=xp.float32, device=device),
                    xp.full((), -3.0461009, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 7.532715, dtype=xp.float32, device=device),
                    xp.full((), -2.9131699, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 6.739746, dtype=xp.float32, device=device),
                    xp.full((), -2.7526941, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 6.0976563, dtype=xp.float32, device=device),
                    xp.full((), -2.608255, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 5.5668945, dtype=xp.float32, device=device),
                    xp.full((), -2.4768727, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 5.121582, dtype=xp.float32, device=device),
                    xp.full((), -2.3565896, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.7421875, dtype=xp.float32, device=device),
                    xp.full((), -2.2455528, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.415039, dtype=xp.float32, device=device),
                    xp.full((), -2.1424263, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.129883, dtype=xp.float32, device=device),
                    xp.full((), -2.0461009, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.7663574, dtype=xp.float32, device=device),
                    xp.full((), -1.9131699, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.369873, dtype=xp.float32, device=device),
                    xp.full((), -1.7526942, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.0488281, dtype=xp.float32, device=device),
                    xp.full((), -1.6082548, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.7834473, dtype=xp.float32, device=device),
                    xp.full((), -1.4768728, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.560791, dtype=xp.float32, device=device),
                    xp.full((), -1.3565896, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.3710938, dtype=xp.float32, device=device),
                    xp.full((), -1.2455527, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.2075195, dtype=xp.float32, device=device),
                    xp.full((), -1.1424263, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.0649414, dtype=xp.float32, device=device),
                    xp.full((), -1.0461009, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.8831787, dtype=xp.float32, device=device),
                    xp.full((), -0.9131699, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.6849365, dtype=xp.float32, device=device),
                    xp.full((), -0.75269425, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.5244141, dtype=xp.float32, device=device),
                    xp.full((), -0.60825485, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.3917236, dtype=xp.float32, device=device),
                    xp.full((), -0.47687274, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.2803955, dtype=xp.float32, device=device),
                    xp.full((), -0.35658953, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.1855469, dtype=xp.float32, device=device),
                    xp.full((), -0.2455527, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.1037598, dtype=xp.float32, device=device),
                    xp.full((), -0.14242621, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0324707, dtype=xp.float32, device=device),
                    xp.full((), -0.046100847, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.94158936, dtype=xp.float32, device=device),
                    xp.full((), 0.08683009, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.84246826, dtype=xp.float32, device=device),
                    xp.full((), 0.24730575, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.76220703, dtype=xp.float32, device=device),
                    xp.full((), 0.39174518, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6958618, dtype=xp.float32, device=device),
                    xp.full((), 0.52312726, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.64019775, dtype=xp.float32, device=device),
                    xp.full((), 0.6434105, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.59277344, dtype=xp.float32, device=device),
                    xp.full((), 0.7544473, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5518799, dtype=xp.float32, device=device),
                    xp.full((), 0.8575738, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.51623535, dtype=xp.float32, device=device),
                    xp.full((), 0.95389915, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.47079468, dtype=xp.float32, device=device),
                    xp.full((), 1.0868301, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.42123413, dtype=xp.float32, device=device),
                    xp.full((), 1.2473056, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.38110352, dtype=xp.float32, device=device),
                    xp.full((), 1.3917451, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3479309, dtype=xp.float32, device=device),
                    xp.full((), 1.5231272, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.32009888, dtype=xp.float32, device=device),
                    xp.full((), 1.6434104, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.29638672, dtype=xp.float32, device=device),
                    xp.full((), 1.7544473, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.27593994, dtype=xp.float32, device=device),
                    xp.full((), 1.8575737, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.25811768, dtype=xp.float32, device=device),
                    xp.full((), 1.9538991, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.23539734, dtype=xp.float32, device=device),
                    xp.full((), 2.0868301, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.21061707, dtype=xp.float32, device=device),
                    xp.full((), 2.2473059, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.19055176, dtype=xp.float32, device=device),
                    xp.full((), 2.391745, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.17396545, dtype=xp.float32, device=device),
                    xp.full((), 2.5231273, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.16004944, dtype=xp.float32, device=device),
                    xp.full((), 2.6434104, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.14819336, dtype=xp.float32, device=device),
                    xp.full((), 2.7544472, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.13796997, dtype=xp.float32, device=device),
                    xp.full((), 2.8575737, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.12905884, dtype=xp.float32, device=device),
                    xp.full((), 2.9538991, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.11769867, dtype=xp.float32, device=device),
                    xp.full((), 3.0868301, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.10530853, dtype=xp.float32, device=device),
                    xp.full((), 3.2473059, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.09527588, dtype=xp.float32, device=device),
                    xp.full((), 3.391745, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.08698273, dtype=xp.float32, device=device),
                    xp.full((), 3.5231273, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.08002472, dtype=xp.float32, device=device),
                    xp.full((), 3.6434104, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.07409668, dtype=xp.float32, device=device),
                    xp.full((), 3.7544472, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.068984985, dtype=xp.float32, device=device),
                    xp.full((), 3.8575737, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.06452942, dtype=xp.float32, device=device),
                    xp.full((), 3.9538991, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.058849335, dtype=xp.float32, device=device),
                    xp.full((), 4.08683, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.052654266, dtype=xp.float32, device=device),
                    xp.full((), 4.247306, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.04763794, dtype=xp.float32, device=device),
                    xp.full((), 4.391745, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.043491364, dtype=xp.float32, device=device),
                    xp.full((), 4.523127, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.04001236, dtype=xp.float32, device=device),
                    xp.full((), 4.6434107, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.03704834, dtype=xp.float32, device=device),
                    xp.full((), 4.7544475, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.034492493, dtype=xp.float32, device=device),
                    xp.full((), 4.857574, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.03226471, dtype=xp.float32, device=device),
                    xp.full((), 4.9538994, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.029424667, dtype=xp.float32, device=device),
                    xp.full((), 5.08683, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.026327133, dtype=xp.float32, device=device),
                    xp.full((), 5.247306, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.02381897, dtype=xp.float32, device=device),
                    xp.full((), 5.391745, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.021745682, dtype=xp.float32, device=device),
                    xp.full((), 5.523127, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.02000618, dtype=xp.float32, device=device),
                    xp.full((), 5.6434107, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01852417, dtype=xp.float32, device=device),
                    xp.full((), 5.7544475, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.017246246, dtype=xp.float32, device=device),
                    xp.full((), 5.857574, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.016132355, dtype=xp.float32, device=device),
                    xp.full((), 5.9538994, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.014712334, dtype=xp.float32, device=device),
                    xp.full((), 6.08683, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.013163567, dtype=xp.float32, device=device),
                    xp.full((), 6.247306, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.011909485, dtype=xp.float32, device=device),
                    xp.full((), 6.391745, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.010872841, dtype=xp.float32, device=device),
                    xp.full((), 6.523127, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01000309, dtype=xp.float32, device=device),
                    xp.full((), 6.6434107, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.009262085, dtype=xp.float32, device=device),
                    xp.full((), 6.7544475, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.008623123, dtype=xp.float32, device=device),
                    xp.full((), 6.857574, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.008066177, dtype=xp.float32, device=device),
                    xp.full((), 6.9538994, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.007356167, dtype=xp.float32, device=device),
                    xp.full((), 7.08683, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0065817833, dtype=xp.float32, device=device),
                    xp.full((), 7.247306, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0059547424, dtype=xp.float32, device=device),
                    xp.full((), 7.391745, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0054364204, dtype=xp.float32, device=device),
                    xp.full((), 7.523127, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.005001545, dtype=xp.float32, device=device),
                    xp.full((), 7.6434107, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0046310425, dtype=xp.float32, device=device),
                    xp.full((), 7.7544475, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0043115616, dtype=xp.float32, device=device),
                    xp.full((), 7.857574, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0040330887, dtype=xp.float32, device=device),
                    xp.full((), 7.9538994, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0036780834, dtype=xp.float32, device=device),
                    xp.full((), 8.08683, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0032908916, dtype=xp.float32, device=device),
                    xp.full((), 8.247306, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0029773712, dtype=xp.float32, device=device),
                    xp.full((), 8.391746, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0027182102, dtype=xp.float32, device=device),
                    xp.full((), 8.523128, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0025007725, dtype=xp.float32, device=device),
                    xp.full((), 8.643411, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0023155212, dtype=xp.float32, device=device),
                    xp.full((), 8.754447, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0021557808, dtype=xp.float32, device=device),
                    xp.full((), 8.8575735, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0020165443, dtype=xp.float32, device=device),
                    xp.full((), 8.953899, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0018390417, dtype=xp.float32, device=device),
                    xp.full((), 9.08683, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0016454458, dtype=xp.float32, device=device),
                    xp.full((), 9.247306, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0014886856, dtype=xp.float32, device=device),
                    xp.full((), 9.391746, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0013591051, dtype=xp.float32, device=device),
                    xp.full((), 9.523128, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0012503862, dtype=xp.float32, device=device),
                    xp.full((), 9.643411, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0011577606, dtype=xp.float32, device=device),
                    xp.full((), 9.754447, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0010778904, dtype=xp.float32, device=device),
                    xp.full((), 9.8575735, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0010082722, dtype=xp.float32, device=device),
                    xp.full((), 9.953899, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00091952085, dtype=xp.float32, device=device),
                    xp.full((), 10.08683, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0008227229, dtype=xp.float32, device=device),
                    xp.full((), 10.247306, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0007443428, dtype=xp.float32, device=device),
                    xp.full((), 10.391746, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00067955256, dtype=xp.float32, device=device),
                    xp.full((), 10.523128, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0006251931, dtype=xp.float32, device=device),
                    xp.full((), 10.643411, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0005788803, dtype=xp.float32, device=device),
                    xp.full((), 10.754447, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0005389452, dtype=xp.float32, device=device),
                    xp.full((), 10.8575735, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0005041361, dtype=xp.float32, device=device),
                    xp.full((), 10.953899, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00045976043, dtype=xp.float32, device=device),
                    xp.full((), 11.08683, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00041136146, dtype=xp.float32, device=device),
                    xp.full((), 11.247306, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0003721714, dtype=xp.float32, device=device),
                    xp.full((), 11.391746, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00033977628, dtype=xp.float32, device=device),
                    xp.full((), 11.523128, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00031259656, dtype=xp.float32, device=device),
                    xp.full((), 11.643411, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00028944016, dtype=xp.float32, device=device),
                    xp.full((), 11.754447, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0002694726, dtype=xp.float32, device=device),
                    xp.full((), 11.8575735, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00025206804, dtype=xp.float32, device=device),
                    xp.full((), 11.953899, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00022988021, dtype=xp.float32, device=device),
                    xp.full((), 12.08683, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00020568073, dtype=xp.float32, device=device),
                    xp.full((), 12.247306, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0001860857, dtype=xp.float32, device=device),
                    xp.full((), 12.391746, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00016988814, dtype=xp.float32, device=device),
                    xp.full((), 12.523128, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00015629828, dtype=xp.float32, device=device),
                    xp.full((), 12.643411, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00014472008, dtype=xp.float32, device=device),
                    xp.full((), 12.754447, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0001347363, dtype=xp.float32, device=device),
                    xp.full((), 12.8575735, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00012603402, dtype=xp.float32, device=device),
                    xp.full((), 12.953899, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00011494011, dtype=xp.float32, device=device),
                    xp.full((), 13.08683, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000102840364, dtype=xp.float32, device=device),
                    xp.full((), 13.247306, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00009304285, dtype=xp.float32, device=device),
                    xp.full((), 13.391746, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00008494407, dtype=xp.float32, device=device),
                    xp.full((), 13.523128, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00007814914, dtype=xp.float32, device=device),
                    xp.full((), 13.643411, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00007236004, dtype=xp.float32, device=device),
                    xp.full((), 13.754447, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00006736815, dtype=xp.float32, device=device),
                    xp.full((), 13.8575735, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00006301701, dtype=xp.float32, device=device),
                    xp.full((), 13.953899, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000057470053, dtype=xp.float32, device=device),
                    xp.full((), 14.08683, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000051420182, dtype=xp.float32, device=device),
                    xp.full((), 14.247306, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000046521425, dtype=xp.float32, device=device),
                    xp.full((), 14.391746, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000042472035, dtype=xp.float32, device=device),
                    xp.full((), 14.523128, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00003907457, dtype=xp.float32, device=device),
                    xp.full((), 14.643411, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00003618002, dtype=xp.float32, device=device),
                    xp.full((), 14.754447, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000033684075, dtype=xp.float32, device=device),
                    xp.full((), 14.8575735, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000031508505, dtype=xp.float32, device=device),
                    xp.full((), 14.953899, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000028735027, dtype=xp.float32, device=device),
                    xp.full((), 15.08683, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000025710091, dtype=xp.float32, device=device),
                    xp.full((), 15.247306, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000023260713, dtype=xp.float32, device=device),
                    xp.full((), 15.391746, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000021236017, dtype=xp.float32, device=device),
                    xp.full((), 15.523128, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000019537285, dtype=xp.float32, device=device),
                    xp.full((), 15.643411, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00001809001, dtype=xp.float32, device=device),
                    xp.full((), 15.754447, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000016842037, dtype=xp.float32, device=device),
                    xp.full((), 15.8575735, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000015754253, dtype=xp.float32, device=device),
                    xp.full((), 15.953899, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000014367513, dtype=xp.float32, device=device),
                    xp.full((), 16.08683, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0000128550455, dtype=xp.float32, device=device),
                    xp.full((), 16.247305, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000011630356, dtype=xp.float32, device=device),
                    xp.full((), 16.391745, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000010618009, dtype=xp.float32, device=device),
                    xp.full((), 16.523127, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0000097686425, dtype=xp.float32, device=device),
                    xp.full((), 16.64341, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000009045005, dtype=xp.float32, device=device),
                    xp.full((), 16.754448, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000008421019, dtype=xp.float32, device=device),
                    xp.full((), 16.857574, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000007877126, dtype=xp.float32, device=device),
                    xp.full((), 16.9539, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
)


def log2p1_small[Shape: tuple[int, ...], Device: utils.Device](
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
        out = (res) * (xp.full((), 1.442695, dtype=xp.float32, device=device))
        return out

    return out


def log2p1[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded base-2 biased logarithm function for binary16 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = log2p1_impl(xp, device, x)
    return out


def log2p1_impl[Shape: tuple[int, ...], Device: utils.Device](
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
                        lambda v: log2p1_small(xp, device, v),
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
                                xp.full((), 3114188800, dtype=xp.uint32, device=device)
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
                                    -0.000437,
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
                                xp.full((), 3131088896, dtype=xp.uint32, device=device)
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
                                    -0.001769,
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
                                xp.full((), 3166298112, dtype=xp.uint32, device=device)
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
                                    (), -0.0331, dtype=utils._float16(xp), device=device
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
                        lambda u: utils._cast_bool(
                            xp,
                            (u)
                            == (
                                xp.full((), 3091349504, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0_1_2_3,
                        ...,
                        u=u,
                    )
                    if xp.any(cond_0_1_0_1_2_3):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3,
                                lambda: xp.full(
                                    (),
                                    -0.0000668,
                                    dtype=utils._float16(xp),
                                    device=device,
                                ),
                                out,
                                ...,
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
                    cond_0_1_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = (
                        xp.zeros((), dtype=xp.bool, device=device)
                    )
                    cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda u: utils._cast_bool(
                            xp,
                            (u)
                            == (xp.full((), 949379072, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4,
                        ...,
                        u=u,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4,
                                lambda: xp.full(
                                    (),
                                    0.0001034,
                                    dtype=utils._float16(xp),
                                    device=device,
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1_2_3_4 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2_3_4,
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
                    cond_0_1_0_1_2_3_4_5: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda u: utils._cast_bool(
                            xp,
                            (u)
                            == (xp.full((), 963166208, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4_5,
                        ...,
                        u=u,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5,
                                lambda: xp.full(
                                    (),
                                    0.0003202,
                                    dtype=utils._float16(xp),
                                    device=device,
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1_2_3_4_5 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2_3_4_5,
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
                    cond_0_1_0_1_2_3_4_5_6: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda u: utils._cast_bool(
                            xp,
                            (u)
                            == (
                                xp.full((), 1019207680, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0_1_2_3_4_5_6,
                        ...,
                        u=u,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6,
                                lambda: xp.full(
                                    (), 0.03342, dtype=utils._float16(xp), device=device
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1_2_3_4_5_6 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2_3_4_5_6,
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
                    cond_0_1_0_1_2_3_4_5_6_7: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda u: utils._cast_bool(
                            xp,
                            (u)
                            == (xp.full((), 972431360, dtype=xp.uint32, device=device)),
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7,
                        ...,
                        u=u,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7,
                                lambda: xp.full(
                                    (),
                                    0.000677,
                                    dtype=utils._float16(xp),
                                    device=device,
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1_2_3_4_5_6_7 = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7,
                                    lambda: xp.full(
                                        (), False, dtype=xp.bool, device=device
                                    ),
                                    cond_0_1_0_1_2_3_4_5_6_7,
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
                    cond_0_1_0_1_2_3_4_5_6_7_8: utils.ShapedArray[
                        Shape, Device, utils.bool
                    ] = xp.zeros((), dtype=xp.bool, device=device)
                    cond_0_1_0_1_2_3_4_5_6_7_8 = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1,
                        lambda u: utils._cast_bool(
                            xp,
                            (u)
                            == (
                                xp.full((), 1006592000, dtype=xp.uint32, device=device)
                            ),
                        ),
                        cond_0_1_0_1_2_3_4_5_6_7_8,
                        ...,
                        u=u,
                    )
                    if xp.any(cond_0_1_0_1_2_3_4_5_6_7_8):
                        if True:  # scope
                            out = utils._apply_where_with_out(
                                xp,
                                cond_0_1_0_1_2_3_4_5_6_7_8,
                                lambda: xp.full(
                                    (), 0.0112, dtype=utils._float16(xp), device=device
                                ),
                                out,
                                ...,
                            )
                            if True:  # scope
                                r_return = utils._apply_where_with_out(
                                    xp,
                                    cond_0_1_0_1_2_3_4_5_6_7_8,
                                    lambda: xp.full(
                                        (), True, dtype=xp.bool, device=device
                                    ),
                                    r_return,
                                    ...,
                                )
                                if xp.all(r_return):
                                    return out

                                cond_0_1_0_1_2_3_4_5_6_7_8 = (
                                    utils._apply_where_with_out(
                                        xp,
                                        cond_0_1_0_1_2_3_4_5_6_7_8,
                                        lambda: xp.full(
                                            (), False, dtype=xp.bool, device=device
                                        ),
                                        cond_0_1_0_1_2_3_4_5_6_7_8,
                                        ...,
                                    )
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
                        lambda au, x, res: xp.astype(
                            xp.where(
                                utils._cast_bool(
                                    xp,
                                    (au)
                                    == (xp.full((), 0, dtype=xp.uint32, device=device)),
                                ),
                                xp.astype(x, xp.float32),
                                res,
                            ),
                            utils._float16(xp),
                        ),
                        out,
                        ...,
                        au=au,
                        x=x,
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

        v = utils._apply_where_with_out(
            xp,
            cond,
            lambda v: (v) + (xp.full((), 1, dtype=xp.float32, device=device)),
            v,
            ...,
            v=v,
        )
        u = utils._apply_where_with_out(
            xp, cond, lambda v: utils._view_float32_as_uint32(xp, v), u, ..., v=v
        )
        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda u: (
                    (
                        utils._cast_bool(
                            xp,
                            ((u) << (xp.full((), 9, dtype=xp.uint32, device=device)))
                            == (xp.full((), 0, dtype=xp.uint32, device=device)),
                        )
                    )
                    & (
                        utils._cast_bool(
                            xp,
                            (u)
                            >= (xp.full((), 973078528, dtype=xp.uint32, device=device)),
                        )
                    )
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
                        lambda u: xp.astype(
                            (
                                xp.astype(
                                    (u)
                                    >> (
                                        xp.full((), 23, dtype=xp.uint32, device=device)
                                    ),
                                    xp.int32,
                                )
                            )
                            - (xp.full((), 127, dtype=xp.int32, device=device)),
                            utils._float16(xp),
                        ),
                        out,
                        ...,
                        u=u,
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
                xp, cond, lambda z: log2p1_small(xp, device, z), tmp_0_0, ..., z=z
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
