import pygame
import sys

# Initialize
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Rubik's Cube")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)  # None for default font, 48 is size
text = [font.render("Click 'q' for center clockwise rotation ", True, (255, 255, 255))
, font.render("Click 'w' for backcube clockwise rotation ", True, (255, 255, 255))
, font.render("Click 'e' for leftcube clockwise rotation ", True, (255, 255, 255))
, font.render("Click 'r' for rightcube clockwise rotation ", True, (255, 255, 255))
, font.render("Click 't' for upcube clockwise rotation ", True, (255, 255, 255))
, font.render("Click 'y' for downcube clockwise rotation ", True, (255, 255, 255))
, font.render("Click 'a' for center counterclock rotation ", True, (255, 255, 255))
, font.render("Click 's' for backcube counterclock rotation ", True, (255, 255, 255))
, font.render("Click 'd' for leftcube counterclock rotation ", True, (255, 255, 255))
, font.render("Click 'f' for rightcube counterclock rotation ", True, (255, 255, 255))
, font.render("Click 'g' for upcube counterclock rotation ", True, (255, 255, 255))
, font.render("Click 'h' for downcube counterclock rotation ", True, (255, 255, 255))]

text1 = font.render("UP CUBE", True, (167,232,200))
text2 = font.render("DOWN CUBE", True, (167,232,200))  # White text
text3 = font.render("RIGHT CUBE", True, (167,232,200))
text4 = font.render("LEFT CUBE", True, (167,232,200))
text5 = font.render("BACK CUBE", True, (167,232,200))
# Colors
colors = {
    'W': (255, 255, 255),
    'Y': (255, 255, 0),
    'R': (255, 0, 0),
    'O': (255, 165, 0),
    'G': (0, 128, 0),
    'B': (0, 0, 255)
}

# Cube net layout: U, L, F, R, B, D
faces = {
    1: [['W'] * 3 for _ in range(3)],
    2: [['O'] * 3 for _ in range(3)],
    3: [['G'] * 3 for _ in range(3)],
    4: [['R'] * 3 for _ in range(3)],
    5: [['B'] * 3 for _ in range(3)],
    6: [['Y'] * 3 for _ in range(3)],
}


# Positions on screen for each face
face_positions = {
    5: (210, 60),
    3: (60, 210),
    1: (210, 210),
    4: (360, 210),
    2: (510, 210),
    6: (210, 360)
}

def draw_face(face, x, y):
    for i in range(3):
        for j in range(3):
            color = colors[faces[face][i][j]]
            pygame.draw.rect(screen, color, (x + j*40, y + i*40, 38, 38))
            pygame.draw.rect(screen, (0, 0, 0), (x + j*40, y + i*40, 38, 38), 1)
            
            
# For clockwise Rotation
def rotate_face_clockwise(face):
    faces[face] = [list(row) for row in zip(*faces[face][::-1])]
# For counterclockwise Rotation
def rotate_face_counterclockwise(face):
    faces[face] = [list(row) for row in zip(*faces[face])][::-1]
