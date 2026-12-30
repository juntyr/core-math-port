# Correctly-rounded biased logarithm function for binary16 value.
#
# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/8ea8ea35c518d06b72de4cf1d528e7a2d16f104c/src/binary16/log1p/log1pf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

__all__ = ["log1p"]

import typing

from .. import utils

clut: typing.Final[utils.Constant[tuple[typing.Literal[448]], utils.float32]] = (
    utils.Constant(
        lambda xp, device, shape: xp.stack(
            [
                xp.full(shape, 1928.375, dtype=xp.float32, device=device),
                xp.full(shape, -7.5644326, dtype=xp.float32, device=device),
                xp.full(shape, 1725.375, dtype=xp.float32, device=device),
                xp.full(shape, -7.4531994, dtype=xp.float32, device=device),
                xp.full(shape, 1561.0, dtype=xp.float32, device=device),
                xp.full(shape, -7.3530817, dtype=xp.float32, device=device),
                xp.full(shape, 1425.125, dtype=xp.float32, device=device),
                xp.full(shape, -7.2620144, dtype=xp.float32, device=device),
                xp.full(shape, 1311.125, dtype=xp.float32, device=device),
                xp.full(shape, -7.1786404, dtype=xp.float32, device=device),
                xp.full(shape, 1214.0, dtype=xp.float32, device=device),
                xp.full(shape, -7.1016755, dtype=xp.float32, device=device),
                xp.full(shape, 1130.25, dtype=xp.float32, device=device),
                xp.full(shape, -7.030194, dtype=xp.float32, device=device),
                xp.full(shape, 1057.25, dtype=xp.float32, device=device),
                xp.full(shape, -6.963426, dtype=xp.float32, device=device),
                xp.full(shape, 964.1875, dtype=xp.float32, device=device),
                xp.full(shape, -6.8712854, dtype=xp.float32, device=device),
                xp.full(shape, 862.6875, dtype=xp.float32, device=device),
                xp.full(shape, -6.760052, dtype=xp.float32, device=device),
                xp.full(shape, 780.5, dtype=xp.float32, device=device),
                xp.full(shape, -6.6599345, dtype=xp.float32, device=device),
                xp.full(shape, 712.5625, dtype=xp.float32, device=device),
                xp.full(shape, -6.568867, dtype=xp.float32, device=device),
                xp.full(shape, 655.5625, dtype=xp.float32, device=device),
                xp.full(shape, -6.485493, dtype=xp.float32, device=device),
                xp.full(shape, 607.0, dtype=xp.float32, device=device),
                xp.full(shape, -6.4085283, dtype=xp.float32, device=device),
                xp.full(shape, 565.125, dtype=xp.float32, device=device),
                xp.full(shape, -6.3370466, dtype=xp.float32, device=device),
                xp.full(shape, 528.625, dtype=xp.float32, device=device),
                xp.full(shape, -6.270279, dtype=xp.float32, device=device),
                xp.full(shape, 482.09375, dtype=xp.float32, device=device),
                xp.full(shape, -6.1781383, dtype=xp.float32, device=device),
                xp.full(shape, 431.34375, dtype=xp.float32, device=device),
                xp.full(shape, -6.066905, dtype=xp.float32, device=device),
                xp.full(shape, 390.25, dtype=xp.float32, device=device),
                xp.full(shape, -5.9667873, dtype=xp.float32, device=device),
                xp.full(shape, 356.28125, dtype=xp.float32, device=device),
                xp.full(shape, -5.87572, dtype=xp.float32, device=device),
                xp.full(shape, 327.78125, dtype=xp.float32, device=device),
                xp.full(shape, -5.792346, dtype=xp.float32, device=device),
                xp.full(shape, 303.5, dtype=xp.float32, device=device),
                xp.full(shape, -5.715381, dtype=xp.float32, device=device),
                xp.full(shape, 282.5625, dtype=xp.float32, device=device),
                xp.full(shape, -5.6438994, dtype=xp.float32, device=device),
                xp.full(shape, 264.3125, dtype=xp.float32, device=device),
                xp.full(shape, -5.5771317, dtype=xp.float32, device=device),
                xp.full(shape, 241.04688, dtype=xp.float32, device=device),
                xp.full(shape, -5.484991, dtype=xp.float32, device=device),
                xp.full(shape, 215.67188, dtype=xp.float32, device=device),
                xp.full(shape, -5.373758, dtype=xp.float32, device=device),
                xp.full(shape, 195.125, dtype=xp.float32, device=device),
                xp.full(shape, -5.27364, dtype=xp.float32, device=device),
                xp.full(shape, 178.14063, dtype=xp.float32, device=device),
                xp.full(shape, -5.182573, dtype=xp.float32, device=device),
                xp.full(shape, 163.89063, dtype=xp.float32, device=device),
                xp.full(shape, -5.099199, dtype=xp.float32, device=device),
                xp.full(shape, 151.75, dtype=xp.float32, device=device),
                xp.full(shape, -5.022234, dtype=xp.float32, device=device),
                xp.full(shape, 141.28125, dtype=xp.float32, device=device),
                xp.full(shape, -4.9507523, dtype=xp.float32, device=device),
                xp.full(shape, 132.15625, dtype=xp.float32, device=device),
                xp.full(shape, -4.8839846, dtype=xp.float32, device=device),
                xp.full(shape, 120.52344, dtype=xp.float32, device=device),
                xp.full(shape, -4.791844, dtype=xp.float32, device=device),
                xp.full(shape, 107.83594, dtype=xp.float32, device=device),
                xp.full(shape, -4.6806107, dtype=xp.float32, device=device),
                xp.full(shape, 97.5625, dtype=xp.float32, device=device),
                xp.full(shape, -4.580493, dtype=xp.float32, device=device),
                xp.full(shape, 89.07031, dtype=xp.float32, device=device),
                xp.full(shape, -4.4894257, dtype=xp.float32, device=device),
                xp.full(shape, 81.94531, dtype=xp.float32, device=device),
                xp.full(shape, -4.4060516, dtype=xp.float32, device=device),
                xp.full(shape, 75.875, dtype=xp.float32, device=device),
                xp.full(shape, -4.329087, dtype=xp.float32, device=device),
                xp.full(shape, 70.640625, dtype=xp.float32, device=device),
                xp.full(shape, -4.257605, dtype=xp.float32, device=device),
                xp.full(shape, 66.078125, dtype=xp.float32, device=device),
                xp.full(shape, -4.1908374, dtype=xp.float32, device=device),
                xp.full(shape, 60.26172, dtype=xp.float32, device=device),
                xp.full(shape, -4.0986967, dtype=xp.float32, device=device),
                xp.full(shape, 53.91797, dtype=xp.float32, device=device),
                xp.full(shape, -3.9874637, dtype=xp.float32, device=device),
                xp.full(shape, 48.78125, dtype=xp.float32, device=device),
                xp.full(shape, -3.8873458, dtype=xp.float32, device=device),
                xp.full(shape, 44.535156, dtype=xp.float32, device=device),
                xp.full(shape, -3.7962787, dtype=xp.float32, device=device),
                xp.full(shape, 40.972656, dtype=xp.float32, device=device),
                xp.full(shape, -3.7129047, dtype=xp.float32, device=device),
                xp.full(shape, 37.9375, dtype=xp.float32, device=device),
                xp.full(shape, -3.6359398, dtype=xp.float32, device=device),
                xp.full(shape, 35.320313, dtype=xp.float32, device=device),
                xp.full(shape, -3.5644581, dtype=xp.float32, device=device),
                xp.full(shape, 33.039063, dtype=xp.float32, device=device),
                xp.full(shape, -3.4976904, dtype=xp.float32, device=device),
                xp.full(shape, 30.13086, dtype=xp.float32, device=device),
                xp.full(shape, -3.4055498, dtype=xp.float32, device=device),
                xp.full(shape, 26.958984, dtype=xp.float32, device=device),
                xp.full(shape, -3.2943165, dtype=xp.float32, device=device),
                xp.full(shape, 24.390625, dtype=xp.float32, device=device),
                xp.full(shape, -3.1941986, dtype=xp.float32, device=device),
                xp.full(shape, 22.267578, dtype=xp.float32, device=device),
                xp.full(shape, -3.1031315, dtype=xp.float32, device=device),
                xp.full(shape, 20.486328, dtype=xp.float32, device=device),
                xp.full(shape, -3.0197575, dtype=xp.float32, device=device),
                xp.full(shape, 18.96875, dtype=xp.float32, device=device),
                xp.full(shape, -2.9427927, dtype=xp.float32, device=device),
                xp.full(shape, 17.660156, dtype=xp.float32, device=device),
                xp.full(shape, -2.871311, dtype=xp.float32, device=device),
                xp.full(shape, 16.519531, dtype=xp.float32, device=device),
                xp.full(shape, -2.8045433, dtype=xp.float32, device=device),
                xp.full(shape, 15.06543, dtype=xp.float32, device=device),
                xp.full(shape, -2.7124026, dtype=xp.float32, device=device),
                xp.full(shape, 13.479492, dtype=xp.float32, device=device),
                xp.full(shape, -2.6011693, dtype=xp.float32, device=device),
                xp.full(shape, 12.1953125, dtype=xp.float32, device=device),
                xp.full(shape, -2.5010514, dtype=xp.float32, device=device),
                xp.full(shape, 11.133789, dtype=xp.float32, device=device),
                xp.full(shape, -2.4099844, dtype=xp.float32, device=device),
                xp.full(shape, 10.243164, dtype=xp.float32, device=device),
                xp.full(shape, -2.3266103, dtype=xp.float32, device=device),
                xp.full(shape, 9.484375, dtype=xp.float32, device=device),
                xp.full(shape, -2.2496455, dtype=xp.float32, device=device),
                xp.full(shape, 8.830078, dtype=xp.float32, device=device),
                xp.full(shape, -2.1781638, dtype=xp.float32, device=device),
                xp.full(shape, 8.259766, dtype=xp.float32, device=device),
                xp.full(shape, -2.111396, dtype=xp.float32, device=device),
                xp.full(shape, 7.532715, dtype=xp.float32, device=device),
                xp.full(shape, -2.0192554, dtype=xp.float32, device=device),
                xp.full(shape, 6.739746, dtype=xp.float32, device=device),
                xp.full(shape, -1.9080222, dtype=xp.float32, device=device),
                xp.full(shape, 6.0976563, dtype=xp.float32, device=device),
                xp.full(shape, -1.8079044, dtype=xp.float32, device=device),
                xp.full(shape, 5.5668945, dtype=xp.float32, device=device),
                xp.full(shape, -1.7168373, dtype=xp.float32, device=device),
                xp.full(shape, 5.121582, dtype=xp.float32, device=device),
                xp.full(shape, -1.6334633, dtype=xp.float32, device=device),
                xp.full(shape, 4.7421875, dtype=xp.float32, device=device),
                xp.full(shape, -1.5564984, dtype=xp.float32, device=device),
                xp.full(shape, 4.415039, dtype=xp.float32, device=device),
                xp.full(shape, -1.4850166, dtype=xp.float32, device=device),
                xp.full(shape, 4.129883, dtype=xp.float32, device=device),
                xp.full(shape, -1.418249, dtype=xp.float32, device=device),
                xp.full(shape, 3.7663574, dtype=xp.float32, device=device),
                xp.full(shape, -1.3261082, dtype=xp.float32, device=device),
                xp.full(shape, 3.369873, dtype=xp.float32, device=device),
                xp.full(shape, -1.214875, dtype=xp.float32, device=device),
                xp.full(shape, 3.0488281, dtype=xp.float32, device=device),
                xp.full(shape, -1.1147572, dtype=xp.float32, device=device),
                xp.full(shape, 2.7834473, dtype=xp.float32, device=device),
                xp.full(shape, -1.0236901, dtype=xp.float32, device=device),
                xp.full(shape, 2.560791, dtype=xp.float32, device=device),
                xp.full(shape, -0.9403162, dtype=xp.float32, device=device),
                xp.full(shape, 2.3710938, dtype=xp.float32, device=device),
                xp.full(shape, -0.86335135, dtype=xp.float32, device=device),
                xp.full(shape, 2.2075195, dtype=xp.float32, device=device),
                xp.full(shape, -0.79186946, dtype=xp.float32, device=device),
                xp.full(shape, 2.0649414, dtype=xp.float32, device=device),
                xp.full(shape, -0.7251018, dtype=xp.float32, device=device),
                xp.full(shape, 1.8831787, dtype=xp.float32, device=device),
                xp.full(shape, -0.6329611, dtype=xp.float32, device=device),
                xp.full(shape, 1.6849365, dtype=xp.float32, device=device),
                xp.full(shape, -0.52172786, dtype=xp.float32, device=device),
                xp.full(shape, 1.5244141, dtype=xp.float32, device=device),
                xp.full(shape, -0.4216101, dtype=xp.float32, device=device),
                xp.full(shape, 1.3917236, dtype=xp.float32, device=device),
                xp.full(shape, -0.33054298, dtype=xp.float32, device=device),
                xp.full(shape, 1.2803955, dtype=xp.float32, device=device),
                xp.full(shape, -0.24716902, dtype=xp.float32, device=device),
                xp.full(shape, 1.1855469, dtype=xp.float32, device=device),
                xp.full(shape, -0.17020416, dtype=xp.float32, device=device),
                xp.full(shape, 1.1037598, dtype=xp.float32, device=device),
                xp.full(shape, -0.09872232, dtype=xp.float32, device=device),
                xp.full(shape, 1.0324707, dtype=xp.float32, device=device),
                xp.full(shape, -0.03195467, dtype=xp.float32, device=device),
                xp.full(shape, 0.94158936, dtype=xp.float32, device=device),
                xp.full(shape, 0.060186043, dtype=xp.float32, device=device),
                xp.full(shape, 0.84246826, dtype=xp.float32, device=device),
                xp.full(shape, 0.1714193, dtype=xp.float32, device=device),
                xp.full(shape, 0.76220703, dtype=xp.float32, device=device),
                xp.full(shape, 0.2715371, dtype=xp.float32, device=device),
                xp.full(shape, 0.6958618, dtype=xp.float32, device=device),
                xp.full(shape, 0.3626042, dtype=xp.float32, device=device),
                xp.full(shape, 0.64019775, dtype=xp.float32, device=device),
                xp.full(shape, 0.44597816, dtype=xp.float32, device=device),
                xp.full(shape, 0.59277344, dtype=xp.float32, device=device),
                xp.full(shape, 0.522943, dtype=xp.float32, device=device),
                xp.full(shape, 0.5518799, dtype=xp.float32, device=device),
                xp.full(shape, 0.5944249, dtype=xp.float32, device=device),
                xp.full(shape, 0.51623535, dtype=xp.float32, device=device),
                xp.full(shape, 0.66119254, dtype=xp.float32, device=device),
                xp.full(shape, 0.47079468, dtype=xp.float32, device=device),
                xp.full(shape, 0.7533332, dtype=xp.float32, device=device),
                xp.full(shape, 0.42123413, dtype=xp.float32, device=device),
                xp.full(shape, 0.8645665, dtype=xp.float32, device=device),
                xp.full(shape, 0.38110352, dtype=xp.float32, device=device),
                xp.full(shape, 0.96468425, dtype=xp.float32, device=device),
                xp.full(shape, 0.3479309, dtype=xp.float32, device=device),
                xp.full(shape, 1.0557514, dtype=xp.float32, device=device),
                xp.full(shape, 0.32009888, dtype=xp.float32, device=device),
                xp.full(shape, 1.1391253, dtype=xp.float32, device=device),
                xp.full(shape, 0.29638672, dtype=xp.float32, device=device),
                xp.full(shape, 1.2160902, dtype=xp.float32, device=device),
                xp.full(shape, 0.27593994, dtype=xp.float32, device=device),
                xp.full(shape, 1.2875721, dtype=xp.float32, device=device),
                xp.full(shape, 0.25811768, dtype=xp.float32, device=device),
                xp.full(shape, 1.3543397, dtype=xp.float32, device=device),
                xp.full(shape, 0.23539734, dtype=xp.float32, device=device),
                xp.full(shape, 1.4464804, dtype=xp.float32, device=device),
                xp.full(shape, 0.21061707, dtype=xp.float32, device=device),
                xp.full(shape, 1.5577137, dtype=xp.float32, device=device),
                xp.full(shape, 0.19055176, dtype=xp.float32, device=device),
                xp.full(shape, 1.6578314, dtype=xp.float32, device=device),
                xp.full(shape, 0.17396545, dtype=xp.float32, device=device),
                xp.full(shape, 1.7488986, dtype=xp.float32, device=device),
                xp.full(shape, 0.16004944, dtype=xp.float32, device=device),
                xp.full(shape, 1.8322725, dtype=xp.float32, device=device),
                xp.full(shape, 0.14819336, dtype=xp.float32, device=device),
                xp.full(shape, 1.9092374, dtype=xp.float32, device=device),
                xp.full(shape, 0.13796997, dtype=xp.float32, device=device),
                xp.full(shape, 1.9807193, dtype=xp.float32, device=device),
                xp.full(shape, 0.12905884, dtype=xp.float32, device=device),
                xp.full(shape, 2.047487, dtype=xp.float32, device=device),
                xp.full(shape, 0.11769867, dtype=xp.float32, device=device),
                xp.full(shape, 2.1396277, dtype=xp.float32, device=device),
                xp.full(shape, 0.10530853, dtype=xp.float32, device=device),
                xp.full(shape, 2.250861, dtype=xp.float32, device=device),
                xp.full(shape, 0.09527588, dtype=xp.float32, device=device),
                xp.full(shape, 2.3509786, dtype=xp.float32, device=device),
                xp.full(shape, 0.08698273, dtype=xp.float32, device=device),
                xp.full(shape, 2.442046, dtype=xp.float32, device=device),
                xp.full(shape, 0.08002472, dtype=xp.float32, device=device),
                xp.full(shape, 2.5254197, dtype=xp.float32, device=device),
                xp.full(shape, 0.07409668, dtype=xp.float32, device=device),
                xp.full(shape, 2.6023846, dtype=xp.float32, device=device),
                xp.full(shape, 0.068984985, dtype=xp.float32, device=device),
                xp.full(shape, 2.6738665, dtype=xp.float32, device=device),
                xp.full(shape, 0.06452942, dtype=xp.float32, device=device),
                xp.full(shape, 2.7406342, dtype=xp.float32, device=device),
                xp.full(shape, 0.058849335, dtype=xp.float32, device=device),
                xp.full(shape, 2.8327749, dtype=xp.float32, device=device),
                xp.full(shape, 0.052654266, dtype=xp.float32, device=device),
                xp.full(shape, 2.944008, dtype=xp.float32, device=device),
                xp.full(shape, 0.04763794, dtype=xp.float32, device=device),
                xp.full(shape, 3.0441258, dtype=xp.float32, device=device),
                xp.full(shape, 0.043491364, dtype=xp.float32, device=device),
                xp.full(shape, 3.135193, dtype=xp.float32, device=device),
                xp.full(shape, 0.04001236, dtype=xp.float32, device=device),
                xp.full(shape, 3.218567, dtype=xp.float32, device=device),
                xp.full(shape, 0.03704834, dtype=xp.float32, device=device),
                xp.full(shape, 3.2955317, dtype=xp.float32, device=device),
                xp.full(shape, 0.034492493, dtype=xp.float32, device=device),
                xp.full(shape, 3.3670137, dtype=xp.float32, device=device),
                xp.full(shape, 0.03226471, dtype=xp.float32, device=device),
                xp.full(shape, 3.4337814, dtype=xp.float32, device=device),
                xp.full(shape, 0.029424667, dtype=xp.float32, device=device),
                xp.full(shape, 3.525922, dtype=xp.float32, device=device),
                xp.full(shape, 0.026327133, dtype=xp.float32, device=device),
                xp.full(shape, 3.6371553, dtype=xp.float32, device=device),
                xp.full(shape, 0.02381897, dtype=xp.float32, device=device),
                xp.full(shape, 3.737273, dtype=xp.float32, device=device),
                xp.full(shape, 0.021745682, dtype=xp.float32, device=device),
                xp.full(shape, 3.8283403, dtype=xp.float32, device=device),
                xp.full(shape, 0.02000618, dtype=xp.float32, device=device),
                xp.full(shape, 3.911714, dtype=xp.float32, device=device),
                xp.full(shape, 0.01852417, dtype=xp.float32, device=device),
                xp.full(shape, 3.988679, dtype=xp.float32, device=device),
                xp.full(shape, 0.017246246, dtype=xp.float32, device=device),
                xp.full(shape, 4.060161, dtype=xp.float32, device=device),
                xp.full(shape, 0.016132355, dtype=xp.float32, device=device),
                xp.full(shape, 4.126929, dtype=xp.float32, device=device),
                xp.full(shape, 0.014712334, dtype=xp.float32, device=device),
                xp.full(shape, 4.2190695, dtype=xp.float32, device=device),
                xp.full(shape, 0.013163567, dtype=xp.float32, device=device),
                xp.full(shape, 4.3303027, dtype=xp.float32, device=device),
                xp.full(shape, 0.011909485, dtype=xp.float32, device=device),
                xp.full(shape, 4.4304204, dtype=xp.float32, device=device),
                xp.full(shape, 0.010872841, dtype=xp.float32, device=device),
                xp.full(shape, 4.5214877, dtype=xp.float32, device=device),
                xp.full(shape, 0.01000309, dtype=xp.float32, device=device),
                xp.full(shape, 4.6048613, dtype=xp.float32, device=device),
                xp.full(shape, 0.009262085, dtype=xp.float32, device=device),
                xp.full(shape, 4.681826, dtype=xp.float32, device=device),
                xp.full(shape, 0.008623123, dtype=xp.float32, device=device),
                xp.full(shape, 4.7533083, dtype=xp.float32, device=device),
                xp.full(shape, 0.008066177, dtype=xp.float32, device=device),
                xp.full(shape, 4.820076, dtype=xp.float32, device=device),
                xp.full(shape, 0.007356167, dtype=xp.float32, device=device),
                xp.full(shape, 4.9122167, dtype=xp.float32, device=device),
                xp.full(shape, 0.0065817833, dtype=xp.float32, device=device),
                xp.full(shape, 5.02345, dtype=xp.float32, device=device),
                xp.full(shape, 0.0059547424, dtype=xp.float32, device=device),
                xp.full(shape, 5.1235676, dtype=xp.float32, device=device),
                xp.full(shape, 0.0054364204, dtype=xp.float32, device=device),
                xp.full(shape, 5.214635, dtype=xp.float32, device=device),
                xp.full(shape, 0.005001545, dtype=xp.float32, device=device),
                xp.full(shape, 5.2980084, dtype=xp.float32, device=device),
                xp.full(shape, 0.0046310425, dtype=xp.float32, device=device),
                xp.full(shape, 5.3749733, dtype=xp.float32, device=device),
                xp.full(shape, 0.0043115616, dtype=xp.float32, device=device),
                xp.full(shape, 5.4464555, dtype=xp.float32, device=device),
                xp.full(shape, 0.0040330887, dtype=xp.float32, device=device),
                xp.full(shape, 5.513223, dtype=xp.float32, device=device),
                xp.full(shape, 0.0036780834, dtype=xp.float32, device=device),
                xp.full(shape, 5.605364, dtype=xp.float32, device=device),
                xp.full(shape, 0.0032908916, dtype=xp.float32, device=device),
                xp.full(shape, 5.716597, dtype=xp.float32, device=device),
                xp.full(shape, 0.0029773712, dtype=xp.float32, device=device),
                xp.full(shape, 5.816715, dtype=xp.float32, device=device),
                xp.full(shape, 0.0027182102, dtype=xp.float32, device=device),
                xp.full(shape, 5.907782, dtype=xp.float32, device=device),
                xp.full(shape, 0.0025007725, dtype=xp.float32, device=device),
                xp.full(shape, 5.9911556, dtype=xp.float32, device=device),
                xp.full(shape, 0.0023155212, dtype=xp.float32, device=device),
                xp.full(shape, 6.0681205, dtype=xp.float32, device=device),
                xp.full(shape, 0.0021557808, dtype=xp.float32, device=device),
                xp.full(shape, 6.1396027, dtype=xp.float32, device=device),
                xp.full(shape, 0.0020165443, dtype=xp.float32, device=device),
                xp.full(shape, 6.2063704, dtype=xp.float32, device=device),
                xp.full(shape, 0.0018390417, dtype=xp.float32, device=device),
                xp.full(shape, 6.298511, dtype=xp.float32, device=device),
                xp.full(shape, 0.0016454458, dtype=xp.float32, device=device),
                xp.full(shape, 6.4097443, dtype=xp.float32, device=device),
                xp.full(shape, 0.0014886856, dtype=xp.float32, device=device),
                xp.full(shape, 6.509862, dtype=xp.float32, device=device),
                xp.full(shape, 0.0013591051, dtype=xp.float32, device=device),
                xp.full(shape, 6.6009293, dtype=xp.float32, device=device),
                xp.full(shape, 0.0012503862, dtype=xp.float32, device=device),
                xp.full(shape, 6.684303, dtype=xp.float32, device=device),
                xp.full(shape, 0.0011577606, dtype=xp.float32, device=device),
                xp.full(shape, 6.7612677, dtype=xp.float32, device=device),
                xp.full(shape, 0.0010778904, dtype=xp.float32, device=device),
                xp.full(shape, 6.8327494, dtype=xp.float32, device=device),
                xp.full(shape, 0.0010082722, dtype=xp.float32, device=device),
                xp.full(shape, 6.8995175, dtype=xp.float32, device=device),
                xp.full(shape, 0.00091952085, dtype=xp.float32, device=device),
                xp.full(shape, 6.991658, dtype=xp.float32, device=device),
                xp.full(shape, 0.0008227229, dtype=xp.float32, device=device),
                xp.full(shape, 7.1028914, dtype=xp.float32, device=device),
                xp.full(shape, 0.0007443428, dtype=xp.float32, device=device),
                xp.full(shape, 7.203009, dtype=xp.float32, device=device),
                xp.full(shape, 0.00067955256, dtype=xp.float32, device=device),
                xp.full(shape, 7.2940764, dtype=xp.float32, device=device),
                xp.full(shape, 0.0006251931, dtype=xp.float32, device=device),
                xp.full(shape, 7.37745, dtype=xp.float32, device=device),
                xp.full(shape, 0.0005788803, dtype=xp.float32, device=device),
                xp.full(shape, 7.454415, dtype=xp.float32, device=device),
                xp.full(shape, 0.0005389452, dtype=xp.float32, device=device),
                xp.full(shape, 7.525897, dtype=xp.float32, device=device),
                xp.full(shape, 0.0005041361, dtype=xp.float32, device=device),
                xp.full(shape, 7.5926647, dtype=xp.float32, device=device),
                xp.full(shape, 0.00045976043, dtype=xp.float32, device=device),
                xp.full(shape, 7.6848054, dtype=xp.float32, device=device),
                xp.full(shape, 0.00041136146, dtype=xp.float32, device=device),
                xp.full(shape, 7.7960386, dtype=xp.float32, device=device),
                xp.full(shape, 0.0003721714, dtype=xp.float32, device=device),
                xp.full(shape, 7.8961563, dtype=xp.float32, device=device),
                xp.full(shape, 0.00033977628, dtype=xp.float32, device=device),
                xp.full(shape, 7.9872236, dtype=xp.float32, device=device),
                xp.full(shape, 0.00031259656, dtype=xp.float32, device=device),
                xp.full(shape, 8.070598, dtype=xp.float32, device=device),
                xp.full(shape, 0.00028944016, dtype=xp.float32, device=device),
                xp.full(shape, 8.147562, dtype=xp.float32, device=device),
                xp.full(shape, 0.0002694726, dtype=xp.float32, device=device),
                xp.full(shape, 8.219045, dtype=xp.float32, device=device),
                xp.full(shape, 0.00025206804, dtype=xp.float32, device=device),
                xp.full(shape, 8.285812, dtype=xp.float32, device=device),
                xp.full(shape, 0.00022988021, dtype=xp.float32, device=device),
                xp.full(shape, 8.377953, dtype=xp.float32, device=device),
                xp.full(shape, 0.00020568073, dtype=xp.float32, device=device),
                xp.full(shape, 8.489186, dtype=xp.float32, device=device),
                xp.full(shape, 0.0001860857, dtype=xp.float32, device=device),
                xp.full(shape, 8.589304, dtype=xp.float32, device=device),
                xp.full(shape, 0.00016988814, dtype=xp.float32, device=device),
                xp.full(shape, 8.680371, dtype=xp.float32, device=device),
                xp.full(shape, 0.00015629828, dtype=xp.float32, device=device),
                xp.full(shape, 8.763744, dtype=xp.float32, device=device),
                xp.full(shape, 0.00014472008, dtype=xp.float32, device=device),
                xp.full(shape, 8.84071, dtype=xp.float32, device=device),
                xp.full(shape, 0.0001347363, dtype=xp.float32, device=device),
                xp.full(shape, 8.912191, dtype=xp.float32, device=device),
                xp.full(shape, 0.00012603402, dtype=xp.float32, device=device),
                xp.full(shape, 8.978959, dtype=xp.float32, device=device),
                xp.full(shape, 0.00011494011, dtype=xp.float32, device=device),
                xp.full(shape, 9.0711, dtype=xp.float32, device=device),
                xp.full(shape, 0.000102840364, dtype=xp.float32, device=device),
                xp.full(shape, 9.182333, dtype=xp.float32, device=device),
                xp.full(shape, 9.304285e-5, dtype=xp.float32, device=device),
                xp.full(shape, 9.282451, dtype=xp.float32, device=device),
                xp.full(shape, 8.494407e-5, dtype=xp.float32, device=device),
                xp.full(shape, 9.373518, dtype=xp.float32, device=device),
                xp.full(shape, 7.814914e-5, dtype=xp.float32, device=device),
                xp.full(shape, 9.456892, dtype=xp.float32, device=device),
                xp.full(shape, 7.236004e-5, dtype=xp.float32, device=device),
                xp.full(shape, 9.533856, dtype=xp.float32, device=device),
                xp.full(shape, 6.736815e-5, dtype=xp.float32, device=device),
                xp.full(shape, 9.605339, dtype=xp.float32, device=device),
                xp.full(shape, 6.301701e-5, dtype=xp.float32, device=device),
                xp.full(shape, 9.672107, dtype=xp.float32, device=device),
                xp.full(shape, 5.7470053e-5, dtype=xp.float32, device=device),
                xp.full(shape, 9.764247, dtype=xp.float32, device=device),
                xp.full(shape, 5.1420182e-5, dtype=xp.float32, device=device),
                xp.full(shape, 9.875481, dtype=xp.float32, device=device),
                xp.full(shape, 4.6521425e-5, dtype=xp.float32, device=device),
                xp.full(shape, 9.975598, dtype=xp.float32, device=device),
                xp.full(shape, 4.2472035e-5, dtype=xp.float32, device=device),
                xp.full(shape, 10.066665, dtype=xp.float32, device=device),
                xp.full(shape, 3.907457e-5, dtype=xp.float32, device=device),
                xp.full(shape, 10.150039, dtype=xp.float32, device=device),
                xp.full(shape, 3.618002e-5, dtype=xp.float32, device=device),
                xp.full(shape, 10.227004, dtype=xp.float32, device=device),
                xp.full(shape, 3.3684075e-5, dtype=xp.float32, device=device),
                xp.full(shape, 10.298486, dtype=xp.float32, device=device),
                xp.full(shape, 3.1508505e-5, dtype=xp.float32, device=device),
                xp.full(shape, 10.365253, dtype=xp.float32, device=device),
                xp.full(shape, 2.8735027e-5, dtype=xp.float32, device=device),
                xp.full(shape, 10.457395, dtype=xp.float32, device=device),
                xp.full(shape, 2.5710091e-5, dtype=xp.float32, device=device),
                xp.full(shape, 10.568627, dtype=xp.float32, device=device),
                xp.full(shape, 2.3260713e-5, dtype=xp.float32, device=device),
                xp.full(shape, 10.668745, dtype=xp.float32, device=device),
                xp.full(shape, 2.1236017e-5, dtype=xp.float32, device=device),
                xp.full(shape, 10.759812, dtype=xp.float32, device=device),
                xp.full(shape, 1.9537285e-5, dtype=xp.float32, device=device),
                xp.full(shape, 10.843186, dtype=xp.float32, device=device),
                xp.full(shape, 1.809001e-5, dtype=xp.float32, device=device),
                xp.full(shape, 10.920151, dtype=xp.float32, device=device),
                xp.full(shape, 1.6842037e-5, dtype=xp.float32, device=device),
                xp.full(shape, 10.991633, dtype=xp.float32, device=device),
                xp.full(shape, 1.5754253e-5, dtype=xp.float32, device=device),
                xp.full(shape, 11.058401, dtype=xp.float32, device=device),
                xp.full(shape, 1.4367513e-5, dtype=xp.float32, device=device),
                xp.full(shape, 11.150541, dtype=xp.float32, device=device),
                xp.full(shape, 1.28550455e-5, dtype=xp.float32, device=device),
                xp.full(shape, 11.261775, dtype=xp.float32, device=device),
                xp.full(shape, 1.1630356e-5, dtype=xp.float32, device=device),
                xp.full(shape, 11.361893, dtype=xp.float32, device=device),
                xp.full(shape, 1.0618009e-5, dtype=xp.float32, device=device),
                xp.full(shape, 11.45296, dtype=xp.float32, device=device),
                xp.full(shape, 9.7686425e-6, dtype=xp.float32, device=device),
                xp.full(shape, 11.536333, dtype=xp.float32, device=device),
                xp.full(shape, 9.045005e-6, dtype=xp.float32, device=device),
                xp.full(shape, 11.613298, dtype=xp.float32, device=device),
                xp.full(shape, 8.421019e-6, dtype=xp.float32, device=device),
                xp.full(shape, 11.68478, dtype=xp.float32, device=device),
                xp.full(shape, 7.877126e-6, dtype=xp.float32, device=device),
                xp.full(shape, 11.751548, dtype=xp.float32, device=device),
            ],
            axis=0,
        )
    )
)


