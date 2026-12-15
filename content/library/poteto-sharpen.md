---
{
  "category": "library",
  "id": "poteto-sharpen",
  "title": "不是更大，而是更深",
  "english": "/sharpen",
  "kind": "Skill · 原文",
  "tags": [
    "Poteto",
    "pstack",
    "理解"
  ],
  "source": "https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md",
  "status": "未实测",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "pstack 公开 Skill 原文 · MIT；中文为本站译文",
  "collection": "poteto",
  "stage": "理解",
  "hook": "你让 AI 深入研究，它却给你堆出十倍的任务清单。",
  "why": "用专业标准、原始材料、具体方法和外部证据提升研究深度；可实验的选择交给实验，不可实验的偏好留给人。",
  "boundary": "用于研究、架构设计、代码审查；不要把扩张范围误当成提高质量。",
  "source_blob": "2a03402b704012a626e9351b4db9c05cfd3afd20",
  "license": "MIT · Copyright (c) 2026 Lauren Tan",
  "prompt_en": "---\nname: sharpen\ndescription: \"Make a task deeper, not bigger, then rewrite the prompt. Use for /sharpen.\"\ndisable-model-invocation: true\n---\n\nI want a deeper version of this task, not a bigger one. Before rewriting it, do four things:\n\n1. Say what a top professional in this field would do here that I'm not asking for.\n2. Name the rawest material they would start from instead of what has already been digested for me.\n3. Name the specific methods and tools they would use.\n4. Say what, other than you or me, would show the result is right.\n\nThen rewrite my prompt to ask for exactly that.\n\nHave the rewritten prompt ask the agent to prototype any choice an experiment can settle and recommend an option based on what it observed. Leave product or preference choices that no experiment can settle for me to make.\n",
  "prompt_zh": "我想要的是这个任务更深入的版本，而不是更大的版本。改写之前，做四件事：\n\n1. 说明该领域的顶尖专业人士会做哪些我尚未要求的事。\n2. 指出他们会从哪些最原始的材料着手，而不是使用已经替我消化过的材料。\n3. 指出他们会采用的具体方法和工具。\n4. 说明除了你我之外，还有什么能证明结果正确。\n\n然后改写我的提示词，准确要求这些内容。\n\n让改写后的提示词要求 Agent 对任何可由实验裁决的选择制作原型，并根据观察结果推荐方案。实验不能裁决的产品或偏好选择，留给我决定。"
}
---
## 为什么有趣
用专业标准、原始材料、具体方法和外部证据提升研究深度；可实验的选择交给实验，不可实验的偏好留给人。
## 什么时候用
你让 AI 深入研究，它却给你堆出十倍的任务清单。
## 工程边界
用于研究、架构设计、代码审查；不要把扩张范围误当成提高质量。
## 验证建议
在同一任务中比较有无该指令的输出，关注目标偏差、证据质量和返工次数；本站尚未实测。
