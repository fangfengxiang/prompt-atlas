---
{
  "category": "guides",
  "id": "context-budget",
  "title": "上下文预算与渐进披露",
  "english": "Context Budget",
  "kind": "方法论",
  "tags": [
    "上下文",
    "Skill",
    "渐进披露"
  ],
  "source": "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents",
  "status": "未实测",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "本站原创改写，非作者原文"
}
---
## 核心思想
系统提示词负责稳定行为规则，领域资料按需加载。有限上下文应优先保留当前任务所需证据。
## 反模式
每轮注入所有历史规则、文档和工具描述。
## 验证
测量任务成功率、上下文长度和关键信息漏检。

## 可复制示例（本站原创改写）
```text
只在任务确实需要时读取领域说明；引用具体来源，不凭记忆猜测业务口径。
```
