# 贡献说明

这个仓库主要用于维护个人 Codex skills。欢迎通过 issue 或 pull request 反馈问题、补充适配说明或改进已有 skill。

## 提交规范

- 一个 pull request 只处理一个明确主题。
- 新增 skill 放在 `skills/<skill-name>/`。
- skill 目录名使用小写字母、数字和连字符。
- `SKILL.md` 必须包含 `name` 和 `description` frontmatter。
- 不要提交密钥、账号凭据、`.env`、cookie、私有数据或本机绝对路径。

## Skill 内容原则

- 只写 Codex 执行任务需要知道的内容。
- 避免把通用教程、长篇背景和过程记录塞进 `SKILL.md`。
- 复杂参考资料放到 `references/`，并在 `SKILL.md` 中说明什么时候读取。
- 可重复、容易出错的步骤优先沉淀为 `scripts/`。
- 输出模板、图片、字体等资源放到 `assets/`。

## 发布前自检

```powershell
git status --short
```

确认 diff 中没有私有文件后再提交。
