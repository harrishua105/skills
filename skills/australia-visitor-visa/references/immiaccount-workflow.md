# ImmiAccount 填表流程

## 开始前

- 先复核当前官方 Home Affairs 页面，确认签证类别和 stream。
- 对于人在澳洲境外、赴澳旅游的中国大陆普通护照申请人，通常选择 Visitor visa subclass 600 Tourist stream，不选择 eVisitor 651。
- 让用户自己登录并处理 MFA/CAPTCHA。不要索要或保存密码、验证码。
- 创建申请后记录 TRN。

## 表格关键决策点

Application context：

- Current location 和 legal status。
- Stream 和 reason for visit。
- Significant dates：写到达和离开日期，并引用机票/酒店证据。
- Group processing：除非确实作为 group lodging，否则通常 No。
- Special category：除非符合外交、UN Laissez-Passer 等特殊情况，否则通常 No。

Applicant：

- 护照信息严格按护照填写。
- 有中国身份证就填写 National ID。
- Birth city/province/country 优先从身份证、护照、户口本或用户确认中获得。
- Relationship status 按户口本或用户确认填写，不要把未婚伴侣写成 spouse。
- Other passports、other names、other citizenships 只在真实存在时填写。
- Previous Australia travel/application 按事实填写。

Companion：

- 共同机票、共同酒店或共同 itinerary 中有同行人时添加 travelling companion。
- Relationship 必须准确，例如 friend、partner、family member。不要虚构婚姻关系。

Contact：

- 填 current residential address、postal address、phone、email。
- 如果提交居住证或居住地址证明，地址尽量和材料一致。

Employment/finance：

- 涉及公司信息前，先向用户确认职位、公司英文名、入职日期、公司地址、主管/HR 联系人、薪资、电话和邮箱。
- 如果页面提示公司邮箱格式异常，但用户确认该邮箱是官方邮箱，得到用户确认后再继续。
- Financial support 通常选 self-funded；如果有人担保或资助，要补充资助人身份、关系、资金证明和资助说明。

Health、character、visa history、declarations：

- 逐项按原问题理解，不要替用户猜。
- 健康、品格、犯罪、拒签、军警背景、声明类问题必须得到用户明确确认后再选择。
- 如果过去五年在某国连续停留超过三个月，相关问题必须如实披露。

Priority/fast-track：

- 如果页面出现付费 priority consideration，说明额外费用。默认选 No，除非用户明确要加急。

## 安全边界

- 最终 submit 和 payment 前必须停下，等待用户当场确认。
- 不要输入支付卡信息。
- 如果提交后要求 biometrics，说明 Home Affairs 会发送指引，用户需要自行预约并完成。
- 如果浏览器自动化无法稳定上传文件，改为给用户手动上传映射，不要强行操作。