def log1p_small[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float32],
) -> utils.ShapedArray[Shape, Device, utils.float32]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    c3: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    c3 = utils.mul_add_float32(
        xp,
        x,
        xp.full(shape, -0.25, dtype=xp.float32, device=device),
        xp.full(shape, 0.33333334, dtype=xp.float32, device=device),
    )
    c2: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    c2 = utils.mul_add_float32(
        xp, x, c3, xp.full(shape, -0.5, dtype=xp.float32, device=device)
    )
    res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    res = utils.mul_add_float32(xp, x, (x) * (c2), x)
    out = res
    return out
    return out


def log1p[Shape: tuple[int, ...], Device: utils.Device](
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    """Correctly-rounded biased logarithm function for binary16 value."""
    xp = utils.array_namespace(x)
    (x,) = xp.broadcast_arrays(x)
    shape = x.shape
    device = x.device
    out = log1p_impl(xp, shape, device, x)
    return out


def log1p_impl[Shape: tuple[int, ...], Device: utils.Device](
    xp: utils.ArrayNamespace[utils.ShapedArray, utils.DType, Device],
    shape: Shape,
    device: Device,
    x: utils.ShapedArray[Shape, Device, utils.float16],
) -> utils.ShapedArray[Shape, Device, utils.float16]:
    x = utils._copy_array(xp, x)
    out: utils.ShapedArray[Shape, Device, utils.float16] = xp.zeros(
        shape, dtype=utils._float16(xp), device=device
    )
    v: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
        shape, dtype=xp.float32, device=device
    )
    v = xp.astype(x, xp.float32)
    u: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    u = utils._view_float32_as_uint32(xp, v)
    au: utils.ShapedArray[Shape, Device, utils.uint32] = xp.zeros(
        shape, dtype=xp.uint32, device=device
    )
    au = (u) & (xp.full(shape, 2147483647, dtype=xp.uint32, device=device))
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
            lambda shape, u: utils._cast_bool(
                xp, (u) >= (xp.full(shape, 3212836864, dtype=xp.uint32, device=device))
            ),
            cond,
            ...,
            shape=shape,
            u=u,
        )
        if xp.any(cond):
            cond_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0 = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 3212836864, dtype=xp.uint32, device=device)),
                ),
                cond_0,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0,
                    lambda shape: xp.full(
                        shape, float("-inf"), dtype=utils._float16(xp), device=device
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
            out = utils._apply_where_with_out(
                xp,
                cond,
                lambda shape: xp.full(
                    shape, float("nan"), dtype=utils._float16(xp), device=device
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
        cond_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, au: utils._cast_bool(
                xp,
                ((au) >> (xp.full(shape, 23, dtype=xp.uint32, device=device)))
                == (xp.full(shape, 255, dtype=xp.uint32, device=device)),
            ),
            cond_0_1,
            ...,
            shape=shape,
            au=au,
        )
        if xp.any(cond_0_1):
            out = utils._apply_where_with_out(
                xp, cond_0_1, lambda shape, x: (x) + (x), out, ..., shape=shape, x=x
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
            lambda shape, au: utils._cast_bool(
                xp, (au) < (xp.full(shape, 1023410176, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2,
            ...,
            shape=shape,
            au=au,
        )
        if xp.any(cond_0_1_2):
            res: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            impure: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
                shape, dtype=xp.float32, device=device
            )
            impure = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, v: log1p_small(xp, shape, device, v),
                impure,
                ...,
                shape=shape,
                v=v,
            )
            res = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, impure: impure,
                res,
                ...,
                shape=shape,
                impure=impure,
            )
            cond_0_0: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 3149897728, dtype=xp.uint32, device=device)),
                ),
                cond_0_0,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0,
                    lambda shape: xp.full(
                        shape, -0.005863, dtype=utils._float16(xp), device=device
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

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 3170590720, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1,
                    lambda shape: xp.full(
                        shape, -0.03117, dtype=utils._float16(xp), device=device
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

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, u: utils._cast_bool(
                    xp,
                    (u) == (xp.full(shape, 1002463232, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2,
                ...,
                shape=shape,
                u=u,
            )
            if xp.any(cond_0_0_1_2):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2,
                    lambda shape: xp.full(
                        shape, 0.005856, dtype=utils._float16(xp), device=device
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

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            cond_0_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
                shape, dtype=xp.bool, device=device
            )
            cond_0_0_1_2_3 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, au: utils._cast_bool(
                    xp,
                    (au) <= (xp.full(shape, 872415232, dtype=xp.uint32, device=device)),
                ),
                cond_0_0_1_2_3,
                ...,
                shape=shape,
                au=au,
            )
            if xp.any(cond_0_0_1_2_3):
                out = utils._apply_where_with_out(
                    xp,
                    cond_0_0_1_2_3,
                    lambda shape, au, x: xp.astype(
                        xp.where(
                            utils._cast_bool(
                                xp,
                                (au)
                                == (xp.full(shape, 0, dtype=xp.uint32, device=device)),
                            ),
                            xp.astype(x, xp.float32),
                            (xp.astype(x, xp.float32))
                            - (
                                xp.full(
                                    shape, 2.842171e-14, dtype=xp.float32, device=device
                                )
                            ),
                        ),
                        utils._float16(xp),
                    ),
                    out,
                    ...,
                    shape=shape,
                    au=au,
                    x=x,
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

            cond_0_1_2 = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, r_return: ~(r_return),
                cond_0_1_2,
                ...,
                shape=shape,
                r_return=r_return,
            )
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2,
                lambda shape, res: xp.astype(res, utils._float16(xp)),
                out,
                ...,
                shape=shape,
                res=res,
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
        cond_0_1_2_3: utils.ShapedArray[Shape, Device, utils.bool] = xp.zeros(
            shape, dtype=xp.bool, device=device
        )
        cond_0_1_2_3 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, u: utils._cast_bool(
                xp, (u) == (xp.full(shape, 1038909440, dtype=xp.uint32, device=device))
            ),
            cond_0_1_2_3,
            ...,
            shape=shape,
            u=u,
        )
        if xp.any(cond_0_1_2_3):
            out = utils._apply_where_with_out(
                xp,
                cond_0_1_2_3,
                lambda shape: xp.full(
                    shape, 0.1093, dtype=utils._float16(xp), device=device
                ),
                out,
                ...,
                shape=shape,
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
        v = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v: (
                (v) + (xp.full(shape, 1.0, dtype=xp.float32, device=device))
            ),
            v,
            ...,
            shape=shape,
            v=v,
        )
        i: utils.ShapedArray[Shape, Device, utils.int32] = xp.zeros(
            shape, dtype=xp.int32, device=device
        )
        i = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, v: xp.astype(
                (utils._view_float32_as_uint32(xp, v))
                >> (xp.full(shape, 20, dtype=xp.uint32, device=device)),
                xp.int32,
            ),
            i,
            ...,
            shape=shape,
            v=v,
        )
        i = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i: (i) - (xp.full(shape, 928, dtype=xp.int32, device=device)),
            i,
            ...,
            shape=shape,
            i=i,
        )
        z: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        z = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i, v: utils.mul_add_float32(
                xp,
                utils._index_array(
                    xp,
                    utils.Constant.eval(xp, device, clut),
                    (xp.astype(i, xp.uint64))
                    * (xp.full(shape, 2, dtype=xp.uint64, device=device)),
                ),
                v,
                xp.full(shape, -1.0, dtype=xp.float32, device=device),
            ),
            z,
            ...,
            shape=shape,
            i=i,
            v=v,
        )
        impure_0: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        impure_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, i: utils._index_array(
                xp,
                utils.Constant.eval(xp, device, clut),
                (
                    (xp.astype(i, xp.uint64))
                    * (xp.full(shape, 2, dtype=xp.uint64, device=device))
                )
                + (xp.full(shape, 1, dtype=xp.uint64, device=device)),
            ),
            impure_0,
            ...,
            shape=shape,
            i=i,
        )
        impure_0_0: utils.ShapedArray[Shape, Device, utils.float32] = xp.zeros(
            shape, dtype=xp.float32, device=device
        )
        impure_0_0 = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, z: log1p_small(xp, shape, device, z),
            impure_0_0,
            ...,
            shape=shape,
            z=z,
        )
        out = utils._apply_where_with_out(
            xp,
            cond_noreturn,
            lambda shape, impure_0, impure_0_0: xp.astype(
                (impure_0) + (impure_0_0), utils._float16(xp)
            ),
            out,
            ...,
            shape=shape,
            impure_0=impure_0,
            impure_0_0=impure_0_0,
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
    print("not all control flow returned in cr_log1pf16\n", end="")
    raise RuntimeError()
