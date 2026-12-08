"""Time Lagging（时间滞后集合）。"""

from time_lagging.src.time_lagging import GenerateTimeLaggedEnsemble, time_lag

__all__ = ["GenerateTimeLaggedEnsemble", "time_lag"]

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
