import pygame
import settings

btn_window = pygame.Rect(settings.WIDTH // 2 - 150, 260, 300, 60)
btn_fullscreen = pygame.Rect(settings.WIDTH // 2 - 150, 350, 300, 60)


def handle_event(event, mouse_pos):
  """ボタンが押されたら選んだモード名を返す"""
  if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
    if btn_window.collidepoint(mouse_pos):
      return ("Window", settings.WINDOW_AREA)
    elif btn_fullscreen.collidepoint(mouse_pos):
      return ("Fullscreen", settings.FULLSCREEN_AREA)
  return None


def draw(screen, font, title_font, mouse_pos):
  title_surf = title_font.render("YUKI's AIM LAB", True, settings.TARGET_COLOR)
  screen.blit(
      title_surf, (settings.WIDTH // 2 - title_surf.get_width() // 2, 140)
  )

  for rect, label in [
      (btn_window, "Window Mode"),
      (btn_fullscreen, "Fullscreen Mode"),
  ]:
    color = (
        settings.BUTTON_HOVER
        if rect.collidepoint(mouse_pos)
        else settings.BUTTON_COLOR
    )
    pygame.draw.rect(screen, color, rect, border_radius=10)
    pygame.draw.rect(screen, settings.TARGET_COLOR, rect, 2, border_radius=10)
    text_surf = font.render(label, True, settings.TEXT_COLOR)
    screen.blit(
        text_surf,
        (
            rect.centerx - text_surf.get_width() // 2,
            rect.centery - text_surf.get_height() // 2,
        ),
    )
