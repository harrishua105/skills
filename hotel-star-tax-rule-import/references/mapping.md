# Rule And Mapping Reference

## Accepted User Inputs

执行前收集以下信息，有歧义或无效值时追问，不要直接执行：

- 酒店范围：国家/省份/城市（名称或 ID），和/或母酒店 ID 列表
- 覆盖范围：仅标准酒店、仅 AA/非标酒店，还是两者都包含
- 一条或多条税费规则行
- 可选：需要强制填入固定值的模板列（`template_defaults`）

税种和计算方式可以用名称提供，需要读取模板 workbook 转换为 ID：

- `税种备注` sheet：`税费ID <-> 税种名称`
- `计算方式备注` sheet：`计算方式ID <-> 计算方式`

名称到 ID 的转换在 agent 流程中完成，传给脚本时已经是 ID。

## Detail Export Fields

脚本期望导出文件包含以下列：

- 母酒店 ID（表头别名：`母酒店id`、`masterhotelid`、`motherhotelid`、`parenthotelid`）
- 星级（表头别名：`star`、`星级`、`酒店星级`）
- 是否标准/AA（表头别名：`isstandardaa`、`是否非标`、`是否标准酒店`）

`AA` 表示非标准酒店；空值、false 类值或 standard 类值视为标准酒店。

## Import Template Mapping

脚本将桌面模板 `D:\Users\huahz\Desktop\税费规则批量导入模板.xlsx` 中的列按如下方式填充：

| 模板列 | 来源 |
|--------|------|
| `母酒店ID` | 看板明细 `母酒店ID` |
| `税费ID` | rule `tax_id` |
| `税费币种` | rule `currency` |
| `计算方式ID` | rule `calculation_method_id` |
| `金额/值` | rule `amount` |
| `入住日期` | rule `check_in` |
| `离店日期` | rule `check_out` |
| 其余列 | 留空，除非 `template_defaults` 中有指定 |

## Rule JSON Format

创建一个临时 JSON 文件，结构如下：

```json
{
  "fallback_star": 1,
  "include_non_standard": false,
  "template_defaults": {},
  "rules": [
    {
      "stars": [5],
      "non_standard": false,
      "tax_id": 3,
      "currency": "EUR",
      "calculation_method_id": 5,
      "amount": 5,
      "check_in": "2027-01-01",
      "check_out": "2027-06-30"
    }
  ]
}
```

说明：

- `fallback_star`：`star` 列为空或无法解析时的兜底星级。
- `include_non_standard: false`：仅标准酒店任务时设置。
- 仅在用户明确提供 AA/非标规则时，才添加 `non_standard: true` 的规则行。
- 税种名称和计算方式名称在写入 JSON 前已完成 ID 转换。
- `template_defaults` 使用模板的精确列头作为 key，如 `"删除(T/F)"` 或 `"卖价是否包含(T/F)"`。
- 日期统一使用 ISO 格式（`YYYY-MM-DD`）。

## Example

阿姆斯特丹、仅标准酒店，规则示例：

```json
{
  "fallback_star": 1,
  "include_non_standard": false,
  "rules": [
    {"stars": [5], "tax_id": 3, "currency": "EUR", "calculation_method_id": 5, "amount": 5,  "check_in": "2027-01-01", "check_out": "2027-06-30"},
    {"stars": [4], "tax_id": 3, "currency": "EUR", "calculation_method_id": 5, "amount": 4,  "check_in": "2027-01-01", "check_out": "2027-06-30"},
    {"stars": [3], "tax_id": 3, "currency": "EUR", "calculation_method_id": 5, "amount": 3,  "check_in": "2027-01-01", "check_out": "2027-06-30"},
    {"stars": [2], "tax_id": 3, "currency": "EUR", "calculation_method_id": 5, "amount": 2,  "check_in": "2027-01-01", "check_out": "2027-06-30"},
    {"stars": [1], "tax_id": 3, "currency": "EUR", "calculation_method_id": 5, "amount": 1,  "check_in": "2027-01-01", "check_out": "2027-06-30"},
    {"stars": [5], "tax_id": 3, "currency": "EUR", "calculation_method_id": 5, "amount": 10, "check_in": "2027-07-01", "check_out": "2027-12-31"},
    {"stars": [4], "tax_id": 3, "currency": "EUR", "calculation_method_id": 5, "amount": 8,  "check_in": "2027-07-01", "check_out": "2027-12-31"},
    {"stars": [3], "tax_id": 3, "currency": "EUR", "calculation_method_id": 5, "amount": 6,  "check_in": "2027-07-01", "check_out": "2027-12-31"},
    {"stars": [2], "tax_id": 3, "currency": "EUR", "calculation_method_id": 5, "amount": 4,  "check_in": "2027-07-01", "check_out": "2027-12-31"},
    {"stars": [1], "tax_id": 3, "currency": "EUR", "calculation_method_id": 5, "amount": 2,  "check_in": "2027-07-01", "check_out": "2027-12-31"}
  ]
}
```

用户说无星酒店按 1 星处理时，保留 `fallback_star: 1`。
