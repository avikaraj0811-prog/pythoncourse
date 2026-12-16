import pygame
import random
import sys
import os
import array

pygame.mixer.pre_init(44100, -16, 1, 512)
pygame.init()
WIDTH, HEIGHT = 800, 400
WHITE, NIGHT_BG = (255, 255, 255), (32, 33, 36)
GRAY, LIGHT_GRAY = (83, 83, 83), (210, 210, 210)
GREEN, BRIGHT_GREEN = (34, 139, 34), (72, 199, 116)
DARK_RED, BRIGHT_RED = (180, 40, 40), (240, 80, 80)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Chrome Dino Runner")
clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 24, bold=True)
GROUND_Y = 320

HIGHSCORE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "highscore.txt")

def load_high_score():
    if os.path.exists(HIGHSCORE_FILE):
        try:
            with open(HIGHSCORE_FILE, "r") as f:
                return int(f.read().strip())
        except ValueError:
            return 0
    return 0

def save_high_score(new_high):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(int(new_high)))

def make_8bit_sound(notes, volume=0.25):
    sample_rate = 44100
    buf = array.array("h")
    for f_start, f_end, dur in notes:
        n_samples = int(sample_rate * dur)
        phase = 0.0
        for i in range(n_samples):
            t = i / max(1, n_samples - 1)
            freq = f_start + (f_end - f_start) * t
            phase += freq / sample_rate
            env = 1.0 - (t * 0.4)
            val = 1.0 if (phase % 1.0) < 0.5 else -1.0
            buf.append(int(val * 32767 * volume * env))
    return pygame.mixer.Sound(buffer=buf)

SFX_JUMP = make_8bit_sound([(400, 750, 0.11)])
SFX_POINT = make_8bit_sound([(988, 988, 0.07), (1319, 1319, 0.16)])
SFX_OVER = make_8bit_sound([(260, 180, 0.12), (180, 95, 0.25)])

def lerp_color(c1, c2, t):
    return tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))

def make_sprite(art, color, scale=4):
    surf = pygame.Surface((len(art[0]) * scale, len(art) * scale), pygame.SRCALPHA)
    for y, row in enumerate(art):
        for x, ch in enumerate(row):
            if ch == "#":
                pygame.draw.rect(surf, color, (x * scale, y * scale, scale, scale))
    return surf

DINO_1 = ["......######", ".....##.####", ".....#######", ".....####...", "#...######..", "##.#######..", "##########..", ".########...", "..######....", "...#..#.....", "...#..##...."]
DINO_2 = ["......######", ".....##.####", ".....#######", ".....####...", "#...######..", "##.#######..", "##########..", ".########...", "..######....", "...##.#.....", "......#....."]
DINO_D = ["............######", "...........##.####", "#.........########", "##.......######...", "###############...", ".#############....", "...##....##......."]
CACTUS = ["....##....", "....##..#.", ".#..##..#.", ".#..##..#.", ".#####..#.", "....#####.", "....##....", "....##....", "....##....", "....##...."]
BIRD_1 = ["....###.....", ".....###....", "..########..", "###########.", "....###....."]
BIRD_2 = ["............", "............", "..########..", "###########.", ".....###....", "....###....."]
CLOUD  = ["......#####.......", "....#########.....", "..#############...", ".################.", "##################"]

SPRITES = {
    "day": {
        "run": [make_sprite(DINO_1, GRAY, 4), make_sprite(DINO_2, GRAY, 4)],
        "duck": make_sprite(DINO_D, GRAY, 4),
        "cactus": make_sprite(CACTUS, GREEN, 5),
        "bird": [make_sprite(BIRD_1, DARK_RED, 4), make_sprite(BIRD_2, DARK_RED, 4)],
        "cloud": make_sprite(CLOUD, LIGHT_GRAY, 4),
    },
    "night": {
        "run": [make_sprite(DINO_1, LIGHT_GRAY, 4), make_sprite(DINO_2, LIGHT_GRAY, 4)],
        "duck": make_sprite(DINO_D, LIGHT_GRAY, 4),
        "cactus": make_sprite(CACTUS, BRIGHT_GREEN, 5),
        "bird": [make_sprite(BIRD_1, BRIGHT_RED, 4), make_sprite(BIRD_2, BRIGHT_RED, 4)],
        "cloud": make_sprite(CLOUD, (60, 64, 67), 4),
    }
}

class Dino:
    def __init__(self):
        self.x, self.vel_y, self.is_jumping, self.is_ducking = 80, 0, False, False
        self.anim_i, self.anim_t = 0, 0
        self.rect = SPRITES["day"]["run"][0].get_rect(bottomleft=(self.x, GROUND_Y))

    def jump(self):
        if not self.is_jumping:
            self.vel_y, self.is_jumping, self.is_ducking = -15, True, False
            SFX_JUMP.play()

    def duck(self, state):
        if not self.is_jumping:
            self.is_ducking = state

    def update(self):
        if self.is_jumping:
            self.rect.y += self.vel_y
            self.vel_y += 0.8
            if self.rect.bottom >= GROUND_Y:
                self.rect.bottom, self.is_jumping, self.vel_y = GROUND_Y, False, 0

        if self.is_ducking:
            self.rect = SPRITES["day"]["duck"].get_rect(bottomleft=(self.x, GROUND_Y))
        elif not self.is_jumping:
            self.anim_t += 1
            if self.anim_t >= 6:
                self.anim_i, self.anim_t = (self.anim_i + 1) % 2, 0
            self.rect = SPRITES["day"]["run"][self.anim_i].get_rect(bottomleft=(self.x, GROUND_Y))

    def draw(self, surf, theme):
        img = SPRITES[theme]["duck"] if self.is_ducking else (SPRITES[theme]["run"][0] if self.is_jumping else SPRITES[theme]["run"][self.anim_i])
        surf.blit(img, self.rect)

