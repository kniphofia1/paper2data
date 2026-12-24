# 纸质问卷录入与复核清单

[English](README.en.md) · [两页合成卷](examples/synthetic/questionnaire-sample.pdf) · [一行 Excel](examples/synthetic/extracted-data.xlsx) · [变量字典](templates/codebook.csv)

问卷没有答题卡，怎样把扫描页整理成可交接的数据？先清点每份卷的页码，约定每个变量怎么记，再按原图复核。这里提供一套可下载、可离线检查的例子，适合科研团队在第一次试录和交接前共同核对。手录、双录和同版模板识别都可以使用这些清单。

## 用两页练习一次

打开 [第 1 页](examples/synthetic/page-1.png) 和 [第 2 页](examples/synthetic/page-2.png)。两页右上角都是 `00123`，它们应合到同一行。再看 [Excel 字典](examples/synthetic/codebook.xlsx)，确认题目、编码与来源页。

| form_id | format | places | enjoyment | minutes | club | club_status |
| --- | --- | --- | --- | --- | --- | --- |
| 00123 | A | A,C | 4 | | | REVIEW |

- 编号以文本保存。导入 [CSV](examples/synthetic/extracted-data.csv) 时显式指定文本类型，避免丢掉前导零。多选的 `"A,C"` 是同一个单元格。
- 第 2 页的阅读分钟数没有填写，留空。明确写了 0 的情况下保留数字 0。
- 读书会意愿有涂改，答案暂空并另记 `REVIEW`。这是一条待复核草稿。不能根据笔迹深浅自行推定意愿。
- [原始样例包](examples/synthetic/synthetic-demo.zip) 中的 PDF、两份工作簿和说明与独立文件一致。整套样例均为程序生成，答案和状态预设，不能用来估计准确率。

## 运行校验

下载并解压仓库后，在根目录使用 Python 3.9 或更新版本。只用标准库，不访问网络。Windows 可将 `python3` 换成 `py -3`。

```sh
python3 scripts/validate.py --self-test
python3 scripts/validate.py
python3 scripts/validate.py examples/synthetic/extracted-data.csv --expected 1
```

默认命令核对两份工作簿、CSV、字典和 ZIP。预期有 1 份问卷、1 条待复核。以下命令演示交付拦截，预期以状态码 1 退出。

```sh
python3 scripts/validate.py --final
```

对同结构 UTF-8 CSV，使用 `python3 scripts/validate.py my-data.csv --expected 120 --final`，把 120 改成清点表中的交付份数。检查包括五位文本编号、唯一性、列顺序、行数、单选与量表范围、多选排序与去重、分钟数和未决状态。错误会标明行号或原因。请在仓库外保存实际项目文件。

校验器只支持本例的七列规则。正式项目应复制 [字典模板](templates/codebook.csv)，按版次修改变量、选项、跳答和缺失定义，同时调整脚本与测试。多波次研究可用“匿名编号、波次、角色”作为复合键。脚本无法判断原图归属、裁决是否正确或授权是否充分。

## 从收卷到交付

1. [收卷与试扫](checklists/intake.md) 记录授权、版次、应有页数和异常。缺一页会使后续固定分组错位。
2. [原图核对与裁决](checklists/review.md) 区分漏填和涂改，记录差异与裁决。研究要求独立双录时，保留两套独立结果。
3. [交接与留存](checklists/handover.md) 对齐编号集合、复核清单和字典版本，重开数据文件，再确认保管与返还安排。

## 来源与许可

本仓库由 [Paper2Data](https://paper2data.kniplab.com) 项目维护者整理，与[案例页](https://paper2data.kniplab.com/case-study)共用同一份合成样例。使用清单和脚本无需注册或购买服务。请勿在公开仓库、Issue 或讨论中提交真实问卷、身份映射或个人资料。涉及云端服务前，请核对研究授权和[数据处理边界](https://paper2data.kniplab.com/security)。

本仓库按 [MIT 许可](LICENSE) 发布。
