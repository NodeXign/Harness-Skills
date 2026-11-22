# Harness-Skills

各模型通用的 Skill 库，作为子仓库挂在 AI-Harness 的 `skills/` 下。

每个 Skill 一个文件夹，里面至少有一个 `SKILL.md`：开头写清楚什么时候用，正文写怎么做。
任何能读文件的 Agent 都可以直接读取使用；Claude Code 会通过 `bin/setup.sh` 链接到全局 skills 自动触发。

新增 Skill 后提交并推送到本仓库，各端下次开会话自动取得。

## Diagramme

读取 [diagramme/SKILL.md](diagramme/SKILL.md)。Life：Notionaly 40%、Diagram Design 20%、Hairline 40%；Business：0%、80%、20%。[j7-diagram](j7-diagram/SKILL.md) 保留旧入口。上游组件单独安装，见 sources.json；不把规则同步等同于工具可用。
