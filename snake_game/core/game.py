import pygame
from snake_game.config.constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS,
    GAME_STATE_MENU, GAME_STATE_PLAYING, GAME_STATE_GAME_OVER
)
from snake_game.entities.snake import Snake, Food
from snake_game.rendering.renderer import Renderer
from snake_game.input.input_handler import InputHandler
from snake_game.core.score_manager import ScoreManager


class Game:
    """游戏主类，管理游戏循环、状态和各模块协调。"""
    
    def __init__(self):
        """初始化游戏，创建窗口和所有子系统。"""
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        
        self.renderer = Renderer(self.screen)
        self.input_handler = InputHandler()
        self.score_manager = ScoreManager()
        
        self.snake = Snake()
        self.food = Food()
        self.food.spawn(self.snake.get_body_positions())
        
        self.state = GAME_STATE_MENU
        self.score = 0
        self.running = True
    
    def run(self):
        """启动游戏主循环，持续运行直到退出。"""
        while self.running:
            self._handle_events()
            self._update()
            self._render()
            self.clock.tick(FPS)
        
        pygame.quit()
    
    def _handle_events(self):
        """处理用户输入事件，根据游戏状态分发响应。"""
        self.input_handler.process_events()
        
        if self.input_handler.is_quit_requested():
            self.running = False
            return
        
        if self.state == GAME_STATE_MENU:
            if self.input_handler.is_start_requested():
                self._start_game()
        
        elif self.state == GAME_STATE_PLAYING:
            direction = self.input_handler.get_direction()
            if direction:
                self.snake.set_direction(direction)
        
        elif self.state == GAME_STATE_GAME_OVER:
            if self.input_handler.is_start_requested():
                self._start_game()
            elif self.input_handler.is_menu_requested():
                self.state = GAME_STATE_MENU
    
    def _update(self):
        """更新游戏逻辑，包括蛇的移动和碰撞检测。"""
        if self.state != GAME_STATE_PLAYING:
            return
        
        self.snake.move()
        
        if not self.snake.alive:
            self.state = GAME_STATE_GAME_OVER
            self.score_manager.update_high_score(self.score)
            return
        
        snake_head = self.snake.get_head()
        if snake_head == self.food.get_position():
            self.snake.grow()
            self.score += 10
            self.food.spawn(self.snake.get_body_positions())
    
    def _render(self):
        """根据当前游戏状态渲染画面。"""
        self.renderer.clear()
        
        if self.state == GAME_STATE_MENU:
            self.renderer.draw_menu(self.score_manager.get_high_score())
        
        elif self.state == GAME_STATE_PLAYING:
            self.renderer.draw_grid()
            self.renderer.draw_snake(self.snake.get_body_positions())
            self.renderer.draw_food(self.food.get_position(), self.food.get_color())
            self.renderer.draw_score(self.score, self.score_manager.get_high_score())
        
        elif self.state == GAME_STATE_GAME_OVER:
            self.renderer.draw_grid()
            self.renderer.draw_snake(self.snake.get_body_positions())
            self.renderer.draw_food(self.food.get_position(), self.food.get_color())
            self.renderer.draw_game_over(self.score, self.score_manager.get_high_score())
        
        self.renderer.update()
    
    def _start_game(self):
        """重置游戏状态并开始新游戏。"""
        self.snake.reset()
        self.food.spawn(self.snake.get_body_positions())
        self.score = 0
        self.state = GAME_STATE_PLAYING
