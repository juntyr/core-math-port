# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

import core_math_pyo3_numpy_port as pyo3

from core_math_numpy_port.float32 import sinpi

from .utils import check_unary_float32, samples_float32


def test_sinpi_sample():
    xs = samples_float32()
    check_unary_float32(xs, sinpi, pyo3.float32.sinpi, "sinpi")
