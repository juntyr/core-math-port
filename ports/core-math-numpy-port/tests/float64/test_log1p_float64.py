# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from pathlib import Path

import core_math_pyo3_numpy_port as pyo3

from core_math_numpy_port.float64 import cr_log1p

from .utils import check_unary_float64, parse_worst_cases_unary_float64, samples_float64


def test_cr_log1p_sample():
    xs = samples_float64()
    check_unary_float64(xs, cr_log1p, pyo3.float64.cr_log1p, "cr_log1p")


def test_cr_log1p_worst_cases():
    xs = parse_worst_cases_unary_float64(
        Path("core-math-src", "core-math", "src", "binary64", "log1p", "log1p.wc")
        .read_text()
        .splitlines()
    )
    check_unary_float64(xs, cr_log1p, pyo3.float64.cr_log1p, "cr_log1p")
