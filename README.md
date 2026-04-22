# tax-skill

携程酒店税费相关的 Claude Code Skill 集合，由 Harris HUA 维护。

## 包含的 Skill

| Skill | 用途 |
|-------|------|
| `hotel-star-tax-rule-import` | 从 Nova 税费看板导出文件，按星级生成批量导入 Excel |

## 安装方法

**前提：** 需要安装 [Claude Code](https://claude.ai/code)，并且有公司 GitLab 访问权限。

**第一步：克隆仓库**

```bash
git clone https://git.dev.sh.ctripcorp.com/huahz/tax-skill.git
```

**第二步：复制 skill 到本地**

```bash
# macOS / Linux
cp -r tax-skill/hotel-star-tax-rule-import ~/.claude/skills/

# Windows（Git Bash）
cp -r tax-skill/hotel-star-tax-rule-import ~/.claude/skills/
```

**第三步：安装 Python 依赖**

`hotel-star-tax-rule-import` 的脚本依赖 `openpyxl`：

```bash
pip install openpyxl
```

**第四步：重启 Claude Code**

重启后在对话中说"帮我生成税费规则批量导入文件"，Claude 会自动调用对应 skill。

## 更新

```bash
cd tax-skill
git pull
cp -r hotel-star-tax-rule-import ~/.claude/skills/
```

## 维护人

Harris HUA（华泓喆）
