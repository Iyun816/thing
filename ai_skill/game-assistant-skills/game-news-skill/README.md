# 游戏资讯助手 (Game News Skill)

> Agent Skill for Claude Code
> 版本: 1.0.0
> 许可: MIT

## 简介

游戏资讯助手是一个专门用于获取游戏官方资讯的 Agent Skill。它可以帮助 AI 助手快速获取最新的游戏公告、活动信息和版本更新内容,为玩家提供及时准确的游戏动态。

## 功能特性

- ✅ **官方公告查询** - 获取游戏的最新公告和维护通知
- ✅ **活动信息查询** - 查看当前进行中的限时活动
- ✅ **版本更新查询** - 了解最新版本的更新内容
- ✅ **智能缓存** - 自动缓存数据,减少API调用
- ✅ **错误处理** - 完善的错误处理和用户提示
- ✅ **JSON输出** - 统一的JSON格式输出,易于解析

## 目录结构

```
game-news-skill/
├── SKILL.md                    # 技能定义文件(核心)
├── README.md                   # 本文件
├── scripts/                    # 脚本目录
│   ├── fetch_announcement.py   # 获取公告
│   ├── fetch_event.py          # 获取活动
│   └── fetch_patch_notes.py    # 获取更新日志
└── cache/                      # 缓存目录(自动生成)
```

## 安装方法

### 方法一: 手动安装(推荐开发阶段)

```bash
# 复制到个人 skills 目录
cp -r game-news-skill ~/.claude/skills/

# 或复制到项目 skills 目录
cp -r game-news-skill your-project/.claude/skills/
```

### 方法二: 作为 Plugin 安装

```bash
# 如果你已发布为 Plugin
/plugin install game-news-skill@your-company
```

## 配置说明

### 1. 创建配置文件

复制示例配置文件并修改:

```bash
cp ../config.example.json ../config.json
```

### 2. 编辑配置文件

编辑 `config.json` 文件,填入你的游戏API信息:

```json
{
  "api": {
    "base_url": "https://api.yourgame.com/v1",
    "announcement_endpoint": "/announcements",
    "event_endpoint": "/events",
    "patch_notes_endpoint": "/patch-notes",
    "api_key": "your_actual_api_key_here",
    "timeout": 10
  },
  "cache": {
    "enabled": true,
    "announcement_ttl": 3600,
    "event_ttl": 14400,
    "patch_notes_ttl": 86400
  },
  "timezone": "Asia/Shanghai"
}
```

### 3. 实现API调用

打开脚本文件,找到 `TODO` 标记的部分,实现真实的API调用逻辑:

**scripts/fetch_announcement.py** (第60行左右)
```python
# ============ TODO: 在这里实现你的API调用逻辑 ============
import requests

url = f"{config['api']['base_url']}{config['api']['announcement_endpoint']}"
params = {'limit': limit, 'api_key': config['api']['api_key']}
headers = {'User-Agent': 'GameAssistant/1.0'}

response = requests.get(url, params=params, headers=headers, timeout=config['api']['timeout'])
response.raise_for_status()
return response.json()
# ============ TODO END ============
```

对 `fetch_event.py` 和 `fetch_patch_notes.py` 进行类似的修改。

## 使用方法

### 在 Claude Code 中使用

当你启动 Claude Code 后,这个技能会自动被加载。当用户询问游戏资讯相关的问题时,Claude 会自动调用此技能。

**示例对话:**

```
用户: 最近游戏有什么公告吗?
Claude: 让我帮你查看最新的游戏公告...
       [自动调用 fetch_announcement.py]
       [展示公告内容]

用户: 现在有什么活动?
Claude: 我来查看当前进行中的活动...
       [自动调用 fetch_event.py]
       [展示活动信息]
```

### 直接测试脚本

你也可以直接在命令行测试脚本:

```bash
# 测试获取公告
python scripts/fetch_announcement.py --limit 5

# 测试获取活动
python scripts/fetch_event.py --status active

# 测试获取更新日志
python scripts/fetch_patch_notes.py --version latest

# 不使用缓存,强制从API获取
python scripts/fetch_announcement.py --no-cache
```

