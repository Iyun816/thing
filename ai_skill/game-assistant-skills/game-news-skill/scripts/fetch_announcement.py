#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
游戏公告获取脚本

功能：从游戏官方API获取最新公告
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
CACHE_FILE = CACHE_DIR / "announcements.json"
CACHE_TTL = 3600  # 缓存有效期：1小时（秒）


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


def check_cache():
    """检查缓存是否有效"""
    if not CACHE_FILE.exists():
        return None

    try:
        with open(CACHE_FILE, 'r', encoding='utf-8') as f:
            cache_data = json.load(f)

        # 检查缓存时间
        cache_time = datetime.fromisoformat(cache_data.get('timestamp', '2000-01-01'))
        if datetime.now() - cache_time < timedelta(seconds=CACHE_TTL):
            print("ℹ️  使用缓存数据", file=sys.stderr)
            return cache_data.get('data')
        else:
            print("ℹ️  缓存已过期", file=sys.stderr)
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
        print("ℹ️  数据已缓存", file=sys.stderr)
    except Exception as e:
        print(f"⚠️  保存缓存失败: {str(e)}", file=sys.stderr)


def fetch_announcements_from_api(config, limit=5):
    """
    从游戏官方API获取公告

    TODO: 实现API调用逻辑

    API接口说明:
    - 端点: {base_url}/announcements
    - 方法: GET
    - 参数:
        - limit: 返回数量
        - api_key: API密钥
    - 返回: JSON格式的公告列表

    示例请求:
    ```python
    import requests

    url = f"{config['api']['base_url']}{config['api']['announcement_endpoint']}"
    params = {
        'limit': limit,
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
    [
        {
            "id": "123456",
            "title": "维护通知",
            "date": "2025-11-11",
            "content": "服务器将于...",
            "url": "https://...",
            "type": "maintenance"
        },
        ...
    ]
    """

    # ============ TODO: 在这里实现你的API调用逻辑 ============

    # 示例：模拟API返回数据（请替换为真实的API调用）
    mock_data = [
        {
            "id": "ann_001",
            "title": "【维护通知】2025年11月11日维护公告",
            "date": "2025-11-11",
            "content": "亲爱的玩家，服务器将于2025年11月11日10:00-12:00进行例行维护，维护期间无法登录游戏，敬请谅解。",
            "url": "https://www.yourgame.com/announcement/ann_001",
            "type": "maintenance"
        },
        {
            "id": "ann_002",
            "title": "【补偿通知】维护补偿说明",
            "date": "2025-11-10",
            "content": "本次维护将补偿所有玩家钻石x100、金币x10000。",
            "url": "https://www.yourgame.com/announcement/ann_002",
            "type": "compensation"
        },
        {
            "id": "ann_003",
            "title": "【活动预告】双十一狂欢活动即将开启",
            "date": "2025-11-09",
            "content": "双十一期间，充值享受双倍返利，限时时装限量发售！",
            "url": "https://www.yourgame.com/announcement/ann_003",
            "type": "event"
        }
    ]

    # 根据 limit 参数截取数据
    return mock_data[:limit]

    # ============ TODO END ============

    # 取消下面的注释来使用真实的API调用
    # import requests
    # url = f"{config['api']['base_url']}{config['api']['announcement_endpoint']}"
    # params = {'limit': limit}
    # headers = {'Authorization': f"Bearer {config['api']['api_key']}"}
    # response = requests.get(url, params=params, headers=headers, timeout=config['api'].get('timeout', 10))
    # response.raise_for_status()
    # return response.json()


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='获取游戏官方公告')
    parser.add_argument('--limit', type=int, default=5, help='返回的公告数量（默认: 5）')
    parser.add_argument('--no-cache', action='store_true', help='不使用缓存，强制从API获取')

    args = parser.parse_args()

    try:
        # 1. 检查缓存（如果允许使用缓存）
        if not args.no_cache:
            cached_data = check_cache()
            if cached_data:
                result = {
                    "success": True,
                    "data": cached_data[:args.limit],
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
        print(f"ℹ️  正在从API获取公告数据...", file=sys.stderr)
        announcements = fetch_announcements_from_api(config, args.limit)

        # 4. 保存缓存
        save_cache(announcements)

        # 5. 返回结果
        result = {
            "success": True,
            "data": announcements,
            "error": None,
            "source": "api"
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))

    except Exception as e:
        # 出错时返回错误信息
        result = {
            "success": False,
            "data": None,
            "error": f"获取公告失败: {str(e)}"
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
