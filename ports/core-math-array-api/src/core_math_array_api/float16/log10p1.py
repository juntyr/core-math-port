# Correctly-rounded base-10 biased logarithm function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/log10p1/log10p1f16.c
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
                    xp.full((), -3.2851915, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1725.375, dtype=xp.float32, device=device),
                    xp.full((), -3.2368834, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1561, dtype=xp.float32, device=device),
                    xp.full((), -3.193403, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1425.125, dtype=xp.float32, device=device),
                    xp.full((), -3.153853, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1311.125, dtype=xp.float32, device=device),
                    xp.full((), -3.117644, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1214, dtype=xp.float32, device=device),
                    xp.full((), -3.0842187, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1130.25, dtype=xp.float32, device=device),
                    xp.full((), -3.0531745, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1057.25, dtype=xp.float32, device=device),
                    xp.full((), -3.0241778, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 964.1875, dtype=xp.float32, device=device),
                    xp.full((), -2.9841616, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 862.6875, dtype=xp.float32, device=device),
                    xp.full((), -2.9358535, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 780.5, dtype=xp.float32, device=device),
                    xp.full((), -2.8923728, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 712.5625, dtype=xp.float32, device=device),
                    xp.full((), -2.852823, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 655.5625, dtype=xp.float32, device=device),
                    xp.full((), -2.8166142, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 607, dtype=xp.float32, device=device),
                    xp.full((), -2.7831886, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 565.125, dtype=xp.float32, device=device),
                    xp.full((), -2.7521446, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 528.625, dtype=xp.float32, device=device),
                    xp.full((), -2.7231476, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 482.09375, dtype=xp.float32, device=device),
                    xp.full((), -2.6831315, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 431.34375, dtype=xp.float32, device=device),
                    xp.full((), -2.6348236, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 390.25, dtype=xp.float32, device=device),
                    xp.full((), -2.591343, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 356.28125, dtype=xp.float32, device=device),
                    xp.full((), -2.5517929, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 327.78125, dtype=xp.float32, device=device),
                    xp.full((), -2.515584, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 303.5, dtype=xp.float32, device=device),
                    xp.full((), -2.4821587, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 282.5625, dtype=xp.float32, device=device),
                    xp.full((), -2.4511144, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 264.3125, dtype=xp.float32, device=device),
                    xp.full((), -2.4221177, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 241.04688, dtype=xp.float32, device=device),
                    xp.full((), -2.3821015, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 215.67188, dtype=xp.float32, device=device),
                    xp.full((), -2.3337934, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 195.125, dtype=xp.float32, device=device),
                    xp.full((), -2.290313, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 178.14063, dtype=xp.float32, device=device),
                    xp.full((), -2.250763, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 163.89063, dtype=xp.float32, device=device),
                    xp.full((), -2.214554, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 151.75, dtype=xp.float32, device=device),
                    xp.full((), -2.1811287, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 141.28125, dtype=xp.float32, device=device),
                    xp.full((), -2.1500845, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 132.15625, dtype=xp.float32, device=device),
                    xp.full((), -2.1210878, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 120.52344, dtype=xp.float32, device=device),
                    xp.full((), -2.0810716, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 107.83594, dtype=xp.float32, device=device),
                    xp.full((), -2.0327635, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 97.5625, dtype=xp.float32, device=device),
                    xp.full((), -1.989283, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 89.07031, dtype=xp.float32, device=device),
                    xp.full((), -1.949733, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 81.94531, dtype=xp.float32, device=device),
                    xp.full((), -1.9135242, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 75.875, dtype=xp.float32, device=device),
                    xp.full((), -1.8800987, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 70.640625, dtype=xp.float32, device=device),
                    xp.full((), -1.8490546, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 66.078125, dtype=xp.float32, device=device),
                    xp.full((), -1.8200577, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 60.26172, dtype=xp.float32, device=device),
                    xp.full((), -1.7800415, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 53.91797, dtype=xp.float32, device=device),
                    xp.full((), -1.7317336, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 48.78125, dtype=xp.float32, device=device),
                    xp.full((), -1.6882529, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 44.535156, dtype=xp.float32, device=device),
                    xp.full((), -1.648703, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 40.972656, dtype=xp.float32, device=device),
                    xp.full((), -1.6124941, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 37.9375, dtype=xp.float32, device=device),
                    xp.full((), -1.5790687, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 35.320313, dtype=xp.float32, device=device),
                    xp.full((), -1.5480245, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 33.039063, dtype=xp.float32, device=device),
                    xp.full((), -1.5190277, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 30.13086, dtype=xp.float32, device=device),
                    xp.full((), -1.4790115, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 26.958984, dtype=xp.float32, device=device),
                    xp.full((), -1.4307035, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 24.390625, dtype=xp.float32, device=device),
                    xp.full((), -1.3872229, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 22.267578, dtype=xp.float32, device=device),
                    xp.full((), -1.3476729, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 20.486328, dtype=xp.float32, device=device),
                    xp.full((), -1.3114641, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 18.96875, dtype=xp.float32, device=device),
                    xp.full((), -1.2780387, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 17.660156, dtype=xp.float32, device=device),
                    xp.full((), -1.2469945, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 16.519531, dtype=xp.float32, device=device),
                    xp.full((), -1.2179977, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 15.06543, dtype=xp.float32, device=device),
                    xp.full((), -1.1779815, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 13.479492, dtype=xp.float32, device=device),
                    xp.full((), -1.1296735, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 12.1953125, dtype=xp.float32, device=device),
                    xp.full((), -1.086193, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 11.133789, dtype=xp.float32, device=device),
                    xp.full((), -1.046643, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 10.243164, dtype=xp.float32, device=device),
                    xp.full((), -1.0104342, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 9.484375, dtype=xp.float32, device=device),
                    xp.full((), -0.9770087, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 8.830078, dtype=xp.float32, device=device),
                    xp.full((), -0.9459646, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 8.259766, dtype=xp.float32, device=device),
                    xp.full((), -0.91696775, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 7.532715, dtype=xp.float32, device=device),
                    xp.full((), -0.8769515, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 6.739746, dtype=xp.float32, device=device),
                    xp.full((), -0.82864356, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 6.0976563, dtype=xp.float32, device=device),
                    xp.full((), -0.7851629, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 5.5668945, dtype=xp.float32, device=device),
                    xp.full((), -0.745613, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 5.121582, dtype=xp.float32, device=device),
                    xp.full((), -0.7094041, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.7421875, dtype=xp.float32, device=device),
                    xp.full((), -0.6759787, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.415039, dtype=xp.float32, device=device),
                    xp.full((), -0.64493454, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 4.129883, dtype=xp.float32, device=device),
                    xp.full((), -0.61593777, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.7663574, dtype=xp.float32, device=device),
                    xp.full((), -0.57592154, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.369873, dtype=xp.float32, device=device),
                    xp.full((), -0.5276135, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 3.0488281, dtype=xp.float32, device=device),
                    xp.full((), -0.48413295, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.7834473, dtype=xp.float32, device=device),
                    xp.full((), -0.444583, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.560791, dtype=xp.float32, device=device),
                    xp.full((), -0.40837413, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.3710938, dtype=xp.float32, device=device),
                    xp.full((), -0.37494874, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.2075195, dtype=xp.float32, device=device),
                    xp.full((), -0.34390455, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 2.0649414, dtype=xp.float32, device=device),
                    xp.full((), -0.31490773, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.8831787, dtype=xp.float32, device=device),
                    xp.full((), -0.27489153, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.6849365, dtype=xp.float32, device=device),
                    xp.full((), -0.22658354, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.5244141, dtype=xp.float32, device=device),
                    xp.full((), -0.18310295, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.3917236, dtype=xp.float32, device=device),
                    xp.full((), -0.143553, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.2803955, dtype=xp.float32, device=device),
                    xp.full((), -0.10734414, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.1855469, dtype=xp.float32, device=device),
                    xp.full((), -0.07391873, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.1037598, dtype=xp.float32, device=device),
                    xp.full((), -0.04287456, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 1.0324707, dtype=xp.float32, device=device),
                    xp.full((), -0.013877737, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.94158936, dtype=xp.float32, device=device),
                    xp.full((), 0.026138462, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.84246826, dtype=xp.float32, device=device),
                    xp.full((), 0.074446455, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.76220703, dtype=xp.float32, device=device),
                    xp.full((), 0.117927045, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.6958618, dtype=xp.float32, device=device),
                    xp.full((), 0.15747699, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.64019775, dtype=xp.float32, device=device),
                    xp.full((), 0.19368586, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.59277344, dtype=xp.float32, device=device),
                    xp.full((), 0.22711127, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.5518799, dtype=xp.float32, device=device),
                    xp.full((), 0.25815544, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.51623535, dtype=xp.float32, device=device),
                    xp.full((), 0.28715226, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.47079468, dtype=xp.float32, device=device),
                    xp.full((), 0.32716846, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.42123413, dtype=xp.float32, device=device),
                    xp.full((), 0.37547645, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.38110352, dtype=xp.float32, device=device),
                    xp.full((), 0.41895705, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.3479309, dtype=xp.float32, device=device),
                    xp.full((), 0.458507, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.32009888, dtype=xp.float32, device=device),
                    xp.full((), 0.49471584, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.29638672, dtype=xp.float32, device=device),
                    xp.full((), 0.52814126, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.27593994, dtype=xp.float32, device=device),
                    xp.full((), 0.55918545, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.25811768, dtype=xp.float32, device=device),
                    xp.full((), 0.5881823, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.23539734, dtype=xp.float32, device=device),
                    xp.full((), 0.62819844, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.21061707, dtype=xp.float32, device=device),
                    xp.full((), 0.67650646, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.19055176, dtype=xp.float32, device=device),
                    xp.full((), 0.71998703, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.17396545, dtype=xp.float32, device=device),
                    xp.full((), 0.759537, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.16004944, dtype=xp.float32, device=device),
                    xp.full((), 0.79574585, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.14819336, dtype=xp.float32, device=device),
                    xp.full((), 0.82917124, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.13796997, dtype=xp.float32, device=device),
                    xp.full((), 0.8602154, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.12905884, dtype=xp.float32, device=device),
                    xp.full((), 0.88921225, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.11769867, dtype=xp.float32, device=device),
                    xp.full((), 0.9292284, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.10530853, dtype=xp.float32, device=device),
                    xp.full((), 0.97753644, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.09527588, dtype=xp.float32, device=device),
                    xp.full((), 1.0210171, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.08698273, dtype=xp.float32, device=device),
                    xp.full((), 1.060567, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.08002472, dtype=xp.float32, device=device),
                    xp.full((), 1.0967759, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.07409668, dtype=xp.float32, device=device),
                    xp.full((), 1.1302012, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.068984985, dtype=xp.float32, device=device),
                    xp.full((), 1.1612455, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.06452942, dtype=xp.float32, device=device),
                    xp.full((), 1.1902423, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.058849335, dtype=xp.float32, device=device),
                    xp.full((), 1.2302585, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.052654266, dtype=xp.float32, device=device),
                    xp.full((), 1.2785665, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.04763794, dtype=xp.float32, device=device),
                    xp.full((), 1.322047, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.043491364, dtype=xp.float32, device=device),
                    xp.full((), 1.361597, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.04001236, dtype=xp.float32, device=device),
                    xp.full((), 1.3978058, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.03704834, dtype=xp.float32, device=device),
                    xp.full((), 1.4312313, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.034492493, dtype=xp.float32, device=device),
                    xp.full((), 1.4622754, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.03226471, dtype=xp.float32, device=device),
                    xp.full((), 1.4912722, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.029424667, dtype=xp.float32, device=device),
                    xp.full((), 1.5312884, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.026327133, dtype=xp.float32, device=device),
                    xp.full((), 1.5795964, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.02381897, dtype=xp.float32, device=device),
                    xp.full((), 1.623077, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.021745682, dtype=xp.float32, device=device),
                    xp.full((), 1.662627, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.02000618, dtype=xp.float32, device=device),
                    xp.full((), 1.6988358, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01852417, dtype=xp.float32, device=device),
                    xp.full((), 1.7322613, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.017246246, dtype=xp.float32, device=device),
                    xp.full((), 1.7633054, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.016132355, dtype=xp.float32, device=device),
                    xp.full((), 1.7923023, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.014712334, dtype=xp.float32, device=device),
                    xp.full((), 1.8323184, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.013163567, dtype=xp.float32, device=device),
                    xp.full((), 1.8806264, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.011909485, dtype=xp.float32, device=device),
                    xp.full((), 1.9241071, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.010872841, dtype=xp.float32, device=device),
                    xp.full((), 1.963657, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.01000309, dtype=xp.float32, device=device),
                    xp.full((), 1.9998658, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.009262085, dtype=xp.float32, device=device),
                    xp.full((), 2.0332913, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.008623123, dtype=xp.float32, device=device),
                    xp.full((), 2.0643353, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.008066177, dtype=xp.float32, device=device),
                    xp.full((), 2.093332, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.007356167, dtype=xp.float32, device=device),
                    xp.full((), 2.1333485, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0065817833, dtype=xp.float32, device=device),
                    xp.full((), 2.1816564, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0059547424, dtype=xp.float32, device=device),
                    xp.full((), 2.225137, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0054364204, dtype=xp.float32, device=device),
                    xp.full((), 2.264687, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.005001545, dtype=xp.float32, device=device),
                    xp.full((), 2.300896, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0046310425, dtype=xp.float32, device=device),
                    xp.full((), 2.3343213, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0043115616, dtype=xp.float32, device=device),
                    xp.full((), 2.3653655, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0040330887, dtype=xp.float32, device=device),
                    xp.full((), 2.3943622, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0036780834, dtype=xp.float32, device=device),
                    xp.full((), 2.4343784, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0032908916, dtype=xp.float32, device=device),
                    xp.full((), 2.4826865, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0029773712, dtype=xp.float32, device=device),
                    xp.full((), 2.526167, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0027182102, dtype=xp.float32, device=device),
                    xp.full((), 2.565717, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0025007725, dtype=xp.float32, device=device),
                    xp.full((), 2.6019258, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0023155212, dtype=xp.float32, device=device),
                    xp.full((), 2.6353512, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0021557808, dtype=xp.float32, device=device),
                    xp.full((), 2.6663954, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0020165443, dtype=xp.float32, device=device),
                    xp.full((), 2.6953921, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0018390417, dtype=xp.float32, device=device),
                    xp.full((), 2.7354083, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0016454458, dtype=xp.float32, device=device),
                    xp.full((), 2.7837164, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0014886856, dtype=xp.float32, device=device),
                    xp.full((), 2.827197, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0013591051, dtype=xp.float32, device=device),
                    xp.full((), 2.866747, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0012503862, dtype=xp.float32, device=device),
                    xp.full((), 2.9029558, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0011577606, dtype=xp.float32, device=device),
                    xp.full((), 2.9363813, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0010778904, dtype=xp.float32, device=device),
                    xp.full((), 2.9674253, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0010082722, dtype=xp.float32, device=device),
                    xp.full((), 2.9964223, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00091952085, dtype=xp.float32, device=device),
                    xp.full((), 3.0364385, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0008227229, dtype=xp.float32, device=device),
                    xp.full((), 3.0847464, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0007443428, dtype=xp.float32, device=device),
                    xp.full((), 3.128227, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00067955256, dtype=xp.float32, device=device),
                    xp.full((), 3.167777, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0006251931, dtype=xp.float32, device=device),
                    xp.full((), 3.203986, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0005788803, dtype=xp.float32, device=device),
                    xp.full((), 3.2374113, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0005389452, dtype=xp.float32, device=device),
                    xp.full((), 3.2684555, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0005041361, dtype=xp.float32, device=device),
                    xp.full((), 3.2974522, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00045976043, dtype=xp.float32, device=device),
                    xp.full((), 3.3374684, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00041136146, dtype=xp.float32, device=device),
                    xp.full((), 3.3857765, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0003721714, dtype=xp.float32, device=device),
                    xp.full((), 3.429257, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00033977628, dtype=xp.float32, device=device),
                    xp.full((), 3.468807, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00031259656, dtype=xp.float32, device=device),
                    xp.full((), 3.5050159, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00028944016, dtype=xp.float32, device=device),
                    xp.full((), 3.5384412, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0002694726, dtype=xp.float32, device=device),
                    xp.full((), 3.5694854, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00025206804, dtype=xp.float32, device=device),
                    xp.full((), 3.5984821, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00022988021, dtype=xp.float32, device=device),
                    xp.full((), 3.6384983, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00020568073, dtype=xp.float32, device=device),
                    xp.full((), 3.6868064, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0001860857, dtype=xp.float32, device=device),
                    xp.full((), 3.730287, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00016988814, dtype=xp.float32, device=device),
                    xp.full((), 3.769837, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00015629828, dtype=xp.float32, device=device),
                    xp.full((), 3.8060458, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00014472008, dtype=xp.float32, device=device),
                    xp.full((), 3.8394713, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0001347363, dtype=xp.float32, device=device),
                    xp.full((), 3.8705153, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00012603402, dtype=xp.float32, device=device),
                    xp.full((), 3.8995123, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00011494011, dtype=xp.float32, device=device),
                    xp.full((), 3.9395285, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000102840364, dtype=xp.float32, device=device),
                    xp.full((), 3.9878364, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00009304285, dtype=xp.float32, device=device),
                    xp.full((), 4.0313168, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00008494407, dtype=xp.float32, device=device),
                    xp.full((), 4.070867, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00007814914, dtype=xp.float32, device=device),
                    xp.full((), 4.1070757, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00007236004, dtype=xp.float32, device=device),
                    xp.full((), 4.140501, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00006736815, dtype=xp.float32, device=device),
                    xp.full((), 4.1715455, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00006301701, dtype=xp.float32, device=device),
                    xp.full((), 4.200542, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000057470053, dtype=xp.float32, device=device),
                    xp.full((), 4.2405586, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000051420182, dtype=xp.float32, device=device),
                    xp.full((), 4.2888665, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000046521425, dtype=xp.float32, device=device),
                    xp.full((), 4.332347, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000042472035, dtype=xp.float32, device=device),
                    xp.full((), 4.3718967, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00003907457, dtype=xp.float32, device=device),
                    xp.full((), 4.408106, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00003618002, dtype=xp.float32, device=device),
                    xp.full((), 4.441531, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000033684075, dtype=xp.float32, device=device),
                    xp.full((), 4.472575, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000031508505, dtype=xp.float32, device=device),
                    xp.full((), 4.501572, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000028735027, dtype=xp.float32, device=device),
                    xp.full((), 4.5415883, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000025710091, dtype=xp.float32, device=device),
                    xp.full((), 4.589896, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000023260713, dtype=xp.float32, device=device),
                    xp.full((), 4.633377, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000021236017, dtype=xp.float32, device=device),
                    xp.full((), 4.672927, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000019537285, dtype=xp.float32, device=device),
                    xp.full((), 4.709136, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.00001809001, dtype=xp.float32, device=device),
                    xp.full((), 4.7425613, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000016842037, dtype=xp.float32, device=device),
                    xp.full((), 4.7736053, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000015754253, dtype=xp.float32, device=device),
                    xp.full((), 4.8026023, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000014367513, dtype=xp.float32, device=device),
                    xp.full((), 4.8426185, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0000128550455, dtype=xp.float32, device=device),
                    xp.full((), 4.8909264, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000011630356, dtype=xp.float32, device=device),
                    xp.full((), 4.9344068, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000010618009, dtype=xp.float32, device=device),
                    xp.full((), 4.973957, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.0000097686425, dtype=xp.float32, device=device),
                    xp.full((), 5.0101657, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000009045005, dtype=xp.float32, device=device),
                    xp.full((), 5.043591, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000008421019, dtype=xp.float32, device=device),
                    xp.full((), 5.0746355, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
            xp.stack(
                [
                    xp.full((), 0.000007877126, dtype=xp.float32, device=device),
                    xp.full((), 5.103632, dtype=xp.float32, device=device),
                ],
                axis=0,
            ),
        ],
        axis=0,
    )
)


