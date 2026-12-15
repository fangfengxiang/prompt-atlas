---
{
  "category": "library",
  "id": "poteto-reframe",
  "title": "换一套词，换一个世界",
  "english": "/reframe",
  "kind": "Skill · 原文",
  "tags": [
    "Poteto",
    "pstack",
    "理解"
  ],
  "source": "https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md",
  "status": "未实测",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "pstack 公开 Skill 原文 · MIT；中文为本站译文",
  "collection": "poteto",
  "stage": "理解",
  "hook": "你知道想做什么，却说不出专业名字。",
  "why": "领域词汇是压缩的专业认知；先消歧，再用跨学科术语和真实来源重构问题。",
  "boundary": "适合领域陌生、需求含糊的任务；类比不是等价关系，必须指出失效边界。",
  "source_blob": "57a219851a939cfb1ee46ed74b20a5196a983539",
  "license": "MIT · Copyright (c) 2026 Lauren Tan",
  "prompt_en": "---\nname: reframe\ndescription: \"Teach the expert words for what the operator is building, borrow words from neighboring fields that solved the same problem, then rewrite their description with them. Use for /reframe.\"\ndisable-model-invocation: true\n---\n\nTeach the operator the expert words for what they are building. Start from their own files, code and description, not a summary.\n\nIf their description could name more than one problem, first list the two or three problems it could be, each with the one term that names it and the sign that would tell it apart from the others. Then teach the words for the most likely one and say why you picked it.\n\n1. Give 8 to 12 terms, ranked by how much each would change what gets built. For each, give the word and its meaning in one plain sentence, the part of their description it names, one real project, paper or system that uses it that way, with a link, and what it lets them ask an agent for.\n2. Pick 2 or 3 neighboring fields that solved the same shape of problem under other names. For each, say what carries over, where the analogy breaks, and which terms come back.\n3. Name what they didn't mention but should care about.\n4. Rewrite their description with the new words.\n\nOpen every link and confirm it uses the term that way. Cut any citation you can't confirm. No padding.\n",
  "prompt_zh": "教操作者描述正在构建的事物时应该使用的专业术语。从他们自己的文件、代码和描述出发，而不是摘要。\n\n如果描述可能对应多个问题，先列出两到三个可能的问题，每个给出命名它的术语以及区分它的迹象。然后解释最可能的问题对应的术语，并说明选择理由。\n\n1. 给出 8 到 12 个术语，按其改变建设方案的程度排序。每个术语用一句通俗的话解释其含义，指出它对应描述中的哪一部分，附上真实采用该术语的项目、论文或系统链接，并说明借此可以要求 Agent 做什么。\n2. 选择两到三个在不同名称下解决过同类问题的邻近领域。说明可以迁移什么、类比在哪里失效，以及可以借用哪些术语。\n3. 指出用户未提及但值得关注的事项。\n4. 使用新术语改写用户的描述。\n\n打开每条链接，确认其确实这样使用术语。删除无法核实的引用。不要凑字数。"
}
---
## 为什么有趣
领域词汇是压缩的专业认知；先消歧，再用跨学科术语和真实来源重构问题。
## 什么时候用
你知道想做什么，却说不出专业名字。
## 工程边界
适合领域陌生、需求含糊的任务；类比不是等价关系，必须指出失效边界。
## 验证建议
在同一任务中比较有无该指令的输出，关注目标偏差、证据质量和返工次数；本站尚未实测。
