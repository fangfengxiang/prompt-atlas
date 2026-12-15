---
{
  "category": "experiments",
  "id": "dspy-gepa",
  "title": "失败案例就是提示词的养料",
  "english": "GEPA",
  "kind": "优化实验 · 本站原创",
  "tags": [
    "DSPy",
    "实验"
  ],
  "source": "https://github.com/stanfordnlp/dspy/blob/main/docs/docs/learn/optimization/optimizers.md",
  "status": "待运行",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "本站双语实验设计 · 非 DSPy 源码原文",
  "collection": "dspy",
  "stage": "实验",
  "hook": "怎样让 Agent 从错误轨迹中学会写更好的指令？",
  "why": "GEPA 利用执行轨迹和反馈反思失败原因，提出新的指令候选，并通过评测保留有价值的候选。反思本身不等于可靠优化。",
  "boundary": "此卡是借鉴机制的原创实验指令，不能替代实际 GEPA 实现或声称获得论文效果。独立测试、预算和回归门槛不可缺。",
  "bilingual_kind": "adaptation",
  "prompt_en": "Inspect the failed task examples, execution traces, and evaluator feedback. Identify recurring failure modes grounded in evidence. Propose a minimal revised instruction for one failure pattern, explain the targeted change, and evaluate it against the previous instruction on held-out cases. Retain the candidate only when the measured trade-off justifies it; record regressions and uncertainty.",
  "prompt_zh": "检查失败样本、执行轨迹和评估反馈。依据证据识别重复失败模式。针对一个模式提出最小指令修订，解释针对性变化，并在保留的样本上与原指令比较。只有实测权衡支持时才保留候选；记录回归及不确定性。"
}
---
## 为什么有趣
GEPA 利用执行轨迹和反馈反思失败原因，提出新的指令候选，并通过评测保留有价值的候选。反思本身不等于可靠优化。
## 边界
此卡是借鉴机制的原创实验指令，不能替代实际 GEPA 实现或声称获得论文效果。独立测试、预算和回归门槛不可缺。
## 实验契约
选择一个有标签的分类或抽取任务，划分训练、验证、测试数据；固定模型与预算，对比手工基线、优化候选、最终测试结果，同时记录成本、失败样本和版本。未运行，不展示虚构成绩。
