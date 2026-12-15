---
{
  "category": "library",
  "id": "poteto-in-your-own-words",
  "title": "先别动手，复述我的目标",
  "english": "/in-your-own-words",
  "kind": "Skill · 原文",
  "tags": [
    "Poteto",
    "pstack",
    "理解"
  ],
  "source": "https://github.com/cursor/plugins/blob/main/pstack/skills/in-your-own-words/SKILL.md",
  "status": "未实测",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "pstack 公开 Skill 原文 · MIT；中文为本站译文",
  "collection": "poteto",
  "stage": "理解",
  "hook": "当需求听起来很清楚，却总是做偏。",
  "why": "让 Agent 用自己的语言重述目标与问题，暴露它的理解偏差。",
  "boundary": "适合语音长需求、跨团队协作和大改造；复述不是验收，仍需验证。",
  "source_blob": "4b2a476a9017863032c8dba9d12f0a2026943292",
  "license": "MIT · Copyright (c) 2026 Lauren Tan",
  "prompt_en": "---\nname: in-your-own-words\ndescription: \"Restate in your own words what you think the user's goals are and what problem they're trying to solve. Use for /in-your-own-words.\"\ndisable-model-invocation: true\n---\n\nRestate in your own words what you think the user's goals are and what problem they're trying to solve.\n",
  "prompt_zh": "用你自己的话重新表述你认为用户想达成的目标，以及他们试图解决的问题。"
}
---
## 为什么有趣
让 Agent 用自己的语言重述目标与问题，暴露它的理解偏差。
## 什么时候用
当需求听起来很清楚，却总是做偏。
## 工程边界
适合语音长需求、跨团队协作和大改造；复述不是验收，仍需验证。
## 验证建议
在同一任务中比较有无该指令的输出，关注目标偏差、证据质量和返工次数；本站尚未实测。
