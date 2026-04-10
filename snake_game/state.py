"""
游戏状态管理模块

负责管理游戏的全局状态，包括当前场景、得分、最高分记录等
"""

import os
from enum import Enum, auto
from typing import Optional

from snake_game import config


class GameState(Enum):
    """游戏状态枚举"""
    MENU = auto()
    PLAYING = auto()
    PAUSED = auto()
    GAME_OVER = auto()


class StateManager:
    """
    游戏状态管理器
    
    单例模式，集中管理游戏的所有状态数据
    """
    _instance: Optional['StateManager'] = None
    
    def __new__(cls) -> 'StateManager':
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self) -> None:
        if self._initialized:
            return
        self._initialized = True
        self._current_state = GameState.MENU
        self._score = 0
        self._high_score = self._load_high_score()
        self._is_running = True
    
    @property
    def current_state(self) -> GameState:
        """获取当前游戏状态"""
        return self._current_state
    
    @current_state.setter
    def current_state(self, state: GameState) -> None:
        """设置当前游戏状态"""
        self._current_state = state
    
    @property
    def score(self) -> int:
        """获取当前得分"""
        return self._score
    
    @property
    def high_score(self) -> int:
        """获取最高分记录"""
        return self._high_score
    
    @property
    def is_running(self) -> bool:
        """获取游戏是否正在运行"""
        return self._is_running
    
    def add_score(self, points: int) -> None:
        """
        增加得分
        
        Args:
            points: 要增加的分数
        """
        self._score += points
        if self._score > self._high_score:
            self._high_score = self._score
    
    def reset_score(self) -> None:
        """重置当前得分为0"""
        self._score = 0
    
    def start_game(self) -> None:
        """开始新游戏，重置得分并切换到游戏状态"""
        self.reset_score()
        self._current_state = GameState.PLAYING
    
    def pause_game(self) -> None:
        """暂停/继续游戏"""
        if self._current_state == GameState.PLAYING:
            self._current_state = GameState.PAUSED
        elif self._current_state == GameState.PAUSED:
            self._current_state = GameState.PLAYING
    
    def game_over(self) -> None:
        """游戏结束，保存最高分"""
        self._current_state = GameState.GAME_OVER
        self._save_high_score()
    
    def return_to_menu(self) -> None:
        """返回主菜单"""
        self._current_state = GameState.MENU
        self.reset_score()
    
    def quit_game(self) -> None:
        """退出游戏"""
        self._is_running = False
        self._save_high_score()
    
    def _load_high_score(self) -> int:
        """
        从文件加载最高分记录
        
        Returns:
            保存的最高分，如果文件不存在则返回0
        """
        try:
            if os.path.exists(config.HIGH_SCORE_FILE):
                with open(config.HIGH_SCORE_FILE, 'r') as f:
                    return int(f.read().strip())
        except (ValueError, IOError):
            pass
        return 0
    
    def _save_high_score(self) -> None:
        """将最高分记录保存到文件"""
        try:
            with open(config.HIGH_SCORE_FILE, 'w') as f:
                f.write(str(self._high_score))
        except IOError:
            pass


def get_state_manager() -> StateManager:
    """
    获取状态管理器实例
    
    Returns:
        StateManager单例实例
    """
    return StateManager()
