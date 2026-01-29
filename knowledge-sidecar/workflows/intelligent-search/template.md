# 智能检索工作流 - 输出模板

本文件定义工作流Step 9使用的输出模板结构。

---

## 模板1: 标准输出 (高相关性)

**使用条件**: `relevance_level == "high"` (max_relevance_score > 0.6)

```markdown
# 关于「{{问题主题}}」的解答

## 核心内容

{{section_content}}

## 引用来源

- **文章标题**: {{article_title}}
- **章节**: {{section_title}}
- **来源模块**: {{module_name_cn}}
- **数据ID**: {{article_id}}
- **章节位置**: {{section_position}}

---

*本答案由 knowledge-sidecar Agent 通过智能检索工作流生成*
*检索时间*: {{timestamp}}
*相关性评分*: {{max_relevance_score}}
```

**变量说明**:
- `{{问题主题}}`: 从user_query提取的简洁主题(10字以内)
- `{{section_content}}`: Step 8获取的完整Markdown内容(保持原格式)
- `{{article_title}}`: Step 6获取的文章标题
- `{{section_title}}`: Step 7/8获取的章节标题
- `{{module_name_cn}}`: 模块中文名称(game_guides→"游戏攻略")
- `{{article_id}}`: 文章UUID
- `{{section_position}}`: 章节位置(整数,从0开始)
- `{{timestamp}}`: 当前时间 YYYY-MM-DD HH:mm:ss
- `{{max_relevance_score}}`: 相关性评分(保留2位小数)

---

## 模板2: 低相关性警告输出

**使用条件**: `relevance_level == "low"` (max_relevance_score ≤ 0.6)

```markdown
# 关于「{{问题主题}}」的解答

⚠️ **注意**: 以下内容相关性较低（评分: {{max_relevance_score}}），仅供参考。

## 核心内容

{{section_content}}

## 引用来源

- **文章标题**: {{article_title}}
- **章节**: {{section_title}}
- **来源模块**: {{module_name_cn}}
- **数据ID**: {{article_id}}
- **相关性评分**: {{max_relevance_score}}

---

*本答案由 knowledge-sidecar Agent 通过智能检索工作流生成*
*检索时间*: {{timestamp}}
```

**特殊说明**:
- 标题后添加⚠️警告标记
- 突出显示相关性评分
- 移除"章节位置"字段(简化引用)

---

## 模板3: 未找到内容输出

**使用条件**: Step 4向量搜索无结果 (`no_results == true`)

```markdown
# 关于「{{user_query}}」的解答

## 未找到相关内容

很抱歉,暂时没有找到与「{{user_query}}」直接相关的内容。

### 建议

1. 尝试使用更通用的关键词
2. 检查问题是否属于知识库覆盖范围
3. 当前搜索模块: {{module_name_cn 或 "未确定"}}

---

*本答案由 knowledge-sidecar Agent 通过智能检索工作流生成*
*检索时间*: {{timestamp}}
```

**特殊说明**:
- 保留用户原始问题(不提取主题)
- 无核心内容部分
- 提供友好的建议和提示
- 可能无module_name_cn(如果Step 2未执行)

---

## 模块名称映射表

| module_type | 中文名称 |
|------------|---------|
| game_guides | 游戏攻略 |
| game_communique | 官方公告 |
| game_update_notice | 更新日志 |
| game_third_party_board | 社区讨论 |

---

## 问题主题提取规则

从 `user_query` 提取简洁主题:

**提取步骤**:
1. 去除疑问词: "什么"、"如何"、"怎么"、"为什么"、"是什么"
2. 保留核心名词和动词
3. 控制在10字以内

**示例**:
- "战士职业的技能搭配建议是什么?" → "战士职业技能搭配"
- "怎么快速升级到80级?" → "快速升级到80级"
- "传奇装备制作方法?" → "传奇装备制作方法"
- "最新补丁更新了什么内容?" → "最新补丁更新内容"

---

## 时间戳格式

**格式**: `YYYY-MM-DD HH:mm:ss`
**示例**: `2025-12-15 14:30:00`

---

## 相关性评分格式化

**规则**: 保留2位小数
**示例**:
- 0.95123 → "0.95"
- 0.6 → "0.60"
- 0.456 → "0.46"

---

## 输出质量标准

✅ **合格输出应满足**:
- Markdown格式规范,易于阅读
- 引用来源清晰可追溯
- 相关性评分透明展示
- 低相关性时有明确警告
- 未找到内容时提供友好提示
- 保持section_content的原始Markdown格式

❌ **不合格输出**:
- 缺少引用来源信息
- 隐藏或省略相关性评分
- 低相关性时不警告
- Markdown格式错误(标题层级、列表等)
- 对section_content进行二次加工或修改
