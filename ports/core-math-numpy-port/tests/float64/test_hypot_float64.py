import core_math_pyo3_numpy_port as pyo3
import numpy

from core_math_numpy_port.float64 import cr_hypot


def test_cr_hypot_sample():
    from core_math_numpy_port.utils import _check_binary_float64, _samples_float64

    xs1 = _samples_float64()
    xs2 = _samples_float64()
    xs1, xs2 = numpy.repeat(xs1, xs2.size), numpy.tile(xs2, xs1.size)
    _check_binary_float64(xs1, xs2, cr_hypot, pyo3.float64.cr_hypot, "cr_hypot")


def test_cr_hypot_worst_cases():
    from pathlib import Path

    from core_math_numpy_port.utils import (
        _check_binary_float64,
        _parse_worst_cases_binary_float64,
    )

    xs1, xs2 = _parse_worst_cases_binary_float64(
        Path(Path("core-math-src", "core-math", "src", "binary64", "hypot", "hypot.wc"))
        .read_text()
        .splitlines()
    )
    _check_binary_float64(xs1, xs2, cr_hypot, pyo3.float64.cr_hypot, "cr_hypot")
