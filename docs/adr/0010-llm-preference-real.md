# LLM 偏好适配器支持 real 模式

- 状态：Accepted（修订 0008）
- 日期：2026-12-03
- 相关：[0008](./0008-llm-preference-stub-export.md)

## 背景

可选增强 O5：stub-only 偏好推理不足。

## 决策

当环境变量 `LLM_BASE_URL` 与 `LLM_API_KEY` 同时存在时，`llm-preference` 适配器 `mode=real`，经 OpenAI 兼容 `/chat/completions` 选择 a/b/tie；否则保持 stub。

## 后果

- 利：可接外部 LLM  
- 弊：依赖外网与密钥；失败时回退 stub 选择逻辑需运维知晓  
