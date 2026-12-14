---
{
  "category": "patterns",
  "id": "evidence-first",
  "title": "证据优先",
  "english": "Evidence First",
  "kind": "设计模式 · 原创综合",
  "tags": [
    "实证",
    "验证"
  ],
  "source": "https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-help/references/prompting.md",
  "status": "未实测",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "本站原创改写，非作者原文"
}
---
## 问题
模型容易把推测写成事实。
## 解法
定义可接受的证据类型，明确观察、推断与未知的区别。
## 代价
可能增加工具调用与延迟。

## 可复制示例（本站原创改写）
```text
结论必须区分直接观察、推断和未验证事项；在需要时提供证据出处。
```
