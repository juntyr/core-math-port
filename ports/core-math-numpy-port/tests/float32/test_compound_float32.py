import core_math_pyo3_numpy_port as pyo3
import numpy

from core_math_numpy_port.float32 import cr_compoundf


def test_cr_compoundf_sample():
    from core_math_numpy_port.utils import _check_binary_float32, _samples_float32

    xs1 = _samples_float32()
    xs2 = _samples_float32()
    xs1, xs2 = numpy.repeat(xs1, xs2.size), numpy.tile(xs2, xs1.size)
    _check_binary_float32(
        xs1, xs2, cr_compoundf, pyo3.float32.cr_compoundf, "cr_compoundf"
    )


def test_cr_compoundf_worst_cases():
    from pathlib import Path

    from core_math_numpy_port.utils import (
        _check_binary_float32,
        _parse_worst_cases_binary_float32,
    )

    xs1, xs2 = _parse_worst_cases_binary_float32(
        Path(
            "core-math-src", "core-math", "src", "binary32", "compound", "compoundf.wc"
        )
        .read_text()
        .splitlines()
    )
    _check_binary_float32(
        xs1, xs2, cr_compoundf, pyo3.float32.cr_compoundf, "cr_compoundf"
    )
