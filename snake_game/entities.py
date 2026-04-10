"""
游戏实体管理模块

包含蛇、食物等游戏实体的定义和行为
"""

import random
from typing import List, Tuple, Optional
from dataclasses import dataclass

from snake_game import config


@dataclass
class Position:
    """网格位置"""
    x: int
    y: int
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Position):
            return NotImplemented
        return self.x == other.x and self.y == other.y
    
    def __hash__(self) -> int:
        return hash((self.x, self.y))
    
    def to_pixel(self) -> Tuple[int, int]:
        """转换为像素坐标"""
        return (self.x * config.CELL_SIZE, self.y * config.CELL_SIZE)


class Snake:
    """
    蛇实体类
    
    管理蛇的身体、移动方向、生长逻辑
    """
    
    def __init__(self, start_pos: Optional[Position] = None) -> None:
        """
        初始化蛇
        
        Args:
            start_pos: 蛇头初始位置，默认为屏幕中心
        """
        if start_pos is None:
            start_pos = Position(config.GRID_WIDTH // 2, config.GRID_HEIGHT // 2)
        
        # 蛇身，头部在索引0
        self._body: List[Position] = [
            start_pos,
            Position(start_pos.x - 1, start_pos.y),
            Position(start_pos.x - 2, start_pos.y)
        ]
        
        # 当前移动方向
        self._direction = config.DIRECTION_RIGHT
        # 下一帧要移动的方向（缓冲，防止一帧内多次转向）
        self._next_direction = config.DIRECTION_RIGHT
        # 是否需要生长
        self._grow_pending = False
    
    @property
    def head(self) -> Position:
        """获取蛇头位置"""
        return self._body[0]
    
    @property
    def body(self) -> List[Position]:
        """获取蛇身所有位置（包括头部）"""
        return self._body.copy()
    
    @property
    def direction(self) -> Tuple[int, int]:
        """获取当前移动方向"""
        return self._direction
    
    @property
    def length(self) -> int:
        """获取蛇的长度"""
        return len(self._body)
    
    def set_direction(self, direction: Tuple[int, int]) -> None:
        """
        设置移动方向
        
        防止180度掉头（直接撞到自己）
        
        Args:
            direction: 方向向量
        """
        # 检查是否反向
        if (direction[0] * -1, direction[1] * -1) != self._direction:
            self._next_direction = direction
    
    def move(self) -> Position:
        """
        移动蛇一步
        
        Returns:
            新的蛇头位置
        """
        self._direction = self._next_direction
        
        # 计算新头部位置
        new_head = Position(
            self.head.x + self._direction[0],
            self.head.y + self._direction[1]
        )
        
        # 插入新头部
        self._body.insert(0, new_head)
        
        # 如果没有生长需求，移除尾部
        if not self._grow_pending:
            self._body.pop()
        else:
            self._grow_pending = False
        
        return new_head
    
    def grow(self) -> None:
        """标记下一帧需要生长"""
        self._grow_pending = True
    
    def check_self_collision(self) -> bool:
        """
        检查是否撞到自己
        
        Returns:
            如果蛇头与身体任何部分重叠返回True
        """
        return self.head in self._body[1:]
    
    def check_wall_collision(self) -> bool:
        """
        检查是否撞墙
        
        Returns:
            如果蛇头超出边界返回True
        """
        return (
            self.head.x < 0 or 
            self.head.x >= config.GRID_WIDTH or
            self.head.y < 0 or 
            self.head.y >= config.GRID_HEIGHT
        )
    
    def check_collision(self) -> bool:
        """
        检查所有碰撞
        
        Returns:
            如果撞墙或撞到自己返回True
        """
        return self.check_wall_collision() or self.check_self_collision()


class Food:
    """
    食物实体类
    
    管理食物的位置生成
    """
    
    def __init__(self) -> None:
        """初始化食物，位置默认为None，需要调用respawn生成"""
        self._position: Optional[Position] = None
    
    @property
    def position(self) -> Optional[Position]:
        """获取食物位置"""
        return self._position
    
    def respawn(self, occupied_positions: List[Position]) -> Position:
        """
        在空位上重新生成食物
        
        Args:
            occupied_positions: 已被占用的位置列表（蛇身等）
        
        Returns:
            新生成的食物位置
        """
        occupied_set = set(occupied_positions)
        all_positions = {
            Position(x, y) 
            for x in range(config.GRID_WIDTH) 
            for y in range(config.GRID_HEIGHT)
        }
        available = list(all_positions - occupied_set)
        
        if available:
            self._position = random.choice(available)
        else:
            # 没有空位了（胜利条件）
            self._position = Position(0, 0)
        
        return self._position
    
    def is_eaten_by(self, snake: Snake) -> bool:
        """
        检查是否被蛇吃掉
        
        Args:
            snake: 蛇对象
        
        Returns:
            如果蛇头与食物位置重合返回True
        """
        return self._position is not None and snake.head == self._position
