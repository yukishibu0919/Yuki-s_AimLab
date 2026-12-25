import asyncio
import pygame
from scenes import home, result, settings_menu
from scenes.game import GameScene
import settings
from scenes.multiplayer import MultiplayerScene

pygame.init()
screen = pygame.display.set_mode((settings.WIDTH, settings.HEIGHT))
pygame.display.set_caption("Python Aim Trainer")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
title_font = pygame.font.SysFont(None, 64)


async def main():
  state = "home"
  current_game = None
  current_multi = None
  last_mode_name = "Fullscreen"
  last_play_area = settings.FULLSCREEN_AREA

  running = True
  while running:
    # 設定された背景色で塗りつぶす
    screen.fill(settings.get_bg_color())
    mouse_pos = pygame.mouse.get_pos()

    # プレイ中だけ標準のマウスカーソルを隠す
    is_aiming = state == "playing" or (
        state == "multi"
        and current_multi is not None
        and current_multi.phase == "playing"
    )
    pygame.mouse.set_visible(not is_aiming)
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        running = False

      if state == "home":
        selected = home.handle_event(event, mouse_pos)
        if selected:
          action, mode_name, play_area = selected
          if action == "play":
            last_mode_name, last_play_area = mode_name, play_area
            current_game = GameScene(last_mode_name, last_play_area)
            state = "playing"
          elif action == "settings":
            state = "settings"
          elif action == "multi":
            current_multi = MultiplayerScene()
            state = "multi"

      elif state == "settings":
        action = settings_menu.handle_event(event, mouse_pos)
        if action == "home":
          state = "home"

      elif state == "playing" and current_game is not None:
        action = current_game.handle_event(event)
        if action == "home":
          state = "home"
      elif state == "multi" and current_multi is not None:
        action = current_multi.handle_event(event, mouse_pos)
        if action == "home":
          state = "home"

      elif state == "gameover":
        action = result.handle_event(event)
        if action == "restart":
          current_game = GameScene(last_mode_name, last_play_area)
          state = "playing"
        elif action == "home":
          state = "home"

    # 画面描画
    if state == "home":
      home.draw(screen, font, title_font, mouse_pos)

    elif state == "settings":
      settings_menu.draw(screen, font, title_font, mouse_pos)
    elif state == "multi" and current_multi is not None:
      current_multi.draw(screen, font, title_font, mouse_pos)

    elif state == "playing" and current_game is not None:
      if current_game.get_remaining_time() == 0:
        state = "gameover"
      else:
        current_game.draw(screen, font)

    elif state == "gameover" and current_game is not None:
      result.draw(
          screen,
          font,
          title_font,
          current_game.mode_name,
          current_game.score,
          current_game.hits,
          current_game.clicks,
      )

    pygame.display.flip()
    clock.tick(settings.FPS)
    await asyncio.sleep(0)

  pygame.quit()


asyncio.run(main())
