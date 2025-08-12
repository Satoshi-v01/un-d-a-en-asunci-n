import pygame

pygame.init()

#definimos la ventana

ANCHO, ALTO = 1500, 780

pantalla = pygame.display.set_mode((ANCHO,ALTO))
pygame.display.set_caption("Despacho de Werecho")
fondo = pygame.image.load("resources/oficina.png").convert_alpha()
fondo = pygame.transform.scale(fondo, (ANCHO, ALTO))


fuente = pygame.font.Font(None, 36)


#ESTABLECER LAS CLASES, JUGADOR, ENEMIGO Y EL MISIL

class Jugador:
    def __init__ (self, x, y):
        self.x = x
        self.y = y
        self.velocidad = 2
        self.vida = 100
        self.puntos = 0
        self.carpetas = []
        imagen_original = pygame.image.load("resources/jugador.png").convert_alpha()
        self.image = pygame.transform.scale(imagen_original, (200, 200))
        self.rect = self.image.get_rect(topleft=(self.x, self.y))

    def mover(self, direccion):
        prev_x, prev_y = self.x, self.y
        if direccion == "izquierda":
            self.x -= self.velocidad
        if direccion == "derecha":
            self.x += self.velocidad
        if direccion == "arriba":
            self.y -= self.velocidad
        if direccion == "abajo":
            self.y += self.velocidad
    
        if self.x < 0:
            self.x = 0
        elif self.x > ANCHO -200:
            self.x = ANCHO -200

        if self.y < 0:
            self.y = 0
        elif self.y > ALTO - 200:
            self.y = ALTO -200

        self.x = max(0, min(self.x, ANCHO - self.rect.width))
        self.y = max(0, min(self.y, ALTO - self.rect.height))
        self.rect.topleft = (self.x, self.y)

        return prev_x, prev_y

    
    def dibujar (self, pantalla):
        pantalla.blit(self.image, self.rect)


class Misil:
     
     def __init__(self, x, y, velocidad, direccion, owner):
          self.x = x
          self.y = y
          self.velocidad = velocidad
          self.direccion = direccion
          self.owner = owner
          self.activo = True
          imagen_original = pygame.image.load("resources/polvoblanco__1_-removebg-preview.png").convert_alpha()
          self.image = pygame.transform.scale(imagen_original, (75, 75))
          self.rect = self.image.get_rect(center=(x, y))
          
     def mover(self):
            if self.direccion == "arriba":
                self.y -= self.velocidad
            elif self.direccion == "abajo":
                self.y += self.velocidad

            if self.y < 0 or self.y > ALTO:
                self.activo = False

            self.rect.center = (self.x, self.y)
     
     def colision(self, objetivo):
         if (self.x > objetivo.x and self.x < objetivo.x + 200 and
            self.y > objetivo.y and self.y < objetivo.y + 200):
            return True

         return False
     
     def dibujar(self, pantalla):
        pantalla.blit(self.image, self.rect)


class Carpeta:
     
     def __init__(self, x, y, velocidad, direccion, owner):
          self.x = x
          self.y = y
          self.velocidad = velocidad
          self.direccion = direccion
          self.owner = owner
          self.activo = True
          imagen_original = pygame.image.load("resources/carpeta1.png").convert_alpha()
          self.image = pygame.transform.scale(imagen_original, (75, 75))
          self.rect = self.image.get_rect(center=(x, y))
          
     def mover(self):
            if self.direccion == "arriba":
                self.y -= self.velocidad
            elif self.direccion == "abajo":
                self.y += self.velocidad

            if self.y < 0 or self.y > ALTO:
                self.activo = False

            self.rect.center = (self.x, self.y)
     
     def colision(self, objetivo):
         if (self.x > objetivo.x and self.x < objetivo.x + 200 and
            self.y > objetivo.y and self.y < objetivo.y + 200):
            return True

         return False
     
     def dibujar(self, pantalla):
        pantalla.blit(self.image, self.rect)
    

class Enemigo:
    def __init__(self, x, y, color, vida):
            self.x = x
            self.y = y
            self.color = color
            self.vida = vida
            self.tiempo_ultimo_disparo = 0
            self.cooldown_disparo = 1000 
            self.misiles = []
            self.direccion = 1
            imagen_original = pygame.image.load("resources/enemigo.png").convert_alpha()
            self.image = pygame.transform.scale(imagen_original, (200, 200))
            self.rect = self.image.get_rect(topleft=(self.x, self.y))
    
    def mover(self):
        self.x += 2 * self.direccion
        if self.x <= 100 or self.x >= ANCHO - 130:
            self.direccion *= -1
        self.rect.topleft = (self.x, self.y)

    def disparar(self, tiempo_actual):
        if tiempo_actual - self.tiempo_ultimo_disparo > self.cooldown_disparo:
            misil = Misil(self.x + 15, self.y + 30, 1.8, "abajo", "enemigo")
            self.misiles.append(misil)
            self.tiempo_ultimo_disparo = tiempo_actual

            
    def dibujar (self, pantalla):
            pantalla.blit(self.image, self.rect)


#DIBUJANDO LA VIDA DEL ENEMIGO Y JUGADOR
def dibujar_vida(pantalla, x, y, vida, max_vida):
        largo = 100
        alto = 15
        relleno = (vida / max_vida) * largo
        pygame.draw.rect(pantalla, (255, 0, 0), (x, y, largo, alto))          
        pygame.draw.rect(pantalla, (0, 255, 0), (x, y, relleno, alto))  


