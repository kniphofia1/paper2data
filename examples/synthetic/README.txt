Paper2Data | Synthetic Demo
全部材料均为程序生成的合成示例，不含真人答卷。预设结果用于练习复核，不能用于估计模型准确率。
All material is synthetic. The preset values illustrate review, not model performance.

questionnaire-sample.pdf  同一份阅读习惯调查，共两页。Both pages belong to form 00123.
extracted-data.xlsx  两页合为一行。One row per form, with a text ID preserving leading zeros.
codebook.xlsx  变量、取值、页码和异常规则。Variable names, types, rules and source pages.

第 1 页  format = A 纸质书，places = A,C 家中与图书馆。
第 2 页  enjoyment = 4，五级量表从非常不同意至非常同意。
minutes 未填写，留空。club 有涂改，留空并在 club_status 标记 REVIEW，需人工裁决。
Blank minutes means missing. Both club choices are crossed over. Leave club blank pending review.
club_status is a preset review annotation, not a promise of automatic detection.
状态列和变量字典为演示约定，实际导出列取决于模板。请勿发送含个人信息的原卷。
