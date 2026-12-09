# Automatically generated using https://github.com/juntyr/core-math-port.
#
# DO NOT EDIT

from pathlib import Path

import core_math_pyo3_numpy_port as pyo3
import numpy

from core_math_numpy_port.float32 import cr_compoundf

from .utils import (
    check_binary_float32,
    parse_worst_cases_binary_float32,
    samples_float32,
)


def test_cr_compoundf_sample():
    xs1 = samples_float32()
    xs2 = samples_float32()
    xs1, xs2 = numpy.repeat(xs1, xs2.size), numpy.tile(xs2, xs1.size)
    check_binary_float32(
        xs1, xs2, cr_compoundf, pyo3.float32.cr_compoundf, "cr_compoundf"
    )


def test_cr_compoundf_worst_cases():
    xs1, xs2 = parse_worst_cases_binary_float32(
        Path(
            "core-math-src", "core-math", "src", "binary32", "compound", "compoundf.wc"
        )
        .read_text()
        .splitlines()
    )
    check_binary_float32(
        xs1, xs2, cr_compoundf, pyo3.float32.cr_compoundf, "cr_compoundf"
    )
