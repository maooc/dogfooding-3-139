"""输入处理模块，负责捕获和解析用户键盘输入。"""

import pygame
from snake_game.config.constants import (
    DIRECTION_UP, DIRECTION_DOWN, DIRECTION_LEFT, DIRECTION_RIGHT
)


class InputHandler:
    """输入处理器类，将键盘事件转换为游戏可识别的指令。"""
    
    def __init__(self):
        """初始化输入处理器，重置所有输入状态。"""
        self.quit_requested = False
        self.current_direction = None
        self.start_requested = False
        self.menu_requested = False
    
    def process_events(self):
        """
        处理当前帧的所有 pygame 事件。
        
        每帧调用一次，更新内部状态标志。
        包括方向输入、开始/菜单请求和退出信号。
        """
        self.current_direction = None
        self.start_requested = False
        self.menu_requested = False
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit_requested = True
            elif event.type == pygame.KEYDOWN:
                self._handle_keydown(event.key)
    
    def _handle_keydown(self, key):
        """
        处理单个按键按下事件。
        
        Args:
            key: pygame 按键常量，如 pygame.K_UP
        """
        if key == pygame.K_UP:
            self.current_direction = DIRECTION_UP
        elif key == pygame.K_DOWN:
            self.current_direction = DIRECTION_DOWN
        elif key == pygame.K_LEFT:
            self.current_direction = DIRECTION_LEFT
        elif key == pygame.K_RIGHT:
            self.current_direction = DIRECTION_RIGHT
        elif key == pygame.K_SPACE:
            self.start_requested = True
        elif key == pygame.K_ESCAPE:
            self.menu_requested = True
        elif key == pygame.K_q:
            self.quit_requested = True
    
    def get_direction(self):
        """
        获取当前帧的方向输入。
        
        Returns:
            tuple or None: 方向元组如 (0, -1) 表示向上，无输入时返回 None
        """
        return self.current_direction
    
    def is_start_requested(self):
        """
        检查是否请求开始/重新开始游戏。
        
        Returns:
            bool: True 表示玩家按下了空格键
        """
        return self.start_requested
    
    def is_menu_requested(self):
        """
        检查是否请求返回主菜单。
        
        Returns:
            bool: True 表示玩家按下了 ESC 键
        """
        return self.menu_requested
    
    def is_quit_requested(self):
        """
        检查是否请求退出游戏。
        
        Returns:
            bool: True 表示玩家按下了 Q 键或关闭了窗口
        """
        return self.quit_requested
