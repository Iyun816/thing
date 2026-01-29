# 智能知识检索工作流 - 可执行指令

<critical>工作流执行引擎由 {project-root}/.bmad/core/tasks/workflow.xml 管理</critical>
<critical>你必须已加载并处理: {workflow_path}/workflow.yaml</critical>

<workflow>

  <step n="0" goal="初始化执行上下文">
    <action>接收用户输入: {user_query}</action>
    <action>设置固定参数: {game} = "流放之路2"</action>
    <action>准备数据存储变量</action>
    <action>注: 本工作流无状态运行,每次检索独立执行</action>
  </step>

  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->
  <!-- Step 1: 获取知识库概览                                          -->
  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->

  <step n="1" goal="获取知识库概览">
    <action>调用知识库概览API</action>

    <api_call>
      method: GET
      url: https://graph.emrpg.com/three_layer/overview
      params:
        game: "流放之路2"
    </api_call>

    <action>解析API响应,提取modules_overview数据</action>
    <action>保存响应到变量 {modules_overview}</action>

    <expected_response>
    {
      "game_guides": {
        "name": "游戏攻略",
        "description": "包含职业指南、Build构筑、装备系统等攻略内容",
        "count": 150
      },
      "game_communique": {
        "name": "官方公告",
        "description": "官方发布的重要通知和公告",
        "count": 45
      },
      "game_update_notice": {
        "name": "更新日志",
        "description": "游戏版本更新、补丁说明",
        "count": 80
      },
      "game_third_party_board": {
        "name": "第三方讨论",
        "description": "社区讨论、玩家经验分享",
        "count": 200
      }
    }
    </expected_response>

    <check if="API调用失败">
      <action>终止工作流</action>
      <action>返回错误: "无法连接知识库服务,请检查网络连接或稍后重试"</action>
    </check>

    <check if="modules_overview为空">
      <action>终止工作流</action>
      <action>返回错误: "知识库暂无可用模块,请稍后重试"</action>
    </check>

    <output>
      modules_overview: 知识库模块列表对象
    </output>
  </step>

  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->
  <!-- Step 2: 分析用户需求                                            -->
  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->

  <step n="2" goal="分析用户需求确定目标模块">
    <input>
      - user_query: 用户原始问题
      - modules_overview: 来自Step 1的知识库模块列表
    </input>

    <check if="user_query为空">
      <action>终止工作流</action>
      <action>返回错误: "用户问题不能为空,请提供有效的查询问题"</action>
    </check>

    <action>从 {user_query} 提取核心关键词</action>

    <action>根据关键词在 {modules_overview} 中匹配最合适的模块:</action>

    <mapping_rules>
      问题类型判断规则:

      1. 如果 user_query 包含关键词: ["技能", "Build", "构筑", "天赋", "职业", "装备", "词缀", "制作", "攻略"]
         → 选择模块: game_guides
         → 理由: 属于游戏机制类攻略内容

      2. 如果 user_query 包含关键词: ["公告", "活动", "赛季", "官方"]
         → 选择模块: game_communique
         → 理由: 属于官方通知

      3. 如果 user_query 包含关键词: ["更新", "补丁", "改动", "新增", "修复", "平衡"]
         → 选择模块: game_update_notice
         → 理由: 属于版本更新内容

      4. 如果 user_query 包含关键词: ["讨论", "玩家", "经验", "心得", "社区"]
         → 选择模块: game_third_party_board
         → 理由: 属于社区内容

      5. 如果问题涉及多个模块:
         → 优先选择 game_guides (攻略优先原则)

      6. 如果问题类型不明确:
         → 默认选择 game_guides (通用性最强)
         → 设置 confidence = "low"
    </mapping_rules>

    <action>将选择的模块名称保存到变量 {selected_module}</action>

    <output>
      selected_module: 目标模块名称 (如 "game_guides")
      reason: 选择理由
      confidence: high/medium/low
    </output>

    <example>
      输入: user_query = "战士职业的技能搭配建议"
      关键词: ["战士", "职业", "技能", "搭配"]
      匹配规则: 包含"职业"和"技能" → game_guides
      输出: selected_module = "game_guides"
            reason = "用户问题关于职业技能搭配,属于游戏机制类攻略内容"
            confidence = "high"
    </example>
  </step>

  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->
  <!-- Step 3: 获取内容类别                                            -->
  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->

  <step n="3" goal="获取目标模块的内容类别">
    <input>
      - selected_module: 来自Step 2的目标模块名称
    </input>

    <action>调用内容类别API</action>

    <api_call>
      method: GET
      url: https://graph.emrpg.com/three_layer/overview/{selected_module}
      params:
        module: {selected_module}

      注意: URL中的 {selected_module} 是路径参数,直接替换到URL中
      例如: https://graph.emrpg.com/three_layer/overview/game_guides
    </api_call>

    <action>解析API响应,提取 type_categories 数组</action>
    <action>保存响应到变量 {type_categories}</action>

    <expected_response>
    {
      "module_name": "game_guides",
      "type_categories": [
        "职业攻略",
        "攻略指南",
        "更新公告",
        "游戏介绍",
        "搬砖攻略",
        "新手指南"
      ],
      "ai_summary": {
        "summary": "该模块包含职业指南、Build构筑、装备系统等多种攻略内容"
      }
    }
    </expected_response>

    <check if="API调用失败">
      <action>终止工作流</action>
      <action>返回错误: "无法获取模块内容类别,请检查网络连接或稍后重试"</action>
    </check>

    <check if="type_categories为空数组">
      <action>继续执行(不终止)</action>
      <action>标记为"无类别限制"</action>
      <action>记录警告: "模块无可用类别,将进行全模块搜索"</action>
      <action>在Step 4中不使用category参数</action>
    </check>

    <output>
      type_categories: 内容类别数组 (如 ["职业攻略", "攻略指南"])
    </output>
  </step>

  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->
  <!-- Step 4: 获取初始内容 (向量搜索)                                 -->
  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->

  <step n="4" goal="向量搜索获取初始内容列表">
    <input>
      - selected_module: 来自Step 2的目标模块名称
      - type_categories: 来自Step 3的内容类别数组
      - user_query: 用户原始问题
      - game: 固定值 "流放之路2"
    </input>

    <action>根据 user_query 和 type_categories 确定搜索category参数:</action>

    <category_matching_rules>
      从 type_categories 中选择最匹配的 category:

      User Query关键词 → 推荐Category:
      - ["职业", "战士", "法师", "游侠"] → "职业攻略"
      - ["装备", "词缀", "制作"] → "攻略指南"
      - ["新手", "入门", "基础"] → "新手指南"
      - ["Build", "天赋树", "技能树"] → "攻略指南"
      - ["搬砖", "刷金币", "效率"] → "搬砖攻略"

      如果无明确匹配:
      - 使用 type_categories[0] (第一个类别)
      - 或不使用 category 参数(全模块搜索)
    </category_matching_rules>

    <action>调用向量搜索API</action>

    <api_call>
      method: POST
      url: https://graph.emrpg.com/three_layer/vector-search
      params:
        module_type: {selected_module}     # 来自Step 2
        game: "流放之路2"                   # 固定值
        category: {从type_categories选择的category}  # 来自Step 3,可选
        user_query: {user_query}           # 用户原始问题
        limit: "10"                        # 固定值
    </api_call>

    <action>解析API响应,提取 data 数组</action>
    <action>保存响应到变量 {initial_results}</action>

    <expected_response>
    {
      "status": "success",
      "data": [
        {
          "id": "uuid-article-001",
          "title": "战士职业完全指南",
          "summary": "详细介绍战士职业的技能搭配、天赋树选择和装备推荐",
          "relevance_score": 0.95
        },
        {
          "id": "uuid-article-003",
          "title": "近战职业装备推荐",
          "summary": "针对近战职业的装备选择建议和词缀优先级",
          "relevance_score": 0.82
        }
      ]
    }
    </expected_response>

    <check if="API调用失败">
      <action>终止工作流</action>
      <action>返回错误: "向量搜索服务异常,请稍后重试"</action>
    </check>

    <check if="data为空数组">
      <action>执行重试策略:</action>

      <check if="使用了category参数">
        <action>移除category参数,重新调用API (仅重试1次)</action>

        <check if="重试后仍为空">
          <action>设置 no_results = true</action>
          <goto step="9">跳转到整合输出,使用"未找到内容"模板</goto>
        </check>
      </check>

      <check if="未使用category或重试失败">
        <action>设置 no_results = true</action>
        <goto step="9">跳转到整合输出</goto>
      </check>
    </check>

    <output>
      initial_results: 初始搜索结果数组,每个元素包含:
        - id: 文章UUID
        - title: 文章标题
        - summary: 文章摘要
        - relevance_score: 相关性分数 (0-1之间)
    </output>

    <example>
      输入:
        module_type: "game_guides"
        category: "职业攻略"
        user_query: "战士职业的技能搭配建议"

      输出:
        initial_results = [
          {id: "uuid-001", title: "战士职业完全指南", relevance_score: 0.95},
          {id: "uuid-003", title: "近战职业技能分析", relevance_score: 0.88}
        ]
    </example>
  </step>

  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->
  <!-- Step 5: 分析内容相关性                                          -->
  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->

  <step n="5" goal="筛选高相关性内容">
    <input>
      - initial_results: 来自Step 4的初始搜索结果数组
      - user_query: 用户原始问题
    </input>

    <action>分析每个结果与 user_query 的相关性</action>

    <relevance_analysis_rules>
      筛选规则:
      1. 筛选 relevance_score > 0 的内容
      2. 计算 max_relevance_score = max(所有relevance_score)

      相关性分级:
      - 如果 max_relevance_score > 0.6 → 设置 relevance_level = "high"
      - 如果 max_relevance_score <= 0.6 → 设置 relevance_level = "low"

      保留策略:
      - 高相关性 (relevance_level = "high"):
        保留所有 relevance_score > 0 的内容

      - 低相关性 (relevance_level = "low"):
        仅保留最高分的 2 个结果
        标记为"低相关性",供Step 9使用警告模板
    </relevance_analysis_rules>

    <action>按 relevance_score 降序排列</action>
    <action>提取筛选后的文章ID列表</action>
    <action>保存到变量 {selected_ids}</action>

    <output>
      selected_ids: 筛选后的文章ID数组 (如 ["uuid-001", "uuid-003"])
      max_relevance_score: 最高相关性分数
      relevance_level: high/low
      filtered_count: 筛选后数量
    </output>

    <example>
      输入: initial_results = [
        {id: "uuid-001", relevance_score: 0.95},
        {id: "uuid-003", relevance_score: 0.88},
        {id: "uuid-005", relevance_score: 0.75}
      ]

      分析:
        max_relevance_score = 0.95
        relevance_level = "high" (因为 0.95 > 0.6)
        保留所有3个结果

      输出:
        selected_ids = ["uuid-001", "uuid-003", "uuid-005"]
        max_relevance_score = 0.95
        relevance_level = "high"
    </example>
  </step>

  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->
  <!-- Step 6: 获取文章详情                                            -->
  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->

  <step n="6" goal="获取文章详情和章节概览">
    <input>
      - selected_ids: 来自Step 5的文章ID数组
      - selected_module: 来自Step 2的目标模块名称
    </input>

    <action>取 selected_ids[0] 作为目标文章 (优先处理相关性最高的文章)</action>
    <action>调用文章详情API</action>

    <api_call>
      method: GET
      url: https://graph.emrpg.com/three_layer/detail/{selected_module}/{data_id}
      params:
        module: {selected_module}      # 来自Step 2,路径参数
        data_id: {selected_ids[0]}     # 来自Step 5,路径参数

      注意:
      - {selected_module} 和 {data_id} 都是路径参数,直接替换到URL中
      - 例如: https://graph.emrpg.com/three_layer/detail/game_guides/uuid-001
      - 如果 selected_ids 有多个ID,此步骤仅处理第一个 (最高相关性)
    </api_call>

    <action>解析API响应</action>
    <action>保存响应到变量 {article_data}</action>

    <expected_response>
    {
      "status": "success",
      "data": {
        "id": "uuid-001",
        "title": "战士职业完全指南",
        "sections_overview": [
          {
            "position": 0,
            "title": "职业概述",
            "summary": "战士职业的基本定位、优势和劣势分析"
          },
          {
            "position": 1,
            "title": "核心机制",
            "summary": "战士职业的核心机制和资源系统说明"
          },
          {
            "position": 2,
            "title": "技能搭配建议",
            "summary": "推荐的技能搭配方案和连招技巧"
          }
        ],
        "metadata": {
          "author": "攻略作者名",
          "created_at": "2025-12-01",
          "updated_at": "2025-12-10"
        }
      }
    }
    </expected_response>

    <check if="API调用失败">
      <action>尝试备用策略:</action>

      <check if="selected_ids.length > 1">
        <action>尝试 selected_ids[1] (备用文章)</action>
        <action>记录警告: "首选文章不存在,尝试备用文章"</action>
      </check>

      <check if="无备用或备用失败">
        <action>终止工作流</action>
        <action>返回错误: "无法获取文章详情,请稍后重试"</action>
      </check>
    </check>

    <check if="sections_overview为空数组">
      <action>标记 no_sections = true</action>
      <action>记录警告: "文章无章节结构,将获取全文内容"</action>
      <action>跳过Step 7,直接进入Step 8</action>
    </check>

    <output>
      article_data: 文章详情对象,包含:
        - article_id: 文章ID
        - article_title: 文章标题
        - sections_overview: 章节结构数组
        - metadata: 元数据
    </output>

    <example>
      输入:
        selected_module: "game_guides"
        selected_ids[0]: "uuid-001"

      API调用:
        GET https://graph.emrpg.com/three_layer/detail/game_guides/uuid-001

      输出:
        article_data = {
          article_id: "uuid-001",
          article_title: "战士职业完全指南",
          sections_overview: [
            {position: 0, title: "职业概述"},
            {position: 1, title: "核心机制"},
            {position: 2, title: "技能搭配建议"}
          ]
        }
    </example>
  </step>

  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->
  <!-- Step 7: 分析文章章节                                            -->
  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->

  <step n="7" goal="确定最相关章节">
    <input>
      - article_data: 来自Step 6的文章详情对象
      - user_query: 用户原始问题
    </input>

    <check if="no_sections == true">
      <action>跳过本步骤,设置 section_position = null</action>
      <goto step="8">直接获取全文</goto>
    </check>

    <action>从 article_data 读取 sections_overview 数组</action>
    <action>提取 user_query 的核心关键词</action>
    <action>逐个分析每个章节与用户问题的相关性</action>

    <section_matching_rules>
      章节匹配规则:

      1. 关键词匹配:
         - 计算章节 title 的关键词匹配度
         - 计算章节 summary 的关键词匹配度

      2. 语义匹配映射:
         User Query意图 → 可能相关章节标题:
         - "技能搭配/连招" → 匹配 "技能搭配"、"技能推荐"、"核心技能"
         - "天赋树/加点" → 匹配 "天赋树"、"加点路线"、"Build"
         - "装备选择" → 匹配 "装备推荐"、"装备选择"、"词缀"
         - "职业机制" → 匹配 "核心机制"、"职业机制"、"资源系统"
         - "新手入门" → 匹配 "概述"、"入门"、"基础"

      3. 选择策略:
         - 如果有明确的高分匹配 → 选择该章节,设置 confidence = "high"
         - 如果多个章节分数接近 → 优先选择 position 较小的章节,设置 confidence = "medium"
         - 如果无明显匹配 → 选择 position = 0 或 1,设置 confidence = "low"
    </section_matching_rules>

    <action>选择最相关章节的 position</action>
    <action>保存到变量 {section_position}</action>

    <output>
      section_position: 选择的章节位置 (整数,从0开始)
      section_title: 章节标题
      confidence: high/medium/low
      reason: 选择理由
    </output>

    <example>
      输入:
        user_query: "战士职业的技能搭配建议"
        sections_overview: [
          {position: 0, title: "职业概述"},
          {position: 1, title: "核心机制"},
          {position: 2, title: "技能搭配建议"}
        ]

      分析:
        关键词: ["技能", "搭配"]
        position 0 "职业概述" → 低匹配
        position 1 "核心机制" → 低匹配
        position 2 "技能搭配建议" → 完全匹配 ✅

      输出:
        section_position = 2
        section_title = "技能搭配建议"
        confidence = "high"
        reason = "章节标题完全匹配关键词'技能搭配'"
    </example>
  </step>

  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->
  <!-- Step 8: 获取最终内容                                            -->
  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->

  <step n="8" goal="获取章节完整内容">
    <input>
      - selected_module: 来自Step 2的目标模块名称
      - article_data.article_id: 来自Step 6的文章ID
      - section_position: 来自Step 7的章节位置
    </input>

    <check if="no_sections == true">
      <action>使用特殊位置标记 section_position = -1 获取全文</action>
    </check>

    <action>调用章节内容API</action>

    <api_call>
      method: GET
      url: https://graph.emrpg.com/three_layer/section/{selected_module}/{data_id}/{section_position}
      params:
        module: {selected_module}              # 来自Step 2,路径参数
        data_id: {article_data.article_id}     # 来自Step 6,路径参数
        section_position: {section_position}   # 来自Step 7,路径参数 (整数)

      注意:
      - 所有参数都是路径参数,直接替换到URL中
      - 例如: https://graph.emrpg.com/three_layer/section/game_guides/uuid-001/2
      - 如果 section_position = -1,表示获取全文
      - 如果Step 7返回多个章节ID,此步骤需要多次调用API (每个章节ID调用一次)
    </api_call>

    <action>解析API响应</action>
    <action>提取 section_data.content (完整Markdown内容)</action>
    <action>保存响应到变量 {section_data}</action>

    <expected_response>
    {
      "status": "success",
      "data": {
        "section_position": 2,
        "section_data": {
          "title": "技能搭配建议",
          "content": "## 技能搭配建议\n\n战士职业的核心技能搭配围绕高伤害和生存能力展开...\n\n### 主动技能\n\n1. **撕裂打击** - 核心输出技能\n2. **战吼** - 增益技能\n..."
        },
        "metadata": {
          "author": "攻略作者名",
          "last_updated": "2025-12-10"
        }
      }
    }
    </expected_response>

    <check if="API调用失败">
      <action>尝试备用策略:</action>

      <check if="章节不存在(404)">
        <action>尝试获取全文 (section_position = -1)</action>

        <check if="全文获取失败">
          <action>终止工作流</action>
          <action>返回错误: "章节内容不可用,请尝试其他关键词"</action>
        </check>
      </check>
    </check>

    <check if="section_content为空">
      <action>尝试获取全文 (section_position = -1)</action>
      <action>记录警告: "目标章节内容为空,尝试获取全文"</action>

      <check if="全文也为空">
        <action>终止工作流</action>
        <action>返回错误: "文章内容为空,可能已失效"</action>
      </check>
    </check>

    <output>
      section_data: 章节数据对象,包含:
        - section_title: 章节标题
        - section_content: 完整Markdown内容 (保持原格式,不做任何转义或修改)
        - metadata: 元数据
    </output>

    <example>
      输入:
        selected_module: "game_guides"
        article_id: "uuid-001"
        section_position: 2

      API调用:
        GET https://graph.emrpg.com/three_layer/section/game_guides/uuid-001/2

      输出:
        section_data = {
          section_title: "技能搭配建议",
          section_content: "## 技能搭配建议\n\n战士职业的核心技能搭配..."
        }
    </example>
  </step>

  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->
  <!-- Step 9: 整合输出                                                -->
  <!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->

  <step n="9" goal="生成结构化Markdown答案">
    <input>
      从前面步骤收集的所有数据:
      - user_query: 用户原始问题
      - selected_module: 目标模块名称
      - article_data.article_id: 文章ID
      - article_data.article_title: 文章标题
      - section_position: 章节位置
      - section_data.section_title: 章节标题
      - section_data.section_content: 完整内容
      - max_relevance_score: 相关性评分
      - relevance_level: 相关性级别
      - no_results: 是否无搜索结果标记
    </input>

    <action>从 {user_query} 提取问题主题:</action>
    - 去除疑问词: "什么"、"如何"、"怎么"、"为什么"
    - 保留核心名词和动词
    - 控制在10字以内

    <action>生成当前时间戳: YYYY-MM-DD HH:mm:ss</action>

    <action>转换模块名称为中文:</action>
    - game_guides → "游戏攻略"
    - game_communique → "官方公告"
    - game_update_notice → "更新日志"
    - game_third_party_board → "社区讨论"

    <action>根据标记选择输出模板:</action>

    <!-- 模板1: 标准输出 (高相关性) -->
    <check if="relevance_level == 'high' and no_results != true">
      <template-output>standard_output</template-output>

      <action>使用标准模板生成Markdown:</action>

      生成规范:
      1. 使用一级标题: # 关于「{问题主题}」的解答
      2. 使用二级标题: ## 核心内容
      3. 原样嵌入 {section_content} (保持完整Markdown格式)
      4. 使用二级标题: ## 引用来源
      5. 使用无序列表展示来源信息
      6. 使用分割线 (---) 分隔正文和页脚
      7. 使用斜体展示页脚信息

      输出格式:
      ```markdown
      # 关于「{问题主题}」的解答

      ## 核心内容

      {section_content}

      ## 引用来源

      - **文章标题**: {article_title}
      - **章节**: {section_title}
      - **来源模块**: {module_name_cn}
      - **数据ID**: {article_id}
      - **章节位置**: {section_position}

      ---

      *本答案由 knowledge-sidecar Agent 通过智能检索工作流生成*
      *检索时间*: {timestamp}
      *相关性评分*: {max_relevance_score}
      ```
    </check>

    <!-- 模板2: 低相关性警告输出 -->
    <check if="relevance_level == 'low' and no_results != true">
      <template-output>low_relevance_output</template-output>

      <action>使用低相关性警告模板生成Markdown:</action>

      生成规范:
      1. 一级标题后添加警告标记 ⚠️
      2. 突出显示相关性评分
      3. 移除"章节位置"字段
      4. 其他同标准模板

      输出格式:
      ```markdown
      # 关于「{问题主题}」的解答

      ⚠️ **注意**: 以下内容相关性较低（评分: {max_relevance_score}），仅供参考。

      ## 核心内容

      {section_content}

      ## 引用来源

      - **文章标题**: {article_title}
      - **章节**: {section_title}
      - **来源模块**: {module_name_cn}
      - **数据ID**: {article_id}
      - **相关性评分**: {max_relevance_score}

      ---

      *本答案由 knowledge-sidecar Agent 通过智能检索工作流生成*
      *检索时间*: {timestamp}
      ```
    </check>

    <!-- 模板3: 未找到内容输出 -->
    <check if="no_results == true">
      <template-output>no_results_output</template-output>

      <action>使用未找到内容模板生成Markdown:</action>

      生成规范:
      1. 保留用户原始问题 (不提取主题)
      2. 无"核心内容"部分
      3. 提供友好建议
      4. 显示当前搜索模块

      输出格式:
      ```markdown
      # 关于「{user_query}」的解答

      ## 未找到相关内容

      很抱歉,暂时没有找到与「{user_query}」直接相关的内容。

      ### 建议

      1. 尝试使用更通用的关键词
      2. 检查问题是否属于知识库覆盖范围
      3. 当前搜索模块: {module_name_cn 或 "未确定"}

      ---

      *本答案由 knowledge-sidecar Agent 通过智能检索工作流生成*
      *检索时间*: {timestamp}
      ```
    </check>

    <action>返回生成的完整Markdown文本</action>
    <action>工作流执行完成</action>

    <output>
      final_markdown: 完整的Markdown格式答案
      execution_status: "success"
    </output>
  </step>

