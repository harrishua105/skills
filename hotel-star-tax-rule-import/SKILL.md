---
name: hotel-star-tax-rule-import
description: |
  根据 Nova 税费看板导出文件，按星级生成酒店税费规则批量导入 Excel。
  触发场景：用户提供酒店范围（国家/省份/城市名称或 ID，或母酒店 ID 列表）以及按星级设定的税费规则，
  需要生成一个新的税费规则批量导入文件，放入 Downloads 目录。
  关键词：批量导入、税费规则、星级、母酒店规则明细、导入模板、Nova 看板。
metadata:
  author: Harris
  version: "1.0.0"
---

# Hotel Star Tax Rule Import

## Overview

根据 Nova 看板的 `税费看板-规则-母酒店规则明细` 导出文件，结合用户提供的按星级设定的税费规则，
生成一个填好的批量导入 Excel 文件并保存到 Downloads。

- 收集到所有必填信息后再执行，不明确的地方先追问。
- 看板查询和文件下载视为只读操作，无需二次确认。
- **不允许上传文件或变更生产系统**，除非用户额外说明并确认。
- **禁止覆盖原始模板** `D:\Users\huahz\Desktop\税费规则批量导入模板.xlsx`，始终输出到 `D:\Users\huahz\Downloads`。

## Required Inputs

执行前必须确认以下所有信息：

- **酒店范围**：国家/省份/城市（名称或 ID），和/或母酒店 ID 列表。
- **覆盖范围**：仅标准酒店、仅 AA/非标酒店，还是两者都包含。
- **规则行**：星级档位、是否适用于非标酒店、税种名称或税费 ID、币种、计算方式名称或计算方式 ID、金额/值、入住日期、离店日期。
- **可选模板默认值**：需要强制填入固定值的模板列（不填则留空）。

日期校验：如果用户给出无效日期（如 `2027-06-31`），停止执行并要求重新输入。

## Workflow

### 1. 查询并下载看板明细

固定看板 URL：

`http://nova.ops.ctripcorp.com/#/dashboard/904894c8-8154-4935-bdfe-7d909a255c87`

操作要点：

- 清除所有已有筛选条件，包括点击底部 `隐藏/展开全部` 后隐藏的筛选项。
- 只保留用户要求的酒店范围筛选。
- 若默认选择器找不到城市，改用自定义输入框并按 Enter 确认。
- 查询报表后，下载 `税费看板-规则-母酒店规则明细` 的卡片级明细。
- 记录下载文件路径，供下一步使用。

### 2. 将用户规则转为 JSON

将用户的自然语言规则翻译成 [mapping.md](./references/mapping.md) 中定义的 JSON 格式。

转换前先做名称到 ID 的映射：

- 读取模板的 `税种备注` sheet：税费名称 → `tax_id`
- 读取模板的 `计算方式备注` sheet：计算方式名称 → `calculation_method_id`
- 名称转 ID 在 agent 流程中完成，不要在脚本里做。

参数说明：

- `include_non_standard: false`：仅标准酒店任务时使用。
- `fallback_star: 1`：用户说无星酒店按 1 星处理时使用。

### 3. 生成导入文件

调用 Python 脚本：

```bash
python "D:\Users\huahz\.claude\skills\hotel-star-tax-rule-import\scripts\build_import_workbook.py" \
  --detail "<下载的明细文件路径>" \
  --template "D:\Users\huahz\Desktop\税费规则批量导入模板.xlsx" \
  --rules-json "<临时rules.json路径>" \
  --output "D:\Users\huahz\Downloads\税费规则批量导入-<scope>-<timestamp>.xlsx"
```

如果脚本无法识别表头，先检查：

```bash
python "D:\Users\huahz\.claude\skills\hotel-star-tax-rule-import\scripts\build_import_workbook.py" \
  --detail "<下载的明细文件路径>" --list-headers
```

脚本默认期望以下字段：

- 母酒店 ID（`母酒店id` / `masterhotelid` / `motherhotelid`）
- 星级（`star` / `星级` / `酒店星级`）
- 是否标准/AA（`isstandardaa` / `是否非标` / `是否标准酒店`）

若实际表头不同，用显式参数覆盖：

- `--mother-hotel-column "<表头>"`
- `--star-column "<表头>"`
- `--standard-column "<表头>"`

### 4. 返回结果

告知用户：

- 输出文件路径
- 下载的明细文件路径
- 处理的唯一母酒店数量
- 写入的行数
- 是否有非标酒店被跳过，或有未匹配规则的酒店

## Transformation Rules

从明细导出获取：

- `母酒店ID`
- `star`（星级）
- `is_standard（AA）`（是否非标判断）

填入导入模板的映射关系：

| 模板列 | 来源 |
|--------|------|
| `母酒店ID` | 看板明细 |
| `税费ID` | rules JSON（由 agent 将税种名转换为 ID） |
| `税费币种` | rules JSON |
| `计算方式ID` | rules JSON（由 agent 将计算方式名转换为 ID） |
| `金额/值` | rules JSON |
| `入住日期` | rules JSON |
| `离店日期` | rules JSON |
| 其余列 | 留空，除非 `template_defaults` 有指定 |

每个唯一母酒店对应每条匹配规则生成一行输出。
