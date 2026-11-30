# ots_fzmos_rain 整理日志

## 基本信息

| 字段 | 内容 |
| --- | --- |
| 算法名称 | `ots_fzmos_rain` |
| 中文名称 | 福建 OTS 降水订正 |
| 原始路径 | 待补充（仓库内 `ef092bd` 引入时未记录原始路径） |
| 路径说明 | 2026-11-26 由 `ef092bd` 引入算法仓库；2026-11-28 在本地测试仓库完成导入统一后同步回算法仓库 |
| 整理日期 | 2026-11-26（引入）；2026-11-28（导入统一与同步） |
| 算法贡献人 | 待补充 |
| 算法分类 | `04single_calibration` |
| 当前状态 | 已整理至中间目录；导入已统一为模块名；待正式入库 |

## 算法理解

OTS（Optimal Threshold Scheme，最优阈值方案）用历史站点实况和 EC 预报，为每个时效、每个降水等级搜索订正阈值，再用反距离权重把站点订正量插值到格点。

两条任务：

- `threshold`：对应原 autofjyz。读历史样本，由 `OtsThresholdPlugin` 生成 20 个时效、10 个降水等级的阈值表。
- `forecast`：对应原 autofcast。读 12 小时降水场和阈值表，由 `OtsForecastPlugin` 做插值订正，并合成 24 小时降水。

`task=both` 时订正直接使用刚算出的阈值表。搜索上下限和分段订正在 `ots_fzmos_rain_util_plugin`。

CLI 入口 `cli/ots_fzmos_rain_cli.py` 的 `process` 由 `@merge_params` 合并调用参数、`resource/conf.ini` 与函数预设。

## 目录对应关系

| 中间目录 | 内容说明 |
| --- | --- |
| `00temp/ots_fzmos_rain/src/ots_fzmos_rain_util_plugin.py` | 阈值搜索、反距离插值、分段订正、相邻 12 小时合成（原 `_util_plugin.py`） |
| `00temp/ots_fzmos_rain/src/ots_fzmos_rain_plugin.py` | `OtsThresholdPlugin`、`OtsForecastPlugin` 及多进程调度 |
| `00temp/ots_fzmos_rain/src/utils/` | 包内读写与网格工具：站点、阈值表、12 小时降水源场、MICAPS、NetCDF、时间与任务参数 |
| `00temp/ots_fzmos_rain/utils/` | 本地 `utils` 入口，并入 `00temp/utils` 公共模块 |
| `00temp/ots_fzmos_rain/cli/` | CLI 调度与 `__main__.py` |
| `00temp/ots_fzmos_rain/resource/` | `conf.ini`、站点列表 `fjstation70-2021.txt` |
| `00temp/ots_fzmos_rain/test/`、`docs/`、`nbs/` | 测试、文档与 notebook |

## 2026-11-28 更新

- 将 `src/_util_plugin.py` 的实现并入规范文件名 `src/ots_fzmos_rain_util_plugin.py`（字节一致），并删除 `_util_plugin.py`。
- 导入统一为 `ots_fzmos_rain_util_plugin`：涉及 `cli/ots_fzmos_rain_cli.py`、`src/ots_fzmos_rain_plugin.py`、`test/test_ots_plugins.py`、`test/test_ots_entry.py`、`nbs/ots_fzmos_rain.ipynb` 首个代码单元，以及 `docs/ots_fzmos_rain.md` 的实现文件说明。
- 未同步 `resource/showdoc_demo/`（ShowDoc 示例数据和输出，仅用于页面展示）。
- 验证：在 `00temp/ots_fzmos_rain` 目录执行 `python -m pytest test`，8 passed。

## 仍存在问题（需人工补充）

1. 原始路径、算法贡献人待补充。NIMM_list.md 已列入该算法，贡献人列同步待补充。
2. `cli/__main__.py` 仍为 `process()` 直接调用，未改用 `from_argv`。在包目录执行 `python -m cli` 时不接收命令行 `key=value`，`python -m ots_fzmos_rain` 与 `python -m utils.nimm_cli ots_fzmos_rain` 不受影响。
3. `src/utils/` 内部仍为 `from utils.xxx import ...` 的裸导入，依赖 `utils` 包的路径顺序（`src` 需先于 `00temp` 生效）。正式入库时需统一为包名导入。
4. 正式入库需改为 `NIMM` 包路径，并评估统一 `BasePlugin` 基类（当前与其他算法一致，继承 `utils.base_plugin.BasePlugin`）。
5. `resource/showdoc_demo/` 未同步，若正式文档需要示例数据，需另行筛选。
