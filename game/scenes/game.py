import math
import pygame
import settings
import utils


class GameScene:

  def __init__(self, mode_name, play_area):
    self.mode_name = mode_name
    self.play_area = play_area
    self.score = 0
    self.clicks = 0
    self.hits = 0
    self.start_ticks = pygame.time.get_ticks()
    self.targets = []
    for _ in range(settings.NUM_TARGETS):
      self.targets.append(utils.spawn_target(self.targets, self.play_area))

  def get_remaining_time(self):
    elapsed = (pygame.time.get_ticks() - self.start_ticks) / 1000
    return max(0, settings.GAME_DURATION - elapsed)

  def handle_event(self, event, mouse_pos):
    """'home' または 'gameover' を返して画面遷移を伝える"""
    if event.type == pygame.KEYDOWN and event.key == pygame.K_m:
      return "home"

    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
      self.clicks += 1
      mx, my = mouse_pos
      for i, (tx, ty) in enumerate(self.targets):
        if math.hypot(mx - tx, my - ty) <= settings.TARGET_RADIUS:
          self.score += 100
          self.hits += 1
          self.targets.pop(i)
          self.targets.append(utils.spawn_target(self.targets, self.play_area))
          break
    return None

  def draw(self, screen, font):
    remaining_time = self.get_remaining_time()

    # プレイエリアを描画
    pygame.draw.rect(screen, settings.AREA_BG_COLOR, self.play_area)
    pygame.draw.rect(screen, settings.BORDER_COLOR, self.play_area, 2)

    # 的を描画
    for tx, ty in self.targets:
      pygame.draw.circle(
          screen, settings.TARGET_COLOR, (tx, ty), settings.TARGET_RADIUS
      )

    # UIを描画
    accuracy = utils.calc_accuracy(self.hits, self.clicks)
    ui_text = font.render(
        f"[{self.mode_name}]  Score: {self.score}   Time:"
        f" {remaining_time:.1f}s   Acc: {accuracy:.1f}%",
        True,
        settings.TEXT_COLOR,
    )
    screen.blit(ui_text, (20, 20))
