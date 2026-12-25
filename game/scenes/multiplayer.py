import math
import network
import pygame
import settings
import utils

btn_host = pygame.Rect(settings.WIDTH // 2 - 150, 220, 300, 60)
btn_join = pygame.Rect(settings.WIDTH // 2 - 150, 300, 300, 60)
btn_back = pygame.Rect(settings.WIDTH // 2 - 100, 460, 200, 50)


class MultiplayerScene:

  def __init__(self):
    self.net = network.P2PNetwork()
    self.phase = "select"  # "select", "host_wait", "join_input", "playing", "gameover"
    self.ip_input = ""
    self.my_ip = network.get_local_ip()

    # ゲーム変数
    self.play_area = settings.WINDOW_AREA
    self.score = 0
    self.clicks = 0
    self.hits = 0
    self.start_ticks = 0
    self.targets = []
    self.cx = float(settings.WIDTH // 2)
    self.cy = float(settings.HEIGHT // 2)

  def start_match(self):
    self.score = 0
    self.clicks = 0
    self.hits = 0
    self.net.opponent_score = 0
    self.start_ticks = pygame.time.get_ticks()
    self.targets = []
    for _ in range(settings.NUM_TARGETS):
      self.targets.append(utils.spawn_target(self.targets, self.play_area))
    self.phase = "playing"

  def handle_event(self, event, mouse_pos):
    # Mキーでいつでもホームへ戻る（通信は切断）
    if event.type == pygame.KEYDOWN and event.key == pygame.K_m:
      if self.phase != "join_input":
        self.net.close()
        return "home"

    # 1. ホスト／ゲスト選択画面
    if self.phase == "select":
      if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        if btn_host.collidepoint(mouse_pos):
          self.net.start_host()
          self.phase = "host_wait"
        elif btn_join.collidepoint(mouse_pos):
          self.phase = "join_input"
        elif btn_back.collidepoint(mouse_pos):
          self.net.close()
          return "home"

    # 2. ゲストのIPアドレス入力画面
    elif self.phase == "join_input":
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_RETURN and self.ip_input:
          self.net.join_game(self.ip_input)
          self.phase = "host_wait"
        elif event.key == pygame.K_BACKSPACE:
          self.ip_input = self.ip_input[:-1]
        elif event.key == pygame.K_ESCAPE:
          self.phase = "select"
        elif event.unicode in "0123456789.":
          self.ip_input += event.unicode

    # 3. 対戦中
    elif self.phase == "playing":
      if event.type == pygame.MOUSEMOTION:
        sens = settings.current_settings["sensitivity"]
        self.cx = max(0, min(settings.WIDTH, self.cx + event.rel[0] * sens))
        self.cy = max(0, min(settings.HEIGHT, self.cy + event.rel[1] * sens))

      if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        self.clicks += 1
        for i, (tx, ty) in enumerate(self.targets):
          if math.hypot(self.cx - tx, self.cy - ty) <= settings.TARGET_RADIUS:
            self.score += 100
            self.hits += 1
            self.net.send_score(self.score)  # スコアを即座に相手へ送信
            self.targets.pop(i)
            self.targets.append(
                utils.spawn_target(self.targets, self.play_area)
            )
            break

    # 4. 結果画面
    elif self.phase == "gameover":
      if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
        self.start_match()

    return None

  def draw(self, screen, font, title_font, mouse_pos):
    t_color = settings.get_target_color()
    cx = settings.WIDTH // 2

    # 接続できたら自動で対戦開始！
    if self.phase == "host_wait" and self.net.connected:
      self.start_match()

    if self.phase == "select":
      title = title_font.render("LOCAL 1v1 (Wi-Fi)", True, t_color)
      screen.blit(title, (cx - title.get_width() // 2, 110))

      for rect, label in [
          (btn_host, "Host Game"),
          (btn_join, "Join Game"),
          (btn_back, "Back"),
      ]:
        color = (
            settings.BUTTON_HOVER
            if rect.collidepoint(mouse_pos)
            else settings.BUTTON_COLOR
        )
        pygame.draw.rect(screen, color, rect, border_radius=10)
        pygame.draw.rect(screen, t_color, rect, 2, border_radius=10)
        surf = font.render(label, True, settings.TEXT_COLOR)
        screen.blit(
            surf,
            (
                rect.centerx - surf.get_width() // 2,
                rect.centery - surf.get_height() // 2,
            ),
        )

    elif self.phase == "host_wait":
      msg = title_font.render("WAITING...", True, t_color)
      ip_txt = font.render(f"Your IP: {self.my_ip}", True, settings.TEXT_COLOR)
      sub = font.render(self.net.status_msg, True, settings.SUB_TEXT_COLOR)
      hint = font.render("Press 'M' to Cancel", True, settings.SUB_TEXT_COLOR)
      screen.blit(msg, (cx - msg.get_width() // 2, 180))
      screen.blit(ip_txt, (cx - ip_txt.get_width() // 2, 270))
      screen.blit(sub, (cx - sub.get_width() // 2, 330))
      screen.blit(hint, (cx - hint.get_width() // 2, 420))

    elif self.phase == "join_input":
      msg = title_font.render("ENTER HOST IP", True, t_color)
      box = pygame.Rect(cx - 180, 260, 360, 55)
      pygame.draw.rect(screen, settings.AREA_BG_COLOR, box, border_radius=8)
      pygame.draw.rect(screen, t_color, box, 2, border_radius=8)
      txt = font.render(self.ip_input + "_", True, settings.TEXT_COLOR)
      hint = font.render(
          "Press Enter to Connect / ESC to Back", True, settings.SUB_TEXT_COLOR
      )
      screen.blit(msg, (cx - msg.get_width() // 2, 170))
      screen.blit(
          txt,
          (
              box.centerx - txt.get_width() // 2,
              box.centery - txt.get_height() // 2,
          ),
      )
      screen.blit(hint, (cx - hint.get_width() // 2, 350))

    elif self.phase == "playing":
      elapsed = (pygame.time.get_ticks() - self.start_ticks) / 1000
      remaining = max(0, settings.GAME_DURATION - elapsed)
      if remaining == 0:
        self.phase = "gameover"

      # エリアと的
      pygame.draw.rect(screen, settings.AREA_BG_COLOR, self.play_area)
      pygame.draw.rect(screen, settings.BORDER_COLOR, self.play_area, 2)
      for tx, ty in self.targets:
        pygame.draw.circle(screen, t_color, (tx, ty), settings.TARGET_RADIUS)

      # 上部に自分と相手のスコアを表示
      ui = font.render(
          f"YOU: {self.score}   vs   ENEMY: {self.net.opponent_score}   |"
          f"   Time: {remaining:.1f}s",
          True,
          settings.TEXT_COLOR,
      )
      screen.blit(ui, (cx - ui.get_width() // 2, 20))

      # クロスヘア
      x, y = int(self.cx), int(self.cy)
      pygame.draw.circle(screen, (255, 255, 255), (x, y), 4)

    elif self.phase == "gameover":
      if self.score > self.net.opponent_score:
        res_str, col = "YOU WIN!", (70, 255, 120)
      elif self.score < self.net.opponent_score:
        res_str, col = "YOU LOSE...", (255, 70, 70)
      else:
        res_str, col = "DRAW!", (255, 230, 50)

      r1 = title_font.render(res_str, True, col)
      r2 = font.render(
          f"YOU: {self.score}   -   ENEMY: {self.net.opponent_score}",
          True,
          settings.TEXT_COLOR,
      )
      r3 = font.render(
          "Press 'R' to Rematch  /  'M' to Menu", True, settings.SUB_TEXT_COLOR
      )
      screen.blit(r1, (cx - r1.get_width() // 2, 180))
      screen.blit(r2, (cx - r2.get_width() // 2, 270))
      screen.blit(r3, (cx - r3.get_width() // 2, 360))
