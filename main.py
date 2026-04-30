import pygame 
import random
pygame.init()



WIDTH=600
HEIGHT=600
TITLE="PAQUETA CRISPS"

screen=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("PAQUETA CRISPS")
run=True
score=0


bg=pygame.image.load(r"rcycle marathon\background.png")
bin=pygame.image.load(r"rcycle marathon\bin.png")
box=pygame.image.load(r"rcycle marathon\box.png")
paperbag=pygame.image.load(r"rcycle marathon\paper bag.png")
pencil=pygame.image.load(r"rcycle marathon\pencil.png")
plasticbag=pygame.image.load(r"rcycle marathon\plastic bag.png")


class Bin(pygame.sprite.Sprite):
    def __init__(self,image,x,y,angle):
        super().__init__()
        self.image=bin
        self.image=pygame.transform.scale(self.image,(80,80))
        self.image=pygame.transform.rotate(self.image,angle)
        self.rect=self.image.get_rect()
        self.rect.x=x
        self.rect.y=y
    
object=Bin(bin,10,15,0)

bingroup=pygame.sprite.Group()
nonrecyclablegroup=pygame.sprite.Group()
recyclablegroup=pygame.sprite.Group()
bingroup.add(object)




class Recyclable(pygame.sprite.Sprite):
    def __init__(self,image,x,y,angle):
        super().__init__()
        self.image=paperbag
        self.image=pygame.transform.scale(self.image,(50,50))
        self.image=pygame.transform.rotate(self.image,angle)
        self.rect=self.image.get_rect()
        self.rect.x=x
        self.rect.y=y
list=[paperbag,plasticbag,pencil,box]
for i in range(20):
    object2=Recyclable(random.choice(list),random.randint(0,500),random.randint(0,500),0)
    recyclablegroup.add(object2)


class Nonrecyclable(pygame.sprite.Sprite):
    def __init__(self,image,x,y,angle):
        super().__init__()
        self.image=plasticbag
        self.image=pygame.transform.scale(self.image,(50,50))
        self.image=pygame.transform.rotate(self.image,angle)
        self.rect=self.image.get_rect()
        self.rect.x=x
        self.rect.y=y

for i in range(30):
    object1=Nonrecyclable(plasticbag,random.randint(0,500),random.randint(0,500),0)
    nonrecyclablegroup.add(object1)



while run==True:

    screen.blit(bg,(0,0))
    bingroup.draw(screen)
    nonrecyclablegroup.draw(screen)
    recyclablegroup.draw(screen)
    font=pygame.font.SysFont("arial",20)
    text=font.render("you have  = " + str( score) + "points",True,"green")
    screen.blit(text,(300,300))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False 
        


    
    keypressed=pygame.key.get_pressed()
    if keypressed[pygame.K_w]:
        object.rect.y=object.rect.y-1
    if keypressed[pygame.K_s]:
        object.rect.y=object.rect.y+1
    if keypressed[pygame.K_a]:
        object.rect.x=object.rect.x-1
    if keypressed[pygame.K_d]:
        object.rect.x=object.rect.x+1

    if pygame.sprite.groupcollide(bingroup,recyclablegroup,False,True):
        score=score+2
    if pygame.sprite.groupcollide(bingroup,nonrecyclablegroup,False,True):
        score=score-1
    if score>=10:
        font=pygame.font.SysFont("arial",20)
        gameover=font.render("YOU HAVE WON, WELL DONE!",True,"black")
        pygame.QUIT
        screen.blit(gameover,(300,300))
        
    

    
        
































































    pygame.display.update()