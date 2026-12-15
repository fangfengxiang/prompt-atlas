---
{
  "category": "library",
  "id": "poteto-principle-redesign-from-first-principles",
  "title": "假如从第一天就知道这个需求",
  "english": "/principle-redesign-from-first-principles",
  "kind": "Skill · 原文",
  "tags": [
    "Poteto",
    "pstack",
    "设计"
  ],
  "source": "https://github.com/cursor/plugins/blob/main/pstack/skills/principle-redesign-from-first-principles/SKILL.md",
  "status": "未实测",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "pstack 公开 Skill 原文 · MIT；中文为本站译文",
  "collection": "poteto",
  "stage": "设计",
  "hook": "系统不断加补丁，设计越来越不自然。",
  "why": "把新增需求视为最初的基础假设，从整体重新推导目标设计，再分步交付。",
  "boundary": "适用于结构性需求变化，不意味着每次重写系统；实施仍应渐进。",
  "source_blob": "5ca5246cbb0fa08884ce17b0d22c117ae1ad67b8",
  "license": "MIT · Copyright (c) 2026 Lauren Tan",
  "prompt_en": "---\nname: principle-redesign-from-first-principles\ndescription: \"Apply when integrating a new requirement into an existing design.\"\ndisable-model-invocation: true\n---\n\n# Redesign From First Principles\n\nWhen integrating a change, don't bolt it onto the existing design. Redesign as if the requirement had been a foundational assumption from the start.\n\n- Read all affected files and understand the current design\n- Ask: \"if we were writing this from scratch with this new requirement, what would we build?\"\n- Propagate the change through every reference: types, docs, examples, rationale sections\n- Think about the whole redesign, then deliver it incrementally\n\nThis is the method for preserving option value when integrating changes into an existing design.\n",
  "prompt_zh": "# 从第一性原理重新设计\n\n整合变更时，不要把它硬接到已有设计上。重新设计，就像该需求从一开始就是基础假设。\n\n- 阅读所有受影响的文件，理解当前设计。\n- 问自己：如果从零开始，并且已知这个新需求，我们会构建什么？\n- 将变更传播到所有引用处：类型、文档、示例和设计理由。\n- 思考整体重设计，然后渐进交付。\n\n这是整合现有设计变更时保留未来选择价值的方法。"
}
---
## 为什么有趣
把新增需求视为最初的基础假设，从整体重新推导目标设计，再分步交付。
## 什么时候用
系统不断加补丁，设计越来越不自然。
## 工程边界
适用于结构性需求变化，不意味着每次重写系统；实施仍应渐进。
## 验证建议
在同一任务中比较有无该指令的输出，关注目标偏差、证据质量和返工次数；本站尚未实测。
