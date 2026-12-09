# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import core_math_pyo3_numpy_port as pyo3
import numpy

from core_math_numpy_port.float16 import cr_compoundf16

from .utils import check_binary_float16, samples_float16


def test_cr_compoundf16_sample():
    xs1 = samples_float16()
    xs2 = samples_float16()
    xs1, xs2 = numpy.repeat(xs1, xs2.size), numpy.tile(xs2, xs1.size)
    check_binary_float16(
        xs1, xs2, cr_compoundf16, pyo3.float16.cr_compoundf16, "cr_compoundf16"
    )
