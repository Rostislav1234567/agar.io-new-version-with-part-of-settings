import pygame
from settings_audio import draw_settings_audio
from settings_privacy import draw_settings_privacy
from settings_account import draw_settings_account
from settings_bind import draw_settings_bind
SETTINGS_TAB = ["audio"]



def draw_settings(screen, WIDTH, HEIGHT):
    screen.fill((12, 12, 12))



    panel_x = 40
    panel_y = 80
    panel_w = 200
    panel_h = HEIGHT - 120



    pygame.draw.rect(screen, (18, 18, 30), (panel_x, panel_y, panel_w, panel_h), border_radius=14)
    pygame.draw.rect(screen, (50, 50, 80), (panel_x, panel_y, panel_w, panel_h), 1, border_radius=14)


    sf = pygame.font.SysFont("Arial", 11, bold=True)
    lbl = sf.render("Налаштування", True, (100, 100, 140))
    screen.blit(lbl, (panel_x + 16, panel_y + 14))



    tabs = [
        ("audio", "Звук і аудіо"),
        ("privacy", "Конфіденційнсть"),
        ("account", "Акаунт"),
        ("bind", "Прив'язка"),
        ("quality", "Якість картинки"),
        ("achievements", "Досягнення"),
        ("rules", "Правила"),

    ]

    tab_rects = []
    for i, (tab_id, tab_label) in enumerate(tabs):
        r = pygame.Rect(panel_x + 8, panel_y + 38 + i * 52, panel_w - 16, 44)
        is_active = SETTINGS_TAB[0] == tab_id


        if is_active:
            pygame.draw.rect(screen, (30, 30, 50), r, border_radius=10)
            pygame.draw.rect(screen, (120, 70, 255), r, 2, border_radius=10)
            pygame.draw.rect(screen, (120, 70, 255),
                             pygame.Rect(panel_x + 8, r.y + 8, 3, 28), border_radius=2)


        else:
            hover = r.collidepoint(pygame.mouse.get_pos())
            pygame.draw.rect(screen, (25, 25, 40) if hover else (18, 18, 30), r, border_radius=10)



        tf = pygame.font.SysFont("Arial", 13, bold=is_active)#
        color = (220, 220, 255) if is_active else (140, 140, 180) #
        txt = tf.render(tab_label, True, color)#
        screen.blit(txt, (r.x + 16, r.centery - txt.get_height() // 2))#
        tab_rects.append((r, tab_id))#




    content_x = panel_x + panel_w + 20
    content_y = panel_y
    content_w = WIDTH - content_x - 40
    content_h = panel_h




    pygame.draw.rect(screen, (18, 18, 30), (content_x, content_y, content_w, content_h), border_radius=14)
    pygame.draw.rect(screen, (50, 50, 80), (content_x, content_y, content_w, content_h), 1, border_radius=14)


    tab_names = {
        "audio": "Звук і аудіо",
        "privacy": "Конфіденційнсть",
        "account": "Акаунт",
        "bind": "Прив'язка",
        "quality":  "Якість картинки",
        "achievements":  "Досягнення",
        "rules": "Правила",
    }



    title_f = pygame.font.SysFont("Arial", 22, bold=True)
    title = title_f.render(tab_names.get(SETTINGS_TAB[0], ""), True, (220, 220, 255))
    screen.blit(title, (content_x + 20, content_y + 18))


    pygame.draw.line(screen, (50, 50, 80),
                     (content_x + 16, content_y + 52),
                     (content_x + content_w - 16, content_y + 52), 1)



    if SETTINGS_TAB[0] == "audio":
        draw_settings_audio(screen, content_x, content_y + 60, content_w, content_h - 60)
    if SETTINGS_TAB[0] == "privacy":
        draw_settings_privacy(screen, content_x, content_y + 60, content_w, content_h - 60)
    if SETTINGS_TAB[0] == "account":
        draw_settings_account(screen, content_x, content_y + 60, content_w, content_h - 60)
    if SETTINGS_TAB[0] == "bind":
        draw_settings_bind(screen, content_x, content_y + 60, content_w, content_h - 60)




    back_rect = pygame.Rect(panel_x, panel_y - 50, 44, 36)
    pygame.draw.rect(screen, (40, 40, 60), back_rect, border_radius=10)
    pygame.draw.rect(screen, (40, 80, 120), back_rect, 1, border_radius=10)
    arrow = pygame.font.SysFont("Arial", 18, bold=True).render("<-", True, (200, 200, 255))
    screen.blit(arrow, (back_rect.centerx - arrow.get_width() // 2, back_rect.centery - arrow.get_height() // 2))




    return tab_rects, back_rect, content_w, content_y, content_w, content_h





























































































