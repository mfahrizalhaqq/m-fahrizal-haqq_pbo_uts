import pygame
import random

pygame.init()


WIDTH, HEIGHT = 600, 400
BLOCK_SIZE = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game Warna-warni Beda")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)


HEAD_COLOR = (0, 255, 0)  # kepala ular tetap hijau terang
BODY_COLORS = [(0,200,0), (255,0,0), (255,255,0), (0,0,255)]  # hijau, merah, kuning, biru
FOOD_COLOR = (255, 0, 0)
TEXT_COLOR = (255, 255, 255)
GAME_OVER_COLOR = (255, 0, 0)
RETRY_COLOR = (0, 255, 0)
BG_COLOR = (0, 0, 0)


class GameObject:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Food(GameObject):
    def __init__(self, snake_body):
        while True:
            x = random.randrange(0, WIDTH, BLOCK_SIZE)
            y = random.randrange(0, HEIGHT, BLOCK_SIZE)
            if (x, y) not in snake_body:
                break
        super().__init__(x, y)

    def draw(self):
        pygame.draw.circle(screen, FOOD_COLOR, (self.x + BLOCK_SIZE//2, self.y + BLOCK_SIZE//2), BLOCK_SIZE//2)


class Snake(GameObject):
    def __init__(self):
        super().__init__(WIDTH//2, HEIGHT//2)
        self.body = [(self.x, self.y)]
        self.dx = BLOCK_SIZE
        self.dy = 0
        self.grow_flag = False

    def move(self):
        self.x += self.dx
        self.y += self.dy
        self.body.append((self.x, self.y))
        if not self.grow_flag:
            self.body.pop(0)
        else:
            self.grow_flag = False

    def grow(self):
        self.grow_flag = True

    def draw(self):
        for i, segment in enumerate(self.body):
            if i == len(self.body)-1:
                color = HEAD_COLOR
            else:
                color = BODY_COLORS[i % len(BODY_COLORS)]  # loop warna
            pygame.draw.rect(screen, color, (*segment, BLOCK_SIZE, BLOCK_SIZE))

    def check_collision(self):
        if self.x < 0 or self.x >= WIDTH or self.y < 0 or self.y >= HEIGHT:
            return True
        if (self.x, self.y) in self.body[:-1]:
            return True
        return False

class Game:
    def __init__(self):
        self.reset()

    def reset(self):
        self.snake = Snake()
        self.food = Food(self.snake.body)
        self.score = 0
        self.running = True
        self.game_over_state = False

    def draw_score(self):
        text = font.render(f"Score: {self.score}", True, TEXT_COLOR)
        screen.blit(text, (10, 10))

    def draw_game_over(self):
        screen.fill(BG_COLOR)
        text = font.render("GAME OVER", True, GAME_OVER_COLOR)
        score_text = font.render(f"Score: {self.score}", True, TEXT_COLOR)
        retry_text = font.render("Press A to Play Again", True, RETRY_COLOR)

        screen.blit(text, (WIDTH//2 - 80, HEIGHT//2 - 40))
        screen.blit(score_text, (WIDTH//2 - 70, HEIGHT//2))
        screen.blit(retry_text, (WIDTH//2 - 120, HEIGHT//2 + 40))
        pygame.display.update()

    def run(self):
        while self.running:
            if self.game_over_state:
                self.draw_game_over()
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.running = False
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_a:
                            self.reset()
                        if event.key == pygame.K_ESCAPE:
                            self.running = False
                continue

            screen.fill(BG_COLOR)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP and self.snake.dy == 0:
                        self.snake.dx = 0
                        self.snake.dy = -BLOCK_SIZE
                    elif event.key == pygame.K_DOWN and self.snake.dy == 0:
                        self.snake.dx = 0
                        self.snake.dy = BLOCK_SIZE
                    elif event.key == pygame.K_LEFT and self.snake.dx == 0:
                        self.snake.dx = -BLOCK_SIZE
                        self.snake.dy = 0
                    elif event.key == pygame.K_RIGHT and self.snake.dx == 0:
                        self.snake.dx = BLOCK_SIZE
                        self.snake.dy = 0

            self.snake.move()

            if self.snake.x == self.food.x and self.snake.y == self.food.y:
                self.snake.grow()
                self.food = Food(self.snake.body)
                self.score += 1

            if self.snake.check_collision():
                self.game_over_state = True

            self.snake.draw()
            self.food.draw()
            self.draw_score()
            pygame.display.update()
            clock.tick(10 + self.score//5)


if __name__ == "__main__":
    game = Game()
    game.run()
    pygame.quit()