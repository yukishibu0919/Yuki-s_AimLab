import asyncio
import math
import random
import pygame

# 初期設定
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Aim Trainer")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# 色の定義
BG_COLOR = (30, 30, 40)
TARGET_COLOR = (0, 200, 255)
TEXT_COLOR = (255, 255, 255)

# ゲーム変数
TARGET_RADIUS = 30
NUM_TARGETS = 3
GAME_DURATION = 30


def spawn_target(existing_targets):
  while True:
    x = random.randint(TARGET_RADIUS + 20, WIDTH - TARGET_RADIUS - 20)
    y = random.randint(TARGET_RADIUS + 60, HEIGHT - TARGET_RADIUS - 20)
    if all(
        math.hypot(x - tx, y - ty) > TARGET_RADIUS * 2.5
        for tx, ty in existing_targets
    ):
      return (x, y)


async def main():
  score = 0
  clicks = 0
  hits = 0
  start_ticks = pygame.time.get_ticks()

  targets = []
  for _ in range(NUM_TARGETS):
    targets.append(spawn_target(targets))

  running = True
  game_over = False

  while running:
    screen.fill(BG_COLOR)

    elapsed_seconds = (pygame.time.get_ticks() - start_ticks) / 1000
    remaining_time = max(0, GAME_DURATION - elapsed_seconds)

    if remaining_time == 0:
      game_over = True

    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        running = False

      if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        if not game_over:
          clicks += 1
          mx, my = pygame.mouse.get_pos()

          for i, (tx, ty) in enumerate(targets):
            if math.hypot(mx - tx, my - ty) <= TARGET_RADIUS:
              score += 100
              hits += 1
              targets.pop(i)
              targets.append(spawn_target(targets))
              break

      if event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_over:
        score, clicks, hits = 0, 0, 0
        start_ticks = pygame.time.get_ticks()
        game_over = False

    if not game_over:
      for tx, ty in targets:
        pygame.draw.circle(screen, TARGET_COLOR, (tx, ty), TARGET_RADIUS)

      accuracy = (hits / clicks * 100) if clicks > 0 else 0.0
      ui_text = font.render(
          f"Score: {score}   Time: {remaining_time:.1f}s   Acc: {accuracy:.1f}%",
          True,
          TEXT_COLOR,
      )
      screen.blit(ui_text, (20, 20))
    else:
      accuracy = (hits / clicks * 100) if clicks > 0 else 0.0
      res_text1 = font.render(
          f"TIME UP! Final Score: {score}", True, TARGET_COLOR
      )
      res_text2 = font.render(
          f"Accuracy: {accuracy:.1f}% ({hits}/{clicks})", True, TEXT_COLOR
      )
      res_text3 = font.render("Press 'R' to Restart", True, TEXT_COLOR)

      screen.blit(res_text1, (WIDTH // 2 - res_text1.get_width() // 2, 200))
      screen.blit(res_text2, (WIDTH // 2 - res_text2.get_width() // 2, 260))
      screen.blit(res_text3, (WIDTH // 2 - res_text3.get_width() // 2, 340))

    pygame.display.flip()
    clock.tick(60)
    await asyncio.sleep(0)  # ブラウザに処理を譲るための必須行

  pygame.quit()


asyncio.run(main())
