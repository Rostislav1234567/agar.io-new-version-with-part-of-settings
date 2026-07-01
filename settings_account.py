import pygame




def draw_settings_account(screen, content_x, content_y, content_w, content_h):
    tiny = pygame.font.SysFont("Arial", 13)
    small = pygame.font.SysFont("Arial", 15, bold=True)
    title_f = pygame.font.SysFont("Arial", 14, bold=True)





    # =====  АВАТАРКА =======
    avatar_x = content_x + 36
    avatar_y = content_y + 20
    avatar_r = 40


    # ==== завантажуємо фото

    try:
        avatar_img = pygame.image.load("avatar.jpeg").convert_alpha()
        size = avatar_r * 2
        scaled = pygame.transform.smoothscale(avatar_img, (size, size))


        # кругла маска =======
        mask = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.circle(mask, (255, 255, 255, 255), (avatar_r, avatar_r), avatar_r)
        scaled.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)




        # рамка ===
        pygame.draw.circle(screen, (0, 0, 0), (avatar_x, avatar_y), avatar_r +3)
        screen.blit(scaled, (avatar_x - avatar_r, avatar_y - avatar_r))
        pygame.draw.circle(screen, (120, 70, 255), (avatar_x, avatar_y), avatar_r + 3, 3)


    except:
        pygame.draw.circle(screen, (50, 50, 80), (avatar_x, avatar_y), avatar_r)
        pygame.draw.circle(screen, (120, 70, 255), (avatar_x, avatar_y), avatar_r, 3)

        af = pygame.font.SysFont("Arial", 28, bold=True)
        initials = af.render("VS", True, (180, 140, 255))
        screen.blit(initials, (avatar_x - initials.get_width() // 2,
                               avatar_y - initials.get_height() // 2))






    # ===== ІМ'Я І EMAIL ===========
    name_f = pygame.font.SysFont("Arial", 20, bold=True)
    name_txt = name_f.render("Vasyl Stepanenko", True, (220, 220, 255))
    screen.blit(name_txt, (avatar_x + avatar_r + 20, avatar_y - 16))



    email_txt = tiny.render("vasyl.stepanenko@gmail.com", True, (120, 120, 160))
    screen.blit(email_txt, (avatar_x + avatar_r + 20, avatar_y + 8))



    date_txt = tiny.render("Гравець з 12.03.2024", True, (100, 100, 140))
    screen.blit(date_txt, (avatar_x + avatar_r + 20, avatar_y + 24))








    # ==== ІНФО РЯДКИ ===========
    pygame.draw.line(screen, (50, 50, 80),
                     (content_x + 16, content_y + 100),
                     (content_x + content_w - 16, content_y + 100), 1)




    info_title = title_f.render("Особиста інформація", True, (180, 180, 255))
    screen.blit(info_title, (content_x + 16, content_y + 112))



    info_rows = [
        ("Імя", "Василь"),
        ("Прізвище", "Степаненко"),
        ("Дата народження", "14.08.2003"),
        ("Країна", "Україна"),
        ("Нікнейм у грі", "VasyaS_UA"),
    ]


    for i, (label, value) in enumerate(info_rows):
        row_y = content_y + 140 + i * 52
        row_rect = pygame.Rect(content_x + 16, row_y, content_w - 32, 40)



        pygame.draw.rect(screen, (22, 22, 38), row_rect, border_radius=10)
        pygame.draw.rect(screen, (50, 50, 80), row_rect, 1, border_radius=10)


        lbl = tiny.render(label, True, (140, 140, 180))
        screen.blit(lbl, (row_rect.x + 14, row_rect.centery - lbl.get_height() // 2))


        val = small.render(value, True, (200, 200, 255))
        screen.blit(val, (row_rect.right - val.get_width() - 14,
                          row_rect.centery - val.get_height() // 2))
































