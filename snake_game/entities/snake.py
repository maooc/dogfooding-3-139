import random
from snake_game.config.constants import (
    GRID_WIDTH, GRID_HEIGHT, GREEN, DARK_GREEN, RED,
    SNAKE_INITIAL_LENGTH, SNAKE_GROWTH_RATE,
    DIRECTION_UP, DIRECTION_DOWN, DIRECTION_LEFT, DIRECTION_RIGHT
)


class Snake:
    """贪吃蛇实体类，管理蛇的状态和行为。"""
    
    def __init__(self):
        self.reset()
    
    def reset(self):
        """重置蛇到初始状态，位于屏幕中央。"""
        center_x = GRID_WIDTH // 2
        center_y = GRID_HEIGHT // 2
        self.body = []
        for i in range(SNAKE_INITIAL_LENGTH):
            self.body.append((center_x - i, center_y))
        self.direction = DIRECTION_RIGHT
        self.grow_pending = 0
        self.alive = True
    
    def get_head(self):
        """获取蛇头位置。"""
        return self.body[0]
    
    def set_direction(self, new_direction):
        """
        设置蛇的移动方向。
        
        Args:
            new_direction: 新的方向元组，如 (0, -1) 表示向上
        """
        opposite = {
            DIRECTION_UP: DIRECTION_DOWN,
            DIRECTION_DOWN: DIRECTION_UP,
            DIRECTION_LEFT: DIRECTION_RIGHT,
            DIRECTION_RIGHT: DIRECTION_LEFT
        }
        if new_direction != opposite.get(self.direction):
            self.direction = new_direction
    
    def move(self):
        """移动蛇一个格子，处理碰撞和生长逻辑。"""
        if not self.alive:
            return
        
        head_x, head_y = self.get_head()
        dir_x, dir_y = self.direction
        new_head = (head_x + dir_x, head_y + dir_y)
        
        if self._check_collision(new_head):
            self.alive = False
            return
        
        self.body.insert(0, new_head)
        
        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.body.pop()
    
    def grow(self, amount=SNAKE_GROWTH_RATE):
        """
        设置蛇的生长计数。
        
        Args:
            amount: 生长的格子数，默认为配置的生长速率
        """
        self.grow_pending += amount
    
    def _check_collision(self, position):
        """
        检查指定位置是否发生碰撞。
        
        Args:
            position: 要检查的位置元组 (x, y)
            
        Returns:
            bool: True 表示发生碰撞，False 表示安全
        """
        x, y = position
        if x < 0 or x >= GRID_WIDTH or y < 0 or y >= GRID_HEIGHT:
            return True
        if position in self.body:
            return True
        return False
    
    def get_body_positions(self):
        """获取蛇身体的完整位置列表副本。"""
        return self.body.copy()


class Food:
    """食物实体类，管理食物的生成和位置。"""
    
    def __init__(self):
        self.position = (0, 0)
        self.color = RED
    
    def spawn(self, snake_body):
        """
        在随机位置生成食物，避开蛇身。
        
        Args:
            snake_body: 蛇身体的位置列表
            
        Returns:
            bool: True 表示成功生成，False 表示无可用位置
        """
        available_positions = []
        for x in range(GRID_WIDTH):
            for y in range(GRID_HEIGHT):
                if (x, y) not in snake_body:
                    available_positions.append((x, y))
        
        if available_positions:
            self.position = random.choice(available_positions)
            return True
        return False
    
    def get_position(self):
        """获取食物当前位置。"""
        return self.position
    
    def get_color(self):
        """获取食物的颜色。"""
        return self.color
