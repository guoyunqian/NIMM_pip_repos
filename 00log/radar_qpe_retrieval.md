# radar_qpe_retrieval 整理日志

## 基本信息

| 字段 | 内容 |
| --- | --- |
| 算法名称 | `radar_qpe_retrieval` |
| 中文名称 | 雷达降水定量反演QPE |
| 原始路径 | `D:\workspace\pyart_nimm\qpe`（原包名 `qpe`） |
| 路径说明 | 原目录曾含回波分类，已拆分为独立模块 `radar_echo_classification` |
| 整理日期 | 2026-06-29（初整）；2026-07-13（NIMM 标准化）；2026-07-17（文档路径再同步）；2026-10-13（增量同步）；2026-11-30（并入基数据解析、质控与网格化） |
| 算法贡献人 | 郭云谦、王亭波 |
| 算法分类 | `01obs_adustment` |
| 当前状态 | 已整理至中间目录；导入已统一为模块名；待正式入库 |

## 算法理解

该算法基于雷达反射率、KDP、比衰减和水凝物分类等网格数据，使用 Z-R、KDP-R、A-R、融合和水凝物分类等方法估算降水率。面向 `meteva_base.grid_data` 风格输入输出。

核心能力包括：

- `QPEPlugin` 与多类 `EstimateRainRate*` / `est_rain_rate_*` 入口。
- CLI `cli/radar_qpe_retrieval_cli.py` 为主入口（QPE）；`cli=qc`、`cli=grid` 为次入口（质控、无质控网格化）。
- `PolarRadarQCPlugin`、`RadarGridPlugin`：基数据 → 极坐标质控 / 六维经纬网格，自带基数据解析，不依赖 cinrad / Py-ART。

## 目录对应关系

| 中间目录 | 内容说明 |
| --- | --- |
| `00temp/radar_qpe_retrieval/src/qpe.py` | QPE 核心算法与插件 |
| `00temp/radar_qpe_retrieval/src/radar_qc.py`、`src/radar_grid.py` | 质控插件、无质控网格化插件 |
| `00temp/radar_qpe_retrieval/src/utils/` | 频率关系、网格重组装、基数据解析与极坐标网格化 |
| `00temp/radar_qpe_retrieval/cli/` | QPE 主 CLI 与 `cli=qc`、`cli=grid` 次 CLI |
| `00temp/radar_qpe_retrieval/utils/` | 本地插件基类与网格落盘 `grid_io.py` |
| `00temp/radar_qpe_retrieval/test/`、`docs/`、`nbs/` | 测试、文档与 notebook |
| `00temp/radar_qpe_retrieval/resource/` | `conf.ini` 与说明；`sample/` 数据不入库 |

## 2026-11-30 更新

- 自本地工作目录（`D:\workspace\test\00temp\radar_qpe_retrieval`）同步：基数据解析、极坐标质控、经纬网格化并入本包，原独立 `radar` 包已删除。
- 新增：`src/radar_qc.py`、`src/radar_grid.py`、`src/utils/{standard_data,polar_grid,grid_2d}.py`、`utils/grid_io.py`、`cli/radar_qpe_retrieval_qc_cli.py`（`cli=qc`）、`cli/radar_qpe_retrieval_grid_cli.py`（`cli=grid`）、`docs/基数据质控与网格化.md`，以及对应测试。
- 修改：`cli/__init__.py`、`cli/radar_qpe_retrieval_cli.py`、`src/__init__.py`、`src/qpe.py`、`resource/conf.ini`（新增 `[qc]`、`[grid]`）、`resource/README.md`、`utils/__init__.py`、`docs/radar_qpe_retrieval.md`、`docs/radar_qpe_retrieval_overview.md`、`nbs/radar_qpe_retrieval.ipynb`（沿用本地版本）。
- 删除：`cli/cinrad_meb.py`、`cli/cinrad_pyart_prep.py`、`utils/grid_gate_filter.py`、`test/test_grid_gate_filter.py`（无引用，且不再依赖 cinrad / Py-ART）。
- 算法仓库中此前的变更（文档/notebook 改名为 `radar_qpe_retrieval*`、`radar_qpe_retrieval_plugin.py`、`cli` 导入路径）已保留。
- 样例数据（Z9010 基数据、DEM、CMPAS 实况，约 200 MB）未同步，仍放 `NIMM_pip_testdata`；测试数据统一放 `test_data/qpe/`（不入库，需含 Z9010 基数据与 `HGT_M_1KM_CHINA.nc`），缺数据时相关测试自动跳过；`test_qpe_cli.py` 的 Z9010 体扫输入（`cli_input/Z9010_*_volume.nc`）已换成当前质控生成的数据，缺失时由 `test/conftest.py` 从基数据生成。

## 2026-10-13 更新

- 任务一再次整理 `D:\workspace\pyart_nimm\qpe`。路径此前已归入 `00temp/radar_qpe_retrieval/`，本次为增量同步，未新建第二套中间目录，未修改原目录。
- 同步内容：
  - `src/qpe.py`：改用 `meb` / `src/utils/_grid.rebuild_to_meb_griddata`，去掉本地 `utils/utils.py` 封装。
  - 新增 `src/utils/_grid.py`、`utils/grid_gate_filter.py`、`test/test_grid_gate_filter.py`。
  - CLI、测试、`docs/qpe.md`、`nbs/qpe.ipynb` 与原目录对齐；导入统一为 `radar_qpe_retrieval`。
- 按用户要求删除包内脚手架：`00log/`、`00temp/`、`NIMM_list.md`、`.gitignore`。
- 删除中间目录多余的 `utils/utils.py`（原目录已无）。
- 未拷贝 `test_data/`；`resource/` 仅放说明；保留中文概述 `docs/雷达降水定量反演QPE.md` 并更新目录表。
- 中间目录 pytest：**36 passed / 6 skipped**（CLI 缺样例 skip）。

## 2026-07-17 更新

- 自原目录再同步 `docs/qpe.md`，并统一中间目录模块路径表述。

## 2026-07-13 更新

- NIMM 标准化：自 `pyart_nimm/qpe` 同步；导入统一为 `radar_qpe_retrieval`；移除已拆出的 echo_class。
- 未同步 `test_data/`；原目录测试通过；中间目录 pytest 32 passed, 6 skipped（缺样例 CLI）。

## 2026-06-29 更新

- 初整至中间目录；当时仍混有回波分类等内容。

## 仍存在问题（需人工补充）

1. 补充至正式 `NIMM/01obs_adustment/` 时需调整为仓库正式包路径。
2. `PostProcessingPlugin` / 基类正式入库时评估是否改为仓库统一基类。
3. 测试样例在原目录 / `NIMM_pip_testdata`（体量较大），中间目录未同步；正式入库前筛选必要样例。
4. `resource/` 仅有 `conf.ini` 与说明文件，无雷达样例；`resource/sample/` 的数据来源见 `NIMM_pip_testdata`。
5. `nbs/radar_qpe_retrieval.ipynb`（约 6 MB，含执行输出）的 Z9010 小节已改用本包 `cli=qc` 做预处理，并在本地完整执行通过；仍依赖 `pyart`（原方法对比必需）和 `cinrad`（仅绘图色标与字体），数据取自 `test_data/qpe` 与 `resource/sample`。
