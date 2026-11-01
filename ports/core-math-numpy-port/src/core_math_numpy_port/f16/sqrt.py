# Automatically ported from
# https://gitlab.inria.fr/core-math/core-math/-/blob/77792c2c3933e950ae6b058e65018376402f0692/src/binary16/sqrt/sqrtf16.c
# using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import typing
import numpy
def cr_sqrtf16(x: numpy.float16) -> numpy.float16:
    return ((numpy.sqrt((x).astype(numpy.float32, casting='safe'))).astype(numpy.float16, casting='unsafe'))
}
