---
{
  "category": "patterns",
  "id": "progressive-disclosure",
  "title": "渐进披露",
  "english": "Progressive Disclosure",
  "kind": "设计模式 · 原创综合",
  "tags": [
    "Skill",
    "上下文"
  ],
  "source": "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents",
  "status": "未实测",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "本站原创改写，非作者原文"
}
---
## 问题
一份巨大系统提示词承载所有领域细节。
## 解法
稳定规则常驻，具体知识和流程按需加载。
## 边界
必须保证检索到正确的领域信息。

## 可复制示例（本站原创改写）
```text
依据当前任务选择必要的领域说明，不提前加载无关资料。
```
