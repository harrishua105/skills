# Codex Skills

这是我的个人 Codex skills 开源仓库，用来整理、分享和维护可复用的 Codex 工作流。

## 仓库结构

```text
.
├── skills/
│   └── <skill-name>/
│       ├── SKILL.md
│       ├── agents/
│       │   └── openai.yaml
│       ├── scripts/
│       ├── references/
│       └── assets/
├── templates/
│   └── basic-skill/
│       └── SKILL.md
├── CONTRIBUTING.md
└── LICENSE
```

每个 skill 都应该是一个独立目录，目录名使用小写字母、数字和连字符，例如 `pdf-cleanup`、`github-pr-brief`。

## 安装单个 skill

克隆仓库后，把需要的 skill 复制到本机 Codex skills 目录：

```powershell
git clone https://github.com/<your-github-username>/codex-skills.git
cd codex-skills
Copy-Item -Recurse .\skills\<skill-name> "$env:USERPROFILE\.codex\skills\"
```

如果设置了 `CODEX_HOME`，也可以复制到：

```powershell
Copy-Item -Recurse .\skills\<skill-name> "$env:CODEX_HOME\skills\"
```

## 新增 skill

1. 在 `skills/` 下创建一个新的 skill 目录。
2. 添加必需文件 `SKILL.md`。
3. 只在确实有用时添加 `scripts/`、`references/`、`assets/`。
4. 保持 `SKILL.md` 精简，详细资料放到 `references/`。
5. 不要提交密钥、私有数据、`.env` 文件或账号凭据。

可以从模板开始：

```powershell
Copy-Item -Recurse .\templates\basic-skill .\skills\my-skill
```

然后修改 `skills/my-skill/SKILL.md` 里的 `name`、`description` 和正文。

## 发布前检查

- `SKILL.md` 包含 YAML frontmatter，并且至少有 `name` 和 `description`。
- skill 名称和目录名一致，使用小写连字符格式。
- 说明只包含 Codex 执行任务真正需要的内容。
- 脚本可以在干净环境中运行，并且没有硬编码本机私有路径。
- 没有提交 secrets、tokens、cookies、私钥或个人敏感文件。

## 许可

本仓库默认使用 MIT License。单个 skill 如果需要不同许可，应在对应目录中单独说明。
