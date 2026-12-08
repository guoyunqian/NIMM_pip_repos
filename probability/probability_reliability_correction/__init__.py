#!/usr/bin/env python
# -*- coding: utf-8 -*-
# Copyright (c) 2019 NMC Developers.
# Distributed under the terms of the GPL V3 License.
"""概率可靠性订正算法包。"""

from probability_reliability_correction.src.reliability_calibration import (
    AggregateReliabilityCalibrationTables,
    ApplyReliabilityCalibration,
    ConstructReliabilityCalibrationTables,
    ManipulateReliabilityTable,
)

__all__ = [
    "ConstructReliabilityCalibrationTables",
    "AggregateReliabilityCalibrationTables",
    "ManipulateReliabilityTable",
    "ApplyReliabilityCalibration",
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
