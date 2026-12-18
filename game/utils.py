import math
import random
import settings


def spawn_target(existing_targets, play_area):
  while True:
    x = random.randint(
        play_area.left + settings.TARGET_RADIUS,
        play_area.right - settings.TARGET_RADIUS,
    )
    y = random.randint(
        play_area.top + settings.TARGET_RADIUS,
        play_area.bottom - settings.TARGET_RADIUS,
    )
    if all(
        math.hypot(x - tx, y - ty) > settings.TARGET_RADIUS * 2.5
        for tx, ty in existing_targets
    ):
      return (x, y)


def calc_accuracy(hits, clicks):
  return (hits / clicks * 100) if clicks > 0 else 0.0
