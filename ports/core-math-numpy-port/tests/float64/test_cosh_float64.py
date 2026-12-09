# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from pathlib import Path

import core_math_pyo3_numpy_port as pyo3

from core_math_numpy_port.float64 import cosh

from .utils import check_unary_float64, parse_worst_cases_unary_float64, samples_float64


def test_cosh_sample():
    xs = samples_float64()
    check_unary_float64(xs, cosh, pyo3.float64.cosh, "cosh")


def test_cosh_worst_cases():
    xs = parse_worst_cases_unary_float64(
        Path("core-math-src", "core-math", "src", "binary64", "cosh", "cosh.wc")
        .read_text()
        .splitlines()
    )
    check_unary_float64(xs, cosh, pyo3.float64.cosh, "cosh")
