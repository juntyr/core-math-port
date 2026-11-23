import core_math_pyo3_numpy_port as pyo3
import numpy

from core_math_numpy_port.f16 import cr_compoundf16


def test_cr_compoundf16_sample():
    from core_math_numpy_port.utils import _samples_float16

    x1 = _samples_float16()
    x2 = _samples_float16()
    x1, x2 = numpy.repeat(x1, x2.size), numpy.tile(x2, x1.size)
    y1 = cr_compoundf16(x1, x2)
    y2 = pyo3.f16.cr_compoundf16(x1, x2)
    assert y1.shape == y2.shape
    assert y1.dtype == y2.dtype
    i = (y1.view(numpy.uint16) == y2.view(numpy.uint16)) | (
        numpy.isnan(y1) & numpy.isnan(y2)
    )
    assert numpy.all(i), (
        f"{numpy.mean(~i):.2%} @ ({x1[numpy.argmax(~i)]}, {x2[numpy.argmax(~i)]})"
    )
