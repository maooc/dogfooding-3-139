# Snake Game

一个使用 Pygame 开发的经典贪吃蛇游戏。

## 环境要求

- Python 3.8+
- Pygame 2.0+

## 安装依赖

```bash
pip install -r requirements.txt
```

## 启动游戏

```bash
python main.py
```

## 操作说明

| 按键 | 功能 |
|------|------|
| ↑ ↓ ← → | 控制蛇的移动方向 |
| 空格键 | 开始游戏 / 重新开始 |
| ESC | 返回主菜单 |
| Q | 退出游戏 |

## 游戏规则

- 控制蛇吃掉红色食物来增长身体并获得分数
- 每吃一个食物得 10 分
- 撞到墙壁或自己的身体则游戏结束
- 最高分会自动保存到本地文件

## 项目结构

```
snake_game/
├── config/          # 配置常量
├── entities/        # 游戏实体（蛇、食物）
├── rendering/       # 渲染层
├── input/           # 输入处理
└── core/            # 游戏核心逻辑
```
