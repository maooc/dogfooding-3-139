"""
游戏主循环模块

协调所有子系统，驱动游戏运行
"""

import pygame

from snake_game import config
from snake_game.state import GameState, get_state_manager
from snake_game.entities import Snake, Food
from snake_game.input_handler import InputHandler, Command
from snake_game.renderer import Renderer


class Game:
    """
    游戏主类
    
    负责初始化所有子系统，运行游戏主循环
    """
    
    def __init__(self) -> None:
        """初始化游戏"""
        self._state_manager = get_state_manager()
        self._input_handler = InputHandler()
        self._renderer: Renderer = None  # type: ignore
        self._snake: Snake = None  # type: ignore
        self._food: Food = None  # type: ignore
        self._clock = pygame.time.Clock()
        self._move_timer = 0.0
        self._current_speed = config.INITIAL_SPEED
        
        self._setup_pygame()
        self._register_input_handlers()
    
    def _setup_pygame(self) -> None:
        """初始化Pygame"""
        pygame.init()
        pygame.display.set_caption("贪吃蛇")
        self._screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
        self._renderer = Renderer(self._screen)
    
    def _register_input_handlers(self) -> None:
        """注册输入处理回调"""
        self._input_handler.register_handler(Command.START_GAME, self._on_start_game)
        self._input_handler.register_handler(Command.RESTART_GAME, self._on_restart_game)
        self._input_handler.register_handler(Command.RETURN_TO_MENU, self._on_return_to_menu)
        self._input_handler.register_handler(Command.PAUSE_GAME, self._on_pause_game)
        self._input_handler.register_handler(Command.QUIT_GAME, self._on_quit_game)
        self._input_handler.register_handler(Command.MOVE_UP, lambda: self._on_move(config.DIRECTION_UP))
        self._input_handler.register_handler(Command.MOVE_DOWN, lambda: self._on_move(config.DIRECTION_DOWN))
        self._input_handler.register_handler(Command.MOVE_LEFT, lambda: self._on_move(config.DIRECTION_LEFT))
        self._input_handler.register_handler(Command.MOVE_RIGHT, lambda: self._on_move(config.DIRECTION_RIGHT))
    
    def _on_start_game(self) -> None:
        """开始游戏回调"""
        if self._state_manager.current_state == GameState.MENU:
            self._start_new_game()
    
    def _on_restart_game(self) -> None:
        """重新开始游戏回调"""
        if self._state_manager.current_state == GameState.GAME_OVER:
            self._start_new_game()
    
    def _on_return_to_menu(self) -> None:
        """返回菜单回调"""
        if self._state_manager.current_state == GameState.GAME_OVER:
            self._state_manager.return_to_menu()
    
    def _on_pause_game(self) -> None:
        """暂停/继续游戏回调"""
        if self._state_manager.current_state in (GameState.PLAYING, GameState.PAUSED):
            self._state_manager.pause_game()
    
    def _on_quit_game(self) -> None:
        """退出游戏回调"""
        self._state_manager.quit_game()
    
    def _on_move(self, direction: tuple[int, int]) -> None:
        """
        移动方向回调
        
        Args:
            direction: 方向向量
        """
        if self._state_manager.current_state == GameState.PLAYING and self._snake:
            self._snake.set_direction(direction)
    
    def _start_new_game(self) -> None:
        """开始新游戏"""
        self._state_manager.start_game()
        self._snake = Snake()
        self._food = Food()
        self._food.respawn(self._snake.body)
        self._current_speed = config.INITIAL_SPEED
        self._move_timer = 0.0
    
    def run(self) -> None:
        """运行游戏主循环"""
        while self._state_manager.is_running:
            delta_time = self._clock.tick(config.FPS) / 1000.0
            
            self._process_input()
            self._update(delta_time)
            self._render()
        
        self._cleanup()
    
    def _process_input(self) -> None:
        """处理输入"""
        self._input_handler.process_events()
    
    def _update(self, delta_time: float) -> None:
        """
        更新游戏逻辑
        
        Args:
            delta_time: 距上一帧的时间间隔（秒）
        """
        if self._state_manager.current_state != GameState.PLAYING:
            return
        
        if not self._snake:
            return
        
        # 基于速度的蛇移动计时
        self._move_timer += delta_time
        move_interval = 1.0 / self._current_speed
        
        if self._move_timer >= move_interval:
            self._move_timer -= move_interval
            self._update_snake()
    
    def _update_snake(self) -> None:
        """更新蛇的状态"""
        if not self._snake or not self._food:
            return
        
        # 移动蛇
        self._snake.move()
        
        # 检查碰撞
        if self._snake.check_collision():
            self._state_manager.game_over()
            return
        
        # 检查是否吃到食物
        if self._food.is_eaten_by(self._snake):
            self._snake.grow()
            self._state_manager.add_score(10)
            
            # 增加速度
            self._current_speed = min(
                config.MAX_SPEED,
                self._current_speed + config.SPEED_INCREMENT
            )
            
            # 重新生成食物
            self._food.respawn(self._snake.body)
    
    def _render(self) -> None:
        """渲染画面"""
        self._renderer.render(self._snake, self._food)
    
    def _cleanup(self) -> None:
        """清理资源"""
        pygame.quit()


def main() -> None:
    """游戏入口函数"""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
