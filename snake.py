import pygame
import random

# Initialize Pygame
pygame.init()

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Blockpy size
BLOCK_SIZE = 20

# Font
FONT = pygame.font.SysFont(None, 35)

# Clock
CLOCK = pygame.time.Clock()

# Snake class
class Snake:
    def __init__(self):
        self.length = 1
        self.positions = [((SCREEN_WIDTH // 2), (SCREEN_HEIGHT // 2))]
        self.direction = random.choice([UP, DOWN, LEFT, RIGHT])
        self.color = GREEN
        self.dead = False

    def get_head_position(self):
        return self.positions[0]

    def turn(self, point):
        if self.length > 1 and (point[0] * -1, point[1] * -1) == self.direction:
            return
        else:
            self.direction = point

    def move(self):
        cur = self.get_head_position()
        x, y = self.direction
        new_x = cur[0] + (x * BLOCK_SIZE)
        new_y = cur[1] + (y * BLOCK_SIZE)
        # Check if new position is outside screen bounds
        if new_x < 0 or new_x >= SCREEN_WIDTH or new_y < 0 or new_y >= SCREEN_HEIGHT:
            self.reset()
            return
        new = (new_x, new_y)
        if len(self.positions) > 2 and new in self.positions[2:]:
            self.reset()
        else:
            self.positions.insert(0, new)
            if len(self.positions) > self.length:
                self.positions.pop()

    def reset(self):
        self.length = 1
        new_pos = (random.randint(0, SCREEN_WIDTH // BLOCK_SIZE - 1) * BLOCK_SIZE,
                   random.randint(0, SCREEN_HEIGHT // BLOCK_SIZE - 1) * BLOCK_SIZE)
        self.positions = [new_pos]
        self.direction = random.choice([UP, DOWN, LEFT, RIGHT])
        self.dead = True

    def draw(self, surface):
        for p in self.positions:
            r = pygame.Rect((p[0], p[1]), (BLOCK_SIZE, BLOCK_SIZE))
            pygame.draw.rect(surface, self.color, r)
            pygame.draw.rect(surface, BLACK, r, 1)

    def handle_keys(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP or event.key == pygame.K_w:
                    self.turn(UP)
                elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                    self.turn(DOWN)
                elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    self.turn(LEFT)
                elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    self.turn(RIGHT)

# Food class
class Food:
    def __init__(self):
        self.position = (0, 0)
        self.color = RED
        self.randomize_position([])

    def randomize_position(self, snake_positions):
        while True:
            new_position = (random.randint(0, SCREEN_WIDTH // BLOCK_SIZE - 1) * BLOCK_SIZE,
                            random.randint(0, SCREEN_HEIGHT // BLOCK_SIZE - 1) * BLOCK_SIZE)
            if new_position not in snake_positions:
                self.position = new_position
                break

    def draw(self, surface):
        r = pygame.Rect((self.position[0], self.position[1]), (BLOCK_SIZE, BLOCK_SIZE))
        pygame.draw.rect(surface, self.color, r)
        pygame.draw.rect(surface, BLACK, r, 1)

# Draw text
def draw_text(surface, text, color, x, y):
    textobj = FONT.render(text, 1, color)
    textrect = textobj.get_rect()
    textrect.topleft = (x, y)
    surface.blit(textobj, textrect)

# Main function
def load_best_score():
    try:
        with open("best_score.txt", "r") as f:
            return int(f.read())
    except:
        return 0

def save_best_score(score):
    try:
        with open("best_score.txt", "w") as f:
            f.write(str(score))
    except:
        pass

def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Snake Game")

    snake = Snake()
    food = Food()
    food.randomize_position(snake.positions)

    score = 0
    best_score = load_best_score()

    while True:
        screen.fill(BLACK)

        # Draw grid
        for x in range(0, SCREEN_WIDTH, BLOCK_SIZE):
            pygame.draw.line(screen, (50, 50, 50), (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, BLOCK_SIZE):
            pygame.draw.line(screen, (50, 50, 50), (0, y), (SCREEN_WIDTH, y))

        snake.handle_keys()
        snake.move()

        if snake.dead:
            if score > best_score:
                best_score = score
                save_best_score(best_score)
            score = 0
            snake.dead = False
            food.randomize_position(snake.positions)

        if snake.get_head_position() == food.position:
            snake.length += 1
            score += 1          
            food.randomize_position(snake.positions)

        snake.draw(screen)
        food.draw(screen)

        draw_text(screen, f"Score: {score}", WHITE, 10, 10)
        draw_text(screen, f"Best Score: {best_score}", WHITE, 10, 40)

        pygame.display.update()
        CLOCK.tick(10)

if __name__ == "__main__":
    main()
