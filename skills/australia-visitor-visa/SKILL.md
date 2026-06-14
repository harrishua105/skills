---
name: australia-visitor-visa
description: 准备澳大利亚 Visitor visa subclass 600 旅游签证申请。用于澳洲旅游签证规划、中国大陆护照申请、ImmiAccount 填表指导、支持材料清单、cover letter、旅行计划/酒店/机票证明、资金和在职证明、过往旅行证明、附件上传分类映射、提交前一致性核对等场景。
---

# Australia Visitor Visa

## 核心流程

使用本 skill 协助申请人准备和递交澳大利亚 Visitor visa，重点覆盖 subclass 600 Tourist stream。签证规则、费用、审理周期、材料限制和 ImmiAccount 页面都可能变化；给最终建议前必须复核当前官方 Home Affairs 页面和实时 ImmiAccount 页面。

按这个顺序推进：

1. 确认申请人情况：护照国家、当前位置、出行目的、旅行日期、同行人、有无邀请人/担保人、工作/学习状态、资金来源、澳洲历史、拒签史、健康和品格风险。
2. 判断签证路径。中国大陆普通护照赴澳旅游，默认考虑 Visitor visa subclass 600 Tourist stream，除非当前官方资格明确指向其他类别。不要给非符合国家护照选择 eVisitor 651。
3. 建立干净的材料文件夹和清单。见 `references/materials.md`。
4. 起草或修改旅行计划和 cover letter。见 `references/cover-letter.md`。
5. 谨慎填写 ImmiAccount。见 `references/immiaccount-workflow.md`。
6. 根据实时页面分类上传文件。见 `references/upload-mapping.md`。
7. 做提交前一致性核对。最终提交、付款、预约 biometrics 或其他不可逆动作前必须停下，等待用户当场确认。

## 操作原则

- 不要编造缺失的个人信息。能从文件读取就读取；读不到就问用户。
- 未得到用户当前明确确认前，不要提交声明、最终申请、付款、预约 biometrics，或上传个人文件。
- 如果通过浏览器自动化操作 ImmiAccount，让用户自己处理登录、MFA、CAPTCHA、支付信息和最终提交。
- 建议要实用，不要假装提供法律意见。官方规则或页面标签可能变化时，明确说明需要复核。
- 可复用模板、示例和 skill 文档中不要写入真实申请人的个人信息，除非用户明确要求生成个案文件。

## 重点核对

- 姓名必须匹配护照资料页和 MRZ 逻辑：family name、given names、sex、date of birth、passport number、issue/expiry dates、nationality、place of issue。
- 旅行日期必须在表格、机票、酒店、itinerary 和 cover letter 之间一致。
- 材料要共同支持三个点：真实短期访问、资金足够、具备回国约束力。
- 如果无法提供在职证明，要简洁解释原因，并用劳动合同、工资流水、社保、个税、公积金、准假证明、工牌等替代材料支撑。
- 过往旅行记录优先用签证页加出入境记录；如果护照章不完整，不要只依赖印章页。

## 参考文件

- `references/materials.md`：材料清单、文件夹结构、扫描质量规则。
- `references/cover-letter.md`：cover letter 结构和常见解释写法。
- `references/immiaccount-workflow.md`：填表决策点和安全边界。
- `references/upload-mapping.md`：ImmiAccount 附件分类映射。
- `references/official-sources.md`：最终建议前要复核的官方来源。
