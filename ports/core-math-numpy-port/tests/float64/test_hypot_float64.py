# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from pathlib import Path

import core_math_pyo3_numpy_port as pyo3
import numpy

from core_math_numpy_port.float64 import cr_hypot

from .utils import (
    check_binary_float64,
    parse_worst_cases_binary_float64,
    samples_float64,
)


def test_cr_hypot_sample():
    xs1 = samples_float64()
    xs2 = samples_float64()
    xs1, xs2 = numpy.repeat(xs1, xs2.size), numpy.tile(xs2, xs1.size)
    check_binary_float64(xs1, xs2, cr_hypot, pyo3.float64.cr_hypot, "cr_hypot")


def test_cr_hypot_worst_cases():
    xs1, xs2 = parse_worst_cases_binary_float64(
        Path("core-math-src", "core-math", "src", "binary64", "hypot", "hypot.wc")
        .read_text()
        .splitlines()
    )
    check_binary_float64(xs1, xs2, cr_hypot, pyo3.float64.cr_hypot, "cr_hypot")
