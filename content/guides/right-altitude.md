---
{
  "category": "guides",
  "id": "right-altitude",
  "title": "恰当的指令抽象层级",
  "english": "Right Altitude",
  "kind": "方法论",
  "tags": [
    "上下文",
    "指令",
    "自治"
  ],
  "source": "https://www.anthropic.com/research/effective-context-engineering-for-ai-agents",
  "status": "未实测",
  "source_type": "一手资料",
  "checked": "2026-12-15",
  "prompt_origin": "本站原创改写，非作者原文"
}
---
## 核心思想
指令应清楚表达目标、判断准则和必要边界，而不是把所有可能情况编码成流程树。
## 适用与边界
开放式任务适合保留自主空间；支付、授权、数据写入等确定性约束应由外部系统执行。
## 如何验证
固定模型与工具，对比细粒度流程、空泛目标和带验收的目标，观察成功率、越权和耗时。

## 可复制示例（本站原创改写）
```text
目标是完成用户的任务。先确定验收条件；在允许的范围内自行选择实现路径。遇到权限不足或证据缺失时明确报告。
```
