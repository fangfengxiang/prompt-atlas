---
{
  "category": "library",
  "id": "poteto-principle-fix-root-causes",
  "title": "不要在伤口上贴更多创可贴",
  "english": "/principle-fix-root-causes",
  "kind": "Skill · 原文",
  "tags": [
    "Poteto",
    "pstack",
    "验证"
  ],
  "source": "https://github.com/cursor/plugins/blob/main/pstack/skills/principle-fix-root-causes/SKILL.md",
  "status": "未实测",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "pstack 公开 Skill 原文 · MIT；中文为本站译文",
  "collection": "poteto",
  "stage": "验证",
  "hook": "同类 Bug 一直出现，Agent 却不断添加 guard 和 retry。",
  "why": "沿因果链找到首次错误决策；区分合法异常与本不该存在的状态，修复同类模式。",
  "boundary": "适用于生产排障；合法边界仍需防御，不应盲目删除保护机制。",
  "source_blob": "b5e41168eb5944f583cf1d225e39552a48473dfe",
  "license": "MIT · Copyright (c) 2026 Lauren Tan",
  "prompt_en": "---\nname: principle-fix-root-causes\ndescription: \"Apply when debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when the state it handles is legitimate.\"\ndisable-model-invocation: true\n---\n\n# Fix Root Causes\n\nFix the fault, not the place where it surfaced. The root cause is the first place the system did something it should not do, or failed to handle a state it should handle.\n\n- Reproduce first. Ask \"why\" until the answer is a wrong decision in the code. When stuck, instrument and read the actual state.\n- Ask whether the state that triggered the symptom is legitimate. If it is, handle it where the code broke. If it should never exist, a check there hides the bug, so find what produced it. Guards, retries, swallowed errors, clamped values, and discarded state are the usual ways to hide a bug.\n- Fix the pattern, not the instance. Find every place with the same fault.\n- If the deciding fact took a deep dig, propose the cheap, always-on signal that would have shown it at first look.\n",
  "prompt_zh": "# 修复根因\n\n修复故障本身，而不是故障显现的位置。根因是系统第一次做了不该做的事，或没有处理应该处理的状态的位置。\n\n- 首先复现。持续追问为什么，直到找到代码中的错误决策。卡住时，添加观测并读取实际状态。\n- 判断触发症状的状态是否合法。若合法，就在代码出错的位置处理。若它本不应存在，此处加检查只是隐藏 Bug，应寻找产生它的地方。保护判断、重试、吞掉错误、限制数值和丢弃状态是常见的掩盖方式。\n- 修复问题模式，而非单个实例。找出存在同样故障的所有位置。\n- 如果关键事实需要深入挖掘才能发现，就提出一个成本低、持续开启、能让它一眼可见的观测信号。"
}
---
## 为什么有趣
沿因果链找到首次错误决策；区分合法异常与本不该存在的状态，修复同类模式。
## 什么时候用
同类 Bug 一直出现，Agent 却不断添加 guard 和 retry。
## 工程边界
适用于生产排障；合法边界仍需防御，不应盲目删除保护机制。
## 验证建议
在同一任务中比较有无该指令的输出，关注目标偏差、证据质量和返工次数；本站尚未实测。
