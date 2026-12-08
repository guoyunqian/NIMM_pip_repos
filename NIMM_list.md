| 算法名称 | 算法种类 | 算法功能 | 更新时间 | 贡献人 | 仍存在问题 |
| --- | --- | --- | --- | --- | --- |
| `coordinate_projection_transform` / 坐标投影转换 | `standardize` | 经纬度网格、Lambert 等距投影、Iris Cube 与 meteva 格点之间的坐标投影与结构转换 | 2026-06-29 | 郭云谦、陈荣 | 依赖 `iris`/`cartopy` 等；notebook 可能含旧路径；完整业务测试待补 |
| `interpolation_grid_grid` / 格点→格点插值 | `standardize` | 格点重采样：`InterpGgLinear`/`Nearest`/`Cubic`；海陆感知 `InterpGgLandSea`/`LandSea2` | 2026-11-18 | 郭云谦、王亭波 | 大体量样例未全部入库；下游已改接本包 |
| `interpolation_grid_station` / 格点→站点插值 | `standardize` | 格点到站点：`InterpGsNearest`/`Linear`/`Cubic`，统一 `process(grd,sta)` | 2026-11-18 | 郭云谦、王亭波 | 含小样例；正式入库路径已按类别目录调整 |
| `interpolation_station_grid` / 站点→格点插值融合 | `standardize` | 站点到格点：IDW/Gaussian/Kriging/Cressman；可选背景偏差订正 | 2026-11-20 | 郭云谦、陈荣 | 背景对齐依赖 `interpolation_grid_grid`；已并入原 Cressman 包逻辑 |
| `feels_like_temperature` / 体感温度 | `diagnose_nowcast` | 综合气温、风速、相对湿度与气压计算体感温度诊断场 | 2026-09-28 | 郭云谦、王亭波 | 大样例在独立测试数据仓库；`resource/` 有小样例 |
| `fy4b_argi_l1_decoder` / FY4 卫星 AGRI L1 解码 | `diagnose_nowcast` | 读取 FY-4B AGRI L1 HDF，定标并重采样到经纬网格后输出 NetCDF | 2026-06-29 | 郭云谦、丰硕 | 缺真实 HDF 样例；包名历史拼写 `argi`/`agri` 并存 |
| `optical_flow_nowcast` / 临近光流外推 | `diagnose_nowcast` | Lucas-Kanade / LSQR 估速，半拉格朗日等多时效临近外推 | 2026-06-29 | 郭云谦、陈荣、丰硕 | 依赖 opencv/scipy 等；分类布局下跨包引用已改通 |
| `radar_echo_classification` / 雷达回波分类 | `diagnose_nowcast` | 层状/对流分类、特征识别与半监督水凝物分类 | 2026-10-13 | 郭云谦、王亭波 | `test_data/` 未同步；正式入库路径已按类别调整 |
| `radar_qpe_retrieval` / 雷达降水定量反演 QPE | `diagnose_nowcast` | 基于反射率/KDP/比衰减等估算降水率（Z-R、KDP-R、融合等） | 2026-10-13 | 郭云谦、王亭波 | `test_data/` 未同步；`resource/` 多为说明 |
| `radar_wind_dealiasing` / 雷达风场退模糊 | `diagnose_nowcast` | 区域连通与 Nyquist 展开的径向速度退模糊 | 2026-10-13 | 郭云谦、王亭波 | `test_data/` 未同步 |
| `orographic_nwp_3d_downscaling` / 气温地形三维降尺度 | `downscale` | 模式场与地形三维插值；支持 EC 5 km 网格与配置时效 | 2026-12-07 | 曾晓青、丰硕、赵如奇 | 规范版已同步；完整业务流待服务器复测 |
| `orographic_precipitation_downscaling` / 降水地形降尺度 | `downscale` | 温湿压/风场与地形抬升增强项；支持 cascade 再分配 | 2026-11-11 | 郭云谦、王亭波 | 大体量样例未同步 |
| `orographic_temperature_downscaling` / 气温地形降尺度 | `downscale` | 层结递减率与地形高度差的气温空间订正 | 2026-09-28 | 郭云谦、王亭波 | `test_data/` 在独立仓库 |
| `orographic_wind_downscaling` / 风地形降尺度 | `downscale` | 粗糙度/地形标准差驱动的风速降尺度；可由 DEM 生成辅料 | 2026-11-11 | 郭云谦、王亭波 | 大体量 `resource/data` 未同步 |
| `time_split_linear` / 预报时效线性拆分 | `downscale` | 沿 `dtime`/`time` 线性插值细时间坐标；支持 U/V 合成与累计差分 | 2026-12-07 | cheny | 包内仅保留 `TimeSplit` 与标准 CLI；`conf.ini` 旧节待对齐 |
| `emos_probability_calibration` / EMOS 概率订正 | `probability` | 训练 EMOS 系数并输出订正集合/概率/分位数 | 2026-09-28 | 郭云谦、王亭波 | spot-only；正式入库包路径已按类别调整 |
| `neighbourhood_probability_processing` / 邻域概率处理 | `probability` | 邻域概率、百分位、陆海/地形带分区与分层掩码处理 | 2026-08-24 | 郭云谦、王亭波 | 大样例待筛选；`resource/` 偏空 |
| `probability_reliability_correction` / 概率可靠性订正 | `probability` | 历史概率与阈值化实况建可靠性表后订正待发布概率场 | 2026-09-28 | 郭云谦、王亭波 | 有小样例；pytest 曾 18 passed |
| `quantile_regression_random_forest` / 分位数回归随机森林 | `probability` | 基于随机森林的分位数回归概率校准/订正 | 2026-06-29 | 待补充 | 首次补入总清单；样例与完整测试待核对 |
| `samos_probability_calibration` / SAMOS 概率订正 | `probability` | SAMOS 训练订正系数并输出集合/概率/分位数；复用 EMOS 格点工具 | 2026-09-28 | 郭云谦、王亭波 | spot-only；依赖同类别 `emos_probability_calibration` |
| `threshold_probability_conversion` / 阈值概率转换 | `probability` | 诊断场转相对阈值的 0～1 概率；支持 fuzzy/多阈值/vicinity | 2026-09-28 | 郭云谦、王亭波 | 大样例待筛选 |
| `time_lagging` / 时间滞后集合 | `probability` | 不同起报、同一有效时间的集合成员拼成更大集合 | 2026-06-29 | 待补充 | 首次补入总清单；完整业务测试待补 |
| `frequency_matching_rain01` / 逐小时降水频率匹配 | `calibrate` | 相似筛选 + 光流位移 + CDF 频率匹配的 1h 降水订正 | 2026-06-29 | 郭云谦、陈荣、李东勇 | 依赖真实 Micaps/模式资料；配置可能含生产路径 |
| `frequency_matching_rain03` / 逐 3 小时降水频率匹配 | `calibrate` | 单模式 3h 降水统计订正：相似个例 +（短时效）光流 + 频率匹配 | 2026-08-26 | 曹勇 | 首次补入总清单；完整业务测试依赖业务数据 |
| `frequency_matching_rain24` / 逐日降水频率匹配 | `calibrate` | 相似个例、光流位移与频率匹配的 24h 累积降水订正 | 2026-06-29 | 郭云谦、陈荣、李东勇 | 全业务 CLI 依赖生产路径；临时合成冒烟见 `test/_tmp_smoke_synth.py` |
| `gust_factor` / 阵风系数订正 | `calibrate` | 由历史站点阵风观测与 10 m 风速估计阵风系数，订正 U/V 阵风场 | 2026-06-29 | 待补充 | 首次补入总清单；样例与测试待核对 |
| `kalman_element_forecast_correction` / Kalman 要素订正 | `calibrate` | Kalman 平均误差场更新，对 SWVL/STL 等做单模式偏差订正 | 2026-08-26 | 郭云谦、曹勇、陈荣 | 仍偏生产数据路径；缺独立 NetCDF 小样例 |
| `ots_fzmos_rain` / 福建 OTS 降水订正 | `calibrate` | 按时效与降水等级搜索站点订正阈值，IDW 到格点并合成 24h | 2026-11-28 | 待补充 | `cli/__main__` 与部分导入风格待统一 |
| `simple_bias_correction` / 简单加性偏差订正 | `calibrate` | 历史预报–实况空间偏差平均后对当前预报做加性订正 | 2026-09-28 | 郭云谦、王亭波 | 有小样例；pytest 规模较大 |
| `sklearn_code` / 机器学习回归与分类脚手架 | `calibrate` | 线性/随机森林/贝叶斯岭/逻辑回归等 sklearn 模型统一插件入口 | 2026-11-09 | 待补充 | 多模型共用 CLI；样例与业务对接待补 |
| `station_height_difference_correction` / 站点高差订正 | `calibrate` | 模式格点高度与站点高度差引起的系统性偏差订正 | 2026-08-05 | 郭云谦、王亭波 | 大样例未同步；`resource/` 偏空 |
| `00_blend` / 权重融合 | `multi_blend` | 多源场按权重融合的通用 blending 入口 | 2026-06-29 | 待补充 | 数字前缀包名；经 `nimm_cli` 别名调度 |
| `multi_rain_mait01_blending` / MAIT 逐小时多源降水集成 | `multi_blend` | TS 动态权重、频率匹配与站点到格点的 1h 多源降水融合 | 2026-06-29 | 郭云谦、曹勇、陈荣 | 部分资源/背景 ini 待核对；完整测试待补 |
| `multi_rain_mait03_blending` / MAIT 逐 3 小时多源降水集成 | `multi_blend` | 3h 多模式 TS 加权集成 + 频率匹配 + Cressman | 2026-09-02 | 曹勇等 | 首次补入总清单；完整业务测试待补 |
| `multi_rain_mait24_blending` / MAIT 逐日多源降水集成 | `multi_blend` | 分区 TS、beta 记忆与频率匹配的 24h 多源自适应融合 | 2026-06-29 | 郭云谦、曹勇、陈荣 | 全业务依赖 Micaps 环境；临时合成冒烟见 `test/_tmp_smoke_synth.py` |
| `multi_rain_TCH_blending` / TCH 多源降水集成 | `multi_blend` | TCH 方案的多源降水权重/融合处理 | 2026-06-29 | 待补充 | 首次补入总清单；文档与测试待核对 |
| `wind_fft_blending` / 多风场 FFT 融合 | `multi_blend` | FFT 谱方法估计特征位移并做多风场特征匹配融合 | 2026-07-23 | 胡海川、李振、郭云谦 | 包名以仓库为准（原清单曾写 `multi_wind_fft_blending`）；独立测试数据待补 |
| `linear_scd_multi_time_fusion` / 线性 SCD 多时效融合 | `seamless` | 短临与模式拆到统一细网格后按关键时效权重融合 | 2026-06-29 | 郭云谦、丰硕 | 配置可能含生产路径；缺小样例 NetCDF |
| `steps_multi_time_fusion` / STEPS 多时效融合 | `seamless` | STEPS cascade 对 nowcast/NWP/噪声与气候 skill 做多时效降水融合 | 2026-06-29 | 郭云谦、丰硕 | 依赖 netCDF4/cartopy 等；notebook 可能含旧路径 |
| `grid_stat_merge` / 格站融合 | `consistency` | 站点相对格点偏差经高斯权重订正网格场 | 2026-06-29 | 待补充 | 首次补入总清单；样例与测试待核对 |
| `weather_phenom_grid_12h` / 12h 天气现象网格 | `consistency` | 按 QX/T 740-2024 判识天气现象并输出 12h 综合电码网格 | 2026-07-23 | 待补充 | 多起报可 `is_multi`；完整业务测试待补 |
| `db_trans` / 数据库字段转换 | `ancillary` | 业务库/表字段转换与光流等流程衔接的辅助插件 | 2026-06-29 | 待补充 | 首次补入总清单；多被 `optical_flow_nowcast` 引用 |
| `generate_ancillary` / 地形辅助场生成 | `ancillary` | 海陆掩码纠正、地形分带掩码与折叠权重 | 2026-09-28 | 郭云谦、王亭波 | 大样例待筛选 |
| `generate_derived_solar_fields` / 太阳衍生场生成 | `ancillary` | 地方太阳时与指定时段晴空太阳辐射 | 2026-09-28 | 郭云谦、王亭波 | 大样例待筛选 |
| `generate_orographic_smoothing_coefficients` / 地形平滑系数 | `ancillary` | 由地形邻接梯度生成递归滤波 x/y 平滑系数 | 2026-11-20 | 郭云谦、王亭波 | 大体量样例待筛选 |
| `utils` / 共享工具包 | `ancillary` | `cli_base`/`nimm_cli`/`base_plugin`/`merge_params`/`pkg_layout` 等跨算法工具 | 2026-12-08 | — | 已迁入 `ancillary/utils`；类别布局下由各包 `utils/__init__.py` 与包根引导挂载 |
