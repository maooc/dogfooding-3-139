import pygame
from config import UP, DOWN, LEFT, RIGHT


class InputHandler:
    """Handle and centralize all user input events from pygame."""

    def __init__(self):
        self.quit_requested = False
        self.start_requested = False
        self.restart_requested = False
        self.direction_change = None

    def process_events(self):
        """Process pygame event queue and update input state flags.

        Should be called once per game loop iteration.
        """
        self.quit_requested = False
        self.start_requested = False
        self.restart_requested = False
        self.direction_change = None

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit_requested = True
            elif event.type == pygame.KEYDOWN:
                self._process_keydown(event.key)

    def _process_keydown(self, key):
        """Process individual key press events.

        Args:
            key: pygame key constant
        """
        if key == pygame.K_ESCAPE:
            self.quit_requested = True
        elif key == pygame.K_SPACE or key == pygame.K_RETURN:
            self.start_requested = True
            self.restart_requested = True
        elif key == pygame.K_UP or key == pygame.K_w:
            self.direction_change = UP
        elif key == pygame.K_DOWN or key == pygame.K_s:
            self.direction_change = DOWN
        elif key == pygame.K_LEFT or key == pygame.K_a:
            self.direction_change = LEFT
        elif key == pygame.K_RIGHT or key == pygame.K_d:
            self.direction_change = RIGHT

    def should_quit(self):
        """Check if user requested to quit the game.

        Returns:
            True if quit requested, False otherwise
        """
        return self.quit_requested

    def should_start(self):
        """Check if user requested to start game.

        Returns:
            True if start requested, False otherwise
        """
        return self.start_requested

    def should_restart(self):
        """Check if user requested to restart game.

        Returns:
            True if restart requested, False otherwise
        """
        return self.restart_requested

    def get_direction_change(self):
        """Get latest direction change input.

        Returns:
            Direction tuple if change requested, None otherwise
        """
        return self.direction_change
