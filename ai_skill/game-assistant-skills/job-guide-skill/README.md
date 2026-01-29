# 职业攻略专家 (Job Guide Skill)

> Agent Skill for Claude Code
> 版本: 1.0.0
> 许可: MIT

## 简介

职业攻略专家是一个专门提供游戏职业相关指导的 Agent Skill。它包含详细的职业攻略文档、当前版本强度分析、技能加点推荐、装备配装建议等内容,帮助玩家做出更好的职业选择和角色优化决策。

## 功能特性

- ✅ **职业攻略文档** - 详细的职业玩法指导
- ✅ **实时强度分析** - 获取当前版本职业强度数据
- ✅ **配装推荐** - 智能推荐装备配装方案
- ✅ **技能加点** - 提供多种加点方案
- ✅ **职业对比** - 多维度对比不同职业
- ✅ **模板化扩展** - 轻松添加新职业攻略

## 目录结构

```
job-guide-skill/
├── SKILL.md                     # 技能定义文件(核心)
├── README.md                    # 本文件
├── guides/                      # 职业攻略目录
│   ├── warrior.md               # 战士攻略
│   ├── mage.md                  # 法师攻略
│   └── archer.md                # 弓箭手攻略
├── scripts/                     # 脚本目录
│   ├── fetch_job_meta.py        # 获取职业强度数据
│   └── recommend_build.py       # 配装推荐
└── templates/                   # 模板目录
    └── build_template.md        # 配装文档模板
```

## 安装方法

### 方法一: 手动安装(推荐开发阶段)

```bash
# 复制到个人 skills 目录
cp -r job-guide-skill ~/.claude/skills/

# 或复制到项目 skills 目录
cp -r job-guide-skill your-project/.claude/skills/
```

### 方法二: 作为 Plugin 安装

```bash
# 如果你已发布为 Plugin
/plugin install job-guide-skill@your-company
```

## 配置说明

### 1. 创建配置文件

复制示例配置文件并修改:

```bash
cp ../config.example.json ../config.json
```

### 2. 编辑配置文件

编辑 `config.json` 文件,填入游戏信息:

```json
{
  "api": {
    "base_url": "https://api.yourgame.com/v1",
    "job_meta_endpoint": "/jobs/meta",
    "build_data_endpoint": "/jobs/builds",
    "api_key": "your_actual_api_key_here",
    "timeout": 10
  },
  "game": {
    "current_version": "2.5.0",
    "max_level": 60
  }
}
```

### 3. 实现API调用(可选)

如果你有职业数据API,可以实现真实的API调用。否则,脚本会使用内置的模拟数据。

**scripts/fetch_job_meta.py** (第50行左右)
```python
# ============ TODO: 在这里实现你的API调用逻辑 ============
import requests

url = f"{config['api']['base_url']}{config['api']['job_meta_endpoint']}"
params = {'api_key': config['api']['api_key']}
if job_name:
    params['job'] = job_name

response = requests.get(url, params=params, timeout=config['api']['timeout'])
response.raise_for_status()
return response.json()
# ============ TODO END ============
```

## 使用方法

### 在 Claude Code 中使用

当用户询问职业相关的问题时,Claude 会自动调用此技能。

**示例对话:**

```
用户: 新手玩家选什么职业好?
Claude: 让我为你分析各职业的特点...
       [读取职业攻略文档]
       [调用 fetch_job_meta.py 获取强度数据]
       [综合分析并推荐]

用户: 战士怎么加点?
Claude: [读取 guides/warrior.md]
       [展示技能加点方案]

用户: 战士PVE怎么配装?
Claude: [调用 recommend_build.py --job warrior --type pve]
       [展示配装推荐]
```

### 直接测试脚本

你也可以直接在命令行测试脚本:

```bash
# 获取所有职业数据
python scripts/fetch_job_meta.py

# 获取特定职业数据
python scripts/fetch_job_meta.py --job warrior

# 表格形式输出
python scripts/fetch_job_meta.py --format table

# 获取配装推荐
python scripts/recommend_build.py --job warrior --type pve

# 查看所有可用配装
python scripts/recommend_build.py --list
```

## 添加新职业攻略

### 步骤1: 创建攻略文档

参考现有攻略文档的格式,创建新职业的攻略:

```bash
cp guides/warrior.md guides/new_job.md
# 然后编辑 new_job.md
```

### 步骤2: 更新 SKILL.md

在 `SKILL.md` 的"可用职业"章节添加新职业:

```markdown
### 4. 新职业 (NewJob)
- **定位**: [职业定位]
- **特点**: [核心特点]
- **适合玩家**: [适合的玩家类型]
- **攻略文档**: [guides/new_job.md](guides/new_job.md)
```

