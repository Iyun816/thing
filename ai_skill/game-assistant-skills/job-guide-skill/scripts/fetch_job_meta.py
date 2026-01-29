#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
职业强度数据获取脚本

功能：从游戏数据API获取当前版本的职业强度、胜率、使用率等数据
作者：Your Name
版本：1.0.0
"""

import json
import sys
import argparse
from datetime import datetime

def fetch_job_meta_from_api(config, job_name=None):
    """
    从游戏数据API获取职业元数据

    TODO: 实现API调用逻辑

    API接口说明:
    - 端点: {base_url}/jobs/meta
    - 方法: GET
    - 参数:
        - job: 可选,职业名称
        - api_key: API密钥
    - 返回: JSON格式的职业数据

    示例请求:
    ```python
    import requests

    url = f"{config['api']['base_url']}{config['api']['job_meta_endpoint']}"
    params = {'api_key': config['api']['api_key']}
    if job_name:
        params['job'] = job_name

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
        "warrior": {
            "name": "战士",
            "tier": "S",
            "pve_rating": 9.2,
            "pvp_rating": 8.5,
            ...
        },
        ...
    }
    """

    # ============ TODO: 在这里实现你的API调用逻辑 ============

    # 示例：模拟API返回数据（请替换为真实的API调用）
    mock_data = {
        "warrior": {
            "name": "战士",
            "name_en": "Warrior",
            "tier": "S",
            "pve_rating": 9.2,
            "pvp_rating": 8.5,
            "difficulty": "简单",
            "difficulty_stars": 1,
            "popularity": 25.3,
            "win_rate": {
                "pve": 78.5,
                "pvp": 52.3
            },
            "strengths": ["高生存", "团队保护", "稳定输出", "新手友好"],
            "weaknesses": ["机动性低", "缺乏爆发", "追击能力弱"],
            "recommended_for": ["新手玩家", "坦克位", "团队副本玩家"],
            "playstyle": "近战坦克/输出",
            "role": ["Tank", "Bruiser"]
        },
        "mage": {
            "name": "法师",
            "name_en": "Mage",
            "tier": "A",
            "pve_rating": 9.5,
            "pvp_rating": 7.8,
            "difficulty": "中等",
            "difficulty_stars": 3,
            "popularity": 22.8,
            "win_rate": {
                "pve": 72.3,
                "pvp": 48.9
            },
            "strengths": ["超高爆发", "大范围AOE", "远程输出", "清怪效率高"],
            "weaknesses": ["生存能力弱", "蓝耗大", "操作要求高", "装备依赖"],
            "recommended_for": ["追求高输出玩家", "单刷玩家", "有操作基础玩家"],
            "playstyle": "远程魔法输出",
            "role": ["DPS", "AoE"]
        },
        "archer": {
            "name": "弓箭手",
            "name_en": "Archer",
            "tier": "A",
            "pve_rating": 8.5,
            "pvp_rating": 8.8,
            "difficulty": "较简单",
            "difficulty_stars": 2,
            "popularity": 20.5,
            "win_rate": {
                "pve": 75.2,
                "pvp": 55.1
            },
            "strengths": ["高机动", "持续输出", "风筝能力", "生存中等"],
            "weaknesses": ["缺乏爆发", "AOE能力弱", "装备依赖", "近战能力差"],
            "recommended_for": ["喜欢远程物理玩家", "风筝流玩家", "PVP玩家"],
            "playstyle": "远程物理输出",
            "role": ["DPS", "Kiter"]
        },
        "assassin": {
            "name": "刺客",
            "name_en": "Assassin",
            "tier": "S",
            "pve_rating": 8.0,
            "pvp_rating": 9.5,
            "difficulty": "困难",
            "difficulty_stars": 4,
            "popularity": 18.7,
            "win_rate": {
                "pve": 68.5,
                "pvp": 61.2
            },
            "strengths": ["超高爆发", "机动性极强", "隐身能力", "单杀能力强"],
            "weaknesses": ["生存极低", "操作要求极高", "团队价值低", "失误致命"],
            "recommended_for": ["高手玩家", "PVP爱好者", "单挑专家"],
            "playstyle": "近战刺杀",
            "role": ["DPS", "Assassin"]
        }
    }

    # 如果指定了职业，只返回该职业数据
    if job_name:
        job_name_lower = job_name.lower()
        if job_name_lower in mock_data:
            return {job_name_lower: mock_data[job_name_lower]}
        else:
            raise Exception(f"未找到职业: {job_name}")

    return mock_data

    # ============ TODO END ============

    # 取消下面的注释来使用真实的API调用
    # import requests
    # url = f"{config['api']['base_url']}{config['api']['job_meta_endpoint']}"
    # params = {'api_key': config['api']['api_key']}
    # if job_name:
    #     params['job'] = job_name
    # headers = {'Authorization': f"Bearer {config['api']['api_key']}"}
    # response = requests.get(url, params=params, headers=headers, timeout=config['api'].get('timeout', 10))
    # response.raise_for_status()
    # return response.json()


def load_config():
    """加载配置文件"""
    from pathlib import Path

    config_file = Path(__file__).parent.parent / "config.json"

    try:
        if config_file.exists():
            with open(config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            print(f"⚠️  配置文件不存在: {config_file}", file=sys.stderr)
            print("使用模拟数据", file=sys.stderr)
            return {"api": {"base_url": "", "api_key": "", "timeout": 10}}
    except Exception as e:
        print(f"❌ 加载配置文件失败: {str(e)}", file=sys.stderr)
        return {"api": {"base_url": "", "api_key": "", "timeout": 10}}


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='获取游戏职业强度数据')
    parser.add_argument('--job', type=str, help='职业名称(不指定则返回所有职业)')
    parser.add_argument('--format', choices=['json', 'table'], default='json', help='输出格式')

    args = parser.parse_args()

    try:
        # 1. 加载配置
        config = load_config()

        # 2. 获取数据
        print(f"ℹ️  正在获取职业数据...", file=sys.stderr)
        job_data = fetch_job_meta_from_api(config, args.job)

        # 3. 添加版本和更新时间
        result = {
            "success": True,
            "data": job_data,
            "version": config.get('game', {}).get('current_version', '2.5.0'),
            "updated_at": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "error": None
        }

        # 4. 输出结果
        if args.format == 'json':
            print(json.dumps(result, ensure_ascii=False, indent=2))
        elif args.format == 'table':
            # 简单的表格输出
            print("\n职业强度排行 (当前版本: {})".format(result['version']))
            print("-" * 80)
            print(f"{'职业':<10} {'等级':<6} {'PVE评分':<10} {'PVP评分':<10} {'难度':<10} {'人气':<8}")
            print("-" * 80)
            for job_key, job_info in sorted(job_data.items(), key=lambda x: x[1]['pve_rating'], reverse=True):
                print(f"{job_info['name']:<8} {job_info['tier']:<6} {job_info['pve_rating']:<10.1f} "
                      f"{job_info['pvp_rating']:<10.1f} {job_info['difficulty']:<10} {job_info['popularity']:<6.1f}%")
            print("-" * 80)

    except Exception as e:
        result = {
            "success": False,
            "data": None,
            "error": f"获取职业数据失败: {str(e)}"
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
