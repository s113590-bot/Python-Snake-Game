# draw.py
import time
import random
from turtle import Screen, Turtle

# ---------------- 遊戲參數 ----------------
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
SCREEN_COLOR = "black"
SCREEN_TITLE = "貪食蛇"
MOVE_DISTANCE = 20
ALIGNMENT_FACTOR = 20

# ---------------- 建立螢幕 ----------------
snake_screen = Screen()
snake_screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
snake_screen.bgcolor(SCREEN_COLOR)
snake_screen.title(SCREEN_TITLE)
snake_screen.tracer(0)

# ---------------- 輸入遊戲難度 ----------------
level = None
while level is None:
    inp = snake_screen.textinput(title="貪食蛇-遊戲難度",
                                 prompt="請選擇遊戲難度：1(簡單) ~ 9(困難)")
    if inp is None:
        inp = "5"  # 預設難度
    try:
        level = int(inp)
        if not (1 <= level <= 9):
            level = None
    except ValueError:
        level = None
time_delay = (10 - level) * 0.05

# ---------------- 蛇 ----------------
START_POSITION = [(0, 0), (-20, 0), (-40, 0)]

class Snake:
    def __init__(self):
        self.snake_body = []
        self.move_angle_list = []
        self.create_snake()
        self.head = self.snake_body[0]

    def create_snake(self):
        for pos in START_POSITION:
            self.add_snake_body(pos)

    def add_snake_body(self, position):
        body_seg = Turtle("square")
        body_seg.color("green")
        body_seg.penup()
        body_seg.goto(position)
        self.snake_body.append(body_seg)

    def move(self):
        # 轉彎
        while self.move_angle_list:
            next_move_angle = self.move_angle_list.pop(0)
            if next_move_angle != self.head.heading() and \
               next_move_angle != (self.head.heading() + 180) % 360:
                self.head.setheading(next_move_angle)
                break
        # 移動身體
        for i in range(len(self.snake_body)-1, 0, -1):
            x = self.snake_body[i-1].xcor()
            y = self.snake_body[i-1].ycor()
            self.snake_body[i].goto(x, y)
        self.head.forward(MOVE_DISTANCE)

    # 控制方向
    def move_up(self): self.move_angle_list.append(90)
    def move_down(self): self.move_angle_list.append(270)
    def turn_right(self): self.move_angle_list.append(0)
    def turn_left(self): self.move_angle_list.append(180)

    # 碰撞檢查
    def is_collision_with_food(self, food):
        return self.head.distance(food) < 15

    def extend_snake(self):
        self.add_snake_body(self.snake_body[-1].position())

    def is_collision_with_wall(self, width, height):
        x, y = self.head.xcor(), self.head.ycor()
        return x > width/2-20 or x < -width/2+20 or y > height/2-20 or y < -height/2+20

    def is_collision_with_body(self):
        for seg in self.snake_body[1:]:
            if self.head.distance(seg) < 10:
                return True
        return False

# ---------------- 食物 ----------------
class Food(Turtle):
    def __init__(self, width, height):
        super().__init__()
        self.shape("circle")
        self.color("gold")
        self.penup()
        self.speed("fastest")
        self.screen_width = width
        self.screen_height = height
        self.random_food()

    def random_food(self):
        rand_x = random.randint(-(self.screen_width//2 - 40), self.screen_width//2 - 40)
        rand_x = ALIGNMENT_FACTOR * round(rand_x / ALIGNMENT_FACTOR)
        rand_y = random.randint(-(self.screen_height//2 - 40), self.screen_height//2 - 40)
        rand_y = ALIGNMENT_FACTOR * round(rand_y / ALIGNMENT_FACTOR)
        self.goto(rand_x, rand_y)

# ---------------- 計分板 ----------------
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.hideturtle()
        self.penup()
        self.color("white")
        self.speed("fastest")
        self.goto(0, 265)
        self.write(f"score: {self.score}", align="center", font=("Arial", 20, "normal"))

    def get_score(self):
        self.score += 1
        self.clear()
        self.write(f"score: {self.score}", align="center", font=("Arial", 20, "normal"))

    def game_over(self):
        self.goto(0,0)
        self.write("GAME OVER", align="center", font=("Arial", 40, "normal"))

# ---------------- 建立物件 ----------------
snake = Snake()
food = Food(SCREEN_WIDTH, SCREEN_HEIGHT)
scoreboard = Scoreboard()

# ---------------- 按鍵設定 ----------------
snake_screen.listen()
snake_screen.onkeypress(snake.move_up, "Up")
snake_screen.onkeypress(snake.move_down, "Down")
snake_screen.onkeypress(snake.turn_left, "Left")
snake_screen.onkeypress(snake.turn_right, "Right")

# ---------------- 遊戲主迴圈 ----------------
is_game_on = True
while is_game_on:
    snake_screen.update()
    time.sleep(time_delay)
    snake.move()

    # 吃到食物
    if snake.is_collision_with_food(food):
        food.random_food()
        snake.extend_snake()
        scoreboard.get_score()

    # 撞牆或撞自己
    if snake.is_collision_with_wall(SCREEN_WIDTH, SCREEN_HEIGHT) or \
       snake.is_collision_with_body():
        is_game_on = False
        scoreboard.game_over()

snake_screen.exitonclick()