#CREANDO A LOS JUGADORES
jugador = Jugador(ANCHO//2, ALTO//2)
enemigo = Enemigo(750, 50, (255, 0, 0), 150)


corriendo = True

while corriendo:
     for evento in pygame.event.get():
          if evento.type == pygame.QUIT:
            corriendo = False
            #ESTABLECIENDO LA TECLA DEL MISIL
          if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                carpeta = Carpeta(jugador.x + 15, jugador.y, 4, "arriba", "jugador")
                jugador.carpetas.append(carpeta)
    #ESTABLECIENDO TECLAS DEL CONTROL DE JUEGO DEL JUGADOR
     teclas = pygame.key.get_pressed()
     
     if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            jugador.mover("izquierda")
     if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            jugador.mover("derecha")
     if teclas[pygame.K_UP] or teclas[pygame.K_w]:
            jugador.mover("arriba")
     if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
            jugador.mover("abajo")

    # COMPORTAMIENTO DEL MISIL
    ##POR CADA COLISION AL JUGADOR, EL MISIL LE MATA INSTANTANEAMENTE
     for misil in enemigo.misiles[:]:
        if misil.colision(jugador):
            jugador.vida = 0
            enemigo.misiles.remove(misil)

    #POR CADA COLISION DEL MISIL DEL JUGADOR AL ENEMIGO, LE RESTA VIDAS Y SUMA PUNTOS PARA PODER DAÑAR AL ENEMIGO
     for carpeta in jugador.carpetas[:]:
        if carpeta.colision(enemigo):
            jugador.puntos += 10  #PUNTOS ACUMULADOS POR GOLPE
            jugador.carpetas.remove(carpeta)

     if jugador.puntos >= 20: #MAXIMO DE PUNTOS PARA DAÑAR AL ENEMIGO
        enemigo.vida -= 10 #VIDA QUE LE SACA POR DAÑO
        jugador.puntos = 0 
     
                
    #DIBUJANDO LA PANTALLA
     pantalla.blit(fondo, (0, 0)) 
     jugador.dibujar(pantalla) 
     enemigo.dibujar(pantalla)

    #DIBUJANDO EL MISIL SI SE VUELVE ACTIVO
     for carpeta in jugador.carpetas[:]:
        carpeta.mover() 
        if not carpeta.activo:
            jugador.carpetas.remove(carpeta)
        else:
            carpeta.dibujar(pantalla)



     for misil in enemigo.misiles[:]:
        misil.mover()
        if not misil.activo:
            enemigo.misiles.remove(misil)
        else:
            misil.dibujar(pantalla)

     #APLICANDO TIEMPO (MS) PARA EL DISPARO POR INTERVALOS
     tiempo_actual = pygame.time.get_ticks()

    #LLAMANDO LA FUNCIÓN DE MOVIMIENTO DEL ENEMIGO Y SU DISPARO
     enemigo.mover()
     enemigo.disparar(tiempo_actual)

    
    #DIBUJANDO LA VIDA DEL JUGADOR Y ENEMIGO
     dibujar_vida(pantalla, 20, 20, jugador.vida, 100)
     texto_vida_j = fuente.render(f'{jugador.vida}', True, (255,255,255))
     pantalla.blit(texto_vida_j, (60, 18))

     dibujar_vida(pantalla, ANCHO - 120, 20, enemigo.vida, 150)
     texto_vida_e = fuente.render(f'{enemigo.vida}', True, (255,250,25))
     pantalla.blit(texto_vida_e, (ANCHO - 80, 18))

    #DIBUJANDO LOS PUNTOS ACUMULADOS
     texto_puntos = fuente.render(f'Puntos: {jugador.puntos}', True, (255, 255, 255))
     pantalla.blit(texto_puntos, (20, 50))

    #DIBUJANDO EL MENSAJE DE MUERTE O VICTORIA
     if jugador.vida <= 0:
        texto_muerte = fuente.render("¡Has morido, mortado, muertísimo! Fin del juego", True, (255, 0, 0))
        x = ANCHO // 2 - texto_muerte.get_width() // 2
        y = ALTO // 2
    
        pygame.draw.rect(pantalla, (255, 255, 255), (x - 10, y - 5, texto_muerte.get_width() + 20, texto_muerte.get_height() + 10))
        pantalla.blit(texto_muerte, (x, y))
        pygame.display.flip()
        pygame.time.delay(4000)
        corriendo = False

     if enemigo.vida <= 0:
        texto_muerte = fuente.render("Eliminaste a Werecho ¡Salvaste Asunción! Fin del juego", True, (255, 0, 0))
        x = ANCHO // 2 - texto_muerte.get_width() // 2
        y = ALTO // 2
    
        pygame.draw.rect(pantalla, (255, 255, 255), (x - 10, y - 5, texto_muerte.get_width() + 20, texto_muerte.get_height() + 10))
        pantalla.blit(texto_muerte, (x, y))
        pygame.display.flip()
        pygame.time.delay(5000)
        corriendo = False

    #ACTUALIZANDO LA PANTALLA CADA VEZ
     pygame.display.flip()

pygame.quit()
