---
{
  "category": "museum",
  "id": "delusional",
  "title": "妄想式目标",
  "english": "Delusional Prompting",
  "kind": "用户提示词 · 改写",
  "tags": [
    "Poteto",
    "探索",
    "性能"
  ],
  "source": "https://github.com/cursor/plugins/issues/1376",
  "status": "未实测",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "本站双语原创改写 · 非作者原文",
  "collection": "poteto",
  "stage": "挑战",
  "hook": "不要只求快一点，试试十倍目标。",
  "why": "大胆的目标迫使 Agent 搜索不同的算法或架构，而不是只微调现有实现。",
  "prompt_en": "Try to make this operation 10× faster. Preserve observable behavior; measure before and after using the same data and environment. If the target is unattainable, identify the primary bottleneck with evidence and report the actual limit.",
  "prompt_zh": "尝试让该操作快 10 倍。保持原有可观察行为；用相同数据和环境测量前后结果。如果达不到，证明主要瓶颈并报告真实上限。",
  "bilingual_kind": "adaptation"
}
---
## 为什么有趣
与其给出微小优化目标，不如用高挑战目标探索算法、数据布局和架构的新空间，同时保留原有行为与验证要求。
## 边界
挑战目标不是承诺；不能为了数字破坏正确性。来源为公开 issue 中讨论的示例，不等同于已发布的系统提示词。
## 可验证实验
对同一瓶颈设置 20% 与 10 倍目标，比较实测性能和回归结果。

