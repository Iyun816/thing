# 🎮 真实API接入指南

## ✅ 已完成的工作

我已经为你创建了**接入真实API的完整方案**,基于你们的实际API接口。

---

## 📦 新增的文件

### 1. **统一API工具类**
[shared/game_api.py](../shared/game_api.py)

包含两个核心类:
- `GameDataAPI` - 游戏数据查询(公告、攻略、更新说明等)
- `POE2BuildAPI` - POE2构筑推荐

### 2. **真实API配置文件**
[config.json](../config.json)

```json
{
  "api": {
    "base_url": "https://graph.emrpg.com",
    "timeout": 10,
    "game": "poe2"
  }
}
```

### 3. **真实API脚本**
- [game-news-skill/scripts/fetch_communique_real.py](../game-news-skill/scripts/fetch_communique_real.py) - 获取游戏公告
- [shared/poe2_build_recommend.py](../shared/poe2_build_recommend.py) - POE2构筑推荐

---

## 🚀 快速测试

### 1. 安装依赖

```bash
# 安装 requests 库(如果还没安装)
pip install requests
```

### 2. 测试统一API工具

```bash
cd d:/ai_skill/game-assistant-skills/shared

# 直接运行,会执行内置的测试示例
python game_api.py
```

**测试内容:**
- 示例1: 获取游戏公告
- 示例2: 获取游戏更新说明
- 示例3: 获取游戏攻略
- 示例4: POE2构筑推荐

### 3. 测试公告脚本

```bash
cd d:/ai_skill/game-assistant-skills/game-news-skill/scripts

# 获取5条公告
python fetch_communique_real.py --limit 5

# 不使用缓存,强制从API获取
python fetch_communique_real.py --limit 3 --no-cache
```

### 4. 测试构筑推荐

```bash
cd d:/ai_skill/game-assistant-skills/shared

# 基础用法
python poe2_build_recommend.py --question "泰坦开荒构筑推荐"

# 返回更多结果
python poe2_build_recommend.py --question "冰霜法师构筑" --limit 5

# 其他示例
python poe2_build_recommend.py --question "新手战士推荐"
python poe2_build_recommend.py --question "高伤害弓箭手"
```

---

## 📋 API接口说明

### 接口1: 游戏数据读取

**端点:** `POST https://graph.emrpg.com/game_data/read`

**请求体:**
```json
{
  "type": "game_communique",  // 数据类型
  "game": "poe2",              // 游戏名称
  "id": "optional_id",         // 可选,具体数据ID
  "limit": 10                  // 返回数量
}
```

**支持的type类型:**
- `game_guides` - 游戏攻略
- `terminological_dictionary` - 术语词典
- `user_feedback` - 用户反馈
- `game_communique` - 游戏公告 ✅
- `game_update_notice` - 游戏更新说明 ✅
- `game_third_party_board` - 游戏第三方数据

### 接口2: POE2构筑推荐

**端点:** `POST https://graph.emrpg.com/poe2/build/recommend`

**请求体:**
```json
{
  "question": "泰坦开荒构筑推荐",
  "limit": 2
}
```

---

## 🔧 如何使用

### 方式1: 直接使用Python脚本

```python
from shared.game_api import GameDataAPI, POE2BuildAPI

# 初始化API
game_api = GameDataAPI()
build_api = POE2BuildAPI()

# 获取公告
communique = game_api.get_game_communique(game="poe2", limit=5)
print(communique)

# 获取构筑推荐
builds = build_api.recommend_builds("泰坦开荒构筑推荐", limit=3)
print(builds)
```

### 方式2: 在Claude Code中使用

当你的技能包被Claude Code加载后,Claude会自动:
1. 识别用户问题类型
2. 读取相应的SKILL.md
3. 执行对应的Python脚本
4. 解析结果并返回给用户

**示例对话:**
```
你: POE2最近有什么公告?
→ Claude调用: fetch_communique_real.py --limit 5
→ 展示公告内容

你: 泰坦开荒用什么构筑?
→ Claude调用: poe2_build_recommend.py --question "泰坦开荒构筑推荐"
→ 展示推荐的构筑列表
```

---

## 🎯 API返回格式

### 成功响应

```json
{
  "success": true,
  "data": {
    // API返回的实际数据
  },
  "error": null,
  "source": "api"  // 或 "cache"
}
```

### 错误响应

```json
{
  "success": false,
  "data": null,
  "error": "具体错误信息"
}
```

---

## 🐛 故障排除

### 问题1: ModuleNotFoundError: No module named 'game_api'

**原因:** Python找不到shared目录下的模块

**解决:**
```python
# 脚本中已经添加了路径,确保这段代码存在:
sys.path.insert(0, str(SCRIPT_DIR.parent.parent / "shared"))
```

### 问题2: requests.exceptions.ConnectionError

**原因:** 网络连接问题或API地址错误

**解决:**
1. 检查网络连接
2. 确认API地址: `https://graph.emrpg.com`
3. 测试API是否可访问

### 问题3: API返回404

**原因:** 接口不存在或路径错误

**解决:**
- 确认API端点正确
- 检查API文档: https://graph.emrpg.com/docs

### 问题4: API返回422(Validation Error)

**原因:** 请求参数错误

**解决:**
- 检查type参数是否正确
- 确认game参数为"poe2"
- 查看API错误详情

---

## 📝 代码示例

### 示例1: 获取所有类型的游戏数据

```python
from shared.game_api import GameDataAPI

api = GameDataAPI()

# 获取公告
communique = api.get_game_communique()

# 获取更新说明
updates = api.get_game_update_notice()

# 获取攻略
guides = api.get_game_guides()

# 获取术语词典
terms = api.get_terminological_dictionary()

# 获取第三方数据
board = api.get_third_party_board()
```

### 示例2: 批量查询构筑

```python
from shared.game_api import POE2BuildAPI

api = POE2BuildAPI()

questions = [
    "泰坦开荒构筑推荐",
    "冰霜法师构筑",
    "高伤害弓箭手构筑"
]

for question in questions:
    print(f"\n查询: {question}")
    builds = api.recommend_builds(question, limit=2)
    print(builds)
```

### 示例3: 错误处理

```python
from shared.game_api import GameDataAPI

api = GameDataAPI()

try:
    data = api.get_game_communique(game="poe2", limit=5)
    print("成功:", data)
except Exception as e:
    print(f"错误: {str(e)}")
```

---

## ✅ 测试清单

在正式使用前,建议完成以下测试:

- [ ] 测试game_api.py的所有示例
- [ ] 测试fetch_communique_real.py获取公告
- [ ] 测试poe2_build_recommend.py构筑推荐
- [ ] 测试缓存功能(第二次查询应使用缓存)
- [ ] 测试错误处理(断网情况)
- [ ] 在Claude Code中测试技能包

---

## 🔄 从模拟数据切换到真实API

### 步骤1: 替换脚本

```bash
# 备份旧脚本
mv fetch_announcement.py fetch_announcement.old.py

# 使用新脚本
cp fetch_communique_real.py fetch_announcement.py
```

### 步骤2: 更新SKILL.md

修改SKILL.md中脚本调用部分,指向新的脚本。

### 步骤3: 测试

```bash
python fetch_announcement.py --limit 5
```

---

## 📞 需要帮助?

如果遇到问题:
1. 检查API文档: https://graph.emrpg.com/docs
2. 查看错误日志
3. 确认网络连接
4. 验证API参数

---

**祝测试顺利! 🚀**
