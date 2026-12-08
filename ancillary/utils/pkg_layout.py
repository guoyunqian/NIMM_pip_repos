# -*- coding: utf-8 -*-
"""按类别目录定位算法包（分类布局下的路径锚点）。

仓库布局::

    <repo>/
      standardize/<pkg>/
      diagnose_nowcast/<pkg>/
      ...
      ancillary/utils/   # 本文件

``Path(__file__).parents[2]`` 为仓库根。跨类别引用请用本模块，
不要再写 ``join(..., "..", "..", "<包名>")`` 这种扁平 ``00temp`` 假设。
"""
from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Iterable, List, Optional, Sequence, Union

CATEGORIES: Sequence[str] = (
    "standardize",
    "diagnose_nowcast",
    "downscale",
    "probability",
    "calibrate",
    "multi_blend",
    "seamless",
    "consistency",
    "ancillary",
)

_PathLike = Union[str, os.PathLike]


def repo_root() -> Path:
    """返回算法仓库根目录。"""
    return Path(__file__).resolve().parents[2]


def category_dirs(root: Optional[Path] = None) -> List[Path]:
    """返回仓库下存在的类别目录列表。"""
    root = root or repo_root()
    return [root / c for c in CATEGORIES if (root / c).is_dir()]


def package_dir(name: str, root: Optional[Path] = None) -> Path:
    """按包名查找 ``<类别>/<包名>`` 目录。"""
    root = root or repo_root()
    for c in CATEGORIES:
        p = root / c / name
        if p.is_dir():
            return p
    raise FileNotFoundError(
        "未在类别目录中找到包 %r（已查: %s）" % (name, ", ".join(CATEGORIES))
    )


def ensure_on_path(*paths: _PathLike) -> List[str]:
    """将存在的目录追加到 ``sys.path``（已在其中则跳过）。"""
    out: List[str] = []
    for path in paths:
        p = Path(path)
        s = str(p)
        if p.is_dir():
            if s not in sys.path:
                sys.path.append(s)
            out.append(s)
    return out


def ensure_packages(
    *names: str,
    add_src: bool = True,
    add_root: bool = True,
    add_category: bool = True,
) -> List[str]:
    """把指定算法包挂到 ``sys.path``，供裸模块或 ``包名.src`` 导入。

    Parameters
    ----------
    add_src:
        追加 ``<包>/src``（支持 ``from interp_sg_plugin import ...``）。
    add_root:
        追加 ``<包>`` 根目录。
    add_category:
        追加所属类别目录（支持 ``from <包名>.src... import ...``）。
        默认 True：被依赖包内部常按包名导入。
    """
    ensured: List[str] = []
    for name in names:
        root = package_dir(name)
        candidates: List[Path] = []
        if add_category:
            candidates.append(root.parent)
        if add_root:
            candidates.append(root)
        if add_src:
            candidates.append(root / "src")
        ensured.extend(ensure_on_path(*candidates))
    return ensured


def ensure_categories_on_path(root: Optional[Path] = None) -> List[str]:
    """把九个类别目录都挂到 ``sys.path``（``nimm_cli`` / 统一调度用）。"""
    return ensure_on_path(*category_dirs(root))
