# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import core_math_pyo3_numpy_port as pyo3

from core_math_numpy_port.float32 import cr_asinpif

from .utils import check_unary_float32, samples_float32


def test_cr_asinpif_sample():
    xs = samples_float32()
    check_unary_float32(xs, cr_asinpif, pyo3.float32.cr_asinpif, "cr_asinpif")
