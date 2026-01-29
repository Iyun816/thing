#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
游戏活动信息获取脚本

功能：从游戏官方API获取活动信息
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
CACHE_FILE = CACHE_DIR / "events.json"
CACHE_TTL = 14400  # 缓存有效期：4小时（秒）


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


def filter_events_by_status(events, status):
    """根据状态筛选活动"""
    if status == 'all':
        return events

    now = datetime.now()
    filtered = []

    for event in events:
        start_time = datetime.fromisoformat(event['start_time'].replace(' ', 'T'))
        end_time = datetime.fromisoformat(event['end_time'].replace(' ', 'T'))

        if status == 'active':
            # 进行中的活动
            if start_time <= now <= end_time:
                filtered.append(event)
        elif status == 'upcoming':
            # 即将开始的活动
            if now < start_time:
                filtered.append(event)

    return filtered


def fetch_events_from_api(config):
    """
    从游戏官方API获取活动信息

    TODO: 实现API调用逻辑

    API接口说明:
    - 端点: {base_url}/events
    - 方法: GET
    - 参数:
        - api_key: API密钥
    - 返回: JSON格式的活动列表

    示例请求:
    ```python
    import requests

    url = f"{config['api']['base_url']}{config['api']['event_endpoint']}"
    params = {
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
            "id": "event_001",
            "title": "双十一狂欢活动",
            "start_time": "2025-11-11 00:00:00",
            "end_time": "2025-11-13 23:59:59",
            "description": "活动期间...",
            "rewards": ["限定时装", "钻石x1000"],
            "url": "https://...",
            "status": "active"
        },
        ...
    ]
    """

    # ============ TODO: 在这里实现你的API调用逻辑 ============

    # 示例：模拟API返回数据（请替换为真实的API调用）
    mock_data = [
        {
            "id": "event_001",
            "title": "双十一狂欢活动",
            "start_time": "2025-11-11 00:00:00",
            "end_time": "2025-11-13 23:59:59",
            "description": "活动期间充值享受双倍返利，限时时装限量发售！参与活动即可获得丰厚奖励。",
            "rewards": ["限定时装·星辰", "钻石x1000", "金币x50000"],
            "url": "https://www.yourgame.com/event/event_001",
            "status": "active",
            "type": "limited"
        },
        {
            "id": "event_002",
            "title": "每日签到送好礼",
            "start_time": "2025-01-01 00:00:00",
            "end_time": "2025-12-31 23:59:59",
            "description": "每日登录即可领取签到奖励，连续签到7天可获得额外奖励。",
            "rewards": ["金币", "经验药水", "强化石"],
            "url": "https://www.yourgame.com/event/event_002",
            "status": "active",
            "type": "daily"
        },
        {
            "id": "event_003",
            "title": "圣诞狂欢派对",
            "start_time": "2025-12-24 00:00:00",
            "end_time": "2025-12-26 23:59:59",
            "description": "圣诞特别活动，参与活动可获得圣诞限定外观和道具。",
            "rewards": ["圣诞时装", "圣诞坐骑", "钻石x2000"],
            "url": "https://www.yourgame.com/event/event_003",
            "status": "upcoming",
            "type": "seasonal"
        },
        {
            "id": "event_004",
            "title": "周末经验加倍",
            "start_time": "2025-11-13 00:00:00",
            "end_time": "2025-11-14 23:59:59",
            "description": "每周末经验获取翻倍，快速升级的好机会！",
            "rewards": ["经验加成", "升级礼包"],
            "url": "https://www.yourgame.com/event/event_004",
            "status": "upcoming",
            "type": "weekend"
        }
    ]

    return mock_data

    # ============ TODO END ============

    # 取消下面的注释来使用真实的API调用
    # import requests
    # url = f"{config['api']['base_url']}{config['api']['event_endpoint']}"
    # headers = {'Authorization': f"Bearer {config['api']['api_key']}"}
    # response = requests.get(url, headers=headers, timeout=config['api'].get('timeout', 10))
    # response.raise_for_status()
    # return response.json()


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='获取游戏活动信息')
    parser.add_argument(
        '--status',
        choices=['active', 'upcoming', 'all'],
        default='active',
        help='活动状态筛选: active(进行中), upcoming(即将开始), all(所有) [默认: active]'
    )
    parser.add_argument('--no-cache', action='store_true', help='不使用缓存，强制从API获取')

    args = parser.parse_args()

    try:
        # 1. 检查缓存（如果允许使用缓存）
        if not args.no_cache:
            cached_data = check_cache()
            if cached_data:
                filtered_data = filter_events_by_status(cached_data, args.status)
                result = {
                    "success": True,
                    "data": filtered_data,
                    "error": None,
                    "source": "cache",
                    "filter": args.status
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
        print(f"ℹ️  正在从API获取活动数据...", file=sys.stderr)
        events = fetch_events_from_api(config)

        # 4. 保存缓存（保存完整数据）
        save_cache(events)

        # 5. 根据状态筛选
        filtered_events = filter_events_by_status(events, args.status)

        # 6. 返回结果
        result = {
            "success": True,
            "data": filtered_events,
            "error": None,
            "source": "api",
            "filter": args.status
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))

    except Exception as e:
        result = {
            "success": False,
            "data": None,
            "error": f"获取活动信息失败: {str(e)}"
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
