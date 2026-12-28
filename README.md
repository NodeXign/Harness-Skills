# Harness-Skills

各模型通用的 Skill 库，作为子仓库挂在 AI-Harness 的 `skills/` 下。

每个 Skill 一个文件夹，里面至少有一个 `SKILL.md`：开头写清楚什么时候用，正文写怎么做。
任何能读文件的 Agent 都可以直接读取使用；Claude Code 会通过 `bin/setup.sh` 链接到全局 skills 自动触发。

新增 Skill 后提交并推送到本仓库，各端下次开会话自动取得。

## Diagramme

读取 [diagramme/SKILL.md](diagramme/SKILL.md)。Life：Notionaly 40%、Diagram Design 20%、Hairline 40%；Business：0%、80%、20%。[j7-diagram](j7-diagram/SKILL.md) 保留旧入口。上游组件单独安装，见 sources.json；不把规则同步等同于工具可用。

## Data centre planning

Read [dc-planning/SKILL.md](dc-planning/SKILL.md), version 2.1.0 (2026-12-07). Includes site screening, capacity and energy scenarios, rack-to-land arithmetic, spatial benchmark checks, ROW and community interfaces. Source ranges remain unverified scenarios unless supported by project evidence. Six arithmetic regression checks and skill format validation passed; no engineering or regulatory approval is implied.

For existing devices, link or copy this folder into the tool's skill directory after preserving any older local version. A repository pull updates the shared library; tools with an independent copy need that copy updated separately. Never replace a locally edited skill silently.

## Diagramme XHS Video

读取 [diagramme-xhs-video/SKILL.md](diagramme-xhs-video/SKILL.md)。小红书 3:4 竖版产品演示与活动复盘短视频制作技能；默认接入 ElevenLabs 专属克隆音色（`BaSZAdVTmCUQq0RUuJbo`，密钥放 `~/AI-Harness/local/tts.env`），支持已有音频复用（`files` / `--skip-tts`）、本机 Apple Silicon 克隆（`mlx-qwen3`）与 `edge_tts` 兜底，以及 `--tts-only` 两步省额度时间轴校准。

## Travel Film

读取 [travel-film/SKILL.md](travel-film/SKILL.md)。把旅行照片和视频做成电影感影片：照片转 3D 运镜、真实路线地图、照片墙、整首歌配乐与字幕，出横版、竖版 3:4 和合照版。本仓只有做法和参数；画面引擎与素材不入库，位置见各设备的 `~/AI-Harness/local/locations.md`。

## Visual reference extraction

Read [extract-taste/SKILL.md](extract-taste/SKILL.md) to turn a website, image, video, app or PDF into a measured, editable code canvas, then carry its visual language into a new piece. Measurement uses Node.js 18+ and Chromium when available. Upstream: [ibelick/skills](https://github.com/ibelick/skills).

## E-books

Read [zlib/SKILL.md](zlib/SKILL.md) to search Z-Library, [metadata/SKILL.md](metadata/SKILL.md) to edit local e-book metadata, and [kindle/SKILL.md](kindle/SKILL.md) to send a local book to Kindle. The zlib CLI and a user-owned account login are separate prerequisites; Kindle and WeRead delivery need their own configuration. Keep account sessions and mail credentials out of this repository. Upstream: [heartleo/zlib](https://github.com/heartleo/zlib).
