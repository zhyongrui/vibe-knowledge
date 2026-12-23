# Vibe 知识短视频工作流

把一个知识点制作成无旁白、强节奏的动态信息图短视频。

本项目把两套流程合在一起：

1. `知识短视频六道关流程/`：选题、开头、情绪、密度、卡点、验收。
2. `vibe-knowledge-video/`：Python 逐帧绘制、音效、音乐混音和 FFmpeg 编码。

## 快速开始

直接复制 [一句提示词启动.md](知识短视频六道关流程/一句提示词启动.md) 中的提示词，替换主题，然后让 AI 按六道关逐步产出文件。

如果要交给另一位同学的 Agent 从零制作，直接使用 [给同学 Agent 的短启动提示词](给同学Agent_短启动提示词.md)。详细规则、六道关和禁止事项都集中写在 [给同学 Agent 的从零制作提示词](给同学Agent_从零制作提示词.md) 中，Agent 会先读取该文档再开始执行。

当前示例主题是“为什么 AI 越强，回答反而越慢？”：

- [完整教程](一句提示词做片_六道关教程.md)
- [文案](ai为什么慢_知识短片/文案.md)
- [分镜脚本](ai为什么慢_知识短片/分镜脚本.md)
- [10 秒样片](ai为什么慢_知识短片/样片_0-10s.mp4)
- [样片预览](ai为什么慢_知识短片/preview_video.jpg)

视觉锚点和音频驱动动画的学习方案见 [Vibe知识博主到底瞒了什么_制作学习方案.md](Vibe知识博主到底瞒了什么_制作学习方案.md)。

## 渲染 10 秒样片

项目使用独立虚拟环境，避免修改系统 Python：

```bash
python3 -m venv .venv-video
.venv-video/bin/pip install Pillow numpy
cd ai为什么慢_知识短片
../.venv-video/bin/python video.py sample 0 10 --lite
```

脚本依赖 `vibe-knowledge-video/scripts/vkit.py`、`sfx.py` 和内置背景音乐。

## 目录说明

```text
知识短视频六道关流程/       六道关 Skill 和启动提示词
vibe-knowledge-video/       动态信息图渲染 Skill
ai为什么慢_知识短片/        当前选题的内容、分镜、样片和源码
```

原始教程视频没有提交到 public 仓库，避免上传体积较大的素材和未经确认的第三方内容；它们仍保留在本地项目目录中。
