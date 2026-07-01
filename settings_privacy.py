import pygame


def draw_settings_privacy(screen, content_x, content_y, content_w, content_h):
    tiny = pygame.font.SysFont("Arial", 13)
    small = pygame.font.SysFont("Arial", 15, bold=True)
    title_f = pygame.font.SysFont("Arial", 14, bold=True)




    # ====  ІНФО КАРТКИ ========
    info_cards = [
        ("ID Гравця", "#UA-2841-9XKZ", (100, 150, 255)),
        ("Крайній вхід", "29.06.2026 - 10:15", (100, 200, 150)),
        ("Версія гри", "v2.4.1", (200, 150, 100)),
        ("Регіон сервера", "EU-West", (150, 100, 255)),
        ("Шифрування даних", "Active", (100, 220, 100)),
    ]



    for i, (label, value, color) in enumerate(info_cards):
        card_x = content_x + 16
        card_y = content_y + 16 + i * 52
        card_w = content_w - 32
        card_h = 44





        pygame.draw.rect(screen, (22, 22, 38),
                         (card_x, card_y, card_w, card_h), border_radius=10)
        pygame.draw.rect(screen, (50, 50, 80),
                         (card_x, card_y, card_w, card_h), 1, border_radius=10)

        lbl = tiny.render(label, True, (140, 140, 180))
        screen.blit(lbl, (card_x + 14, card_y + 8))
        val = small.render(value, True, color)
        screen.blit(val, (card_x + card_w - val.get_width() - 14,
                          card_y + card_h // 2 - val.get_height() // 2))







    # ====== ТОГЛИ БЕЗПЕКИ ========
    sec_label = title_f.render("Безпека" ,True, (180, 180, 255))
    screen.blit(sec_label, (content_x + 16, content_y + 290))




    toggles = [
        ("Двофакторна автентифікація", False),
        ("Збереження статистики", True),
        ("Показувати профіль іншим", True),
    ]




    for i, (name, state) in enumerate(toggles):
        row_y = content_y + 316 + i * 52
        row_rect = pygame.Rect(content_x + 16 ,row_y, content_w - 32, 40)





        pygame.draw.rect(screen, (25, 25, 42), row_rect, border_radius=10)
        pygame.draw.rect(screen, (50, 50, 80), row_rect, 1, border_radius=10)


        label = small.render(name, True, (200, 200, 255))
        screen.blit(label, (row_rect.x + 16,
                            row_rect.centery - label.get_height() // 2))



        tog_x = row_rect.right - 56
        tog_y = row_rect.centery - 10
        tog_color = (120, 70, 255) if state else (60, 60, 80)
        pygame.draw.rect(screen, tog_color, (tog_x, tog_y, 36, 20), border_radius=10)
        circle_x = tog_x + (26 if state else 10)
        pygame.draw.circle(screen, (255, 255, 255), (circle_x, tog_y + 10), 8)
























