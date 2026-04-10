"""
输入处理模块

负责处理所有用户输入，包括键盘事件和窗口事件
将原始输入转换为游戏命令
"""

from typing import Optional, Callable
from dataclasses import dataclass
from enum import Enum, auto

import pygame

from snake_game import config
from snake_game.state import GameState, get_state_manager


class Command(Enum):
    """游戏命令枚举"""
    MOVE_UP = auto()
    MOVE_DOWN = auto()
    MOVE_LEFT = auto()
    MOVE_RIGHT = auto()
    START_GAME = auto()
    PAUSE_GAME = auto()
    RESTART_GAME = auto()
    RETURN_TO_MENU = auto()
    QUIT_GAME = auto()
    SELECT = auto()


@dataclass
class InputEvent:
    """输入事件数据类"""
    command: Command
    timestamp: int


class InputHandler:
    """
    输入处理器
    
    将Pygame事件转换为游戏命令，支持不同状态下的不同按键映射
    """
    
    def __init__(self) -> None:
        """初始化输入处理器"""
        self._state_manager = get_state_manager()
        # 命令回调函数字典
        self._command_handlers: dict[Command, Callable[[], None]] = {}
    
    def register_handler(self, command: Command, handler: Callable[[], None]) -> None:
        """
        注册命令处理器
        
        Args:
            command: 命令类型
            handler: 处理函数
        """
        self._command_handlers[command] = handler
    
    def unregister_handler(self, command: Command) -> None:
        """
        注销命令处理器
        
        Args:
            command: 命令类型
        """
        if command in self._command_handlers:
            del self._command_handlers[command]
    
    def process_events(self) -> None:
        """处理所有待处理的Pygame事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self._execute_command(Command.QUIT_GAME)
                continue
            
            if event.type == pygame.KEYDOWN:
                command = self._map_key_to_command(event.key)
                if command:
                    self._execute_command(command)
    
    def _map_key_to_command(self, key: int) -> Optional[Command]:
        """
        根据当前游戏状态将按键映射为命令
        
        Args:
            key: Pygame按键代码
        
        Returns:
            对应的命令，如果没有映射则返回None
        """
        current_state = self._state_manager.current_state
        
        # 全局快捷键
        if key == pygame.K_ESCAPE:
            if current_state == GameState.PLAYING:
                return Command.PAUSE_GAME
            elif current_state == GameState.PAUSED:
                return Command.PAUSE_GAME
            elif current_state in (GameState.MENU, GameState.GAME_OVER):
                return Command.QUIT_GAME
        
        # 菜单状态
        if current_state == GameState.MENU:
            if key == pygame.K_RETURN or key == pygame.K_SPACE:
                return Command.START_GAME
        
        # 游戏进行中状态
        elif current_state == GameState.PLAYING:
            if key == pygame.K_UP or key == pygame.K_w:
                return Command.MOVE_UP
            elif key == pygame.K_DOWN or key == pygame.K_s:
                return Command.MOVE_DOWN
            elif key == pygame.K_LEFT or key == pygame.K_a:
                return Command.MOVE_LEFT
            elif key == pygame.K_RIGHT or key == pygame.K_d:
                return Command.MOVE_RIGHT
            elif key == pygame.K_p:
                return Command.PAUSE_GAME
        
        # 暂停状态
        elif current_state == GameState.PAUSED:
            if key == pygame.K_p or key == pygame.K_SPACE:
                return Command.PAUSE_GAME
        
        # 游戏结束状态
        elif current_state == GameState.GAME_OVER:
            if key == pygame.K_r:
                return Command.RESTART_GAME
            elif key == pygame.K_RETURN:
                return Command.RETURN_TO_MENU
        
        return None
    
    def _execute_command(self, command: Command) -> None:
        """
        执行命令
        
        Args:
            command: 要执行的命令
        """
        if command in self._command_handlers:
            self._command_handlers[command]()
    
    def get_direction_from_command(self, command: Command) -> Optional[tuple[int, int]]:
        """
        将移动命令转换为方向向量
        
        Args:
            command: 移动命令
        
        Returns:
            方向向量，如果不是移动命令则返回None
        """
        direction_map = {
            Command.MOVE_UP: config.DIRECTION_UP,
            Command.MOVE_DOWN: config.DIRECTION_DOWN,
            Command.MOVE_LEFT: config.DIRECTION_LEFT,
            Command.MOVE_RIGHT: config.DIRECTION_RIGHT,
        }
        return direction_map.get(command)


class InputState:
    """
    输入状态追踪器
    
    用于追踪按键的持续按下状态（用于平滑移动等）
    """
    
    def __init__(self) -> None:
        """初始化输入状态"""
        self._pressed_keys: set[int] = set()
    
    def update(self) -> None:
        """更新当前按键状态"""
        self._pressed_keys = set(pygame.key.get_pressed())
    
    def is_pressed(self, key: int) -> bool:
        """
        检查按键是否被按下
        
        Args:
            key: Pygame按键代码
        
        Returns:
            如果按键被按下返回True
        """
        return pygame.key.get_pressed()[key]