### 步骤3: 更新脚本数据

在 `scripts/fetch_job_meta.py` 和 `scripts/recommend_build.py` 中添加新职业的数据。

## 职业攻略文档格式

每个职业攻略文档应包含以下章节:

```markdown
# [职业名称]职业攻略

## 职业概述
- 职业定位
- 难度等级
- 核心特点
- 适合玩家

## 职业机制
- 核心资源
- 职业特性

## 技能说明
- 主动技能列表

## 技能加点方案
- 方案一: [PVE/坦克/输出等]
- 方案二: [PVP/其他]

## 装备推荐
- 武器选择
- 护甲选择
- 属性优先级
- 宝石镶嵌

## 玩法思路
- PVE副本
- PVP竞技场

## 进阶技巧
## 常见问题
## 总结
```

## API接口要求(可选)

### 职业元数据接口

- **端点**: `GET /jobs/meta`
- **参数**:
  - `job`: 职业名称(可选)
  - `api_key`: API密钥
- **返回格式**:
```json
{
  "warrior": {
    "name": "战士",
    "tier": "S",
    "pve_rating": 9.2,
    "pvp_rating": 8.5,
    "difficulty": "简单",
    "popularity": 25.3,
    "win_rate": {
      "pve": 78.5,
      "pvp": 52.3
    },
    "strengths": ["高生存", "团队保护"],
    "weaknesses": ["机动性低", "缺乏爆发"]
  }
}
```

### 配装数据接口(可选)

- **端点**: `GET /jobs/builds`
- **参数**:
  - `job`: 职业名称
  - `type`: 玩法类型(pve/pvp)
  - `level`: 角色等级
  - `api_key`: API密钥

## 配装推荐系统

### 内置配装数据

脚本 `recommend_build.py` 内置了常见职业的配装数据。你可以:

1. **直接使用内置数据** - 适合快速上手
2. **修改内置数据** - 根据你的游戏调整
3. **接入API** - 从服务器获取最新配装

### 创建自定义配装

参考 `templates/build_template.md` 创建配装文档:

```bash
cp templates/build_template.md guides/warrior_tank_build.md
# 然后填写配装详情
```

## 故障排除

### 问题1: 找不到职业攻略

**现象**: Claude 说"未找到该职业的攻略"

**解决方法**:
1. 确认 `guides/` 目录下存在对应的 `.md` 文件
2. 检查文件名是否正确(如 `warrior.md` 而不是 `Warrior.md`)
3. 确认 `SKILL.md` 中引用了该攻略

### 问题2: 脚本返回模拟数据

**现象**: 职业数据看起来是假的

**解决方法**:
- 这是正常的!脚本默认使用模拟数据
- 如需真实数据,实现API调用或修改内置数据

### 问题3: 配装推荐失败

**现象**: 提示"未找到配装数据"

**解决方法**:
1. 检查职业名称拼写是否正确
2. 确认该职业在 `recommend_build.py` 中有配装数据
3. 查看日志了解具体错误信息

## 扩展建议

### 添加更多内容

- **职业转职指南** - 二次觉醒、专精选择
- **职业技能计算器** - 精确计算伤害和属性
- **职业视频攻略** - 嵌入视频教程链接
- **职业皮肤推荐** - 外观和时装推荐
- **职业组队搭配** - 团队配置建议

### 数据维护

- 定期更新职业强度数据
- 跟进版本更新调整攻略
- 收集玩家反馈优化内容

### 社区贡献

- 建立攻略贡献流程
- 开放社区提交攻略
- 建立攻略评分机制

## 版本历史

### v1.0.0 (2025-11-11)
- ✨ 初始版本发布
- ✅ 支持3个基础职业(战士/法师/弓箭手)
- ✅ 职业强度数据查询
- ✅ 配装推荐系统
- ✅ 完整的攻略文档

## 许可证

MIT License - 详见 LICENSE 文件

## 贡献指南

欢迎提交新的职业攻略和优化建议!

### 贡献攻略流程

1. Fork 本项目
2. 创建新的职业攻略文档
3. 提交 Pull Request
4. 等待审核

## 相关资源

- [Claude Code 文档](https://docs.claude.com/claude-code)
- [Agent Skills 指南](https://www.anthropic.com/news/skills)
- [配装计算器工具](https://example.com)

## 联系方式

- 作者: Your Name
- Email: your.email@example.com
- GitHub: https://github.com/yourusername/game-assistant-skills

---

**祝你游戏愉快! ⚔️**