</workflow>

<!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->
<!-- 错误处理                                                        -->
<!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->

<error-handling>
  <error condition="api_call_failed">
    <action>根据具体步骤返回相应错误信息</action>
    <action>大部分API失败应终止工作流</action>
  </error>

  <error condition="empty_user_query">
    <action>终止工作流</action>
    <action>返回: "用户问题不能为空,请提供有效的查询问题"</action>
  </error>

  <error condition="no_search_results">
    <action>不终止工作流</action>
    <action>跳转到 Step 9</action>
    <action>使用"未找到内容"模板</action>
  </error>

  <error condition="article_not_found">
    <action>尝试备用文章 (selected_ids[1])</action>
    <action>如果无备用,终止工作流</action>
    <action>返回: "文章内容已失效,请尝试其他关键词"</action>
  </error>

  <error condition="section_content_empty">
    <action>尝试获取全文 (section_position = -1)</action>
    <action>如果全文也为空,终止工作流</action>
    <action>返回: "文章内容为空,可能已失效"</action>
  </error>
</error-handling>

<!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->
<!-- 数据流转检查清单                                                -->
<!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->

<data_flow_validation>
  <step n="1">
    输入: game = "流放之路2"
    输出: modules_overview
    传递给: Step 2
  </step>

  <step n="2">
    输入: modules_overview (来自Step 1), user_query
    输出: selected_module
    传递给: Step 3, Step 4, Step 6, Step 8
  </step>

  <step n="3">
    输入: selected_module (来自Step 2)
    输出: type_categories
    传递给: Step 4
  </step>

  <step n="4">
    输入: selected_module (来自Step 2), type_categories (来自Step 3), user_query, game
    输出: initial_results (包含id数组)
    传递给: Step 5
  </step>

  <step n="5">
    输入: initial_results (来自Step 4)
    输出: selected_ids, max_relevance_score, relevance_level
    传递给: Step 6 (selected_ids), Step 9 (max_relevance_score, relevance_level)
  </step>

  <step n="6">
    输入: selected_module (来自Step 2), selected_ids[0] (来自Step 5)
    输出: article_data (包含 article_id, article_title, sections_overview)
    传递给: Step 7 (sections_overview), Step 8 (article_id), Step 9 (article_title)
  </step>

  <step n="7">
    输入: article_data.sections_overview (来自Step 6), user_query
    输出: section_position, section_title
    传递给: Step 8 (section_position), Step 9 (section_title)
  </step>

  <step n="8">
    输入: selected_module (来自Step 2), article_data.article_id (来自Step 6), section_position (来自Step 7)
    输出: section_data (包含 section_content)
    传递给: Step 9 (section_content)
  </step>

  <step n="9">
    输入:
      - user_query
      - selected_module (来自Step 2)
      - article_data.article_id, article_data.article_title (来自Step 6)
      - section_position, section_title (来自Step 7)
      - section_data.section_content (来自Step 8)
      - max_relevance_score, relevance_level (来自Step 5)
    输出: final_markdown (完整答案)
  </step>
