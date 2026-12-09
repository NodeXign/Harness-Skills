---
name: diagramme-xhs-video
description: 制作小红书 3:4 竖版（1080×1440）产品演示、线下活动复盘与工具工作流短视频。默认接入 ElevenLabs 专属克隆音色（BaSZAdVTmCUQq0RUuJbo），并支持已有音频复用（files）、本机 Apple Silicon 免费克隆（mlx-qwen3）与 edge_tts 兜底，含两步省额度时间轴校准、112 BPM 科技风配乐与烧录中文字幕。
---

# Diagramme XHS Video（小红书 3:4 演示与复盘视频 Skill）

将产品演示、线下活动复盘、AI 工具工作流制作为 **3:4 竖版（`1080 × 1440`、`30 fps`、H.264 + AAC）** 带旁白配音、112 BPM 科技风配乐与烧录中文字幕的小红书成品短视频。

执行脚本固定在：`~/AI-Harness/templates/diagramme-xhs-video/video-pipeline.mjs`。

## 何时触发
- 制作小红书 / Life 系列 3:4 竖版产品宣传、新功能 Demo、活动复盘或教程视频。
- 复用已有配音片段、或使用专属克隆声音批量合成中文/中英混读旁白。

## 默认声音与配音路由

| `ttsProvider` | 适用场景 | 关键配置 |
|---|---|---|
| **`elevenlabs`（默认首选）** | 个人专属音色全自动配音（中英混读自然） | `voice: "BaSZAdVTmCUQq0RUuJbo"`，`elevenlabsModel: "eleven_multilingual_v2"` |
| **`files` / `--skip-tts`** | 已有网页端导出的 `vo-01.mp3`..`vo-NN.mp3`，或调画面重出时零扣费复用 | 把音频放进 `src/assets/`，直接跳过合成 |
| **`mlx-qwen3`** | Mac Apple Silicon 本机 \$0 离线克隆 | 需先建 `~/AI-Harness/local/mlx-tts-venv` 与 `~/AI-Harness/local/voice-clone/profile.json` |
| **`edge`（兜底）** | 跨设备免密钥免费试做 | `voice: "zh-CN-YunxiNeural"` 或 `en-US-BrianMultilingualNeural` 等 |

**密钥安全红线**：`ELEVENLABS_API_KEY` 只存放在已被 `.gitignore` 忽略的本机文件 `~/AI-Harness/local/tts.env`（或系统环境变量），**严禁**写入 `video-manifest.json`、Git 仓库或任何输出日志。

## 两步省额度标准制作流程

使用 ElevenLabs 等按字数计费接口时，务必拆成两步，避免改一次动画重扣一次语音额度：

### 1. 准备素材与初版清单
- 现场照片：`avif` 等格式先用 `ffmpeg` 转为高画质 `.jpg`；实拍首图放第 1 幕展示在场感。
- 网页/产品录屏截图：若原片底部带英文字幕条，先用 `ffmpeg -vf "crop=1920:950:0:0"` 裁干净并看图确认无残留字符，再嵌入 `.browser-frame`。
- 编写 `src/video-manifest.json`：
  ```json
  {
    "output": "Demo_Output.mp4",
    "html": "demo-video.html",
    "fps": 30,
    "ttsProvider": "elevenlabs",
    "voice": "BaSZAdVTmCUQq0RUuJbo",
    "elevenlabsModel": "eleven_multilingual_v2",
    "bgmVolume": 0.16,
    "scenes": [
      {
        "dur": 12.0,
        "voiceover": "第 1 幕完整旁白。",
        "subtitles": []
      }
    ]
  }
  ```

### 2. 第一步：仅合成旁白并测算时长（`--tts-only`）
```bash
node ~/AI-Harness/templates/diagramme-xhs-video/video-pipeline.mjs --dir "<输出目录>" --tts-only
```
- 管线会自动调用 `ffprobe` 打印每一幕的真实 `voDur`、建议 `suggestedDur = ceil((voDur + 1.0) * 2) / 2` 与绝对语音窗口 `vo_window`。
- 按实际 `voDur` 更新 `src/video-manifest.json` 中每幕 `dur` 与 `subtitles` 全局绝对秒数，并同步更新 `src/demo-video.html` 的 `SCENES` 与 `TOTAL`。
- **字幕单行规则**：每条字幕控制在不超出 **22–24 个汉字宽度**，保证在 `PingFang SC 34px`（`MarginV=96`）下单行清晰不折行。

### 3. 第二步：跳过合成直接出片（`--skip-tts`）
```bash
node ~/AI-Harness/templates/diagramme-xhs-video/video-pipeline.mjs --dir "<输出目录>" --skip-tts
```
- 直接复用已生成并校准好的 `src/assets/vo-01.mp3`..`vo-NN.mp3`，完成 112 BPM 科技风 BGM 混音、Playwright 逐帧渲染与 `cwd: root` 相对路径 `ass=src/assets/subtitles.ass` 字幕烧录。
- 后续如果只微调 HTML 动效、文案卡片或字幕时间戳，**只跑 `--skip-tts` 即可**，不重复消耗 ElevenLabs 额度。

## 品牌版式与视觉红线
- **画布与配色**：`1080 × 1440`（3:4），白底 `#FFFFFF`、暖黑 `#231F20`、辅助灰 `#616161`、强调蓝 `#1257FD`。
- **品牌页眉**：左上角黑色胶囊 **`人在坡岛`** + 右上角 **`Stay SG`** 内联 SVG Logo（可加轻量蓝色栏目胶囊）。
- **页脚规范**：左下角**只写内容主题**（严禁把“朋友口吻”等对 Agent 指令印在画面上），右下角写两位数页码 `01 / 0N`。
- **字幕安全区**：`.scene` 底部预留 `bottom: 168px`（保证正文卡片与 URL 按钮结束于 `y ≤ 1272px`），不与 `MarginV=96` 烧录字幕重叠。
- **开场钩子**：第 1 幕优先抛真实痛点或现场产品实拍图建立在场感；不要直接用二维码贴片（避开平台审核风险），用清晰 URL 引导即可。

## 必做质检与合规边界
1. **技术校验**：对成品 `.mp4` 跑 `ffprobe` 确认 `1080×1440`、`30 fps`、`h264 (yuv420p)`、`aac 44100 Hz stereo` 与总时长匹配 `TOTAL`。
2. **逐幕抽帧目视质检**：用 `ffmpeg` 按每幕高潮时间点抽取 `src/assets/qa-s1.png`..`qa-sN.png`，逐张看图确认无文字裁切、无残留英文字幕、中文单行字幕不遮挡正文与按钮。
3. **交付落盘**：输出至 `人在坡岛/待发布/<包名>/`，附按 `tone-and-caption.md` 编写的 `caption.md`（正文不堆裸链，外链统一放“置顶评论”区块）；**严禁自动发布、上传或外发**，须交用户审阅确认。
