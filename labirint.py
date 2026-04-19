from pygame import *
#EP EP BURIK
#parent class for other sprites
class GameSprite(sprite.Sprite):
    #class constructor
    def __init__(self, player_image, player_x, player_y, size_x, size_y):
        # Calling the class constructor (Sprite):
        sprite.Sprite.__init__(self)
        # each sprite must store an image property
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
  
        # each sprite must store the rect property - the rectangle which it's inscribed in
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    # the method that draws the character in the window
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    #the method where the sprite is controlled by the arrow keys of the keyboard
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_x_speed,player_y_speed):
        # Calling the class constructor (Sprite):
        GameSprite.__init__(self, player_image, player_x, player_y,size_x, size_y)
  
        self.x_speed = player_x_speed
        self.y_speed = player_y_speed
    def update(self):
        # horizontal movement
        if packman.rect.x <= win_width-80 and packman.x_speed > 0 or packman.rect.x >= 0 and packman.x_speed < 0:
            self.rect.x += self.x_speed

        # check collision with walls
        platforms_touched = sprite.spritecollide(self, barriers, False)

        if self.x_speed > 0:  # moving right
            for p in platforms_touched:
                self.rect.right = min(self.rect.right, p.rect.left)

        elif self.x_speed < 0:  # moving left
            for p in platforms_touched:
                self.rect.left = max(self.rect.left, p.rect.right)
        # vertical movement
        if packman.rect.y <= win_height-80 and packman.y_speed > 0 or packman.rect.y >= 0 and packman.y_speed < 0:
            self.rect.y += self.y_speed

      # check collision again
        platforms_touched = sprite.spritecollide(self, barriers, False)

        if self.y_speed > 0:  # moving down
            for p in platforms_touched:
                self.y_speed = 0  # stop vertical movement
                if p.rect.top < self.rect.bottom:
                    self.rect.bottom = p.rect.top  # align to top of platform

        elif self.y_speed < 0:  # moving up
            for p in platforms_touched:
                self.y_speed = 0  # stop movement
                self.rect.top = max(self.rect.top, p.rect.bottom)
    # shooting method
    def fire(self):
        bullet = Bullet('bullet.png', self.rect.right, self.rect.centery, 30, 40, 15)
        bullets.add(bullet)  # add bullet to group

class Bullet(GameSprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        GameSprite.__init__(self, player_image, player_x, player_y, size_x, size_y)
        self.speed = player_speed
    def update(self):
        self.rect.x += self.speed
        if self.rect.x > win_width+10:
            self.kill()


class Enemy(GameSprite):
    side = "left"
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        GameSprite.__init__(self, player_image, player_x, player_y, size_x, size_y)
        self.speed = player_speed
    def update(self):
        if self.rect.x <= 420:
            self.side = "right"
        if self.rect.x >= win_width - 85:
            self.side = "left"
        if self.side == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

win_width = 700
win_height = 500
display.set_caption("Free Fire burik")
window = display.set_mode((win_width, win_height))
back = (174, 197, 235)

barriers = sprite.Group()
bullets = sprite.Group()
monsters = sprite.Group()
w1 = GameSprite('platform2.png',win_width / 2 - win_width / 3, win_height / 2, 300, 50)
w2 = GameSprite('platfrom2_v.png', 370, 100, 50, 400)
barriers.add(w1, w2)
#creating sprites
packman = Player('player.png', 5, win_height - 80, 80, 80, 0, 0)
final = GameSprite('robux.png', 500, 400, 80, 80)
monster = Enemy('enemy.png', win_height - 80, 180, 80, 80, 5)
monsters.add(monster)

#win = transform.scale(image.load('win.jpg'), (700, 500))
#lose = transform.scale(image.load('lose.png'), (700, 500))

finish = False
run = True
while run:
    time.delay(50)
    #window.fill(back)
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_a:
                packman.x_speed = -5
            elif e.key == K_d:
                packman.x_speed = 5
            elif e.key == K_w:
                packman.y_speed = -5
            elif e.key == K_s:
                packman.y_speed = 5
            elif e.key == K_SPACE:
                packman.fire()
        elif e.type == KEYUP:
            if e.key == K_a:
                packman.x_speed = 0
            elif e.key == K_d:
                packman.x_speed = 0
            elif e.key == K_w:
                packman.y_speed = 0
            elif e.key == K_s:
                packman.y_speed = 0

    if not finish:
        window.fill(back)

        w1.reset()
        w2.reset()
        packman.reset()
        bullets.draw(window)
        barriers.draw(window)
        final.reset()
        sprite.groupcollide(monsters, bullets, True, True)
        monsters.draw(window)
        monsters.update()
    
        #turning on the movement
        packman.update()
        bullets.update()

        sprite.groupcollide(bullets, barriers, True, False)
        if sprite.spritecollide(packman, monsters, False):
            finish = True
            img = image.load('lose.png')
            d = img.get_width() // img.get_height()
            window.fill((255, 255, 255))
            window.blit(transform.scale(img, (win_width * d, win_height)), (90, 0))


        if sprite.collide_rect(packman, final):
            finish = True
            img = image.load("win.jpg")
            window.fill((255, 255, 255))
            window.blit(transform.scale(img, (win_width, win_height)), (0, 0))


    display.update()