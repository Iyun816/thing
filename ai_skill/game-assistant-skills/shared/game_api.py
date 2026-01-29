#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
统一的游戏数据API工具类

基于你们的实际API: https://graph.emrpg.com
用于查询游戏攻略、公告、更新说明等数据

作者: Your Name
版本: 1.0.0
"""

import requests
import json
from typing import Optional, Dict, Any


class GameDataAPI:
    """
    统一的游戏数据API调用工具

    支持的数据类型:
    - game_guides: 游戏攻略
    - terminological_dictionary: 术语词典
    - user_feedback: 用户反馈
    - game_communique: 游戏公告
    - game_update_notice: 游戏更新说明
    - game_third_party_board: 游戏第三方数据
    """

    def __init__(self, base_url: str = "https://graph.emrpg.com", timeout: int = 10):
        """
        初始化API客户端

        Args:
            base_url: API基础地址
            timeout: 请求超时时间(秒)
        """
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'User-Agent': 'GameAssistant/1.0'
        })

    def read_game_data(
        self,
        data_type: str,
        game: str = "poe2",
        data_id: Optional[str] = None,
        limit: int = 10
    ) -> Dict[str, Any]:
        """
        读取游戏数据 (核心接口)

        Args:
            data_type: 数据类型
                - game_guides: 游戏攻略
                - terminological_dictionary: 术语词典
                - user_feedback: 用户反馈
                - game_communique: 游戏公告
                - game_update_notice: 游戏更新说明
                - game_third_party_board: 游戏第三方数据
            game: 游戏名称，默认 "poe2"
            data_id: 可选，具体数据的ID
            limit: 返回数量限制，默认10

        Returns:
            dict: API返回的数据

        Raises:
            requests.RequestException: API请求失败
        """
        url = f"{self.base_url}/game_data/read"

        payload = {
            "type": data_type,
            "game": game,
            "limit": limit
        }

        # 如果指定了ID，添加到请求中
        if data_id:
            payload["id"] = data_id

        try:
            response = self.session.post(
                url,
                json=payload,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                raise Exception(f"数据不存在: {data_type}")
            elif e.response.status_code == 422:
                raise Exception(f"请求参数错误: {e.response.json()}")
            else:
                raise Exception(f"API请求失败: {e}")

        except requests.exceptions.Timeout:
            raise Exception("API请求超时")

        except requests.exceptions.RequestException as e:
            raise Exception(f"网络请求失败: {str(e)}")

    def get_game_guides(self, game: str = "poe2", guide_id: Optional[str] = None, limit: int = 10) -> Dict:
        """获取游戏攻略"""
        return self.read_game_data("game_guides", game=game, data_id=guide_id, limit=limit)

    def get_game_communique(self, game: str = "poe2", limit: int = 10) -> Dict:
        """获取游戏公告"""
        return self.read_game_data("game_communique", game=game, limit=limit)

    def get_game_update_notice(self, game: str = "poe2", limit: int = 10) -> Dict:
        """获取游戏更新说明"""
        return self.read_game_data("game_update_notice", game=game, limit=limit)

    def get_terminological_dictionary(self, game: str = "poe2", term_id: Optional[str] = None, limit: int = 10) -> Dict:
        """获取术语词典"""
        return self.read_game_data("terminological_dictionary", game=game, data_id=term_id, limit=limit)

    def get_third_party_board(self, game: str = "poe2", limit: int = 10) -> Dict:
        """获取第三方数据"""
        return self.read_game_data("game_third_party_board", game=game, limit=limit)

    def get_user_feedback(self, game: str = "poe2", limit: int = 10) -> Dict:
        """获取用户反馈"""
        return self.read_game_data("user_feedback", game=game, limit=limit)


class POE2BuildAPI:
    """
    POE2构筑推荐API
    """

    def __init__(self, base_url: str = "https://graph.emrpg.com", timeout: int = 10):
        """
        初始化API客户端

        Args:
            base_url: API基础地址
            timeout: 请求超时时间(秒)
        """
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'User-Agent': 'GameAssistant/1.0'
        })

    def recommend_builds(self, question: str, limit: int = 2) -> Dict[str, Any]:
        """
        基于用户问题推荐POE2构筑

        Args:
            question: 用户问题，例如："泰坦开荒构筑推荐"
            limit: 返回构筑数量，默认2个，最多10个

        Returns:
            dict: 推荐的构筑列表
                包含: 构筑ID、标题、职业、升华、总结、相似度分数

        Raises:
            requests.RequestException: API请求失败
        """
        url = f"{self.base_url}/poe2/build/recommend"

        payload = {
            "question": question,
            "limit": min(limit, 10)  # 最多10个
        }

        try:
            response = self.session.post(
                url,
                json=payload,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                raise Exception("构筑推荐服务不可用")
            elif e.response.status_code == 422:
                raise Exception(f"请求参数错误: {e.response.json()}")
            else:
                raise Exception(f"API请求失败: {e}")

        except requests.exceptions.Timeout:
            raise Exception("API请求超时")

        except requests.exceptions.RequestException as e:
            raise Exception(f"网络请求失败: {str(e)}")


# 使用示例
if __name__ == "__main__":
    # 初始化API客户端
    game_api = GameDataAPI()
    build_api = POE2BuildAPI()

    try:
        # 示例1: 获取游戏公告
        print("=" * 50)
        print("示例1: 获取游戏公告")
        print("=" * 50)
        communique = game_api.get_game_communique(limit=5)
        print(json.dumps(communique, ensure_ascii=False, indent=2))

        # 示例2: 获取游戏更新说明
        print("\n" + "=" * 50)
        print("示例2: 获取游戏更新说明")
        print("=" * 50)
        updates = game_api.get_game_update_notice(limit=3)
        print(json.dumps(updates, ensure_ascii=False, indent=2))

        # 示例3: 获取游戏攻略
        print("\n" + "=" * 50)
        print("示例3: 获取游戏攻略")
        print("=" * 50)
        guides = game_api.get_game_guides(limit=5)
        print(json.dumps(guides, ensure_ascii=False, indent=2))

        # 示例4: POE2构筑推荐
        print("\n" + "=" * 50)
        print("示例4: POE2构筑推荐")
        print("=" * 50)
        builds = build_api.recommend_builds("泰坦开荒构筑推荐", limit=3)
        print(json.dumps(builds, ensure_ascii=False, indent=2))

    except Exception as e:
        print(f"❌ 错误: {str(e)}")
