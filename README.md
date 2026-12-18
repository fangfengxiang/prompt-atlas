# Prompt Atlas · 系统提示词图鉴

探索系统提示词背后的艺术、科学与工程思想。

## 定位
不是万能提示词收藏夹，而是面向 AI 工程师的知识库、案例博物馆与实验室。研究指令、角色、推理引导、行为、上下文、工具、安全边界、实证优化八条路线。

## 栏目
工程指南 / 提示词博物馆 / 系统提示词库 / 设计模式 / 专题研究 / 实验室。
策展专题：武夷梅占 / Poteto / Fabric / 李继刚 / Mollick / DSPy。系统提示词、用户指令、Skill 分别标记，原文只链接经许可或可公开查阅的源头，原创示例明确注明。

## 本地使用
Python 3.11+，无第三方依赖。`python scripts/build.py` 生成 `docs/index.html`，直接双击即可离线阅读、搜索、筛选、复制本站原创示例。也可执行 `python -m http.server 8000 --directory docs`。

## 发布到 GitHub Pages
公开仓库 `fangfengxiang/prompt-atlas` 已初始化。进入 Settings → Pages → Build and deployment，选择 GitHub Actions；在 Actions 页面手动运行 Deploy Prompt Atlas，后续 main 推送自动构建发布。也可改用 Deploy from a branch → main → /docs（此时禁用 Actions 部署工作流，且每次提交前更新生成文件）。

站点地址：https://fangfengxiang.github.io/prompt-atlas/ （以 Pages 部署状态为准）。

## 内容维护
`content/<栏目>/<id>.md` 是唯一内容源，头部 JSON 元数据（用 `---` 分隔），正文为 Markdown。`site/index.html` 为模板，`docs/index.html` 为生成产物。不要直接编辑 docs。运行构建会检查字段、ID、目录与链接格式。

## 建设路线
1. 建立知识库及可搜索静态站（本次首批内容）。
2. 深入八条研究路线，补充真实原文版本、许可与来源证据。
3. 提示词模式、反模式和写作风格，建立可复用方法。
4. 引入真实模型实验，记录模型版本、预算、样本、原始输出和结果；未运行不展示数据。
5. 形成 Coding、业务、Data、SRE Agent 的工程实践。

## 设计决策
首版使用 Python 标准库静态生成代替 Astro，便于零依赖构建和离线验证；未来可在内容契约保持不变的情况下迁移 Astro。生成站支持单页检索及可分享条目 hash。

## 展览与许可
- [武夷梅占 · 做事之道](https://fangfengxiang.github.io/prompt-atlas/#wuyi-meizhan)：作者主动提供原作并要求本站收录；未声明开放许可，英文为本站译文。
- [Poteto](https://fangfengxiang.github.io/prompt-atlas/#poteto)：pstack MIT。
- [Fabric](https://fangfengxiang.github.io/prompt-atlas/#fabric)：MIT。
- [李继刚](https://fangfengxiang.github.io/prompt-atlas/#lijigang)：write-prompt Apache-2.0；英文为本站译文。
- [Mollick](https://fangfengxiang.github.io/prompt-atlas/#mollick)：Microsoft prompts-for-edu MIT 版署名原文；Wharton 官方提示词库 CC BY 4.0（仅提示词）。
- [DSPy](https://fangfengxiang.github.io/prompt-atlas/#dspy)：MIT 源码元指令与本站原创实验。未实测。

许可证见 licenses/；各原文保留来源及 blob SHA，翻译明确标注。
