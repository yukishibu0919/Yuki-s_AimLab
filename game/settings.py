import pygame

WIDTH, HEIGHT = 800, 600
FPS = 60

BG_COLOR = (30, 30, 40)
AREA_BG_COLOR = (40, 42, 54)
BORDER_COLOR = (100, 100, 120)
TARGET_COLOR = (0, 200, 255)
TEXT_COLOR = (255, 255, 255)
SUB_TEXT_COLOR = (180, 180, 200)
BUTTON_COLOR = (50, 55, 70)
BUTTON_HOVER = (70, 80, 105)

TARGET_RADIUS = 30
NUM_TARGETS = 3
GAME_DURATION = 30

FULLSCREEN_AREA = pygame.Rect(20, 60, WIDTH - 40, HEIGHT - 80)
WINDOW_AREA = pygame.Rect(WIDTH // 2 - 200, HEIGHT // 2 - 140, 400, 300)

# 画面サイズ
WIDTH, HEIGHT = 800, 600
FPS = 60

# 色の定義（UI用）
AREA_BG_COLOR = (40, 42, 54)
BORDER_COLOR = (100, 100, 120)
TEXT_COLOR = (255, 255, 255)
SUB_TEXT_COLOR = (180, 180, 200)
BUTTON_COLOR = (50, 55, 70)
BUTTON_HOVER = (70, 80, 105)

# カスタマイズ用の選択肢
TARGET_COLORS = [
    ("Cyan", (0, 200, 255)),
    ("Red", (255, 70, 70)),
    ("Green", (70, 255, 120)),
    ("Yellow", (255, 230, 50)),
]

BG_COLORS = [
    ("Dark", (30, 30, 40)),
    ("Black", (10, 10, 15)),
    ("Navy", (20, 30, 55)),
    ("Gray", (55, 58, 68)),
]

CROSSHAIRS = ["Cross", "Dot", "Circle"]

# 現在のユーザー設定（ゲーム中に変更される）
current_settings = {
    "sensitivity": 1.0,  # 0.5 ～ 2.0
    "target_color_idx": 0,  # TARGET_COLORS の番号
    "bg_color_idx": 0,  # BG_COLORS の番号
    "crosshair_idx": 0,  # CROSSHAIRS の番号
}


def get_target_color():
  return TARGET_COLORS[current_settings["target_color_idx"]][1]


def get_bg_color():
  return BG_COLORS[current_settings["bg_color_idx"]][1]


def get_crosshair():
  return CROSSHAIRS[current_settings["crosshair_idx"]]


# ゲームバランス
TARGET_RADIUS = 30
NUM_TARGETS = 3
GAME_DURATION = 30

# プレイエリアの定義
FULLSCREEN_AREA = pygame.Rect(20, 60, WIDTH - 40, HEIGHT - 80)
WINDOW_AREA = pygame.Rect(WIDTH // 2 - 200, HEIGHT // 2 - 140, 400, 300)
