# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import core_math_pyo3_numpy_port as pyo3

from core_math_numpy_port.float32 import exp10m1

from .utils import check_unary_float32, samples_float32


def test_exp10m1_sample():
    xs = samples_float32()
    check_unary_float32(xs, exp10m1, pyo3.float32.exp10m1, "exp10m1")
