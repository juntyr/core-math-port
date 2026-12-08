import core_math_pyo3_numpy_port as pyo3

from core_math_numpy_port.float32 import cr_rsqrtf


def test_cr_rsqrtf_sample():
    from core_math_numpy_port.utils import _check_unary_float32, _samples_float32

    xs = _samples_float32()
    _check_unary_float32(xs, cr_rsqrtf, pyo3.float32.cr_rsqrtf, "cr_rsqrtf")
