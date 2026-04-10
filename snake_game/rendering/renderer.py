import pygame
from snake_game.config.constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT, GRID_SIZE,
    BLACK, WHITE, GREEN, DARK_GREEN, YELLOW, GRAY, RED
)


class Renderer:
    """渲染器类，负责所有游戏画面的绘制。"""
    
    def __init__(self, screen):
        """
        初始化渲染器。
        
        Args:
            screen: pygame 的 Surface 对象，代表游戏窗口
        """
        self.screen = screen
        self.font_large = pygame.font.Font(None, 74)
        self.font_medium = pygame.font.Font(None, 48)
        self.font_small = pygame.font.Font(None, 36)
    
    def clear(self):
        """清空屏幕，填充黑色背景。"""
        self.screen.fill(BLACK)
    
    def draw_snake(self, snake_body):
        """
        绘制蛇的身体。
        
        Args:
            snake_body: 蛇身体的位置列表，每个元素为 (x, y) 元组
        """
        for i, (x, y) in enumerate(snake_body):
            rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
            if i == 0:
                pygame.draw.rect(self.screen, GREEN, rect)
                pygame.draw.rect(self.screen, DARK_GREEN, rect, 2)
            else:
                pygame.draw.rect(self.screen, DARK_GREEN, rect)
                pygame.draw.rect(self.screen, GREEN, rect, 1)
    
    def draw_food(self, position, color):
        """
        绘制食物。
        
        Args:
            position: 食物的网格位置 (x, y)
            color: 食物的颜色
        """
        x, y = position
        center_x = x * GRID_SIZE + GRID_SIZE // 2
        center_y = y * GRID_SIZE + GRID_SIZE // 2
        radius = GRID_SIZE // 2 - 2
        pygame.draw.circle(self.screen, color, (center_x, center_y), radius)
    
    def draw_score(self, score, high_score):
        """
        绘制当前分数和最高分。
        
        Args:
            score: 当前分数
            high_score: 最高分
        """
        score_text = self.font_small.render(f"Score: {score}", True, WHITE)
        high_score_text = self.font_small.render(f"High Score: {high_score}", True, YELLOW)
        self.screen.blit(score_text, (10, 10))
        self.screen.blit(high_score_text, (SCREEN_WIDTH - high_score_text.get_width() - 10, 10))
    
    def draw_menu(self, high_score):
        """
        绘制主菜单界面。
        
        Args:
            high_score: 当前最高分
        """
        title = self.font_large.render("SNAKE GAME", True, GREEN)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(title, title_rect)
        
        start_text = self.font_medium.render("Press SPACE to Start", True, WHITE)
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(start_text, start_rect)
        
        high_score_text = self.font_small.render(f"High Score: {high_score}", True, YELLOW)
        high_score_rect = high_score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT * 2 // 3))
        self.screen.blit(high_score_text, high_score_rect)
        
        controls_text = self.font_small.render("Use Arrow Keys to Move", True, GRAY)
        controls_rect = controls_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT * 3 // 4))
        self.screen.blit(controls_text, controls_rect)
    
    def draw_game_over(self, score, high_score):
        """
        绘制游戏结束界面。
        
        Args:
            score: 最终得分
            high_score: 最高分
        """
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        game_over_text = self.font_large.render("GAME OVER", True, RED)
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        self.screen.blit(game_over_text, game_over_rect)
        
        score_text = self.font_medium.render(f"Final Score: {score}", True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(score_text, score_rect)
        
        if score >= high_score:
            new_high = self.font_small.render("NEW HIGH SCORE!", True, YELLOW)
            new_high_rect = new_high.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
            self.screen.blit(new_high, new_high_rect)
        
        restart_text = self.font_small.render("Press SPACE to Restart", True, WHITE)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT * 2 // 3))
        self.screen.blit(restart_text, restart_rect)
        
        menu_text = self.font_small.render("Press ESC for Menu", True, GRAY)
        menu_rect = menu_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT * 2 // 3 + 40))
        self.screen.blit(menu_text, menu_rect)
    
    def draw_grid(self):
        """绘制背景网格线。"""
        for x in range(0, SCREEN_WIDTH, GRID_SIZE):
            pygame.draw.line(self.screen, (30, 30, 30), (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
            pygame.draw.line(self.screen, (30, 30, 30), (0, y), (SCREEN_WIDTH, y))
    
    def update(self):
        """刷新屏幕显示。"""
        pygame.display.flip()
