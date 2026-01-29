#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
游戏公告获取脚本 (接入真实API版本)

功能: 从你们的知识库获取游戏公告
API: POST https://graph.emrpg.com/game_data/read
     type=game_communique
"""

import json
import sys
import argparse
from datetime import datetime, timedelta
from pathlib import Path

# 添加shared目录到路径
SCRIPT_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPT_DIR.parent.parent / "shared"))

from game_api import GameDataAPI

# 缓存配置
CACHE_DIR = SCRIPT_DIR.parent / "cache"
CACHE_FILE = CACHE_DIR / "communique.json"
CACHE_TTL = 3600  # 1小时


def load_config():
    """加载配置文件"""
    config_file = SCRIPT_DIR.parent.parent / "config.json"

    try:
        if config_file.exists():
            with open(config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            # 使用默认配置
            return {
                "api": {
                    "base_url": "https://graph.emrpg.com",
                    "timeout": 10,
                    "game": "poe2"
                }
            }
    except Exception as e:
        print(f"❌ 加载配置失败: {str(e)}", file=sys.stderr)
        return {"api": {"base_url": "https://graph.emrpg.com", "timeout": 10, "game": "poe2"}}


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


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='获取游戏公告')
    parser.add_argument('--limit', type=int, default=5, help='返回的公告数量(默认: 5)')
    parser.add_argument('--no-cache', action='store_true', help='不使用缓存,强制从API获取')

    args = parser.parse_args()

    try:
        # 1. 检查缓存
        if not args.no_cache:
            cached_data = check_cache()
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
        base_url = config['api'].get('base_url', 'https://graph.emrpg.com')
        timeout = config['api'].get('timeout', 10)
        game = config['api'].get('game', 'poe2')

        # 3. 调用真实API
        print(f"ℹ️  正在从API获取公告数据 (game={game}, limit={args.limit})...", file=sys.stderr)
        api = GameDataAPI(base_url=base_url, timeout=timeout)
        response = api.get_game_communique(game=game, limit=args.limit)

        # 4. 保存缓存
        save_cache(response)

        # 5. 返回结果
        result = {
            "success": True,
            "data": response,
            "error": None,
            "source": "api"
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))

    except Exception as e:
        result = {
            "success": False,
            "data": None,
            "error": f"获取公告失败: {str(e)}"
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
