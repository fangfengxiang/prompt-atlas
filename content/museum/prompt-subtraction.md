---
{
  "category": "museum",
  "id": "prompt-subtraction",
  "title": "提示词减法",
  "english": "Prompt Subtraction",
  "kind": "研究案例 · 改写",
  "tags": [
    "Poteto",
    "Harness",
    "确定性"
  ],
  "source": "https://poteto.fyi/en/",
  "status": "未实测",
  "source_type": "二手线索",
  "checked": "2026-12-15",
  "prompt_origin": "本站双语原创改写 · 非作者原文",
  "collection": "poteto",
  "stage": "设计",
  "hook": "如果规则能被代码保证，为什么还要写给 AI？",
  "why": "将可确定性验证的约束下沉到工程机制，减轻提示词负担。",
  "prompt_en": "Audit the agent-facing instructions. Identify rules that types, tests, or linters can enforce; validate the mechanism before removing the corresponding prose. Preserve necessary safety constraints.",
  "prompt_zh": "审查 Agent 指令。标记能由类型、测试或检查器保证的规则；先验证机制，再删除对应文字，不移除必要的安全约束。",
  "bilingual_kind": "adaptation"
}
---
## 为什么有趣
用类型、测试和自动检查承载可机械判定的规则，让提示词专注目标与判断。
## 来源状态
当前使用第三方整理作为线索，不将其认定为已核验的原始系统提示词。
## 失效边界
不可机械判定的价值冲突仍需自然语言与人工决策。

