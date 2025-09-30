from kivy.app import App
from kivy.clock import Clock
from kivy.uix.widget import Widget
from kivy.graphics import Rectangle, Color
from random import randint

GRID_SIZE = 20
SPEED = 0.2

class SnakeGame(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.snake = [[5, 5]]
        self.food = [10, 10]
        self.direction = (1, 0)
        Clock.schedule_interval(self.update, SPEED)

    def on_touch_move(self, touch):
        # Swipe controls
        if abs(touch.dx) > abs(touch.dy):
            self.direction = (1, 0) if touch.dx > 0 else (-1, 0)
        else:
            self.direction = (0, 1) if touch.dy > 0 else (0, -1)

    def update(self, dt):
        head = [self.snake[0][0] + self.direction[0],
                self.snake[0][1] + self.direction[1]]

        # Game over check
        if head in self.snake or head[0] < 0 or head[1] < 0 or \
           head[0] >= self.width // GRID_SIZE or head[1] >= self.height // GRID_SIZE:
            self.snake = [[5, 5]]
            self.food = [10, 10]
            self.direction = (1, 0)
            return

        self.snake.insert(0, head)

        # Eat food
        if head == self.food:
            self.food = [randint(0, self.width // GRID_SIZE - 1),
                         randint(0, self.height // GRID_SIZE - 1)]
        else:
            self.snake.pop()

        self.draw()

    def draw(self):
        self.canvas.clear()
        with self.canvas:
            # Draw snake
            Color(0, 1, 0)
            for x, y in self.snake:
                Rectangle(pos=(x * GRID_SIZE, y * GRID_SIZE),
                          size=(GRID_SIZE, GRID_SIZE))
            # Draw food
            Color(1, 0, 0)
            Rectangle(pos=(self.food[0] * GRID_SIZE, self.food[1] * GRID_SIZE),
                      size=(GRID_SIZE, GRID_SIZE))

class SnakeApp(App):
    def build(self):
        return SnakeGame()

if __name__ == '__main__':
    SnakeApp().run()