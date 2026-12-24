# Paper2Data

[在线产品](https://paper2data.kniplab.com) · [English](README.en.md) · [两页合成卷 PDF](examples/synthetic/questionnaire-sample.pdf) · [导出 Excel 样例](examples/synthetic/extracted-data.xlsx) · [变量字典模板](templates/codebook.csv)

**Paper2Data** 是面向同版纸质问卷的批量识别与结构化导出工具，无需预印光学标记识别（OMR）专用答题卡。导入扫描 PDF 或图片后，系统按同版模板批量提取题项字段，提供左侧原图、右侧字段的逐页对照复核界面，最终将每份问卷（含跨页问卷）导出为结构化 Excel 中的 1 行。

核心识别与在线复核服务闭源运行于 [paper2data.kniplab.com](https://paper2data.kniplab.com)。本仓库开源配套的**纸质问卷录入与复核清单**、**两页合成问卷样例（`00123`）**与**离线 Python 校验脚本**，供课题组在试扫、双录或结构化交接前核对数据规范。

## 合成样例对照（`00123`）

打开 [第 1 页](examples/synthetic/page-1.png) 和 [第 2 页](examples/synthetic/page-2.png)。两页右上角问卷编号均为 `00123`，导出时合并为同一行记录；字段定义与编码说明见 [Excel 变量字典](examples/synthetic/codebook.xlsx)。

| form_id | format | places | enjoyment | minutes | club | club_status |
| --- | --- | --- | --- | --- | --- | --- |
| 00123 | A | A,C | 4 | | | REVIEW |

- **前导零保护**：问卷编号以文本保存。导入 [CSV 镜像](examples/synthetic/extracted-data.csv) 时请显式指定文本列，避免丢失前导零；多选题 `"A,C"` 保存在同一单元格内。
- **漏填与零值区分**：第 2 页阅读分钟数未填写时留空；受访者明确填写 `0` 时保留数字 `0`。
- **涂改待裁决标记**：读书会意愿同时存在涂改痕迹时，答案列留空并在状态列标记 `REVIEW`，交由人工对照原图裁决，不按笔迹深浅强行猜测。
- [完整样例压缩包](examples/synthetic/synthetic-demo.zip) 内含合成 PDF、两份 Excel 工作簿与说明文件，全部由程序合成生成，仅用于演示编码与复核规范。

## 离线数据校验

克隆或下载本仓库后，在根目录使用 Python 3.9+（仅依赖标准库，无需联网）即可运行校验：

```sh
python3 scripts/validate.py --self-test
python3 scripts/validate.py
python3 scripts/validate.py examples/synthetic/extracted-data.csv --expected 1
```

默认检查涵盖五位文本编号、唯一性、列顺序、预期行数、单选与量表值域、多选去重排序、整数分钟数与未决复核状态。由于样例中保留了 1 条 `REVIEW` 待裁决记录，执行最终交付门禁检查时会按预期拦截并以状态码 `1` 退出：

```sh
python3 scripts/validate.py --final
```

正式项目可复制 [变量字典模板](templates/codebook.csv)，按实际问卷版次调整变量定义、跳答规则与校验脚本（请将真实调研数据保存在公开仓库之外）。

## 纸质问卷数据处理清单

1. [收卷与试扫清单](checklists/intake.md) — 核对调研授权、问卷版次、每份固定页数与缺页/漏扫异常。
2. [原图复核与裁决清单](checklists/review.md) — 区分漏填、跳答与涂改，保留复核记录或独立双录底稿。
3. [数据交接与留存清单](checklists/handover.md) — 对齐编号集合、变量字典版本与统计软件重开自检。

## 隐私边界与许可

本仓库与 [Paper2Data 案例页](https://paper2data.kniplab.com/case-study) 共用同一套合成样例，使用清单与校验脚本无需注册账号。**请勿在公开仓库、Issue 或 Pull Request 中上传任何含受访者信息的真实答卷、扫描原图或身份对照表。** 使用在线识别服务前请确认课题组数据处理规范，详见 [数据处理与安全说明](https://paper2data.kniplab.com/security)。

本仓库文档、合成样例与校验脚本按 [MIT 许可](LICENSE) 发布。
