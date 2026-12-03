# web-audio-annotator 规格

## 目的

使 annotator 播放音频任务、查看简易波形，并标注时间段。

## 需求

### 需求：用户可在波形时间轴上标注音频片段
Web 应用应为 audio 模态任务提供音频标注器，含播放、简易波形，以及通过 annotations API 持久化 start/end 片段时间标注的能力。

#### 场景：添加音频片段
- **当** 用户设置 start 与 end 时间、添加片段并保存
- **则** 标注集包含带这些时间的 audio_span