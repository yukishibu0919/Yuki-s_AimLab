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

    # 仮想クロスヘアの初期位置（画面中央）
    self.cx = float(settings.WIDTH // 2)
    self.cy = float(settings.HEIGHT // 2)

  def get_remaining_time(self):
    elapsed = (pygame.time.get_ticks() - self.start_ticks) / 1000
    return max(0, settings.GAME_DURATION - elapsed)

  def update_crosshair(self, mouse_rel):
    sens = settings.current_settings["sensitivity"]
    self.cx += mouse_rel[0] * sens
    self.cy += mouse_rel[1] * sens
    # 画面外に出ないように制限
    self.cx = max(0, min(settings.WIDTH, self.cx))
    self.cy = max(0, min(settings.HEIGHT, self.cy))

  def handle_event(self, event):
    if event.type == pygame.KEYDOWN and event.key == pygame.K_m:
      return "home"

    if event.type == pygame.MOUSEMOTION:
      self.update_crosshair(event.rel)

    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
      self.clicks += 1
      for i, (tx, ty) in enumerate(self.targets):
        if math.hypot(self.cx - tx, self.cy - ty) <= settings.TARGET_RADIUS:
          self.score += 100
          self.hits += 1
          self.targets.pop(i)
          self.targets.append(utils.spawn_target(self.targets, self.play_area))
          break
    return None

  def draw_crosshair(self, screen):
    x, y = int(self.cx), int(self.cy)
    style = settings.get_crosshair()
    color = (255, 255, 255)

    if style == "Cross":
      pygame.draw.line(screen, color, (x - 10, y), (x - 3, y), 2)
      pygame.draw.line(screen, color, (x + 3, y), (x + 10, y), 2)
      pygame.draw.line(screen, color, (x, y - 10), (x, y - 3), 2)
      pygame.draw.line(screen, color, (x, y + 3), (x, y + 10), 2)
    elif style == "Dot":
      pygame.draw.circle(screen, color, (x, y), 4)
    elif style == "Circle":
      pygame.draw.circle(screen, color, (x, y), 8, 2)
      pygame.draw.circle(screen, color, (x, y), 2)

  def draw(self, screen, font):
    remaining_time = self.get_remaining_time()

    # プレイエリアを描画
    pygame.draw.rect(screen, settings.AREA_BG_COLOR, self.play_area)
    pygame.draw.rect(screen, settings.BORDER_COLOR, self.play_area, 2)

    # 的を描画（設定した色を使用）
    t_color = settings.get_target_color()
    for tx, ty in self.targets:
      pygame.draw.circle(screen, t_color, (tx, ty), settings.TARGET_RADIUS)

    # UIを描画
    accuracy = utils.calc_accuracy(self.hits, self.clicks)
    ui_text = font.render(
        f"[{self.mode_name}]  Score: {self.score}   Time:"
        f" {remaining_time:.1f}s   Acc: {accuracy:.1f}%",
        True,
        settings.TEXT_COLOR,
    )
    screen.blit(ui_text, (20, 20))

    # クロスヘアを描画
    self.draw_crosshair(screen)
