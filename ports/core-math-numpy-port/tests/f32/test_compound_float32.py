import core_math_pyo3_numpy_port as pyo3
import numpy

from core_math_numpy_port.f32 import cr_compoundf


def test_cr_compoundf_sample():
    from core_math_numpy_port.utils import _check_binary_float32, _samples_float32

    xs1 = _samples_float32()
    xs2 = _samples_float32()
    xs1, xs2 = numpy.repeat(xs1, xs2.size), numpy.tile(xs2, xs1.size)
    _check_binary_float32(xs1, xs2, cr_compoundf, pyo3.f32.cr_compoundf, "cr_compoundf")
