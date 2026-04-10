"""分数管理模块，负责最高分的持久化存储和读取。"""

import os
from snake_game.config.constants import SCORE_FILE


class ScoreManager:
    """分数管理器类，管理游戏最高分的读取、更新和保存。"""
    
    def __init__(self):
        """初始化分数管理器，从文件加载历史最高分。"""
        self.high_score = 0
        self._load_high_score()
    
    def _load_high_score(self):
        """
        从本地文件加载最高分。
        
        如果文件不存在或读取失败，最高分初始化为 0。
        """
        try:
            if os.path.exists(SCORE_FILE):
                with open(SCORE_FILE, 'r') as f:
                    self.high_score = int(f.read().strip())
        except (IOError, ValueError):
            self.high_score = 0
    
    def _save_high_score(self):
        """
        将当前最高分保存到本地文件。
        
        保存失败时静默忽略错误。
        """
        try:
            with open(SCORE_FILE, 'w') as f:
                f.write(str(self.high_score))
        except IOError:
            pass
    
    def update_high_score(self, score):
        """
        更新最高分（如果新分数更高）。
        
        Args:
            score: 本局游戏的得分
            
        Returns:
            bool: True 表示刷新了最高分，False 表示未刷新
        """
        if score > self.high_score:
            self.high_score = score
            self._save_high_score()
            return True
        return False
    
    def get_high_score(self):
        """
        获取当前最高分。
        
        Returns:
            int: 历史最高分
        """
        return self.high_score