def log10p1_small[Shape: tuple[int, ...], Device: utils.Device](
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
        out = (res) * (xp.full((), 0.4342945, dtype=xp.float32, device=device))
        return out

    return out


def log10p1[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded base-10 biased logarithm function for binary16 value."""
    xp = utils.array_namespace(x)
    device = x.device
    out = log10p1_impl(xp, device, x)
    return out


def log10p1_impl[Shape: tuple[int, ...], Device: utils.Device](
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
                        lambda v: log10p1_small(xp, device, v),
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
                                xp.full((), 3147890688, dtype=xp.uint32, device=device)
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
                                    -0.002138,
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
                                xp.full((), 3107684352, dtype=xp.uint32, device=device)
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
                                    -0.00007766,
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
                                xp.full((), 1009221632, dtype=xp.uint32, device=device)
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
                                    0.004417,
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
                        lambda u: utils._cast_bool(
                            xp,
                            (u)
                            == (xp.full((), 963641344, dtype=xp.uint32, device=device)),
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
                                    0.00009936,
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

        if True:  # scope
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1091567616, dtype=xp.uint32, device=device))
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
                        lambda: xp.full((), 1, dtype=utils._float16(xp), device=device),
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

        if True:  # scope
            cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1120272384, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1_2_3,
                ...,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3,
                        lambda: xp.full((), 2, dtype=utils._float16(xp), device=device),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0_1_2_3 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2_3,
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
            cond_0_0_1_2_3_4: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                (), dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                xp,
                cond,
                lambda u: utils._cast_bool(
                    xp, (u) == (xp.full((), 1148829696, dtype=xp.uint32, device=device))
                ),
                cond_0_0_1_2_3_4,
                ...,
                u=u,
            )
            if xp.any(cond_0_0_1_2_3_4):
                if True:  # scope
                    out = utils._apply_where_with_out(
                        xp,
                        cond_0_0_1_2_3_4,
                        lambda: xp.full((), 3, dtype=utils._float16(xp), device=device),
                        out,
                        ...,
                    )
                    if True:  # scope
                        r_return = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda: xp.full((), True, dtype=xp.bool, device=device),
                            r_return,
                            ...,
                        )
                        if xp.all(r_return):
                            return out

                        cond_0_0_1_2_3_4 = utils._apply_where_with_out(
                            xp,
                            cond_0_0_1_2_3_4,
                            lambda: xp.full((), False, dtype=xp.bool, device=device),
                            cond_0_0_1_2_3_4,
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
                xp, cond, lambda z: log10p1_small(xp, device, z), tmp_0_0, ..., z=z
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
