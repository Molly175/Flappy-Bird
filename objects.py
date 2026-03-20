import pygame as pg
from random import randint

NONE, X, Y, BOTH = "none", "x", "y", "both"

PipeList = []

def clamp(x, a, b):
    return max(a, min(x, b))
class BaseObject:
    def __init__(self, x, y, width, height, center: str, color: tuple):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.center = center.lower() if center.lower() in [NONE, X, Y, BOTH] else NONE
        self.rect = pg.Rect(x-(width/2 if self.center in [X, BOTH] else 0), y-(height/2 if self.center in [Y, BOTH] else 0), width, height)
        self.color = color
    def draw(self, surface, show_rect=True, texture=pg.Surface((0, 0)), new_x=None, new_y=None):
        if show_rect:
            pg.draw.rect(surface, self.color, self.rect)
        x = self.rect.x if new_x is None else new_x
        y = self.rect.y if new_y is None else new_y
        surface.blit(texture, (x, y))
    def update(self):
        self.rect = pg.Rect(self.x-(self.width/2 if self.center in [X, BOTH] else 0), self.y-(self.height/2 if self.center in [Y, BOTH] else 0), self.width, self.height)
    def is_collide(self, collide_mode, rect):
        if collide_mode == "rect": return self.rect.colliderect(rect)
        elif collide_mode == "list":
            for rect_one in rect:
                if self.rect.colliderect(rect_one.up_rect.rect) or self.rect.colliderect(rect_one.down_rect.rect): return True
            return False
class Pipe:
    def __init__(self, start_x, max_y, texture=pg.Surface((1, 1)), new_size_gap=250, speed=400):
        self.draw_image = True
        if len(PipeList) > 20: self.draw_image = False
        PipeList.append(self)
        self.surface_width = start_x
        self.surface_height = max_y
        self.x = start_x+50
        self.new_pipe_offset = max(0, new_size_gap-50)
        new_list = list(PipeList)
        new_list.remove(self)
        if len(new_list) != 0:
            self.y = randint(max(300, PipeList[PipeList.index(self)-1].y-self.new_pipe_offset), min(max_y-self.new_pipe_offset, PipeList[PipeList.index(self)-1].y+self.new_pipe_offset))
        else:
            self.y = round(max_y/2)
        self.color = (0, 255, 0)
        self.speed = speed
        self.size_gap = new_size_gap
        self.texture = texture
        self.create_rects()
    def draw(self, surface):
        self.up_rect.x = self.x
        self.up_rect.update()
        image = pg.transform.scale_by(self.texture, (100/self.texture.get_rect().width, 100/self.texture.get_rect().width))
        self.up_rect.draw(surface, not self.draw_image, image if self.draw_image else pg.Surface((1, 1)), None, self.y-self.size_gap/2-image.get_rect().height)
        self.down_rect.x = self.x
        self.down_rect.update()
        image = pg.transform.rotate(self.texture, 180)
        image = pg.transform.flip(image, True, False)
        image = pg.transform.scale_by(image, (100/image.get_rect().width, 100/image.get_rect().width))
        self.down_rect.draw(surface, not self.draw_image, image if self.draw_image else pg.Surface((1, 1)))
        self.beat_pipe_rect.x = self.x+125
        self.beat_pipe_rect.update()
        self.beat_pipe_rect.draw(surface, True)
    def create_rects(self):
        self.up_rect = BaseObject(self.x, self.y-self.surface_height-self.size_gap/2, 100, self.surface_height, X, (0, 100, 0))
        self.down_rect = BaseObject(self.x, self.y+self.size_gap/2, 100, self.surface_height, X, (0, 100, 0))
        self.beat_pipe_rect = BaseObject(0, self.y, 5, self.surface_height*2, Y, (255, 255, 255))
    def update(self, deltatime):
        self.x -= self.speed*deltatime
        if self.x <= -100 and PipeList.index(self)+1 < len(PipeList):
            if PipeList[PipeList.index(self)+1].x <= -100: self.destroy()
    def destroy(self):
        PipeList.remove(self)
class Player:
    def __init__(self, surface_width, surface_height, texture):
        self.points = 0
        self.surface_width, self.surface_height = surface_width, surface_height
        self.delta_speed = -25
        self.texture = texture
        self.width, self.height = self.texture.get_rect().width/5, self.texture.get_rect().height/5
        self.speed = 0
        self.last_tick = -1
        self.max_speed = 500
        self.game_over = False
        self.create_hitbox()
    def draw(self, surface):
        image = pg.transform.scale_by(self.texture, (self.width/self.texture.get_rect().width, self.height/self.texture.get_rect().height))
        image = pg.transform.rotate(image, self.speed/7)
        image_rect = image.get_rect(center=self.hitbox.rect.center)
        self.hitbox.draw(surface, True, image, image_rect.x, image_rect.y)
    def create_hitbox(self):
        self.hitbox = BaseObject(self.surface_width//3, self.surface_height//2, self.width, self.height, BOTH, (255, 255, 0))
    def jump(self, streng):
        self.speed = clamp(streng, 0, self.max_speed*1000)
    def update(self, deltatime, tick):
        self.speed = max(-self.max_speed, (self.speed+round(self.delta_speed)))
        self.hitbox.y -= self.speed*deltatime
        self.hitbox.update()
        if self.hitbox.is_collide("list", PipeList):
            if self.last_tick == -1: self.last_tick = tick + 5
            if self.last_tick == tick: self.game_over = True  # You can comment this line for noclip
        else: self.last_tick = -1
        for pipe in list(PipeList):
            if self.hitbox.is_collide("rect", pipe.beat_pipe_rect.rect):
                self.points += 1
                pipe.beat_pipe_rect = BaseObject(0, 0, 1, 1, NONE, (255,255,255))