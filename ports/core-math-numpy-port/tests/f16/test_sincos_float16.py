import core_math_pyo3_numpy_port as pyo3
import numpy

from core_math_numpy_port.f16 import cr_sincosf16


def test_cr_sincosf16_exhaustive():
    x = numpy.arange(2**16, dtype=numpy.uint16).view(numpy.float16)
    y11, y12 = cr_sincosf16(x)
    y21, y22 = pyo3.f16.cr_sincosf16(x)
    assert y11.shape == y21.shape
    assert y11.dtype == y21.dtype
    i1 = (y11.view(numpy.uint16) == y21.view(numpy.uint16)) | (
        numpy.isnan(y11) & numpy.isnan(y21)
    )
    assert numpy.all(i1), f"{numpy.mean(~i1):.2%} @ {x[numpy.argmax(~i1)]}"
    assert y12.dtype == y22.dtype
    assert y12.shape == y22.shape
    i2 = (y12.view(numpy.uint16) == y22.view(numpy.uint16)) | (
        numpy.isnan(y12) & numpy.isnan(y22)
    )
    assert numpy.all(i2), f"{numpy.mean(~i2):.2%} @ {x[numpy.argmax(~i2)]}"
