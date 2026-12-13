import registation
import background

import socket
import pygame

import math
import json

import os

width = 800
height = 600

ball_raduis = 50
life_time = 0

color = ""
name = ""
sound_path = ""

registation.gui()

with open("info.json", "r", encoding="utf-8") as file:
    data = json.load(file)

color = data.get("color", color)
name = data.get("name", name)
sound_path = data.get("sound", sound_path)

os.remove("info.json")

fps = 80
screen_center = (width//2, height//2)

mouse = pygame.mouse
old_pos = None

con = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
con.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
con.connect(("localhost", 10000))

con.send(f"nac:<{name},{color}>".encode())

pygame.init()
pygame.mixer.init()
clock = pygame.time.Clock()

fonts = [
    pygame.font.SysFont("arial", 10),
    pygame.font.SysFont("arial", 25)
]

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("bugteries")

grid = background.Grid("grey", screen)

run = True
timer = 0
bg_color = "seashell4"

def play_sound(path):
    try:
        sound = pygame.mixer.Sound(path)
        sound.play()

    except:
        pass

def find_plrs():
    if msg[0:13] == "visible_plrs<":
        start_index = 13

        for index, char in enumerate(msg):
            if char == ">":
                total = msg[start_index:index]
                return total

def find_bg():
    if msg[0:8] == "bgcolor<":
        start_index = 8

        for index, char in enumerate(msg):
            if char == ">":
                total = msg[start_index:index]
                return total

def find_pos():
    if msg[0:4] == "pos<":
        start_index = 4

        for index, char in enumerate(msg):
            if char == ">":
                total = msg[start_index:index]
                return total

def draw_plrs(total:str):
    dict = total.split(" ")
    setted = []

    for index in dict:
        part = index.split(",")

        x = int(float(part[0]))+screen_center[0]
        y = int(float(part[1]))+screen_center[1]

        try:
            size = int(part[4])
        except:
            continue

        name = part[2]
        if name in setted:
            continue
        else:
            setted.append(name)

        pygame.draw.circle(screen, part[3], (x, y), size)
        text_surface = fonts[0].render(name, True, (255, 255, 255))

        part_size = size // 2
        screen.blit(text_surface, (x + part_size, y + part_size))

play_sound(sound_path)

while run:
    clock.tick(fps)
    pygame.display.flip()
    timer += 1

    if timer%100 == 0: life_time += 1

    screen.fill(bg_color)

    msg = con.recv(2048).decode()
    print("сообщение от сервера:", msg)

    plr_pos = find_pos()
    if plr_pos:

        print(":", plr_pos)
        parts = plr_pos.split(",")
        print(":", parts, "\n")

        grid.update(int(parts[0]), int(parts[1]))

    grid.draw()
    pygame.draw.circle(screen, color, screen_center, ball_raduis)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    if mouse.get_focused():
        pos = mouse.get_pos()
        pos = (pos[0]-screen_center[0], pos[1]-screen_center[1])

        x_in = pos[0] * pos[0]
        y_in = pos[1] * pos[1]

        vector_len = math.sqrt(x_in + y_in)

        pos = (pos[0]/vector_len, pos[1]/vector_len)

        if vector_len <= ball_raduis: pos = (0, 0)

        if old_pos != pos:
            con.send(f"<{pos[0]},{pos[1]}>".encode())
            old_pos = pos

    total = find_plrs()
    if total: draw_plrs(total)

    pre_bg_color = find_bg()
    if pre_bg_color:
        bg_color = pre_bg_color

    text_surface = fonts[1].render(f"life time: {life_time}", True, (255, 255, 255))
    screen.blit(text_surface, (0, 0))

    pygame.draw.circle(screen, (0, 0, 0), mouse.get_pos(), 10)

pygame.quit()