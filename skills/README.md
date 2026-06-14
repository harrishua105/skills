# Skills

把准备公开分享的 skill 放在这个目录下。

推荐结构：

```text
skills/
└── my-skill/
    ├── SKILL.md
    ├── agents/
    │   └── openai.yaml
    ├── scripts/
    ├── references/
    └── assets/
```

只有 `SKILL.md` 是必需的。其他目录按需添加。

发布前确认：

- `SKILL.md` 的 `name` 与目录名一致。
- `description` 清楚说明什么时候应该触发这个 skill。
- 没有包含私有路径、密钥、账号信息或不可公开的数据。
