---
{
  "category": "library",
  "id": "dspy-grounded-proposer",
  "title": "让提示词参考失败历史",
  "english": "Grounded Instruction Proposer",
  "kind": "元指令 · 源码摘录",
  "tags": [
    "DSPy",
    "实验"
  ],
  "source": "https://github.com/stanfordnlp/dspy/blob/main/dspy/propose/grounded_proposer.py",
  "status": "未实测",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "DSPy GenerateSingleModuleInstruction 签名中的真实 docstring；非完整运行时消息；本站中文译文",
  "collection": "dspy",
  "stage": "实验",
  "hook": "优化提示词不靠灵感，而是把任务证据喂给另一个模型。",
  "why": "真实 DSPy 源码中的元指令负责生成候选指令；可选上下文包含数据集描述、程序、模块、任务示例、历史指令与分数和提示。不是自动部署，最终仍需评价。",
  "boundary": "适合有可验证任务和样本的指令优化。候选指令须独立评测；避免训练集泄漏和优化代理指标。",
  "source_blob": "8b878d519b462a61a33871febfce981f5a2dbe3c",
  "license": "MIT",
  "license_path": "licenses/dspy-MIT.txt",
  "author": "DSPy / Stanford Future Data Systems",
  "original_lang": "en",
  "prompt_en": "Use the information below to learn about a task that we are trying to solve using calls to an LM, then generate a new instruction that will be used to prompt a Language Model to better solve the task.",
  "prompt_zh": "使用下方信息了解我们试图通过调用语言模型解决的任务，然后生成一条新的指令，用来提示语言模型更好地完成任务。"
}
---
## 为什么有趣
真实 DSPy 源码中的元指令负责生成候选指令；可选上下文包含数据集描述、程序、模块、任务示例、历史指令与分数和提示。不是自动部署，最终仍需评价。
## 怎么用与边界
适合有可验证任务和样本的指令优化。候选指令须独立评测；避免训练集泄漏和优化代理指标。
## 试一试
优化提示词不靠灵感，而是把任务证据喂给另一个模型。 对同一任务比较默认指令与此卡片，记录可核验的表现差异；本站尚未实测。