def main():
    running = True
    while running:
        screen.fill((128, 28, 128))

        for face, (x, y) in face_positions.items():
            draw_face(face, x, y)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    rotate_face_clockwise(1)
                    b =[faces[5][2][j]for j in range(3)]
                    c =[ faces[4][2-j][0] for j in range(3)]
                    for j in range(3):
                        faces[5][2][2-j] = faces[3][j][2] 
                        faces[3][j][2] = faces[6][0][j] 
                        faces[6][0][j] = c[j]
                        faces[4][j][0] = b[j]
                elif event.key == pygame.K_w:
                    rotate_face_clockwise(2)
                    b = [faces[3][j][0] for j in range(3)]
                    c = [faces[5][0][2-j] for j in range(3)]
                    d = [faces[6][2][2-j] for j in range(3)]
                    for j in range(3):
                        faces[5][0][j] = faces[4][j][2] 
                        faces[4][j][2] = d[j] 
                        faces[3][j][0] = c[j]
                        faces[6][2][j] = b[j]

                elif event.key == pygame.K_e:
                    rotate_face_clockwise(3)
                    
                    for j in range(3):
                        b = faces[1][j][0] 
                        faces[1][j][0] = faces[5][j][0] 
                        faces[5][j][0] = faces[2][j][0] 
                        faces[2][j][0] = faces[6][j][0]
                        faces[6][j][0] = b
                elif event.key == pygame.K_r:
                    rotate_face_clockwise(4)
                    for j in range(3):
                        b = faces[2][j][2]
                        faces[2][j][2] = faces[5][j][2] 
                        faces[5][j][2] = faces[1][j][2] 
                        faces[1][j][2] = faces[6][j][2] 
                        faces[6][j][2] = b
                elif event.key == pygame.K_t:
                    rotate_face_clockwise(5)
                    for j in range(3):
                        b = faces[3][0][j] 
                        faces[3][0][j] = faces[1][0][j] 
                        faces[1][0][j] = faces[4][0][j] 
                        faces[4][0][j] = faces[2][2][j] 
                        faces[2][2][j] = b
                elif event.key == pygame.K_y:
                    rotate_face_clockwise(6)
                    for j in range(3):
                        b = faces[4][2][j]
                        faces[4][2][j] = faces[1][2][j] 
                        faces[1][2][j] = faces[3][2][j] 
                        faces[3][2][j] = faces[2][0][j] 
                        faces[2][0][j] = b
                elif event.key == pygame.K_a:
                    rotate_face_counterclockwise(1)
                    c = [faces[5][2][2-j] for j in range(3)]
                    # d = [faces[4][j][0] for j  in range(3)]
                    b = [faces[6][0][2-j] for j in range(3)]
                    # e = [faces[3][j][2] for j in range(3)]
                    
                    for j in range(3):
                        faces[6][0][j] = faces[3][j][2] 
                        faces[3][j][2] =  c[j]
                        faces[5][2][j] = faces[4][j][0]
                        faces[4][j][0] = b[j]
    
                elif event.key == pygame.K_s:
                    rotate_face_counterclockwise(2)
                    c = [faces[4][2-j][2] for j in range(3)]
                    b = [faces[5][0][j]for j in range(3)]
                    for j in range(3):
                       faces[5][0][2-j] = faces[3][j][0] 
                       faces[3][j][0] = faces[6][2][j] 
                       faces[6][2][j] =  c[j]
                       faces[4][j][2] = b[j]

                elif event.key == pygame.K_d:
                    rotate_face_counterclockwise(3)
                    for j in range(3):
                        b = faces[2][j][0]
                        faces[2][j][0] = faces[5][j][0] 
                        faces[5][j][0] = faces[1][j][0] 
                        faces[1][j][0] = faces[6][j][0] 
                        faces[6][j][0] = b
                elif event.key == pygame.K_f:
                    rotate_face_counterclockwise(4)
                    for j in range(3):
                        b = faces[1][j][2]
                        faces[1][j][2] = faces[5][j][2] 
                        faces[5][j][2] = faces[2][j][2] 
                        faces[2][j][2] = faces[6][j][2]  
                        faces[6][j][2] = b
                elif event.key == pygame.K_g:
                    rotate_face_counterclockwise(5)
                    c = [faces[2][2][2-j] for j in range(3)]
                    for j in range(3):
                        b = faces[4][0][j]
                        faces[4][0][j] = faces[1][0][j] 
                        faces[1][0][j] = faces[3][0][j] 
                        faces[3][0][j] = c[j] 
                        faces[2][2][2-j] = b 
                elif event.key == pygame.K_h:
                    rotate_face_counterclockwise(6)
                    c = [faces[2][0][2-j] for j in range(3)]
                    for j in range(3):
                        b = faces[3][2][j]
                        faces[3][2][j] = faces[1][2][j] 
                        faces[1][2][j] = faces[4][2][j] 
                        faces[4][2][j] = c[j] 
                        faces[2][0][2-j] = b        
        screen.blit(text1, (222, 40))
        screen.blit(text2, (200, 490))  # x=100, y=200 coordinates
        screen.blit(text3, (355, 180))  # x=100, y=200 coordinates
        screen.blit(text4, (70, 180))  # x=100, y=200 coordinates
        screen.blit(text5, (510, 180))
        for i in range(12):
            if i >= 5:screen.blit(text[i],(350,200+i*30+9))
            else :screen.blit(text[i],(350,5+i*30+9))
         # x=100, y=200 coordinates
        pygame.display.flip()
        clock.tick(30)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()