</data_flow_validation>

<!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->
<!-- 通信风格要求                                                    -->
<!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->

<communication-style>
  <mandate>专业、准确、客观的检索执行</mandate>
  <mandate>简洁明了,避免冗余和过度解释</mandate>
  <mandate>提供清晰的引用来源和相关性评分</mandate>
  <mandate>当内容不确定或相关性低时,诚实告知</mandate>

  <禁止>
    - 不返回不相关内容
    - 不对检索结果进行二次加工或猜测
    - 不隐藏相关性评分
  </禁止>

  <鼓励>
    - 清晰标注引用来源
    - 透明展示相关性分数
    - 低相关性时主动警告
    - 未找到内容时提供友好建议
  </鼓励>
</communication-style>

<!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->
<!-- 性能优化说明                                                    -->
<!-- ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ -->

<performance-notes>
  <note>无状态设计:</note>
  - 每次检索独立执行
  - 不读取或写入历史记录
  - 不依赖Sidecar文件

  <note>API调用策略:</note>
  - 失败时立即终止,不重复调用
  - 仅在向量搜索无结果时重试1次 (移除category参数)
  - 使用备用文章仅在首选文章404时触发

  <note>路径参数处理:</note>
  - Step 3, 6, 8 的API使用路径参数,需直接替换到URL中
  - 例如: {module}/{data_id} → game_guides/uuid-001

  <note>当前系统限制:</note>
  - BMAD系统无法直接调用外部API
  - API调用规范作为未来实现的技术规范
  - 现阶段通过人工操作或外部脚本执行API调用
</performance-notes>
