#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Copyright (c) 2019 NMC Developers.
# Distributed under the terms of the GPL V3 License.
"""简单加性偏差订正模块。"""

from simple_bias_correction.src.simple_bias_correction import (
    ApplyBiasCorrection,
    CalculateForecastBias,
    apply_additive_correction,
    evaluate_additive_error,
)

__all__ = [
    "CalculateForecastBias",
    "ApplyBiasCorrection",
    "evaluate_additive_error",
    "apply_additive_correction",
]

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
