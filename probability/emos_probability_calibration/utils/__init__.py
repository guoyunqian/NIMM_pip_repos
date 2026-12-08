"""把共享 ``ancillary/utils`` 并入本包 ``utils``，以便 ``merge_params``。"""
import os

_here = os.path.dirname(os.path.abspath(__file__))
_shared_utils = os.path.normpath(os.path.join(_here, "..", "..", "..", "ancillary", "utils"))
if os.path.isdir(_shared_utils) and _shared_utils not in __path__:
    __path__.append(_shared_utils)
