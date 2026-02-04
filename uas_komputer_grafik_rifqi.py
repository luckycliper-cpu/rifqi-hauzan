import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import math

# ================== INIT ==================
pygame.init()
display = (800, 600)
pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
pygame.display.set_caption("Kubus 3D & Persegi 2D")

glClearColor(0.1, 0.1, 0.1, 1)

# ================== VAR KUBUS 3D ==================
cube_pos = [-2.0, 0.0, -6.0]
cube_rot = [0, 0]
cube_scale = 1.0

# ================== VAR PERSEGI 2D ==================
sq_x, sq_y = 2.0, 0.0
sq_rot = 0
sq_scale = 1.0
shear_x = 0.0
shear_y = 0.0
reflect_x = 1
reflect_y = 1

# ================== FUNGSI KUBUS ==================
vertices = (
    (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, -1),
    (1, -1, 1), (1, 1, 1), (-1, -1, 1), (-1, 1, 1)
)

edges = (
    (0,1),(1,2),(2,3),(3,0),
    (4,5),(5,7),(7,6),(6,4),
    (0,4),(1,5),(2,7),(3,6)
)

def draw_cube():
    glBegin(GL_LINES)
    glColor3f(0, 1, 1)
    for edge in edges:
        for vertex in edge:
            glVertex3fv(vertices[vertex])
    glEnd()

# ================== FUNGSI PERSEGI ==================
def draw_square():
    glBegin(GL_QUADS)
    glColor3f(1, 0, 0)
    glVertex2f(-0.5, -0.5)
    glVertex2f(0.5, -0.5)
    glVertex2f(0.5, 0.5)
    glVertex2f(-0.5, 0.5)
    glEnd()

# ================== LOOP ==================
clock = pygame.time.Clock()
running = True

while running:
    clock.tick(60)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glEnable(GL_DEPTH_TEST)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # ===== KONTROL KUBUS 3D =====
    if keys[K_w]: cube_pos[1] += 0.05
    if keys[K_s]: cube_pos[1] -= 0.05
    if keys[K_a]: cube_pos[0] -= 0.05
    if keys[K_d]: cube_pos[0] += 0.05
    if keys[K_q]: cube_rot[0] += 2
    if keys[K_e]: cube_rot[1] += 2
    if keys[K_z]: cube_scale -= 0.02
    if keys[K_x]: cube_scale += 0.02

    # ===== KONTROL PERSEGI 2D =====
    if keys[K_UP]: sq_y += 0.05
    if keys[K_DOWN]: sq_y -= 0.05
    if keys[K_LEFT]: sq_x -= 0.05
    if keys[K_RIGHT]: sq_x += 0.05
    if keys[K_r]: sq_rot += 2
    if keys[K_t]: sq_rot -= 2
    if keys[K_f]: sq_scale -= 0.02
    if keys[K_g]: sq_scale += 0.02
    if keys[K_h]: shear_x += 0.02
    if keys[K_j]: shear_y += 0.02
    if keys[K_v]: reflect_x *= -1
    if keys[K_b]: reflect_y *= -1

    # ===== DRAW KUBUS =====
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, display[0]/display[1], 0.1, 50)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    glTranslatef(*cube_pos)
    glRotatef(cube_rot[0], 1, 0, 0)
    glRotatef(cube_rot[1], 0, 1, 0)
    glScalef(cube_scale, cube_scale, cube_scale)
    draw_cube()

    # ===== DRAW PERSEGI =====
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(-4, 4, -3, 3, -1, 1)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    glTranslatef(sq_x, sq_y, 0)
    glRotatef(sq_rot, 0, 0, 1)
    glScalef(sq_scale * reflect_x, sq_scale * reflect_y, 1)

    shear_matrix = [
        1, shear_x, 0, 0,
        shear_y, 1, 0, 0,
        0, 0, 1, 0,
        0, 0, 0, 1
    ]
    glMultMatrixf(shear_matrix)

    draw_square()

    pygame.display.flip()

pygame.quit()