## API接口要求

### 公告接口

- **端点**: `GET /announcements`
- **参数**:
  - `limit`: 返回数量(可选)
  - `api_key`: API密钥
- **返回格式**:
```json
[
  {
    "id": "ann_001",
    "title": "维护通知",
    "date": "2025-11-11",
    "content": "服务器将于...",
    "url": "https://...",
    "type": "maintenance"
  }
]
```

### 活动接口

- **端点**: `GET /events`
- **参数**: `api_key`
- **返回格式**:
```json
[
  {
    "id": "event_001",
    "title": "双十一活动",
    "start_time": "2025-11-11 00:00:00",
    "end_time": "2025-11-13 23:59:59",
    "description": "活动说明...",
    "rewards": ["奖励1", "奖励2"],
    "url": "https://...",
    "status": "active"
  }
]
```

### 更新日志接口

- **端点**: `GET /patch-notes`
- **参数**:
  - `version`: 版本号(可选,默认latest)
  - `api_key`: API密钥
- **返回格式**:
```json
{
  "version": "2.5.0",
  "release_date": "2025-11-10",
  "title": "版本标题",
  "new_features": ["新功能1", "新功能2"],
  "improvements": ["优化1", "优化2"],
  "bug_fixes": ["修复1", "修复2"],
  "url": "https://..."
}
```

## 缓存机制

- **公告缓存**: 1小时有效期(`cache/announcements.json`)
- **活动缓存**: 4小时有效期(`cache/events.json`)
- **更新日志缓存**: 24小时有效期(`cache/patch_notes.json`)

缓存文件格式:
```json
{
  "timestamp": "2025-11-11T10:00:00",
  "data": [ ... ]
}
```

## 故障排除

### 问题1: 配置文件未找到

**现象**: 脚本提示"配置文件不存在"

**解决方法**:
1. 确认 `config.json` 文件存在于技能包的父目录
2. 检查文件路径是否正确
3. 确认文件名为 `config.json` 而不是 `config.example.json`

### 问题2: API请求失败

**现象**: 返回错误 `"API请求失败"`

**解决方法**:
1. 检查网络连接
2. 确认API地址正确
3. 验证API密钥是否有效
4. 查看API是否有访问限制

### 问题3: 脚本返回模拟数据

**现象**: 数据看起来是假的

**解决方法**:
- 这是正常的!脚本默认使用模拟数据
- 按照"配置说明"章节实现真实的API调用

### 问题4: 中文显示乱码

**现象**: 输出的中文显示为乱码

**解决方法**:
- Windows用户: 在命令行执行 `chcp 65001` 切换到UTF-8编码
- 或者修改终端设置,使用UTF-8编码

## 开发建议

### 自定义API适配

不同游戏的API返回格式可能不同,你需要:

1. **查看API文档** - 了解实际的返回格式
2. **调整数据映射** - 修改脚本中的数据解析逻辑
3. **测试验证** - 使用真实API测试脚本

### 扩展功能

你可以轻松扩展这个技能:

- 添加更多资讯类型(如商城折扣、排行榜等)
- 增加数据过滤和排序功能
- 集成推送通知功能
- 添加多语言支持

### 性能优化

- 合理设置缓存过期时间
- 使用异步请求提升速度
- 添加数据库存储历史记录

## 版本历史

### v1.0.0 (2025-11-11)
- ✨ 初始版本发布
- ✅ 支持公告、活动、更新日志查询
- ✅ 智能缓存机制
- ✅ 完整的错误处理

## 许可证

MIT License - 详见 LICENSE 文件

## 贡献指南

欢迎提交 Issue 和 Pull Request!

## 相关资源

- [Claude Code 文档](https://docs.claude.com/claude-code)
- [Agent Skills 指南](https://www.anthropic.com/news/skills)
- [示例技能库](https://github.com/anthropics/skills)

## 联系方式

- 作者: Your Name
- Email: your.email@example.com
- GitHub: https://github.com/yourusername/game-assistant-skills

---

**祝你使用愉快! 🎮**
