"""
渲染层模块

负责所有绘制操作，与游戏逻辑解耦
"""

from typing import Optional, List, Tuple
import os

import pygame

from snake_game import config
from snake_game.state import GameState, get_state_manager
from snake_game.entities import Snake, Food, Position


class Renderer:
    """
    游戏渲染器
    
    封装所有绘制操作，提供清晰的渲染接口
    """
    
    def __init__(self, screen: pygame.Surface) -> None:
        """
        初始化渲染器
        
        Args:
            screen: Pygame屏幕表面
        """
        self._screen = screen
        self._state_manager = get_state_manager()
        self._font_title: Optional[pygame.font.Font] = None
        self._font_menu: Optional[pygame.font.Font] = None
        self._font_score: Optional[pygame.font.Font] = None
        self._init_fonts()
    
    def _init_fonts(self) -> None:
        """初始化字体"""
        try:
            # 尝试使用系统字体
            self._font_title = pygame.font.SysFont(config.FONT_NAME, config.FONT_SIZE_TITLE)
            self._font_menu = pygame.font.SysFont(config.FONT_NAME, config.FONT_SIZE_MENU)
            self._font_score = pygame.font.SysFont(config.FONT_NAME, config.FONT_SIZE_SCORE)
        except:
            # 回退到默认字体
            self._font_title = pygame.font.Font(None, config.FONT_SIZE_TITLE)
            self._font_menu = pygame.font.Font(None, config.FONT_SIZE_MENU)
            self._font_score = pygame.font.Font(None, config.FONT_SIZE_SCORE)
    
    def clear(self) -> None:
        """清空屏幕"""
        self._screen.fill(config.COLOR_BACKGROUND)
    
    def render(self, snake: Optional[Snake] = None, food: Optional[Food] = None) -> None:
        """
        根据当前状态渲染游戏画面
        
        Args:
            snake: 蛇对象，游戏状态时需要
            food: 食物对象，游戏状态时需要
        """
        self.clear()
        
        current_state = self._state_manager.current_state
        
        if current_state == GameState.MENU:
            self._render_menu()
        elif current_state == GameState.PLAYING:
            self._render_game(snake, food)
            self._render_score()
        elif current_state == GameState.PAUSED:
            self._render_game(snake, food)
            self._render_pause_overlay()
        elif current_state == GameState.GAME_OVER:
            self._render_game(snake, food)
            self._render_game_over()
        
        pygame.display.flip()
    
    def _render_menu(self) -> None:
        """渲染主菜单"""
        # 标题
        title = self._font_title.render("贪吃蛇", True, config.COLOR_TEXT_HIGHLIGHT)
        title_rect = title.get_rect(center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 3))
        self._screen.blit(title, title_rect)
        
        # 提示文字
        hint = self._font_menu.render("按 ENTER 或空格键开始游戏", True, config.COLOR_TEXT)
        hint_rect = hint.get_rect(center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2))
        self._screen.blit(hint, hint_rect)
        
        # 最高分
        high_score_text = self._font_score.render(
            f"最高分: {self._state_manager.high_score}", 
            True, 
            config.COLOR_TEXT
        )
        high_score_rect = high_score_text.get_rect(
            center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT * 2 // 3)
        )
        self._screen.blit(high_score_text, high_score_rect)
        
        # 操作说明
        controls = self._font_score.render("WASD 或方向键移动 | ESC 退出", True, config.COLOR_TEXT)
        controls_rect = controls.get_rect(
            center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT * 3 // 4)
        )
        self._screen.blit(controls, controls_rect)
    
    def _render_game(self, snake: Optional[Snake], food: Optional[Food]) -> None:
        """
        渲染游戏画面
        
        Args:
            snake: 蛇对象
            food: 食物对象
        """
        # 绘制网格线（可选，增加视觉效果）
        self._render_grid()
        
        # 绘制食物
        if food and food.position:
            self._render_food(food.position)
        
        # 绘制蛇
        if snake:
            self._render_snake(snake)
    
    def _render_grid(self) -> None:
        """绘制背景网格"""
        for x in range(0, config.SCREEN_WIDTH, config.CELL_SIZE):
            pygame.draw.line(
                self._screen, 
                config.COLOR_GRID_LINE, 
                (x, 0), 
                (x, config.SCREEN_HEIGHT)
            )
        for y in range(0, config.SCREEN_HEIGHT, config.CELL_SIZE):
            pygame.draw.line(
                self._screen, 
                config.COLOR_GRID_LINE, 
                (0, y), 
                (config.SCREEN_WIDTH, y)
            )
    
    def _render_snake(self, snake: Snake) -> None:
        """
        绘制蛇
        
        Args:
            snake: 蛇对象
        """
        body = snake.body
        for i, pos in enumerate(body):
            pixel_x, pixel_y = pos.to_pixel()
            rect = pygame.Rect(pixel_x, pixel_y, config.CELL_SIZE, config.CELL_SIZE)
            
            # 头部用不同颜色
            if i == 0:
                pygame.draw.rect(self._screen, config.COLOR_SNAKE_HEAD, rect)
                # 绘制眼睛
                self._render_snake_eyes(pos, snake.direction)
            else:
                pygame.draw.rect(self._screen, config.COLOR_SNAKE_BODY, rect)
                # 身体格子稍微小一点，形成间隙效果
                inner_rect = rect.inflate(-2, -2)
                pygame.draw.rect(self._screen, config.COLOR_SNAKE_BODY, inner_rect)
    
    def _render_snake_eyes(self, pos: Position, direction: Tuple[int, int]) -> None:
        """
        绘制蛇的眼睛
        
        Args:
            pos: 蛇头位置
            direction: 蛇的移动方向
        """
        pixel_x, pixel_y = pos.to_pixel()
        center_x = pixel_x + config.CELL_SIZE // 2
        center_y = pixel_y + config.CELL_SIZE // 2
        
        eye_size = 3
        eye_offset = 4
        
        # 根据方向确定眼睛位置
        if direction == config.DIRECTION_RIGHT:
            eye1 = (center_x + 2, center_y - eye_offset)
            eye2 = (center_x + 2, center_y + eye_offset)
        elif direction == config.DIRECTION_LEFT:
            eye1 = (center_x - 2, center_y - eye_offset)
            eye2 = (center_x - 2, center_y + eye_offset)
        elif direction == config.DIRECTION_UP:
            eye1 = (center_x - eye_offset, center_y - 2)
            eye2 = (center_x + eye_offset, center_y - 2)
        else:  # DOWN
            eye1 = (center_x - eye_offset, center_y + 2)
            eye2 = (center_x + eye_offset, center_y + 2)
        
        pygame.draw.circle(self._screen, (255, 255, 255), eye1, eye_size)
        pygame.draw.circle(self._screen, (255, 255, 255), eye2, eye_size)
    
    def _render_food(self, pos: Position) -> None:
        """
        绘制食物
        
        Args:
            pos: 食物位置
        """
        pixel_x, pixel_y = pos.to_pixel()
        center_x = pixel_x + config.CELL_SIZE // 2
        center_y = pixel_y + config.CELL_SIZE // 2
        radius = config.CELL_SIZE // 2 - 2
        
        pygame.draw.circle(
            self._screen, 
            config.COLOR_FOOD, 
            (center_x, center_y), 
            radius
        )
    
    def _render_score(self) -> None:
        """渲染当前得分"""
        score_text = self._font_score.render(
            f"得分: {self._state_manager.score}", 
            True, 
            config.COLOR_TEXT
        )
        self._screen.blit(score_text, (10, 10))
        
        high_score_text = self._font_score.render(
            f"最高分: {self._state_manager.high_score}", 
            True, 
            config.COLOR_TEXT
        )
        high_score_rect = high_score_text.get_rect(topright=(config.SCREEN_WIDTH - 10, 10))
        self._screen.blit(high_score_text, high_score_rect)
    
    def _render_pause_overlay(self) -> None:
        """渲染暂停遮罩"""
        # 半透明背景
        overlay = pygame.Surface((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        self._screen.blit(overlay, (0, 0))
        
        # 暂停文字
        pause_text = self._font_title.render("暂 停", True, config.COLOR_TEXT_HIGHLIGHT)
        pause_rect = pause_text.get_rect(center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2))
        self._screen.blit(pause_text, pause_rect)
        
        # 提示
        hint = self._font_score.render("按 P 或 ESC 继续", True, config.COLOR_TEXT)
        hint_rect = hint.get_rect(center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 + 60))
        self._screen.blit(hint, hint_rect)
    
    def _render_game_over(self) -> None:
        """渲染游戏结束画面"""
        # 半透明背景
        overlay = pygame.Surface((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        self._screen.blit(overlay, (0, 0))
        
        # 游戏结束文字
        over_text = self._font_title.render("游戏结束", True, config.COLOR_FOOD)
        over_rect = over_text.get_rect(center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 3))
        self._screen.blit(over_text, over_rect)
        
        # 最终得分
        score_text = self._font_menu.render(
            f"最终得分: {self._state_manager.score}", 
            True, 
            config.COLOR_TEXT
        )
        score_rect = score_text.get_rect(center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2))
        self._screen.blit(score_text, score_rect)
        
        # 是否创造新纪录
        if self._state_manager.score >= self._state_manager.high_score and self._state_manager.score > 0:
            record_text = self._font_score.render("新纪录!", True, config.COLOR_TEXT_HIGHLIGHT)
            record_rect = record_text.get_rect(center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 + 50))
            self._screen.blit(record_text, record_rect)
        
        # 操作提示
        hint1 = self._font_score.render("按 R 重新开始", True, config.COLOR_TEXT)
        hint1_rect = hint1.get_rect(center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT * 2 // 3))
        self._screen.blit(hint1, hint1_rect)
        
        hint2 = self._font_score.render("按 ENTER 返回菜单", True, config.COLOR_TEXT)
        hint2_rect = hint2.get_rect(center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT * 2 // 3 + 40))
        self._screen.blit(hint2, hint2_rect)
