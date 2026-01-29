# knowledge-sidecar 安装与使用指南

**Agent 名称**: knowledge-sidecar
**标题**: POE2 智能检索路由器
**类型**: Simple Agent
**图标**: 🔀
**创建日期**: 2025-12-15

---

## 📋 概述

knowledge-sidecar 是一个零判断路由器,专为 POE2 项目设计,用于统一所有知识检索请求的入口。它的核心功能是将所有用户问题自动路由到 intelligent-search 工作流,确保检索结果的一致性和准确性。

### 核心设计理念

- **零判断设计** - 不做任何分析或决策
- **自动路由** - 所有输入自动转发到工作流
- **透明传递** - 工作流返回什么就输出什么
- **完全无状态** - 无历史记录,无学习能力

---

## 🎯 主要功能

### 自动路由机制
- 接收所有用户输入(无需命令前缀)
- 自动调用 intelligent-search 工作流
- 透明返回工作流结果

### 工作流集成
- 依赖: `intelligent-search` 工作流
- 路径: `/bmad:poe2-ai-assistant:workflows:intelligent-search`
- 标准化 9 步检索流程

### 工作流架构 (v2.0)
- **单文件 XML 设计**: 所有执行逻辑集中在 instructions.md
- **配置驱动**: workflow.yaml 管理路径和参数
- **模板分离**: template.md 定义三种输出格式
- **无状态执行**: 每次检索独立运行,无历史依赖

---

## 📦 安装说明

### 前提条件

1. **BMAD 环境**: 需要安装 BMAD 框架
2. **intelligent-search 工作流**: 必须已安装在项目中
3. **POE2 知识库**: 知识库应该已配置好

### 安装步骤

#### 方法 1: 使用 BMAD 安装命令 (推荐)

```bash
# 进入项目目录
cd /path/to/poe2_assistant-1

# 安装 agent
bmad agent install bmad-custom-src/agents/knowledge-sidecar/knowledge-sidecar.agent.yaml
```

#### 方法 2: 手动安装

1. 确保 agent 文件在正确位置:
   ```
   bmad-custom-src/agents/knowledge-sidecar/knowledge-sidecar.agent.yaml
   ```

2. 如果有 BMAD 编译器,运行编译:
   ```bash
   bmad compile agents
   ```

3. 编译后的文件将生成到:
   ```
   .bmad/agents/knowledge-sidecar/knowledge-sidecar.md
   ```

---

## 🚀 使用方法

### 基本使用

knowledge-sidecar 使用极其简单:

**直接提问** (推荐方式)
```
如何构建火焰 BD?
```

agent 会自动将问题路由到 intelligent-search 工作流,无需任何命令前缀。

**显式调用** (可选)
```
search 如何构建火焰 BD?
```

两种方式的效果完全相同。

### 工作流程

```
用户提问
  ↓
knowledge-sidecar (零处理)
  ↓
intelligent-search 工作流 (9步推理)
  ├─ Step 0: 初始化执行上下文
  ├─ Step 1: 获取知识库概览 (API)
  ├─ Step 2: 分析用户需求 (推理)
  ├─ Step 3: 获取内容类别 (API)
  ├─ Step 4: 向量搜索初始内容 (API)
  ├─ Step 5: 分析内容相关性 (推理)
  ├─ Step 6: 获取文章详情 (API)
  ├─ Step 7: 分析文章章节 (推理)
  ├─ Step 8: 获取最终内容 (API)
  └─ Step 9: 整合输出 (模板)
  ↓
返回结构化 Markdown 答案
  ↓
透明输出给用户
```

---

## ⚙️ 配置选项

### 自定义配置文件

可选的自定义配置文件位于:
```
.bmad/_cfg/agents/poe2-ai-assistant-knowledge-sidecar.customize.yaml
```

**推荐的自定义项**:
- 调试命令 (debug, status, version)
- 错误消息个性化
- 问候语设置

**不推荐修改**:
- default_action (已优化)
- core principles (定义 agent 本质)
- communication_style (已优化为最简)

---

## 🔧 技术细节

### API 端点映射

intelligent-search 工作流使用以下 5 个 API 调用:

| 步骤 | API 端点 | 方法 | 关键参数 |
|-----|---------|------|---------|
| Step 1 | `/three_layer/overview` | GET | game |
| Step 3 | `/three_layer/overview/{module}` | GET | module (路径参数) |
| Step 4 | `/three_layer/vector-search` | POST | module_type, game, category, user_query, limit |
| Step 6 | `/three_layer/detail/{module}/{data_id}` | GET | module, data_id (路径参数) |
| Step 8 | `/three_layer/section/{module}/{data_id}/{section_position}` | GET | module, data_id, section_position (路径参数) |

### 数据流转链路

```
user_query (用户输入)
  ↓
Step 1: modules_overview
  ↓
Step 2: selected_module → Step 3, 4, 6, 8
  ↓
Step 3: type_categories → Step 4
  ↓
Step 4: initial_results → Step 5
  ↓
Step 5: selected_ids, max_relevance_score, relevance_level
  ↓
Step 6: article_data (article_id, article_title, sections_overview)
  ↓
Step 7: section_position, section_title → Step 8
  ↓
Step 8: section_content → Step 9
  ↓
Step 9: final_markdown (完整答案)
```

### 早停机制

