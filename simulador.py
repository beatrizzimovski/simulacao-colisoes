import pygame
import random
import math


LARGURA = 1000
ALTURA = 700
FPS = 60


NUM_BOLAS = random.randint(10, 23)

pygame.init()

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Simulação de Colisões")

clock = pygame.time.Clock()
fonte = pygame.font.SysFont(None, 25)


class Bola:
    def __init__(self):
        self.raio = 20

        self.x = random.randint(self.raio, LARGURA - self.raio)
        self.y = random.randint(self.raio, ALTURA - self.raio)

      
        self.vx = random.uniform(-8, 8)
        self.vy = random.uniform(-8, 8)

      
        while abs(self.vx) < 0.5:
            self.vx = random.uniform(-8, 8)

        while abs(self.vy) < 0.5:
            self.vy = random.uniform(-8, 8)

        self.cor = (
            random.randint(50, 255),
            random.randint(50, 255),
            random.randint(50, 255)
        )

    def mover(self):
        self.x += self.vx
        self.y += self.vy

      
        if self.x - self.raio <= 0:
            self.x = self.raio
            self.vx *= -1

        if self.x + self.raio >= LARGURA:
            self.x = LARGURA - self.raio
            self.vx *= -1

        if self.y - self.raio <= 0:
            self.y = self.raio
            self.vy *= -1

        if self.y + self.raio >= ALTURA:
            self.y = ALTURA - self.raio
            self.vy *= -1

    def desenhar(self):
        pygame.draw.circle(
            tela,
            self.cor,
            (int(self.x), int(self.y)),
            self.raio
        )

        texto = fonte.render(
            f"vx:{self.vx:.1f} vy:{self.vy:.1f}",
            True,
            (255, 255, 255)
        )

        tela.blit(
            texto,
            (int(self.x + self.raio + 3),
             int(self.y - 8))
        )


def tratar_colisao(b1, b2):

    dx = b2.x - b1.x
    dy = b2.y - b1.y

    distancia = math.sqrt(dx * dx + dy * dy)

    if distancia <= (b1.raio + b2.raio):

        
        b1.vx, b2.vx = b2.vx, b1.vx
        b1.vy, b2.vy = b2.vy, b1.vy

     
        sobreposicao = (b1.raio + b2.raio) - distancia

        if distancia > 0:

            nx = dx / distancia
            ny = dy / distancia

            b1.x -= nx * sobreposicao / 2
            b1.y -= ny * sobreposicao / 2

            b2.x += nx * sobreposicao / 2
            b2.y += ny * sobreposicao / 2



bolas = []

while len(bolas) < NUM_BOLAS:

    nova = Bola()

    valido = True

    for b in bolas:

        dx = nova.x - b.x
        dy = nova.y - b.y

        distancia = math.sqrt(dx * dx + dy * dy)

        if distancia < (nova.raio + b.raio + 5):
            valido = False
            break

    if valido:
        bolas.append(nova)


rodando = True

while rodando:

    clock.tick(FPS)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    
    for bola in bolas:
        bola.mover()

   
    for i in range(len(bolas)):
        for j in range(i + 1, len(bolas)):
            tratar_colisao(bolas[i], bolas[j])

  
    tela.fill((20, 20, 20))

    info = fonte.render(
        f"Quantidade de bolas: {NUM_BOLAS}",
        True,
        (255, 255, 255)
    )

    tela.blit(info, (10, 10))

    for bola in bolas:
        bola.desenhar()

    pygame.display.flip()

pygame.quit()