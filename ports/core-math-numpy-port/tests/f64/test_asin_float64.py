import core_math_pyo3_numpy_port as pyo3

from core_math_numpy_port.f64 import cr_asin


def test_cr_asin_sample():
    from core_math_numpy_port.utils import _check_unary_float64, _samples_float64

    xs = _samples_float64()
    _check_unary_float64(xs, cr_asin, pyo3.f64.cr_asin, "cr_asin")
