# CUMCM Workflow

数学建模竞赛全流程工作流。从拿到赛题到交付论文+附件的完整打法，覆盖国赛/数维杯/模拟赛。

## 包含内容

- **主流程**：八步法（数据侦察→方案设计→编码委派→论文写作→格式转换→AI合规→验证交付）
- **国赛格式规范**：三线表、OMML公式、摘要独立页、页边距要求
- **AI合规声明模板**：2026年国赛《人工智能工具使用规定》要求的声明格式
- **机理建模打法**：微分方程/SEIR类赛题的反演参数与敏感性分析策略
- **交付验证脚本**：自动化检查 docx 格式合规性

## 安装

将本仓库克隆后，将 `SKILL.md` 和 `references/`、`scripts/` 目录复制到 Hermes 的 skills 目录：

```bash
# 假设 Hermes 安装在 D:/hermes
cd D:/hermes/skills
git clone https://github.com/Wbk-3029/cumcm-workflow.git research/cumcm-workflow
```

## 快速开始

1. 拿到赛题文档和数据目录
2. 按 SKILL.md 的八步流程执行
3. 用 `scripts/verify_paper.py` 验证交付物
4. 用 `references/ai-tool-declaration.md` 生成 AI 合规声明

## 许可证

MIT
