"""贪吃蛇游戏入口模块。"""

from snake_game.core.game import Game


def main():
    """游戏主入口函数，创建并启动游戏实例。"""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
