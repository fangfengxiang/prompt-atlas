---
{
  "category": "patterns",
  "id": "constraint-offloading",
  "title": "约束下沉",
  "english": "Constraint Offloading",
  "kind": "设计模式 · 原创综合",
  "tags": [
    "Harness",
    "权限",
    "确定性"
  ],
  "source": "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents",
  "status": "未实测",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "本站原创改写，非作者原文"
}
---
## 问题
用自然语言保证本应确定性的权限、格式或状态约束。
## 解法
将可判定不变量移入工具、类型、测试或权限层。
## 边界
系统提示词仍需说明工具的能力和限制。

## 可复制示例（本站原创改写）
```text
使用已授权工具执行动作；不要用文本声明替代权限检查、事务或数据校验。
```
