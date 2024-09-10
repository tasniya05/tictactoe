import pygame

pygame.init()

# game variables 
width = 720
height = 720
screen = pygame.display.set_mode([width,height])
fps = 30
clock = pygame.time.Clock()
run = True 

# board design
line_colour = "#40a9bf"
X_colour = "#ED7512"
O_colour = "#128AED"
line_width = 15

#text colour
win1_colour = "#9A5808"
win2_colour = "#063978"
draw_colour = "#686869"

# rect colour
win1_rect = "#F8C484"
win2_rect = "#84B8F8"
draw_rect = "#C3C7C4"

# font
font = pygame.font.SysFont(None, 40)

# game variables 
grid=[]
game_over = False
winner = 0
player = 1
again_rect = pygame.Rect(width//2 - 100 , height//2 +20, 200,50)

# populating grid with 10s
for i in range(3):
    col = []
    for j in range(3):
        col.append(10)
    grid.append(col)
print(grid)


def lines():
    screen.fill((255,255,255))
    # lines
    for i in range(1,3):
        # vertical grid lines 
        pygame.draw.line(screen,line_colour,(i*240,20), (i*240,700), 5)
        # horizontal grid lines
        pygame.draw.line(screen,line_colour,(20,i*240), (700,i*240), 5)


def draw_XO():
    x_pos = 0
    for col in grid:
        y_pos = 0
        for square in col:
            if square == 1:
                # draw Xs
                pygame.draw.line(screen,X_colour,(x_pos*240 + 60, y_pos*240 + 60), (x_pos*240 + 180, y_pos*240 + 180), line_width )
                pygame.draw.line(screen,X_colour,(x_pos*240 + 60, y_pos*240 + 180), (x_pos*240 + 180, y_pos*240 + 60), line_width )
            if square == -1:
                # draw Os
                pygame.draw.circle(screen,O_colour,(x_pos*240 + 120, y_pos*240+ 120),80, line_width)
            y_pos+=1
        x_pos+=1

def check_winner():
    global game_over
    global winner

    # check for draw
    if sum(grid[0])+sum(grid[1])+sum(grid[2]) == 1:
        winner = 0
        game_over = True

    row = 0
    for col in grid:
        #check col wins
        if sum(col) == 3:
            winner = 1
            game_over = True
        if sum(col) == -3:
            winner = 2
            game_over = True

        # check row wins
        if grid[0][row] + grid[1][row] + grid[2][row] == 3:
            winner = 1
            game_over = True
        if grid[0][row] + grid[1][row] + grid[2][row] == -3:
            winner = 2
            game_over = True
        row += 1

    # check diagonal wins
    if grid[0][0] + grid[1][1] + grid[2][2] == 3 or grid[2][0] + grid[1][1] + grid[0][2] == 3:
        winner = 1
        game_over = True
    if grid[0][0] + grid[1][1] + grid[2][2] == -3 or grid[2][0] + grid[1][1] + grid[0][2] == -3: 
        winner = 2
        game_over = True

def draw_winner(winner):
    win_text = "Player " + str(winner) + " wins"
    draw_text = "Draw"

    if winner == 0:
        draw_image = font.render(draw_text, True, draw_colour )
        pygame.draw.rect(screen,draw_rect,(width//2 - 100 , height//2 -50, 200,50 ))
        screen.blit(draw_image, (width//2 -40 ,height//2 - 40))
    
    elif winner ==1:
        win_image = font.render(win_text, True, win1_colour)
        pygame.draw.rect(screen,win1_rect,(width//2 - 100 , height//2 -50, 200,50 ))
        screen.blit(win_image, (width//2 - 90 ,height//2 -40))

    elif winner == 2:
        win_image = font.render(win_text, True, win2_colour)
        pygame.draw.rect(screen,win2_rect,(width//2 - 100 , height//2 -50, 200,50 ))
        screen.blit(win_image, (width//2 - 90 ,height//2 - 40))


    # draw play again button
    again_text = "Play Again?"
    again_image = font.render(again_text, True, draw_colour)
    pygame.draw.rect(screen,draw_rect, again_rect)
    screen.blit(again_image, (width//2 -80 ,height//2 +30 ))


while run:
    clock.tick(fps)
    lines()
    draw_XO()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        
        print(game_over)
        if event.type == pygame.MOUSEBUTTONDOWN:
            # if no one has one 
            if game_over == False:
                # check for mouse clicks
                if pygame.mouse.get_pressed():    
                    pos = pygame.mouse.get_pos()
                    square_x = pos[0]
                    square_y = pos[1]
                    # if the clicked square is empty assign it to a player
                    if grid[square_x // 240][square_y // 240] == 10:
                        grid[square_x // 240][square_y // 240] = player
                        player*=-1
                        check_winner()
    if game_over:
        draw_winner(winner)
        # if again button is clicked reset game variables 
        if event.type == pygame.MOUSEBUTTONDOWN:
            if pygame.mouse.get_pressed(): 
                pos = pygame.mouse.get_pos()
                if again_rect.collidepoint(pos):
                    grid=[]
                    game_over = False
                    winner = 0
                    player = 1

                    for i in range(3):
                        col = []
                        for j in range(3):
                            col.append(10)
                        grid.append(col)
    
    pygame.display.update()
