import core_math_pyo3_numpy_port as pyo3

from core_math_numpy_port.float64 import cr_exp10m1


def test_cr_exp10m1_sample():
    from core_math_numpy_port.utils import _check_unary_float64, _samples_float64

    xs = _samples_float64()
    _check_unary_float64(xs, cr_exp10m1, pyo3.float64.cr_exp10m1, "cr_exp10m1")


def test_cr_exp10m1_worst_cases():
    from pathlib import Path

    from core_math_numpy_port.utils import (
        _check_unary_float64,
        _parse_worst_cases_unary_float64,
    )

    xs = _parse_worst_cases_unary_float64(
        Path(
            Path(
                "core-math-src", "core-math", "src", "binary64", "exp10m1", "exp10m1.wc"
            )
        )
        .read_text()
        .splitlines()
    )
    _check_unary_float64(xs, cr_exp10m1, pyo3.float64.cr_exp10m1, "cr_exp10m1")
