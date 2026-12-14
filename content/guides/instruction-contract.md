---
{
  "category": "guides",
  "id": "instruction-contract",
  "title": "目标、约束与验收",
  "english": "Instruction Contract",
  "kind": "方法论",
  "tags": [
    "指令",
    "契约",
    "验收"
  ],
  "source": "https://developers.openai.com/api/docs/guides/prompt-engineering",
  "status": "未实测",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "本站原创改写，非作者原文"
}
---
## 核心思想
先定义希望改变什么，再描述允许与禁止的行为，最后明确如何判断成功。
## 反模式
把角色形容词、执行步骤和业务规则混写，不区分目标与手段。
## 验证
对比只给任务与同时给验收条件的完成率。

## 可复制示例（本站原创改写）
```text
完成指定任务；遵守权限与输入边界；用可复查证据说明是否达到验收条件。
```
