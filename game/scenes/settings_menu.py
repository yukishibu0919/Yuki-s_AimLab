import pygame
import settings

# ボタン配置
btn_sens_minus = pygame.Rect(420, 180, 50, 45)
btn_sens_plus = pygame.Rect(580, 180, 50, 45)

btn_target_color = pygame.Rect(420, 250, 210, 45)
btn_bg_color = pygame.Rect(420, 320, 210, 45)
btn_crosshair = pygame.Rect(420, 390, 210, 45)

btn_back = pygame.Rect(settings.WIDTH // 2 - 100, 480, 200, 55)


def handle_event(event, mouse_pos):
  if event.type == pygame.KEYDOWN and event.key == pygame.K_m:
    return "home"

  if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
    cs = settings.current_settings

    # 感度調整（0.2 〜 2.5）
    if btn_sens_minus.collidepoint(mouse_pos):
      cs["sensitivity"] = max(0.2, round(cs["sensitivity"] - 0.1, 1))
    elif btn_sens_plus.collidepoint(mouse_pos):
      cs["sensitivity"] = min(2.5, round(cs["sensitivity"] + 0.1, 1))

    # 的の色
    elif btn_target_color.collidepoint(mouse_pos):
      cs["target_color_idx"] = (cs["target_color_idx"] + 1) % len(
          settings.TARGET_COLORS
      )

    # 背景の色
    elif btn_bg_color.collidepoint(mouse_pos):
      cs["bg_color_idx"] = (cs["bg_color_idx"] + 1) % len(settings.BG_COLORS)

    # クロスヘア
    elif btn_crosshair.collidepoint(mouse_pos):
      cs["crosshair_idx"] = (cs["crosshair_idx"] + 1) % len(settings.CROSSHAIRS)

    # ホームへ戻る
    elif btn_back.collidepoint(mouse_pos):
      return "home"

  return None


def draw_button(screen, font, rect, text, mouse_pos, accent_color=None):
  color = (
      settings.BUTTON_HOVER
      if rect.collidepoint(mouse_pos)
      else settings.BUTTON_COLOR
  )
  border = accent_color if accent_color else settings.get_target_color()
  pygame.draw.rect(screen, color, rect, border_radius=8)
  pygame.draw.rect(screen, border, rect, 2, border_radius=8)
  surf = font.render(text, True, settings.TEXT_COLOR)
  screen.blit(
      surf,
      (rect.centerx - surf.get_width() // 2, rect.centery - surf.get_height() // 2),
  )


def draw(screen, font, title_font, mouse_pos):
  cs = settings.current_settings
  cx = settings.WIDTH // 2

  # タイトル
  title_surf = title_font.render(
      "SETTINGS", True, settings.get_target_color()
  )
  screen.blit(title_surf, (cx - title_surf.get_width() // 2, 70))

  # 左側ラベル
  labels = [
      ("Sensitivity", 180),
      ("Target Color", 250),
      ("Background", 320),
      ("Crosshair", 390),
  ]
  for text, y in labels:
    surf = font.render(text, True, settings.TEXT_COLOR)
    screen.blit(surf, (180, y + 10))

  # 感度 UI
  draw_button(screen, font, btn_sens_minus, "-", mouse_pos)
  draw_button(screen, font, btn_sens_plus, "+", mouse_pos)
  sens_surf = font.render(f"{cs['sensitivity']:.1f}", True, settings.TEXT_COLOR)
  screen.blit(sens_surf, (525 - sens_surf.get_width() // 2, 190))

  # 的の色 UI
  t_name, t_rgb = settings.TARGET_COLORS[cs["target_color_idx"]]
  draw_button(
      screen, font, btn_target_color, t_name, mouse_pos, accent_color=t_rgb
  )

  # 背景の色 UI
  b_name, _ = settings.BG_COLORS[cs["bg_color_idx"]]
  draw_button(screen, font, btn_bg_color, b_name, mouse_pos)

  # クロスヘア UI
  draw_button(
      screen, font, btn_crosshair, settings.get_crosshair(), mouse_pos
  )

  # 戻るボタン
  draw_button(screen, font, btn_back, "Back to Menu", mouse_pos)
