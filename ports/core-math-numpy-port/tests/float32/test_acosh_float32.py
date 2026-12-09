# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import core_math_pyo3_numpy_port as pyo3

from core_math_numpy_port.float32 import cr_acoshf

from .utils import check_unary_float32, samples_float32


def test_cr_acoshf_sample():
    xs = samples_float32()
    check_unary_float32(xs, cr_acoshf, pyo3.float32.cr_acoshf, "cr_acoshf")
