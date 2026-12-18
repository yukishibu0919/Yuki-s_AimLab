import pygame
import settings
import utils


def handle_event(event):
  if event.type == pygame.KEYDOWN:
    if event.key == pygame.K_r:
      return "restart"
    elif event.key == pygame.K_m:
      return "home"
  return None


def draw(screen, font, title_font, mode_name, score, hits, clicks):
  accuracy = utils.calc_accuracy(hits, clicks)
  res1 = title_font.render(
      f"TIME UP! ({mode_name})", True, settings.TARGET_COLOR)
  res2 = font.render(f"Final Score: {score}", True, settings.TEXT_COLOR)
  res3 = font.render(
      f"Accuracy: {accuracy:.1f}% ({hits}/{clicks})", True, settings.TEXT_COLOR
  )
  res4 = font.render(
      "Press 'R' to Restart  /  'M' to Menu", True, settings.SUB_TEXT_COLOR
  )

  cx = settings.WIDTH // 2
  screen.blit(res1, (cx - res1.get_width() // 2, 160))
  screen.blit(res2, (cx - res2.get_width() // 2, 250))
  screen.blit(res3, (cx - res3.get_width() // 2, 300))
  screen.blit(res4, (cx - res4.get_width() // 2, 380))
