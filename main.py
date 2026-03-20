import pygame as pg
from objects import Player, Pipe, PipeList
import random, os, math

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSET_DIR = os.path.join(BASE_DIR, "asset")

pg.init()
RES = WIDTH, HEIGHT = pg.display.get_desktop_sizes()[0][0], pg.display.get_desktop_sizes()[0][1]-60
FPS, BG, Clock = 60, (50,150,200), pg.time.Clock()
screen = pg.display.set_mode(RES)
screen.fill(BG)
pg.display.flip()
pg.display.set_caption("Flappy Bird")
icon = pg.image.load(os.path.join(ASSET_DIR, "FBBird.png"))
pg.display.set_icon(pg.transform.rotate(icon, 30))

medium_font = pg.font.SysFont("Arial", 32)
large_font = pg.font.SysFont("Arial", 64)

player = Player(WIDTH, HEIGHT, pg.image.load(os.path.join(ASSET_DIR, "FBBird.png")))
game_over = large_font.render("Game Over!", True, (255, 0, 0))
game_over_rect = game_over.get_rect(center=(WIDTH//2, HEIGHT//2))
points_image = medium_font.render(":Points:", True, (0,0,0))

pipe_image = pg.image.load(os.path.join(ASSET_DIR, "FBPipe.png"))

running = True
tick = 0
while running:
    points = player.points
    dt = Clock.tick(FPS)/1000
    events = pg.event.get()
    for e in events:
        if e.type in [pg.QUIT, pg.K_ESCAPE]: running = False
        if e.type == pg.KEYDOWN:
            if e.key == pg.K_1 and not player.game_over:
                player.jump(50)
            if e.key == pg.K_2 and not player.game_over:
                player.jump(100) 
            if e.key == pg.K_3 and not player.game_over:
                player.jump(150)
            if e.key == pg.K_4 and not player.game_over:
                player.jump(200)
            if e.key == pg.K_5 and not player.game_over:
                player.jump(250)
            if e.key == pg.K_6 and not player.game_over:
                player.jump(300)
            if e.key == pg.K_7 and not player.game_over:
                player.jump(350)
            if e.key == pg.K_8 and not player.game_over:
                player.jump(400)
            if e.key == pg.K_9 and not player.game_over:
                player.jump(450)
            if e.key in [pg.K_0, pg.K_SPACE] and not player.game_over:
                player.jump(500)
    screen.fill(BG)
    tick += 1
    if tick-FPS < 0: continue
    if not player.game_over:
        if tick%50 == 0:
            Pipe(WIDTH, HEIGHT, pipe_image, max(75, 250-(50*math.floor(points/100))), 400)
        for pipe in PipeList:
            pipe.update(dt)
        player.update(dt, tick)
    player.draw(screen)
    for pipe in PipeList:
        pipe.draw(screen)
    points_image = medium_font.render(str(points), True, (0,0,0))
    screen.blit(points_image, (5, 5))
    if player.game_over: screen.blit(game_over, game_over_rect)
    pg.display.flip()
pg.quit()