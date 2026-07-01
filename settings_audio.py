import pygame
import math



def draw_settings_audio(screen, content_x, content_y, content_w, content_h):
    tiny = pygame.font.SysFont("Arial", 13)
    small = pygame.font.SysFont("Arial", 15, bold=True)
    t = pygame.time.get_ticks() * 0.001



    spk1_x = content_x + content_w // 2 - 80
    spk2_x = content_x + content_w // 2 + 80
    spk_y = content_y + 100


    for spk_x in [spk1_x, spk2_x]:
        pygame.draw.rect(screen, (30, 30, 50), (spk_x - 25, spk_y - 40, 50, 70), border_radius=8)
        pygame.draw.rect(screen, (80, 80, 120), (spk_x - 25, spk_y - 40, 50, 70), 2, border_radius=8)
        pygame.draw.circle(screen, (20, 20, 40), (spk_x, spk_y), 18)
        pygame.draw.circle(screen, (100, 100, 180), (spk_x, spk_y), 18, 2)
        pygame.draw.circle(screen, (60, 60, 100), (spk_x, spk_y), 10)
        pygame.draw.circle(screen, (120, 70, 255), (spk_x, spk_y), 4)
        pygame.draw.rect(screen, (50, 50, 80), (spk_x - 10, spk_y + 32, 20, 8), border_radius=4)



    for i in range(6):
        nx = content_x + 40 + i * (content_w // 7)
        ny = content_y + 100 + int(math.sin(t * 1.5 + i) * 18)
        alpha = abs(math.sin(t * 0.8 + i * 0.5))
        nf = pygame.font.SysFont("Arial", 20, bold=True)
        nt = nf.render("~", True, (int(100 + 120 * alpha), int(50 + 50 * alpha), 255))
        screen.blit(nt, (nx, ny))



    knob_x = content_x + content_w // 2
    knob_y = content_y + 100
    knob_angle = t * 40 % 360
    pygame.draw.circle(screen, (30, 30, 50), (knob_x, knob_y), 22)
    pygame.draw.circle(screen, (120, 70, 255), (knob_x, knob_y), 22, 3)
    kx = knob_x + int(math.cos(math.radians(knob_angle - 90)) * 14)
    ky = knob_y + int(math.sin(math.radians(knob_angle - 90)) * 14)
    pygame.draw.line(screen, (200, 150, 255), (knob_x, knob_y), (kx, ky), 3)
    pygame.draw.circle(screen, (120, 70, 255), (knob_x, knob_y), 5)
    lbl = tiny.render("Huchnist", True, (120, 120, 180))
    screen.blit(lbl, (knob_x - lbl.get_width() // 2, knob_y + 28))



    toggles = [
        ("Звуки гри", True),
        ("Музика", False),
        ("Звуки меню", True),
        ("Сповіщення", False),
    ]


    for i, (name, state) in enumerate(toggles):
        row_y = content_y + 165 + i * 48
        row_rect = pygame.Rect(content_x + 16, row_y, content_w - 32, 40)
        pygame.draw.rect(screen, (25, 25, 42), row_rect, border_radius=10)
        pygame.draw.rect(screen, (50, 50, 80), row_rect, 1, border_radius=10)
        label = small.render(name, True, (200, 200, 255))
        screen.blit(label, (row_rect.x + 16, row_rect.centery - label.get_height() // 2))
        tog_x = row_rect.right - 56
        tog_y = row_rect.centery - 10
        tog_color = (120, 70, 255) if state else(60, 60, 80)
        pygame.draw.rect(screen, tog_color, (tog_x, tog_y, 36, 20), border_radius=10)
        circle_x = tog_x + (26 if state else 10)
        pygame.draw.circle(screen, (255, 255, 255), (circle_x, tog_y + 10), 8)
        
        
        
        
    sliders = [
        ("Гучність звуку", 70),
        ("ГУчність музики", 40),
    ]



    for i, (name, val) in enumerate(sliders):
        row_y = content_y + 370 + i * 52
        label = small.render(name, True, (180, 180, 220))
        screen.blit(label, (content_x + 16, row_y))
        bar_x = content_x + 16
        bar_y = row_y + 26
        bar_w = content_w - 32
        pygame.draw.rect(screen, (30, 30, 50), (bar_x, bar_y, bar_w, 8), border_radius=4)
        fill_w = int(bar_w * val / 100)
        pygame.draw.rect(screen, (120, 70, 255), (bar_x, bar_y, fill_w, 8), border_radius=4)
        pygame.draw.circle(screen, (200, 150, 255), (bar_x + fill_w, bar_y + 4), 10)






































