# AI游戏助手 Skills 技能包集合

> Agent Skills for Claude Code
> 为游戏AI助手量身打造的技能包集合

## 📦 项目简介

这是一套专为AI游戏助手设计的 Agent Skills 技能包集合,基于 [Anthropic Claude Code](https://claude.com/product/claude-code) 的 Skills 系统构建。通过模块化的技能包设计,让 AI 助手能够更专业地回答游戏相关的问题。

## ✨ 特性

- 🎯 **模块化设计** - 每个技能包职责清晰,独立维护
- 🔄 **按需加载** - AI 根据用户问题自动选择相关技能包
- 📝 **完整文档** - 详细的攻略文档和使用说明
- 🛠️ **脚本工具** - Python 脚本实现确定性操作
- 💾 **智能缓存** - 减少API调用,提升响应速度
- 🔧 **易于扩展** - 模板化设计,轻松添加新内容

## 📚 技能包列表

### 1. 游戏资讯助手 (game-news-skill)

**功能**: 获取游戏的最新官方资讯

- ✅ 官方公告查询
- ✅ 活动信息查询
- ✅ 版本更新日志查询
- ✅ 智能缓存机制

[查看详细文档](game-news-skill/README.md)

---

### 2. 职业攻略专家 (job-guide-skill)

**功能**: 提供各职业的详细攻略和指导

- ✅ 职业攻略文档(战士/法师/弓箭手)
- ✅ 职业强度分析
- ✅ 技能加点推荐
- ✅ 装备配装建议
- ✅ 职业对比分析

[查看详细文档](job-guide-skill/README.md)

---

## 🚀 快速开始

### 前置要求

- [Claude Code](https://claude.com/product/claude-code) 已安装
- Python 3.7+ (用于运行脚本)

### 安装步骤

#### 1. 克隆或下载项目

```bash
# 如果使用 Git
git clone https://github.com/yourusername/game-assistant-skills.git
cd game-assistant-skills

# 或直接下载 ZIP 并解压
```

#### 2. 配置API信息

```bash
# 复制配置文件模板
cp config.example.json config.json

# 编辑配置文件,填入你的游戏API信息
# 使用你喜欢的编辑器打开 config.json
```

#### 3. 安装技能包到 Claude Code

```bash
# 方式A: 安装到个人级别(所有项目可用)
cp -r game-news-skill ~/.claude/skills/
cp -r job-guide-skill ~/.claude/skills/

# 方式B: 安装到项目级别(仅当前项目)
# 在你的游戏助手项目根目录执行:
cp -r /path/to/game-assistant-skills/game-news-skill .claude/skills/
cp -r /path/to/game-assistant-skills/job-guide-skill .claude/skills/
```

#### 4. 重启 Claude Code

重启 Claude Code 使技能包生效。

### 验证安装

启动 Claude Code 后,询问:

```
你: 你有哪些技能可以帮助我?
Claude: 我可以帮你...
        - 获取游戏最新资讯和公告
        - 提供职业攻略和配装建议
        ...
```

## 🎮 使用示例

### 示例1: 查询游戏公告

```
你: 最近游戏有什么公告吗?
Claude: 让我帮你查看最新的游戏公告...

       📢 最新公告

       1. 【维护通知】2025年11月11日维护公告
          时间: 2025-11-11 10:00
          内容: 服务器将于11月11日进行例行维护...

       2. 【补偿通知】维护补偿说明
          ...
```

### 示例2: 职业选择咨询

```
你: 新手玩家,选什么职业好?
Claude: 作为新手玩家,我推荐以下职业:

       🛡️ 战士 (最推荐)
       - 难度: ★☆☆☆☆ (简单)
       - 生存能力强,容错率高
       - 操作简单,易于上手
       - 当前强度: S级

       ...
```

### 示例3: 职业技能加点

```
你: 战士怎么加点?
Claude: ⚔️ 战士技能加点推荐

       根据当前版本(v2.5.0),战士有两个主流加点方向:

       **1. 坦克流加点**
       - 铁壁 (满级) - 提升防御力
       - 嘲讽 (满级) - 核心仇恨技能
       ...
```

## 🏗️ 项目结构

```
game-assistant-skills/
├── README.md                    # 本文件
├── config.example.json          # 配置文件模板
│
├── game-news-skill/             # 游戏资讯助手技能包
│   ├── SKILL.md                 # 技能定义
│   ├── README.md                # 说明文档
│   ├── scripts/                 # Python脚本
│   │   ├── fetch_announcement.py
│   │   ├── fetch_event.py
│   │   └── fetch_patch_notes.py
│   └── cache/                   # 缓存目录
│
└── job-guide-skill/             # 职业攻略专家技能包
    ├── SKILL.md                 # 技能定义
    ├── README.md                # 说明文档
    ├── guides/                  # 攻略文档
    │   ├── warrior.md
    │   ├── mage.md
    │   └── archer.md
    ├── scripts/                 # Python脚本
    │   ├── fetch_job_meta.py
    │   └── recommend_build.py
    └── templates/               # 模板文件
        └── build_template.md
```

## ⚙️ 配置说明

### config.json 配置项

```json
{
  "api": {
    "base_url": "https://api.yourgame.com/v1",
    "announcement_endpoint": "/announcements",
    "event_endpoint": "/events",
    "patch_notes_endpoint": "/patch-notes",
    "job_meta_endpoint": "/jobs/meta",
    "build_data_endpoint": "/jobs/builds",
    "api_key": "YOUR_API_KEY_HERE",
    "timeout": 10
  },
  "cache": {
    "enabled": true,
    "announcement_ttl": 3600,
    "event_ttl": 14400,
    "patch_notes_ttl": 86400
  },
  "game": {
    "current_version": "2.5.0",
    "max_level": 60
  },
  "timezone": "Asia/Shanghai"
}
```

### 关键配置项说明

| 配置项 | 说明 | 示例 |
|--------|------|------|
| `api.base_url` | 游戏API基础地址 | `https://api.yourgame.com/v1` |
| `api.api_key` | API密钥 | `your_api_key_here` |
| `cache.enabled` | 是否启用缓存 | `true` |
| `game.current_version` | 当前游戏版本 | `2.5.0` |

## 🔧 自定义与扩展

### 添加新的职业攻略

1. 创建新的攻略文档:
```bash
cp job-guide-skill/guides/warrior.md job-guide-skill/guides/new_job.md
```

2. 编辑攻略内容

3. 更新 `job-guide-skill/SKILL.md` 添加新职业说明

### 添加新的技能包

参考现有技能包的结构创建新的技能包:

```
new-skill/
├── SKILL.md          # 必需: 技能定义
├── README.md         # 推荐: 使用说明
├── scripts/          # 可选: Python脚本
├── guides/           # 可选: 文档资源
└── templates/        # 可选: 模板文件
```

关键要点:
- `SKILL.md` 必须包含 YAML 元数据(name, description)
- 采用渐进式信息披露(三层结构)
- 脚本使用统一的 JSON 输出格式

## 📖 学习资源

### Agent Skills 官方资源

- [Introducing Agent Skills](https://www.anthropic.com/news/skills)
- [Claude Code Skills 文档](https://docs.claude.com/en/docs/claude-code/skills)
- [官方示例技能包](https://github.com/anthropics/skills)

### 相关教程

- [技能包设计最佳实践](./docs/best-practices.md) (TODO)
- [API适配指南](./docs/api-integration.md) (TODO)
- [扩展开发教程](./docs/extension-guide.md) (TODO)

## 🤝 贡献指南

我们欢迎任何形式的贡献!

### 如何贡献

1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

### 贡献内容

- 🐛 Bug 修复
- ✨ 新功能或技能包
- 📝 文档改进
- 🎨 攻略内容优化
- 🌍 多语言支持

## ❓ 常见问题

### Q: 技能包不生效怎么办?

**A**:
1. 确认技能包已正确安装到 `~/.claude/skills/` 或项目的 `.claude/skills/`
2. 重启 Claude Code
3. 检查 `SKILL.md` 格式是否正确

### Q: 脚本一直返回模拟数据?

**A**: 这是正常的!脚本默认使用模拟数据。如需真实数据:
1. 配置 `config.json` 填入真实API信息
2. 在脚本中实现 API 调用逻辑(搜索 `TODO` 标记)

### Q: 如何添加更多职业?

**A**: 参考"自定义与扩展"章节,复制现有职业攻略模板进行修改。

### Q: 可以商用吗?

**A**: 本项目采用 MIT 许可证,可以自由使用、修改和商用。

## 📊 路线图

### v1.0 (当前版本)
- ✅ 游戏资讯助手
- ✅ 职业攻略专家(3个职业)
- ✅ 基础配装推荐

### v1.1 (计划中)
- ⏳ 装备配装顾问技能包
- ⏳ 副本攻略指南技能包
- ⏳ 更多职业攻略(刺客、牧师等)

### v2.0 (未来)
- 💡 战力评估系统
- 💡 市场价格监控
- 💡 任务路线规划
- 💡 Web UI 管理界面

## 📄 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

## 👥 团队

- **项目维护者**: Your Name ([@yourusername](https://github.com/yourusername))
- **贡献者**: [查看贡献者列表](https://github.com/yourusername/game-assistant-skills/contributors)

## 🙏 致谢

- 感谢 [Anthropic](https://www.anthropic.com/) 提供的 Claude Code 和 Agent Skills 框架
- 感谢所有贡献者的辛勤付出
- 感谢游戏社区的反馈和支持

## 📬 联系方式

- **Issues**: [GitHub Issues](https://github.com/yourusername/game-assistant-skills/issues)
- **Email**: your.email@example.com
- **Discord**: [加入我们的社区](https://discord.gg/yourinvite)

---

<div align="center">

**⭐ 如果这个项目对你有帮助,请给我们一个 Star! ⭐**

Made with ❤️ for Game AI Assistants

</div>
