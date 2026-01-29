#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
POE2构筑推荐脚本

功能: 基于用户问题推荐POE2构筑
API: POST https://graph.emrpg.com/poe2/build/recommend
"""

import json
import sys
import argparse
from pathlib import Path

# 添加shared目录到路径
SCRIPT_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPT_DIR.parent.parent / "shared"))

from game_api import POE2BuildAPI


def load_config():
    """加载配置文件"""
    config_file = SCRIPT_DIR.parent.parent / "config.json"

    try:
        if config_file.exists():
            with open(config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            return {
                "api": {
                    "base_url": "https://graph.emrpg.com",
                    "timeout": 10
                }
            }
    except Exception as e:
        print(f"❌ 加载配置失败: {str(e)}", file=sys.stderr)
        return {"api": {"base_url": "https://graph.emrpg.com", "timeout": 10}}


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='POE2构筑推荐',
        epilog='示例: python poe2_build_recommend.py --question "泰坦开荒构筑推荐" --limit 3'
    )
    parser.add_argument(
        '--question',
        type=str,
        required=True,
        help='用户问题,例如: "泰坦开荒构筑推荐"'
    )
    parser.add_argument(
        '--limit',
        type=int,
        default=2,
        help='返回构筑数量,默认2个,最多10个'
    )

    args = parser.parse_args()

    try:
        # 1. 加载配置
        config = load_config()
        base_url = config['api'].get('base_url', 'https://graph.emrpg.com')
        timeout = config['api'].get('timeout', 10)

        # 2. 限制最多10个
        limit = min(args.limit, 10)

        # 3. 调用API
        print(f"ℹ️  正在查询构筑推荐: \"{args.question}\"...", file=sys.stderr)
        api = POE2BuildAPI(base_url=base_url, timeout=timeout)
        response = api.recommend_builds(question=args.question, limit=limit)

        # 4. 返回结果
        result = {
            "success": True,
            "data": response,
            "query": {
                "question": args.question,
                "limit": limit
            },
            "error": None
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))

    except Exception as e:
        result = {
            "success": False,
            "data": None,
            "query": {
                "question": args.question,
                "limit": args.limit
            },
            "error": f"构筑推荐失败: {str(e)}"
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
