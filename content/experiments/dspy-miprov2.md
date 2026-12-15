---
{
  "category": "experiments",
  "id": "dspy-miprov2",
  "title": "把提示词交给优化器",
  "english": "MIPROv2",
  "kind": "优化实验 · 本站原创",
  "tags": [
    "DSPy",
    "实验"
  ],
  "source": "https://github.com/stanfordnlp/dspy/blob/main/docs/docs/api/optimizers/MIPROv2.md",
  "status": "待运行",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "本站双语实验设计 · 非 DSPy 源码原文",
  "collection": "dspy",
  "stage": "实验",
  "hook": "不用人工试几十个版本，能否由数据选择指令与示例？",
  "why": "MIPROv2 生成并搜索指令和少样本示例组合，以任务指标选择候选。",
  "boundary": "以下只是可复制的实验设计指令，不是 MIPROv2 内部提示词。实际实验须调用 DSPy 优化器并隔离测试集。",
  "bilingual_kind": "adaptation",
  "prompt_en": "Given a task specification, representative labeled examples, and a scoring metric, propose three alternative instructions and candidate demonstrations. Explain the expected differences. Evaluate candidates on a separate validation split; report the measured scores and costs. Do not select by subjective preference. Keep the final test set unseen until selection is frozen.",
  "prompt_zh": "给定任务契约、代表性标注样本与评分指标，提出三组替代指令及候选示例，说明预期差异。在独立验证集上评测各候选，报告实测分数与成本，不以主观喜好选优。候选确定前不得查看最终测试集。"
}
---
## 为什么有趣
MIPROv2 生成并搜索指令和少样本示例组合，以任务指标选择候选。
## 边界
以下只是可复制的实验设计指令，不是 MIPROv2 内部提示词。实际实验须调用 DSPy 优化器并隔离测试集。
## 实验契约
选择一个有标签的分类或抽取任务，划分训练、验证、测试数据；固定模型与预算，对比手工基线、优化候选、最终测试结果，同时记录成本、失败样本和版本。未运行，不展示虚构成绩。