class Obstacle:
    def __init__(self, speed):
        self.speed = speed
        self.type = random.choice(["cactus", "bird"])
        self.anim_i, self.anim_t = 0, 0
        if self.type == "cactus":
            self.h = random.choice([45, 55, 65])
            self.rect = pygame.Rect(WIDTH + random.randint(50, 150), GROUND_Y - self.h, 45, self.h)
        else:
            self.rect = SPRITES["day"]["bird"][0].get_rect(bottomleft=(WIDTH + random.randint(50, 150), GROUND_Y - random.choice([30, 65])))

    def update(self):
        self.rect.x -= self.speed
        if self.type == "bird":
            self.anim_t += 1
            if self.anim_t >= 10:
                self.anim_i, self.anim_t = (self.anim_i + 1) % 2, 0

    def draw(self, surf, theme):
        img = pygame.transform.scale(SPRITES[theme]["cactus"], (45, self.h)) if self.type == "cactus" else SPRITES[theme]["bird"][self.anim_i]
        surf.blit(img, self.rect)

def main():
    dino = Dino()
    clouds = [[random.randint(100, 750), random.randint(40, 150), random.uniform(1.0, 2.0)] for _ in range(3)]
    pebbles = [[random.randint(0, WIDTH), random.randint(GROUND_Y + 6, GROUND_Y + 28), random.choice([3, 6, 10])] for _ in range(35)]
    stars = [[random.randint(0, WIDTH), random.randint(25, 190), random.choice([2, 3])] for _ in range(18)]
    obstacles = []
    score, high_score, last_milestone = 0, load_high_score(), 0
    speed, spawn_t, game_over, new_record, night = 7, 0, False, False, 0.0

    while True:
        target_night = 1.0 if (int(score) // 500) % 2 == 1 else 0.0
        night = min(1.0, night + 0.02) if night < target_night else max(0.0, night - 0.02)
        theme = "night" if night >= 0.5 else "day"
        bg, fg = lerp_color(WHITE, NIGHT_BG, night), lerp_color(GRAY, LIGHT_GRAY, night)
        screen.fill(bg)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if not game_over:
                    if event.key in (pygame.K_SPACE, pygame.K_UP): dino.jump()
                    if event.key == pygame.K_DOWN: dino.duck(True)
                elif event.key == pygame.K_r:
                    return main()
            if event.type == pygame.KEYUP and event.key == pygame.K_DOWN:
                dino.duck(False)

        if not game_over:
            for s in stars: s[0] = s[0] - 0.5 if s[0] > 0 else WIDTH + 20
            for c in clouds:
                c[0] -= c[2]
                if c[0] < -80: c[0], c[1] = WIDTH + 50, random.randint(40, 150)
            for p in pebbles:
                p[0] -= speed
                if p[0] + p[2] < 0: p[0] = WIDTH + random.randint(5, 40)

            dino.update()
            spawn_t += 1
            if spawn_t > random.randint(55, 110):
                obstacles.append(Obstacle(speed))
                spawn_t = 0

            for obs in obstacles[:]:
                obs.update()
                if obs.rect.right < 0: obstacles.remove(obs)
                if dino.rect.inflate(-8, -6).colliderect(obs.rect.inflate(-8, -6)):
                    game_over = True
                    SFX_OVER.play()
                    if int(score) > high_score:
                        high_score = int(score)
                        save_high_score(high_score)
                        new_record = True

            score += 0.2
            if int(score) > high_score: high_score = int(score)
            milestone = int(score) // 100
            if milestone > last_milestone:
                last_milestone = milestone
                speed += 0.35
                SFX_POINT.play()

        if night > 0.2:
            b = int(220 * night)
            for sx, sy, ss in stars: pygame.draw.rect(screen, (b, b, b), (int(sx), int(sy), ss, ss))
        for cx, cy, _ in clouds: screen.blit(SPRITES[theme]["cloud"], (int(cx), int(cy)))
        pygame.draw.line(screen, fg, (0, GROUND_Y), (WIDTH, GROUND_Y), 2)
        for px, py, pw in pebbles: pygame.draw.line(screen, fg, (px, py), (px + pw, py), 2)

        dino.draw(screen, theme)
        for obs in obstacles: obs.draw(screen, theme)
        score_surface = font.render(f"HI {high_score:05d}   {int(score):05d}", True, fg)
        screen.blit(score_surface, (WIDTH - score_surface.get_width() - 25, 20))

        if game_over:
            msg = "NEW HIGH SCORE! Press 'R' to Restart" if new_record else "GAME OVER! Press 'R' to Restart"
            over_surface = font.render(msg, True, fg)
            screen.blit(over_surface, (WIDTH // 2 - over_surface.get_width() // 2, HEIGHT // 2 - 20))

        pygame.display.flip()
        clock.tick(60)

main()
