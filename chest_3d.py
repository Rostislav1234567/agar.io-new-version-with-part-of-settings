import pygame
import math
import random

# ===== 3D КУБА З БУБЛИКАМИ =====
# Вершини куба (від -1 до 1)
CUBE_VERTICES = [
    (-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1),
    (-1, -1,  1), (1, -1,  1), (1, 1,  1), (-1, 1,  1),
]

CUBE_FACES = [
    (0,1,2,3), # задня
    (4,5,6,7), # передня
    (0,1,5,4), # низ
    (2,3,7,6), # верх
    (0,3,7,4), # ліво
    (1,2,6,5), # право
]

FACE_COLORS = [
    (120, 60, 220),   # фіолетовий
    (140, 80, 255),   # світло-фіолетовий
    (80,  40, 180),   # темно-фіолетовий
    (160, 100, 255),  # лавандовий
    (100, 50, 200),   # середній фіолетовий
    (180, 120, 255),  # блідо-фіолетовий
]

FACE_NORMALS = [
    (0, 0, -1), (0, 0, 1),
    (0, -1, 0), (0, 1, 0),
    (-1, 0, 0), (1, 0, 0),
]


def rotate_point(x, y, z, rx, ry, rz):
    # Rotate X
    cos_x, sin_x = math.cos(rx), math.sin(rx)
    y, z = y * cos_x - z * sin_x, y * sin_x + z * cos_x
    # Rotate Y
    cos_y, sin_y = math.cos(ry), math.sin(ry)
    x, z = x * cos_y + z * sin_y, -x * sin_y + z * cos_y
    # Rotate Z
    cos_z, sin_z = math.cos(rz), math.sin(rz)
    x, y = x * cos_z - y * sin_z, x * sin_z + y * cos_z
    return x, y, z


def project(x, y, z, cx, cy, scale, fov=4.0):
    z_off = fov
    factor = scale / (z + z_off)
    sx = int(cx + x * factor)
    sy = int(cy - y * factor)
    return sx, sy


