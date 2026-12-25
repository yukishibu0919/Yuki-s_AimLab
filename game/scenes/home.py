import pygame
import settings

btn_window = pygame.Rect(settings.WIDTH // 2 - 150, 240, 300, 60)
btn_fullscreen = pygame.Rect(settings.WIDTH // 2 - 150, 320, 300, 60)
btn_settings = pygame.Rect(settings.WIDTH // 2 - 150, 400, 300, 60)


def handle_event(event, mouse_pos):
  if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
    if btn_window.collidepoint(mouse_pos):
      return ("play", "Window", settings.WINDOW_AREA)
    elif btn_fullscreen.collidepoint(mouse_pos):
      return ("play", "Fullscreen", settings.FULLSCREEN_AREA)
    elif btn_settings.collidepoint(mouse_pos):
      return ("settings", None, None)
    elif btn_multi.collidepoint(mouse_pos):
      return ("multi", None, None)
  return None


def draw(screen, font, title_font, mouse_pos):
  t_color = settings.get_target_color()
  title_surf = title_font.render("YUKI's AIM LAB", True, t_color)
  screen.blit(
      title_surf, (settings.WIDTH // 2 - title_surf.get_width() // 2, 120)
  )

  buttons = [
      (btn_window, "Window Mode"),
      (btn_fullscreen, "Fullscreen Mode"),
      (btn_settings, "Settings"),
      (btn_multi, "1v1 (Same Wi-Fi)")
  ]
  for rect, label in buttons:
    color = (
        settings.BUTTON_HOVER
        if rect.collidepoint(mouse_pos)
        else settings.BUTTON_COLOR
    )
    pygame.draw.rect(screen, color, rect, border_radius=10)
    pygame.draw.rect(screen, t_color, rect, 2, border_radius=10)
    text_surf = font.render(label, True, settings.TEXT_COLOR)
    screen.blit(
        text_surf,
        (
            rect.centerx - text_surf.get_width() // 2,
            rect.centery - text_surf.get_height() // 2,
        ),
    )
btn_multi = pygame.Rect(settings.WIDTH // 2 - 150, 480, 300, 60)