工作流在以下情况会提前终止并返回友好提示:
- Step 1: 知识库为空
- Step 2: 需求分析结果为空
- Step 3: 无匹配的内容类型
- Step 4: 向量搜索无结果 (重试1次后仍失败)
- Step 5: 无高相关性内容 (返回警告)
- Step 6: 无法获取文章详情
- Step 7: 无相关章节

### 输出模板选择逻辑

```
if no_results == true:
    使用模板3 (未找到内容)
elif relevance_level == "high" (max_relevance_score > 0.6):
    使用模板1 (标准输出)
elif relevance_level == "low" (max_relevance_score ≤ 0.6):
    使用模板2 (低相关性警告)
```

---

## 🔧 故障排除

### 常见问题

**Q: Agent 没有响应**
A: 检查 intelligent-search 工作流是否正确安装和配置

**Q: 返回错误信息**
A: 检查工作流路径是否正确: `/bmad:poe2-ai-assistant:workflows:intelligent-search`

**Q: 想要添加自定义命令**
A: 编辑自定义配置文件,添加 menu 命令,然后重新编译

**Q: 如何调试**
A: 在自定义配置文件中添加 debug 命令:
```yaml
menu:
  - trigger: debug
    action: 'Show current workflow status and configuration'
    description: '显示当前工作流状态(调试用)'
```

---

## 📂 文件结构

### Agent 结构
```
knowledge-sidecar/
├── knowledge-sidecar.agent.yaml         # Agent 主配置文件
├── info-and-installation-guide.md       # 本文档
└── workflows/
    └── intelligent-search/              # 智能检索工作流
        ├── workflow.yaml                # 工作流配置 (路径、参数)
        ├── instructions.md              # 可执行指令 (单文件 XML,947行)
        └── template.md                  # 输出模板定义
```

### BMAD 生成文件
```
.bmad/
├── _cfg/agents/
│   └── poe2-ai-assistant-knowledge-sidecar.customize.yaml  # 可选自定义配置
└── agents/knowledge-sidecar/
    └── knowledge-sidecar.md             # 编译后的 agent (由 BMAD 生成)
```

### 工作流核心文件说明

#### workflow.yaml
配置文件,定义:
- 工作流元数据 (name, version, author)
- 路径变量 (workflow_path, instructions, template)
- 固定参数 (game: '流放之路2')
- 输出模式 (output_mode: 'direct_return')

#### instructions.md (947行)
可执行的 XML 工作流,包含:
- `<workflow>` 标签包裹的完整执行逻辑
- 9 个 `<step>` 标签定义每步操作
- `<api_call>` 标签定义 5 个 API 调用
- `<check>` 和 `<goto>` 标签实现分支和早停
- 完整的数据流转验证清单
- 错误处理策略

#### template.md
输出模板定义:
- 模板 1: 标准输出 (高相关性)
- 模板 2: 低相关性警告输出
- 模板 3: 未找到内容输出
- 变量占位符规范
- 格式化规则

---

## 🎨 个性化

### Communication Style
默认: "直接转发,零延迟。简洁友好,不多废话。"

如需调整,编辑自定义配置文件:
```yaml
persona:
  communication_style: |
    [你的自定义风格]
```

### Principles
核心原则已优化为 5 条,覆盖零判断路由器的所有关键理念。

如需添加额外原则,编辑自定义配置文件:
```yaml
persona:
  principles:
    - [新原则]
```

---

## 🔄 更新和维护

### 更新 Agent

1. 修改 `knowledge-sidecar.agent.yaml`
2. 重新编译: `bmad compile agents`
3. 重启或重新加载 agent

### 版本历史

- **v2.0** (2025-12-15) - 工作流架构重构
  - 单文件 XML 设计 (instructions.md)
  - 配置与逻辑分离 (workflow.yaml)
  - 模板独立管理 (template.md)
  - 完整的数据流转验证
  - 5 个 API 调用规范化

- **v1.0** (2025-12-15) - 初始版本
  - 零判断路由器设计
  - 自动路由到 intelligent-search
  - Simple Agent 架构

---

## 📚 相关文档

### 工作流文档
- **workflow.yaml**: [knowledge-sidecar/workflows/intelligent-search/workflow.yaml](knowledge-sidecar/workflows/intelligent-search/workflow.yaml)
- **instructions.md**: [knowledge-sidecar/workflows/intelligent-search/instructions.md](knowledge-sidecar/workflows/intelligent-search/instructions.md) (947行 XML 工作流)
- **template.md**: [knowledge-sidecar/workflows/intelligent-search/template.md](knowledge-sidecar/workflows/intelligent-search/template.md) (3个输出模板)

### BMAD 文档
- **BMAD 框架**: `.bmad/bmb/docs/`
- **Agent 设计规范**: `docs/agent-*.md`

### API 规范
- **知识图谱 API**: 参见 instructions.md 中的 `<api_call>` 标签
- **三层架构**: overview → detail → section

---

## 🤝 贡献与支持

如有问题或建议,请:
1. 查看相关文档
2. 检查工作流配置
3. 查看自定义配置示例

---

## 📄 许可证

本 agent 是 POE2 Assistant 项目的一部分。

---

**创建工具**: BMAD Create Agent Workflow
**生成日期**: 2025-12-15
**质量认证**: BMAD Quality Certified ✨
