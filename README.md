# 贪吃蛇

基于 Pygame 开发的经典贪吃蛇游戏，采用模块化架构设计。

## 安装依赖

```bash
pip install -r requirements.txt
```

## 运行游戏

```bash
python main.py
```

## 操作说明

| 按键 | 功能 |
|------|------|
| 方向键 / WASD | 控制蛇移动 |
| P / ESC | 暂停/继续游戏 |
| R | 游戏结束后重新开始 |
| ENTER | 游戏结束后返回菜单 |
| ESC | 菜单/结束画面退出游戏 |

## 项目结构

```
├── main.py              # 游戏入口
├── requirements.txt     # 依赖配置
├── README.md           # 项目说明
└── snake_game/         # 游戏核心模块
    ├── config.py       # 配置常量
    ├── entities.py     # 实体管理（蛇、食物）
    ├── game.py         # 游戏主循环
    ├── input_handler.py # 输入处理
    ├── renderer.py     # 渲染层
    └── state.py        # 状态管理
```

## 架构说明

- **config.py** - 集中管理所有游戏参数，避免魔法数字
- **state.py** - 单例模式管理全局状态，自动持久化最高分
- **entities.py** - 蛇和食物独立封装，碰撞检测内聚
- **input_handler.py** - 输入与逻辑解耦，支持状态化按键映射
- **renderer.py** - 纯绘制逻辑，不依赖状态变更
- **game.py** - 协调器角色，通过回调响应输入事件
