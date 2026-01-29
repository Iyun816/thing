#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
游戏版本更新日志获取脚本

功能：从游戏官方API获取版本更新日志
作者：Your Name
版本：1.0.0
"""

import json
import sys
import os
import argparse
from datetime import datetime, timedelta
from pathlib import Path

# 脚本所在目录
SCRIPT_DIR = Path(__file__).parent
CACHE_DIR = SCRIPT_DIR.parent / "cache"
CONFIG_FILE = SCRIPT_DIR.parent / "config.json"

# 缓存文件
CACHE_FILE = CACHE_DIR / "patch_notes.json"
CACHE_TTL = 86400  # 缓存有效期：24小时（秒）


def load_config():
    """加载配置文件"""
    try:
        if CONFIG_FILE.exists():
            with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            print(f"⚠️  配置文件不存在: {CONFIG_FILE}", file=sys.stderr)
            print("请创建 config.json 文件并配置API信息", file=sys.stderr)
            return None
    except Exception as e:
        print(f"❌ 加载配置文件失败: {str(e)}", file=sys.stderr)
        return None


def check_cache(version):
    """检查缓存是否有效"""
    if not CACHE_FILE.exists():
        return None

    try:
        with open(CACHE_FILE, 'r', encoding='utf-8') as f:
            cache_data = json.load(f)

        cache_time = datetime.fromisoformat(cache_data.get('timestamp', '2000-01-01'))
        cached_version = cache_data.get('data', {}).get('version')

        # 如果请求最新版本且缓存未过期，或者缓存的版本号匹配
        if datetime.now() - cache_time < timedelta(seconds=CACHE_TTL):
            if version == 'latest' or version == cached_version:
                print(f"ℹ️  使用缓存数据 (版本: {cached_version})", file=sys.stderr)
                return cache_data.get('data')

        print("ℹ️  缓存已过期或版本不匹配", file=sys.stderr)
        return None
    except Exception as e:
        print(f"⚠️  读取缓存失败: {str(e)}", file=sys.stderr)
        return None


def save_cache(data):
    """保存数据到缓存"""
    try:
        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        cache_data = {
            'timestamp': datetime.now().isoformat(),
            'data': data
        }
        with open(CACHE_FILE, 'w', encoding='utf-8') as f:
            json.dump(cache_data, f, ensure_ascii=False, indent=2)
        print(f"ℹ️  数据已缓存 (版本: {data.get('version')})", file=sys.stderr)
    except Exception as e:
        print(f"⚠️  保存缓存失败: {str(e)}", file=sys.stderr)


def fetch_patch_notes_from_api(config, version='latest'):
    """
    从游戏官方API获取版本更新日志

    TODO: 实现API调用逻辑

    API接口说明:
    - 端点: {base_url}/patch-notes
    - 方法: GET
    - 参数:
        - version: 版本号 (latest 或具体版本号如 2.5.0)
        - api_key: API密钥
    - 返回: JSON格式的更新日志

    示例请求:
    ```python
    import requests

    url = f"{config['api']['base_url']}{config['api']['patch_notes_endpoint']}"
    params = {
        'version': version,
        'api_key': config['api']['api_key']
    }
    headers = {
        'User-Agent': 'GameAssistant/1.0',
        'Content-Type': 'application/json'
    }

    response = requests.get(
        url,
        params=params,
        headers=headers,
        timeout=config['api'].get('timeout', 10)
    )

    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"API请求失败: {response.status_code}")
    ```

    返回数据格式应为:
    {
        "version": "2.5.0",
        "release_date": "2025-11-10",
        "title": "龙之觉醒版本",
        "new_features": [...],
        "improvements": [...],
        "bug_fixes": [...],
        "url": "https://..."
    }
    """

    # ============ TODO: 在这里实现你的API调用逻辑 ============

    # 示例：模拟API返回数据（请替换为真实的API调用）
    mock_data = {
        "version": "2.5.0",
        "release_date": "2025-11-10",
        "title": "龙之觉醒版本",
        "description": "全新职业暗影刺客登场，龙之巢穴副本开启，更多精彩内容等你来体验！",
        "new_features": [
            "【新职业】暗影刺客 - 高机动性的近战刺杀职业",
            "【新副本】龙之巢穴 - 挑战远古巨龙，获取传说装备",
            "【新系统】公会战 - 与其他公会争夺领地和资源",
            "【新时装】龙骑士系列时装上线",
            "【新坐骑】远古龙坐骑 - 可在空中飞行"
        ],
        "improvements": [
            "【职业平衡】优化战士职业技能伤害",
            "【职业平衡】降低法师部分技能的冷却时间",
            "【职业平衡】提升弓箭手的生存能力",
            "【界面优化】重新设计背包界面，提升操作便利性",
            "【性能优化】优化游戏加载速度，降低内存占用",
            "【匹配优化】改进组队匹配算法，缩短等待时间"
        ],
        "bug_fixes": [
            "修复特定情况下登录失败的问题",
            "修复商城显示错误的问题",
            "修复某些技能伤害计算不正确的问题",
            "修复副本中可能卡死的bug",
            "修复好友列表显示异常的问题",
            "修复交易行搜索功能不准确的问题"
        ],
        "balance_changes": [
            "战士·破甲斩：伤害提升 15%",
            "法师·冰霜新星：冷却时间从 12秒 降低至 10秒",
            "弓箭手·闪避：闪避率从 20% 提升至 25%",
            "暗影刺客·背刺：基础伤害调整"
        ],
        "known_issues": [
            "部分低配置设备可能出现卡顿现象，后续版本将进一步优化",
            "公会战功能仍在测试阶段，可能存在不稳定情况"
        ],
        "url": "https://www.yourgame.com/patch-notes/2.5.0",
        "download_url": "https://www.yourgame.com/download"
    }

    # 如果请求的不是最新版本，可以根据版本号返回历史数据
    # 这里简化处理，只返回最新版本数据
    if version != 'latest' and version != mock_data['version']:
        raise Exception(f"未找到版本 {version} 的更新日志")

    return mock_data

    # ============ TODO END ============

    # 取消下面的注释来使用真实的API调用
    # import requests
    # url = f"{config['api']['base_url']}{config['api']['patch_notes_endpoint']}"
    # params = {'version': version}
    # headers = {'Authorization': f"Bearer {config['api']['api_key']}"}
    # response = requests.get(url, params=params, headers=headers, timeout=config['api'].get('timeout', 10))
    # response.raise_for_status()
    # return response.json()


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='获取游戏版本更新日志')
    parser.add_argument(
        '--version',
        default='latest',
        help='版本号 (默认: latest，或指定具体版本号如 2.5.0)'
    )
    parser.add_argument('--no-cache', action='store_true', help='不使用缓存，强制从API获取')

    args = parser.parse_args()

    try:
        # 1. 检查缓存（如果允许使用缓存）
        if not args.no_cache:
            cached_data = check_cache(args.version)
            if cached_data:
                result = {
                    "success": True,
                    "data": cached_data,
                    "error": None,
                    "source": "cache"
                }
                print(json.dumps(result, ensure_ascii=False, indent=2))
                return

        # 2. 加载配置
        config = load_config()
        if not config:
            result = {
                "success": False,
                "data": None,
                "error": "配置文件加载失败，请检查 config.json 是否存在且格式正确"
            }
            print(json.dumps(result, ensure_ascii=False, indent=2))
            sys.exit(1)

        # 3. 从API获取数据
        print(f"ℹ️  正在从API获取版本 {args.version} 的更新日志...", file=sys.stderr)
        patch_notes = fetch_patch_notes_from_api(config, args.version)

        # 4. 保存缓存
        save_cache(patch_notes)

        # 5. 返回结果
        result = {
            "success": True,
            "data": patch_notes,
            "error": None,
            "source": "api"
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))

    except Exception as e:
        result = {
            "success": False,
            "data": None,
            "error": f"获取更新日志失败: {str(e)}"
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
