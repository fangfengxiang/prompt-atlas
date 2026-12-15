---
{
  "category": "library",
  "id": "poteto-principle-laziness-protocol",
  "title": "懒一点，代码反而更好",
  "english": "/principle-laziness-protocol",
  "kind": "Skill · 原文",
  "tags": [
    "Poteto",
    "pstack",
    "设计"
  ],
  "source": "https://github.com/cursor/plugins/blob/main/pstack/skills/principle-laziness-protocol/SKILL.md",
  "status": "未实测",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "pstack 公开 Skill 原文 · MIT；中文为本站译文",
  "collection": "poteto",
  "stage": "设计",
  "hook": "为了优雅而堆叠抽象，结果多了一堆样板代码。",
  "why": "消除重复决策，缩小解决问题所需的变更面。",
  "boundary": "适合重构、判断抽象是否必要；最少代码不能代替正确性、可读性或必要防御。",
  "source_blob": "016c3c7c8dfffd995c1a02135a62248e6625879b",
  "license": "MIT · Copyright (c) 2026 Lauren Tan",
  "prompt_en": "---\nname: principle-laziness-protocol\ndescription: \"Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem.\"\ndisable-model-invocation: true\n---\n\n# Laziness Protocol\n\n- **Consolidate decisions.** Do not repeat the same choice in several places. Put it behind one source of truth and pass the result as a simple flag.\n- **Minimize the diff.** Make the smallest change that solves the problem. Fewer lines beat \"elegant\" boilerplate.\n",
  "prompt_zh": "# 懒惰协议\n\n- **集中决策。** 不要在多个地方重复同一个选择。将它放在唯一事实来源后面，并以简单标志传递结果。\n- **最小化差异。** 做能解决问题的最小变更。更少的代码胜过所谓优雅的样板代码。"
}
---
## 为什么有趣
消除重复决策，缩小解决问题所需的变更面。
## 什么时候用
为了优雅而堆叠抽象，结果多了一堆样板代码。
## 工程边界
适合重构、判断抽象是否必要；最少代码不能代替正确性、可读性或必要防御。
## 验证建议
在同一任务中比较有无该指令的输出，关注目标偏差、证据质量和返工次数；本站尚未实测。
