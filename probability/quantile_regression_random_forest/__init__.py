"""Quantile Regression Random Forest（分位数回归随机森林）。"""

from quantile_regression_random_forest.src.quantile_regression_random_forest import apply_qrf, train_qrf

__all__ = ["apply_qrf", "train_qrf"]

# Ensure shared utils under ancillary/ is importable as top-level ``utils``.
# Appended (not prepended) so a package-local ``utils`` still wins when the
# package root is first on sys.path.
import os as _os
import sys as _sys
_ancillary = _os.path.normpath(
    _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "ancillary")
)
if _os.path.isdir(_ancillary) and _ancillary not in _sys.path:
    _sys.path.append(_ancillary)
del _os, _sys, _ancillary