def draw_torus_on_face(surface, cx, cy, rx, ry, rz,
                       face_idx, scale, color, angle_offset=0):
    """Малює бублик (еліпс) на центрі грані куба."""
    # Центри граней у локальних координатах
    face_centers = [
        (0, 0, -1), (0, 0, 1),
        (0, -1, 0), (0, 1, 0),
        (-1, 0, 0), (1, 0, 0),
    ]
    fc = face_centers[face_idx]
    fx, fy, fz = rotate_point(fc[0], fc[1], fc[2], rx, ry, rz)

    # Перевіряємо чи грань видима (facing camera)
    if fz + 4.0 < 0.1:
        return

    # Проектуємо центр грані
    px, py = project(fx, fy, fz, cx, cy, scale)

    # Розмір бублика залежить від відстані
    z_off = 4.0
    dist_factor = scale / (fz + z_off)
    r_outer = int(dist_factor * 0.55)
    r_inner = int(dist_factor * 0.28)

    if r_outer < 4:
        return

    # Визначаємо орієнтацію еліпса
    normal = FACE_NORMALS[face_idx]
    nx, ny, nz = rotate_point(normal[0], normal[1], normal[2], rx, ry, rz)

    # Малюємо зовнішнє кільце
    bright = tuple(min(255, c + 60) for c in color)
    dark = tuple(max(0, c - 40) for c in color)

    # Зовнішній еліпс
    tilt_x = abs(nx) * 0.3 + 0.7
    tilt_y = abs(ny) * 0.3 + 0.7

    w_outer = max(4, int(r_outer * 2 * tilt_x))
    h_outer = max(4, int(r_outer * 2 * tilt_y))
    w_inner = max(2, int(r_inner * 2 * tilt_x))
    h_inner = max(2, int(r_inner * 2 * tilt_y))

    # Тінь
    shadow_surf = pygame.Surface((w_outer + 4, h_outer + 4), pygame.SRCALPHA)
    pygame.draw.ellipse(shadow_surf, (0, 0, 0, 80),
                        (0, 0, w_outer + 4, h_outer + 4))
    surface.blit(shadow_surf, (px - w_outer//2 - 2 + 3,
                               py - h_outer//2 - 2 + 3))

    # Зовнішній бублик
    pygame.draw.ellipse(surface, dark,
                        (px - w_outer//2, py - h_outer//2, w_outer, h_outer))
    pygame.draw.ellipse(surface, bright,
                        (px - w_outer//2, py - h_outer//2, w_outer, h_outer), 2)

    # Внутрішній отвір (темний)
    if w_inner > 4 and h_inner > 4:
        hole_color = tuple(max(0, c - 80) for c in color)
        pygame.draw.ellipse(surface, hole_color,
                            (px - w_inner//2, py - h_inner//2,
                             w_inner, h_inner))


def draw_3d_chest(surface, cx, cy, rx, ry, rz, scale=120,
                  base_color=(130, 60, 220), open_amount=0.0):
    """
    Малює 3D ящик з бубликами.
    open_amount: 0.0 = закритий, 1.0 = повністю відкритий (кришка піднята)
    """
    # Проектуємо всі вершини
    projected = []
    rotated_z = []
    for vx, vy, vz in CUBE_VERTICES:
        rx2, ry2, rz2 = rotate_point(vx, vy, vz, rx, ry, rz)
        px, py = project(rx2, ry2, rz2, cx, cy, scale)
        projected.append((px, py))
        rotated_z.append(rz2)

    # Сортуємо грані по глибині (painter's algorithm)
    face_depths = []
    for i, face in enumerate(CUBE_FACES):
        avg_z = sum(rotated_z[v] for v in face) / 4
        face_depths.append((avg_z, i))
    face_depths.sort()

    # Малюємо грані
    for avg_z, i in face_depths:
        face = CUBE_FACES[i]
        pts = [projected[v] for v in face]

        # Визначаємо нормаль для освітлення
        nx, ny, nz = rotate_point(
            FACE_NORMALS[i][0],
            FACE_NORMALS[i][1],
            FACE_NORMALS[i][2],
            rx, ry, rz
        )

        # Бекфейс-каллінг
        if nz < -0.1:
            continue

        # Освітлення
        light = max(0.4, min(1.0, 0.5 + nz * 0.6 + ny * 0.2))
        r = int(base_color[0] * light)
        g = int(base_color[1] * light)
        b = int(base_color[2] * light)
        color = (
            min(255, r),
            min(255, g),
            min(255, b)
        )

        # Малюємо грань
        pygame.draw.polygon(surface, color, pts)

        # Рамка грані
        edge_color = tuple(min(255, c + 40) for c in color)
        pygame.draw.polygon(surface, edge_color, pts, 2)

        # Малюємо бублик на грані
        draw_torus_on_face(surface, cx, cy, rx, ry, rz, i,
                           scale, base_color)

    # Замок по центру
    lock_x, lock_y = cx, cy
    # Знаходимо центр передньої грані
    front_pts = [projected[v] for v in CUBE_FACES[1]]
    fnx, fny, fnz = rotate_point(0, 0, 1, rx, ry, rz)
    if fnz > 0:
        fc_x = sum(p[0] for p in front_pts) // 4
        fc_y = sum(p[1] for p in front_pts) // 4
        z_factor = scale / (fnz + 4.0)
        lock_r = max(3, int(z_factor * 0.18))
        # Тіло замка
        pygame.draw.rect(surface, (220, 180, 0),
                         (fc_x - lock_r, fc_y - lock_r//2,
                          lock_r*2, lock_r + lock_r//2),
                         border_radius=lock_r//2)
        # Дужка замка
        pygame.draw.arc(surface, (255, 220, 50),
                        (fc_x - lock_r + 2, fc_y - lock_r*2,
                         lock_r*2 - 4, lock_r*2),
                        0, math.pi, max(1, lock_r//3))


def draw_glow_background(surface, cx, cy, radius, color, intensity=1.0):
    """Малює красивий ореол за ящиком."""
    for i in range(8, 0, -1):
        r = int(radius * i / 4)
        alpha = int(30 * intensity * (1 - i/10))
        glow = pygame.Surface((r*2, r*2), pygame.SRCALPHA)
        pygame.draw.circle(glow, (*color, alpha), (r, r), r)
        surface.blit(glow, (cx - r, cy - r))


def draw_rays(surface, cx, cy, angle_offset, color, width, height):
    """Малює промені від центру."""
    num_rays = 12
    for i in range(num_rays):
        angle = math.radians(angle_offset + i * (360 / num_rays))
        length = max(width, height)
        end_x = cx + math.cos(angle) * length
        end_y = cy + math.sin(angle) * length

        ray_surf = pygame.Surface((width, height), pygame.SRCALPHA)
        pygame.draw.line(ray_surf, (*color, 15),
                         (cx, cy), (int(end_x), int(end_y)), 3)
        surface.blit(ray_surf, (0, 0))


# ===== ОНОВЛЕНА ФУНКЦІЯ АНІМАЦІЇ КЕЙСА =====
def draw_chest_animation_3d(screen, chest_anim, skins, loaded_skins,
                             rarity_colors, WIDTH, HEIGHT, font):
    """
    Замінює стару draw_chest_animation() на 3D версію.
    Вставте цю функцію у свій main.py замість draw_chest_animation()
    """
    ca = chest_anim
    cx, cy = WIDTH // 2, HEIGHT // 2

    # Темний оверлей
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 10, 210))
    screen.blit(overlay, (0, 0))

    ca["timer"] += 1
    t = ca["timer"]

    # ===== ФАЗА 0: Ящик крутиться =====
    if ca["phase"] == 0:
        ca["angle"] += 0.05  # швидкість обертання

        # Промені позаду
        ray_angle = t * 0.5
        for i in range(16):
            angle = math.radians(ray_angle + i * 22.5)
            length = max(WIDTH, HEIGHT)
            end_x = cx + math.cos(angle) * length
            end_y = cy + math.sin(angle) * length
            ray_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            pygame.draw.line(ray_surf, (100, 40, 200, 12),
                             (cx, cy), (int(end_x), int(end_y)), 4)
            screen.blit(ray_surf, (0, 0))

        # Ореол
        draw_glow_background(screen, cx, cy, 200,
                             (140, 60, 255), intensity=1.2)

        # Пульсуючий зовнішній круг
        pulse = math.sin(t * 0.08) * 20
        ring_r = int(160 + pulse)
        ring_surf = pygame.Surface((ring_r*2+4, ring_r*2+4), pygame.SRCALPHA)
        pygame.draw.circle(ring_surf, (180, 80, 255, 60),
                           (ring_r+2, ring_r+2), ring_r, 3)
        screen.blit(ring_surf, (cx - ring_r - 2, cy - ring_r - 2))

        # 3D Ящик
        ry = ca["angle"]
        rx = math.sin(t * 0.03) * 0.3 + 0.4
        draw_3d_chest(screen, cx, cy, rx, ry, 0,
                      scale=130, base_color=(130, 60, 220))

        # Іскри
        if random.random() < 0.3:
            ca["particles"].append({
                "x": float(cx + random.randint(-80, 80)),
                "y": float(cy + random.randint(-80, 80)),
                "vx": random.uniform(-3, 3),
                "vy": random.uniform(-5, -1),
                "color": random.choice([
                    (255, 200, 50), (200, 100, 255),
                    (100, 200, 255), (255, 150, 50)
                ]),
                "size": random.randint(3, 7),
                "life": 1.0,
            })

        # Частинки
        for p in ca["particles"][:]:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["vy"] += 0.15
            p["life"] -= 0.025
            if p["life"] <= 0:
                ca["particles"].remove(p)
                continue
            size = max(1, int(p["size"] * p["life"]))
            alpha = int(255 * p["life"])
            ps = pygame.Surface((size*2, size*2), pygame.SRCALPHA)
            pygame.draw.circle(ps, (*p["color"], alpha), (size, size), size)
            screen.blit(ps, (int(p["x"]) - size, int(p["y"]) - size))

        # Прогрес бар
        bar_w = 320
        bar_h = 10
        bar_x = cx - bar_w // 2
        bar_y = cy + 175
        pygame.draw.rect(screen, (30, 20, 60),
                         (bar_x, bar_y, bar_w, bar_h), border_radius=5)
        progress = min(t / 180, 1.0)
        pygame.draw.rect(screen, (180, 80, 255),
                         (bar_x, bar_y, int(bar_w * progress), bar_h),
                         border_radius=5)
        # Блиск на прогрес барі
        shine_x = bar_x + int(bar_w * progress) - 8
        if shine_x > bar_x:
            pygame.draw.rect(screen, (220, 150, 255),
                             (shine_x, bar_y, 8, bar_h), border_radius=5)

        # Текст
        tf = pygame.font.SysFont("Arial", 24, bold=True)
        txt = tf.render("Відкриваємо кейс...", True, (200, 150, 255))
        screen.blit(txt, (cx - txt.get_width()//2, cy + 155))

        if t > 180:
            ca["phase"] = 1
            ca["timer"] = 0
            ca["lid_offset"] = 0
            # Великий вибух частинок
            for _ in range(60):
                ca["particles"].append({
                    "x": float(cx),
                    "y": float(cy),
                    "vx": random.uniform(-10, 10),
                    "vy": random.uniform(-14, -2),
                    "color": random.choice([
                        (255, 200, 0), (200, 80, 255),
                        (0, 220, 180), (255, 100, 150),
                        (100, 200, 255), (255, 160, 0)
                    ]),
                    "size": random.randint(5, 12),
                    "life": 1.0,
                })
        return None, None

    # ===== ФАЗА 1: Відкривається =====
    if ca["phase"] == 1:
        ca["lid_offset"] = min(ca.get("lid_offset", 0) + 5, 120)
        lo = ca["lid_offset"]

        # Ореол збільшується
        glow_r = 200 + lo
        draw_glow_background(screen, cx, cy, glow_r,
                             (255, 200, 50), intensity=lo/120)

        # Ящик з відкритою кришкою
        rx = 0.4 + lo * 0.005
        ry = ca["angle"]
        draw_3d_chest(screen, cx, cy + lo//3, rx, ry, 0,
                      scale=130, base_color=(130, 60, 220),
                      open_amount=lo/120)

        # Світло що б'є з ящика вгору
        light_h = lo * 3
        light_surf = pygame.Surface((120, light_h + 10), pygame.SRCALPHA)
        for lh in range(light_h):
            alpha = int(180 * (1 - lh/light_h) * (lo/120))
            pygame.draw.line(light_surf, (255, 220, 100, alpha),
                             (60, lh), (60, lh+1), 40)
        screen.blit(light_surf, (cx - 60, cy - light_h - 20))

        # Частинки
        for p in ca["particles"][:]:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["vy"] += 0.2
            p["life"] -= 0.018
            if p["life"] <= 0:
                ca["particles"].remove(p)
                continue
            size = max(1, int(p["size"] * p["life"]))
            alpha = int(255 * p["life"])
            ps = pygame.Surface((size*2, size*2), pygame.SRCALPHA)
            pygame.draw.circle(ps, (*p["color"], alpha), (size, size), size)
            screen.blit(ps, (int(p["x"]) - size, int(p["y"]) - size))

        if lo >= 120:
            ca["phase"] = 2
            ca["timer"] = 0
        return None, None

    # ===== ФАЗА 2: Результат =====
    if ca["phase"] == 2:
        ca["timer"] += 1
        skin_name = ca["result_skin"]
        if not skin_name or skin_name not in skins:
            return None, None

        rarity = skins[skin_name].get("rarity", "none")
        glow = rarity_colors.get(rarity, (255, 255, 255))
        price = skins[skin_name].get("price", 0)
        refund = price // 2
        is_dup = ca["is_duplicate"]

        # Анімація появи карточки
        scale_anim = min(ca["timer"] / 25, 1.0)
        card_w = int(300 * scale_anim)
        card_h = int(400 * scale_anim)
        if card_w < 10:
            return None, None

        # Фоновий ореол кольору рарності
        draw_glow_background(screen, cx, cy, 250, glow, intensity=0.8)

        # Промені кольору рарності
        for i in range(12):
            angle = math.radians(t * 0.3 + i * 30)
            length = max(WIDTH, HEIGHT)
            end_x = cx + math.cos(angle) * length
            end_y = cy + math.sin(angle) * length
            ray_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            pygame.draw.line(ray_surf, (*glow, 8),
                             (cx, cy), (int(end_x), int(end_y)), 5)
            screen.blit(ray_surf, (0, 0))

        # Карточка
        card_x = cx - card_w // 2
        card_y = cy - card_h // 2

        # Тінь карточки
        shadow = pygame.Surface((card_w + 20, card_h + 20), pygame.SRCALPHA)
        pygame.draw.rect(shadow, (0, 0, 0, 100),
                         (0, 0, card_w + 20, card_h + 20), border_radius=24)
        screen.blit(shadow, (card_x - 5, card_y + 10))

        # Фон карточки
        pygame.draw.rect(screen, (12, 8, 28),
                         (card_x, card_y, card_w, card_h), border_radius=20)

        # Верхня смужка кольору рарності
        pygame.draw.rect(screen, glow,
                         (card_x, card_y, card_w, 8), border_radius=4)

        # Рамка
        pygame.draw.rect(screen, glow,
                         (card_x, card_y, card_w, card_h), 3, border_radius=20)

        # Подвійна рамка для legendary/gold
        if rarity in ("legendary", "gold") and card_w > 50:
            dim_glow = tuple(c // 3 for c in glow)
            pygame.draw.rect(screen, dim_glow,
                             (card_x - 4, card_y - 4,
                              card_w + 8, card_h + 8),
                             2, border_radius=24)

        if card_w > 100:
            # Зображення скіна
            img_size = int(140 * scale_anim)
            if skin_name in loaded_skins and img_size > 20:
                img = loaded_skins[skin_name]
                scaled_img = pygame.transform.smoothscale(
                    img, (img_size, img_size))

                # Круглий ореол за скіном
                glow_surf = pygame.Surface(
                    (img_size + 40, img_size + 40), pygame.SRCALPHA)
                pygame.draw.circle(glow_surf, (*glow, 60),
                                   (img_size//2 + 20, img_size//2 + 20),
                                   img_size//2 + 20)
                screen.blit(glow_surf,
                            (cx - img_size//2 - 20,
                             card_y + int(20 * scale_anim)))

                # Маска (круглий скін)
                mask = pygame.Surface((img_size, img_size), pygame.SRCALPHA)
                pygame.draw.circle(mask, (255,255,255,255),
                                   (img_size//2, img_size//2), img_size//2)
                scaled_img.blit(mask, (0,0),
                                special_flags=pygame.BLEND_RGBA_MULT)
                screen.blit(scaled_img,
                            (cx - img_size//2,
                             card_y + int(20 * scale_anim)))

                # Рамка навколо скіна
                pygame.draw.circle(screen, glow,
                                   (cx, card_y + int(20*scale_anim) + img_size//2),
                                   img_size//2 + 3, 2)

            # Назва скіна
            if card_w > 150:
                nf = pygame.font.SysFont("Arial", int(24 * scale_anim), bold=True)
                nt = nf.render(skin_name.upper(), True, (255, 255, 255))
                screen.blit(nt, (cx - nt.get_width()//2,
                                 card_y + int(185 * scale_anim)))

                # Рарність
                rf = pygame.font.SysFont("Arial", int(16 * scale_anim), bold=True)
                rt = rf.render(rarity.upper(), True, glow)
                screen.blit(rt, (cx - rt.get_width()//2,
                                 card_y + int(215 * scale_anim)))

                # Роздільник
                pygame.draw.line(screen,
                                 tuple(c//2 for c in glow),
                                 (card_x + 20, card_y + int(240*scale_anim)),
                                 (card_x + card_w - 20,
                                  card_y + int(240*scale_anim)), 1)

                # Властивості
                pf = pygame.font.SysFont("Arial", int(13 * scale_anim))
                props = [
                    ("Рарність", rarity.capitalize(), glow),
                    ("Ціна", f"{price}", (255, 210, 50)),
                    ("Статус",
                     "Дублікат!" if is_dup else "Новий!",
                     (255,120,50) if is_dup else (0,220,100)),
                ]
                for j, (label, val, col) in enumerate(props):
                    yp = card_y + int((255 + j*24)*scale_anim)
                    screen.blit(pf.render(label, True, (150,150,180)),
                                (card_x + 16, yp))
                    vt = pf.render(val, True, col)
                    screen.blit(vt, (card_x + card_w - vt.get_width() - 16, yp))

        # Частинки продовжують летіти
        for p in ca["particles"][:]:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["vy"] += 0.15
            p["life"] -= 0.012
            if p["life"] <= 0:
                ca["particles"].remove(p)
                continue
            size = max(1, int(p["size"] * p["life"]))
            alpha = int(255 * p["life"])
            ps = pygame.Surface((size*2, size*2), pygame.SRCALPHA)
            pygame.draw.circle(ps, (*p["color"], alpha), (size, size), size)
            screen.blit(ps, (int(p["x"]) - size, int(p["y"]) - size))

        # Кнопки
        close_btn = None
        exchange_btn = None
        if ca["timer"] > 20 and card_w > 220:
            btn_y = card_y + card_h - int(55 * scale_anim)
            btn_h = int(40 * scale_anim)

            if is_dup and refund > 0:
                close_btn = pygame.Rect(card_x + 12, btn_y,
                                        int((card_w-32)*0.55), btn_h)
            else:
                close_btn = pygame.Rect(card_x + 12, btn_y,
                                        card_w - 24, btn_h)

            pygame.draw.rect(screen, (0, 180, 80), close_btn, border_radius=12)
            pygame.draw.rect(screen, (100,255,150), close_btn, 2, border_radius=12)
            cf = pygame.font.SysFont("Arial", int(15*scale_anim), bold=True)
            ct = cf.render("✓ ЗАБРАТИ", True, (255,255,255))
            screen.blit(ct, (close_btn.centerx - ct.get_width()//2,
                             close_btn.centery - ct.get_height()//2))

            if is_dup and refund > 0:
                exchange_btn = pygame.Rect(
                    close_btn.right + 8, btn_y,
                    card_w - close_btn.width - 32, btn_h)
                pygame.draw.rect(screen, (180,120,0),
                                 exchange_btn, border_radius=12)
                pygame.draw.rect(screen, (255,200,50),
                                 exchange_btn, 2, border_radius=12)
                et = cf.render(f"+{refund}", True, (255,255,255))
                screen.blit(et, (exchange_btn.centerx - et.get_width()//2,
                                 exchange_btn.centery - et.get_height()//2))

        return close_btn, exchange_btn

    return None, None







def draw_shop_case_3d(surface, cx, cy, size, color, color2, angle, label, price,tiny_font, rim_color):
    w = size
    h = size
    half = h // 2
    pulse = math.sin(angle * 2) * 3



    # Тінь
    shadow = pygame.Surface((w + 10, h + 10), pygame.SRCALPHA)
    pygame.draw.rect(shadow, (0, 0, 0, 60),
                     (0, 0, w + 10, h + 10), border_radius=10)
    surface.blit(shadow, (cx - w//2 + 4, cy - h//2 + 4))


    # Бічна грань


    depth = 8
    side_pts = [
        (cx + w//2, cy - h//2 + 3),
        (cx + w//2 + depth, cy - h//2 - depth//2 + 3),
        (cx + w//2 + depth, cy + h//2 - depth//2),
        (cx + w//2, cy + h//2),
    ]
    pygame.draw.polygon(surface, color2, side_pts)

    # Верхня грань










print("chest_3d.py — модуль готовий!")
print("Використання у main.py:")
print("  from chest_3d import draw_chest_animation_3d")
print("  # Замініть виклик draw_chest_animation() на:")
print("  close_btn, exchange_btn = draw_chest_animation_3d(")
print("      screen, chest_anim, skins, loaded_skins,")
print("      rarity_colors, WIDTH, HEIGHT, font)")
