#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
配装推荐脚本

功能：根据职业和玩法类型推荐装备配装方案
作者：Your Name
版本：1.0.0
"""

import json
import sys
import argparse


def get_build_recommendation(config, job, build_type, level=60):
    """
    获取配装推荐

    TODO: 实现API调用逻辑或本地配装数据库查询

    API接口说明:
    - 端点: {base_url}/jobs/builds
    - 方法: GET
    - 参数:
        - job: 职业名称
        - type: 玩法类型 (pve/pvp)
        - level: 角色等级
        - api_key: API密钥
    - 返回: JSON格式的配装推荐

    本地实现建议:
    - 可以将配装数据存储在JSON文件中
    - 或者直接在代码中维护配装数据库
    - 或者从游戏API获取最新配装数据

    返回数据格式应为:
    {
        "job": "warrior",
        "type": "pve",
        "build_name": "坦克流配装",
        "equipment": {...},
        "stats_priority": [...],
        ...
    }
    """

    # ============ TODO: 在这里实现你的配装推荐逻辑 ============

    # 示例：模拟配装数据（请替换为真实的数据源）
    builds_database = {
        "warrior": {
            "pve": {
                "build_name": "副本坦克流配装",
                "description": "以生存和仇恨为主的副本坦克配装，适合担任主坦克位",
                "equipment": {
                    "weapon": {
                        "name": "龙鳞巨剑",
                        "type": "单手剑",
                        "stats": {"攻击力": 850, "体质": 120},
                        "special_effect": "受到攻击有10%几率获得护盾",
                        "source": "龙之巢穴副本"
                    },
                    "off_hand": {
                        "name": "守护者之盾",
                        "type": "盾牌",
                        "stats": {"防御力": 500, "体质": 100, "格挡值": 25},
                        "special_effect": "格挡成功后减少下一次受到伤害20%",
                        "source": "声望兑换"
                    },
                    "armor": {
                        "name": "守护者铠甲套装",
                        "type": "重甲",
                        "pieces": {
                            "helmet": {"name": "守护者头盔", "stats": {"体质": 80, "护甲": 120}},
                            "chest": {"name": "守护者胸甲", "stats": {"体质": 120, "护甲": 180}},
                            "legs": {"name": "守护者护腿", "stats": {"体质": 100, "护甲": 150}},
                            "boots": {"name": "守护者战靴", "stats": {"体质": 60, "移速": 10}}
                        },
                        "set_bonus_2": "受到伤害时有20%几率触发护盾(吸收500伤害)",
                        "set_bonus_4": "最大生命值提升15%",
                        "source": "副本掉落+声望兑换"
                    }
                },
                "stats_priority": ["体质", "护甲", "防御力", "格挡值", "攻击力"],
                "gems": [
                    {"slot": "武器", "gem": "红宝石", "effect": "体质+50"},
                    {"slot": "头盔", "gem": "蓝宝石", "effect": "护甲+80"},
                    {"slot": "胸甲", "gem": "蓝宝石", "effect": "护甲+80"},
                    {"slot": "护腿", "gem": "蓝宝石", "effect": "护甲+80"},
                    {"slot": "战靴", "gem": "红宝石", "effect": "体质+50"}
                ],
                "enchants": [
                    {"slot": "武器", "enchant": "威胁值附魔", "effect": "威胁值+20%"},
                    {"slot": "胸甲", "enchant": "减伤附魔", "effect": "受到伤害减少5%"},
                    {"slot": "盾牌", "enchant": "格挡附魔", "effect": "格挡值+15%"}
                ],
                "consumables": [
                    {"name": "巨人药水", "effect": "最大生命值+1000", "duration": "30分钟"},
                    {"name": "铁甲药水", "effect": "护甲值+200", "duration": "30分钟"},
                    {"name": "坦克食物", "effect": "体质+100", "duration": "1小时"}
                ],
                "total_stats_estimate": {
                    "生命值": 35000,
                    "护甲": 2500,
                    "防御力": 1500,
                    "攻击力": 3500
                }
            },
            "pvp": {
                "build_name": "PVP输出战士配装",
                "description": "平衡输出和生存的PVP配装，适合竞技场",
                "equipment": {
                    "weapon": {
                        "name": "嗜血战斧",
                        "type": "双手斧",
                        "stats": {"攻击力": 1200, "暴击": 15},
                        "special_effect": "暴击后下次攻击伤害提升30%",
                        "source": "PVP声望兑换"
                    },
                    "armor": {
                        "name": "角斗士套装",
                        "type": "重甲",
                        "set_bonus_4": "暴击伤害提升25%，韧性+200",
                        "source": "PVP商店"
                    }
                },
                "stats_priority": ["攻击力", "暴击率", "韧性", "体质"],
                "gems": [
                    {"slot": "武器", "gem": "黄宝石", "effect": "攻击力+100"},
                    {"slot": "护甲", "gem": "紫宝石", "effect": "暴击+5%"}
                ]
            }
        },
        "mage": {
            "pve": {
                "build_name": "火焰输出法师配装",
                "description": "最大化魔法输出的火焰法师配装",
                "equipment": {
                    "weapon": {
                        "name": "元素之杖",
                        "stats": {"魔法攻击": 1200, "暴击": 18},
                        "special_effect": "火球术伤害提升20%",
                        "source": "声望兑换"
                    }
                },
                "stats_priority": ["魔法攻击", "暴击率", "暴击伤害", "智力"]
            },
            "pvp": {
                "build_name": "冰霜控制法师配装",
                "description": "强化控制能力的冰霜法师配装",
                "stats_priority": ["魔法攻击", "冷却缩减", "智力", "生命值"]
            }
        },
        "archer": {
            "pve": {
                "build_name": "持续输出弓箭手配装",
                "description": "最大化持续输出的弓箭手配装",
                "equipment": {
                    "weapon": {
                        "name": "龙骨长弓",
                        "stats": {"攻击力": 1100, "暴击": 20},
                        "special_effect": "多重射击额外射出1发箭矢",
                        "source": "龙之巢穴"
                    }
                },
                "stats_priority": ["攻击力", "暴击率", "暴击伤害", "敏捷"]
            },
            "pvp": {
                "build_name": "风筝流弓箭手配装",
                "description": "强化机动性和风筝能力的配装",
                "stats_priority": ["攻击力", "攻速", "移速", "敏捷"]
            }
        }
    }

    # 查找配装
    job_lower = job.lower()
    type_lower = build_type.lower()

    if job_lower not in builds_database:
        raise Exception(f"未找到职业 '{job}' 的配装数据")

    if type_lower not in builds_database[job_lower]:
        raise Exception(f"未找到职业 '{job}' 的 '{build_type}' 类型配装")

    build_data = builds_database[job_lower][type_lower]
    build_data["job"] = job
    build_data["type"] = build_type
    build_data["level"] = level

    return build_data

    # ============ TODO END ============

    # 取消下面的注释来使用真实的API调用
    # import requests
    # url = f"{config['api']['base_url']}{config['api']['build_data_endpoint']}"
    # params = {'job': job, 'type': build_type, 'level': level}
    # headers = {'Authorization': f"Bearer {config['api']['api_key']}"}
    # response = requests.get(url, params=params, headers=headers, timeout=config['api'].get('timeout', 10))
    # response.raise_for_status()
    # return response.json()


def list_available_builds():
    """列出所有可用的配装方案"""
    builds = {
        "warrior": ["pve", "pvp"],
        "mage": ["pve", "pvp"],
        "archer": ["pve", "pvp"]
    }
    return builds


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
            print("使用默认配置", file=sys.stderr)
            return {"api": {}, "game": {"max_level": 60}}
    except Exception as e:
        print(f"❌ 加载配置文件失败: {str(e)}", file=sys.stderr)
        return {"api": {}, "game": {"max_level": 60}}


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='获取职业配装推荐')
    parser.add_argument('--job', type=str, help='职业名称 (warrior/mage/archer)')
    parser.add_argument('--type', type=str, choices=['pve', 'pvp'], help='玩法类型')
    parser.add_argument('--level', type=int, default=60, help='角色等级 (默认: 60)')
    parser.add_argument('--list', action='store_true', help='列出所有可用的配装方案')

    args = parser.parse_args()

    try:
        # 列出所有配装
        if args.list:
            available_builds = list_available_builds()
            print("\n可用的配装方案:")
            print("-" * 50)
            for job, types in available_builds.items():
                print(f"\n{job.capitalize()}:")
                for build_type in types:
                    print(f"  - {build_type.upper()}")
            print("\n使用方法: python recommend_build.py --job warrior --type pve")
            print("-" * 50)
            return

        # 检查必要参数
        if not args.job or not args.type:
            print("❌ 错误: 必须指定 --job 和 --type 参数")
            print("使用 --list 查看所有可用的配装方案")
            sys.exit(1)

        # 1. 加载配置
        config = load_config()
        max_level = config.get('game', {}).get('max_level', 60)

        # 检查等级
        if args.level > max_level:
            print(f"⚠️  警告: 等级 {args.level} 超过最大等级 {max_level}，使用最大等级", file=sys.stderr)
            args.level = max_level

        # 2. 获取配装推荐
        print(f"ℹ️  正在为 {args.job} 获取 {args.type.upper()} 配装推荐...", file=sys.stderr)
        build_data = get_build_recommendation(config, args.job, args.type, args.level)

        # 3. 返回结果
        result = {
            "success": True,
            "data": build_data,
            "error": None
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))

    except Exception as e:
        result = {
            "success": False,
            "data": None,
            "error": f"获取配装推荐失败: {str(e)}"
        }
        print(json.dumps(result, ensure_ascii=False, indent=2))
        sys.exit(1)


if __name__ == "__main__":
    main()
