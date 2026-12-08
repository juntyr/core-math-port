import core_math_pyo3_numpy_port as pyo3
import numpy

from core_math_numpy_port.float16 import cr_hypotf16


def test_cr_hypotf16_sample():
    from core_math_numpy_port.utils import _check_binary_float16, _samples_float16

    xs1 = _samples_float16()
    xs2 = _samples_float16()
    xs1, xs2 = numpy.repeat(xs1, xs2.size), numpy.tile(xs2, xs1.size)
    _check_binary_float16(
        xs1, xs2, cr_hypotf16, pyo3.float16.cr_hypotf16, "cr_hypotf16"
    )
