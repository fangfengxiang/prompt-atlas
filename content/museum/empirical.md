---
{
  "category": "museum",
  "id": "empirical",
  "title": "实证主义提示词",
  "english": "Empirical Prompting",
  "kind": "用户提示词 · 改写",
  "tags": [
    "Poteto",
    "证据",
    "验证"
  ],
  "source": "https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md",
  "status": "未实测",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "本站双语原创改写 · 非作者原文",
  "collection": "poteto",
  "stage": "验证",
  "hook": "别说它应该可以，拿证据来。",
  "why": "把模型自信转化为可观察、可复现的证据。",
  "prompt_en": "Do not infer the conclusion from code alone. Run the smallest reproducible experiment, report the observations, and state what remains unverified.",
  "prompt_zh": "不要仅凭代码推测结论。运行最小可复现实验，提供观察结果，明确尚未验证的部分。",
  "bilingual_kind": "adaptation"
}
---
## 为什么有趣
把判断从语言描述转为可复现观察：命令输出、实际运行状态或测量结果。
## 失效边界
实验环境可能不代表生产；工具输出也可能有缺陷。
## 验证
测试能否区分实际运行成功和仅阅读代码后的推测。

