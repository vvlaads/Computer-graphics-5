import math
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk, filedialog
from PIL import Image, ImageTk
from layout_manager import LayoutManager
from validation import *
from illumination import *
from util import *

# Глобальные переменные и константы
INT_MIN = -10 ** 9
MM_TO_M = 0.001
img = None


def check_size_parameter(value):
    """Проверка параметра размера изображения"""
    result_value = INT_MIN
    error_message = ""

    if is_int(value):
        int_value = int(value)
        if int_value < 100 or int_value > 10000:
            error_message = "Введите число в диапазоне от 100 до 10000"
        else:
            result_value = int_value
    else:
        error_message = "Введите целое число"

    return result_value, error_message


def get_image_size():
    """Найти размер изображения"""
    # Проверяем значение H
    h_value = entry_h.get()
    h_value, h_error["text"] = check_size_parameter(h_value)

    # Проверяем значение W
    w_value = entry_w.get()
    w_value, w_error["text"] = check_size_parameter(w_value)

    return h_value, w_value


def check_resolution_parameter(value):
    """Проверка параметра разрешения изображения"""
    result_value = INT_MIN
    error_message = ""

    if is_int(value):
        int_value = int(value)
        if int_value < 200 or int_value > 800:
            error_message = "Введите число в диапазоне от 200 до 800"
        else:
            result_value = int_value
    else:
        error_message = "Введите целое число"

    return result_value, error_message


def get_image_resolution(height, width):
    """Найти разрешение изображения"""
    h_res_value = entry_h_res.get()
    h_res_value, h_res_error["text"] = check_resolution_parameter(h_res_value)

    w_res_value = entry_w_res.get()
    w_res_value, w_res_error["text"] = check_resolution_parameter(w_res_value)

    if h_res_value * width != w_res_value * height:
        h_res_value, w_res_value = -2, -2
    return h_res_value, w_res_value


def check_xy(value):
    """Проверка координаты X или Y"""
    result_value = INT_MIN
    error_message = ""

    if is_int(value):
        int_value = int(value)
        if int_value < -10000 or int_value > 10000:
            error_message = "Введите число в диапазоне от -10000 до 10000"
        else:
            result_value = int_value
    else:
        error_message = "Введите целое число"

    return result_value, error_message


def check_z(value):
    """Проверка координаты Z"""
    result_value = INT_MIN
    error_message = ""

    if is_int(value):
        int_value = int(value)
        if int_value < 100 or int_value > 10000:
            error_message = "Введите число в диапазоне от 100 до 10000"
        else:
            result_value = int_value
    else:
        error_message = "Введите целое число"

    return result_value, error_message


def get_coordinates(number):
    """Найти координаты точки"""
    if number == 1:
        x_value = entry_x1.get()
        x_value, x1_error["text"] = check_xy(x_value)

        y_value = entry_y1.get()
        y_value, y1_error["text"] = check_xy(y_value)

        z_value = entry_z1.get()
        z_value, z1_error["text"] = check_z(z_value)
    elif number == 2:
        x_value = entry_x2.get()
        x_value, x2_error["text"] = check_xy(x_value)

        y_value = entry_y2.get()
        y_value, y2_error["text"] = check_xy(y_value)

        z_value = entry_z2.get()
        z_value, z2_error["text"] = check_z(z_value)
    elif number == 3:
        x_value = entry_x_center1.get()
        x_value, x_center1_error["text"] = check_xy(x_value)

        y_value = entry_y_center1.get()
        y_value, y_center1_error["text"] = check_xy(y_value)

        z_value = entry_z_center1.get()
        z_value, z_center1_error["text"] = check_z(z_value)
    else:
        x_value = entry_x_center2.get()
        x_value, x_center2_error["text"] = check_xy(x_value)

        y_value = entry_y_center2.get()
        y_value, y_center2_error["text"] = check_xy(y_value)

        z_value = entry_z_center2.get()
        z_value, z_center2_error["text"] = check_z(z_value)
    return x_value, y_value, z_value


def check_intensity(value):
    """Проверка силы излучения"""
    result_value = INT_MIN
    error_message = ""

    if is_float(value):
        float_value = float(value.replace(",", "."))
        if float_value < 0.01 or float_value > 10000:
            error_message = "Введите число в диапазоне от 0.01 до 10000"
        else:
            result_value = float_value
    else:
        error_message = "Введите вещественное число"

    return result_value, error_message


def get_intensity(number):
    """Интенсивность излучения"""
    if number == 1:
        intensity_value = entry_intensity1.get()
        intensity_value, intensity1_error["text"] = check_intensity(intensity_value)
    else:
        intensity_value = entry_intensity2.get()
        intensity_value, intensity2_error["text"] = check_intensity(intensity_value)
    return intensity_value


def check_radius(value):
    """Проверка радиуса сферы"""
    result_value = INT_MIN
    error_message = ""

    if is_float(value):
        float_value = float(value)
        if float_value < 0.01 or float_value > 10000:
            error_message = f"Введите число в диапазоне от 0.01 до 10000"
        else:
            result_value = float_value
    else:
        error_message = "Введите вещественное число"

    return result_value, error_message


def get_radius(number):
    """Радиус сферы"""
    if number == 1:
        radius_value = entry_radius1.get()
        radius_value, radius1_error["text"] = check_radius(radius_value)
    else:
        radius_value = entry_radius2.get()
        radius_value, radius2_error["text"] = check_radius(radius_value)
    return radius_value


def check_observer(value):
    """Проверка координат наблюдателя"""
    result_value = INT_MIN
    error_message = ""

    if is_int(value):
        int_value = int(value)
        result_value = int_value
    else:
        error_message = "Введите целое число"

    return result_value, error_message


def get_observer():
    """Координаты наблюдателя"""
    z_value = entry_observer.get()
    z_value, observer_error["text"] = check_observer(z_value)
    return z_value


def check_kd(value):
    """Проверка диффузного отражения"""
    result_value = INT_MIN
    error_message = ""

    if is_float(value):
        float_value = float(value)
        if float_value < 0 or float_value > 1:
            error_message = "Введите значение из диапазона от 0 до 1"
        else:
            result_value = float_value
    else:
        error_message = "Введите вещественное число"

    return result_value, error_message


def get_kd():
    """Диффузное отражение"""
    value = entry_kd.get()
    value, kd_error["text"] = check_kd(value)
    return value


def check_ks(value):
    """Проверка зеркального отражения"""
    result_value = INT_MIN
    error_message = ""

    if is_float(value):
        float_value = float(value)
        if float_value < 0 or float_value > 1:
            error_message = "Введите значение из диапазона от 0 до 1"
        else:
            result_value = float_value
    else:
        error_message = "Введите вещественное число"

    return result_value, error_message


def get_ks():
    """Зеркальное отражение"""
    value = entry_ks.get()
    value, ks_error["text"] = check_ks(value)
    return value


def check_shininess(value):
    """Проверка блеска"""
    result_value = INT_MIN
    error_message = ""

    if is_int(value):
        int_value = int(value)
        if int_value < 0 or int_value > 10000:
            error_message = "Введите значение из диапазона от 0 до 10000"
        else:
            result_value = int_value
    else:
        error_message = "Введите целое число"

    return result_value, error_message


def get_shininess():
    """Блеск"""
    value = entry_shininess.get()
    value, shininess_error["text"] = check_shininess(value)
    return value


def check_color(value):
    """Проверка цвета"""
    result_value = INT_MIN
    error_message = ""

    if is_float(value):
        float_value = float(value)
        if float_value < 0 or float_value > 1:
            error_message = "Введите значение из диапазона от 0 до 1"
        else:
            result_value = float_value
    else:
        error_message = "Введите вещественное число"

    return result_value, error_message


def get_color(number):
    """Цвет объекта"""
    if number == 1:
        red = entry_source1_red.get()
        green = entry_source1_green.get()
        blue = entry_source1_blue.get()
        red, source1_red_error['text'] = check_color(red)
        green, source1_green_error['text'] = check_color(green)
        blue, source1_blue_error['text'] = check_color(blue)
    elif number == 2:
        red = entry_source2_red.get()
        green = entry_source2_green.get()
        blue = entry_source2_blue.get()
        red, source2_red_error['text'] = check_color(red)
        green, source2_green_error['text'] = check_color(green)
        blue, source2_blue_error['text'] = check_color(blue)
    elif number == 3:
        red = entry_sphere1_red.get()
        green = entry_sphere1_green.get()
        blue = entry_sphere1_blue.get()
        red, sphere1_red_error['text'] = check_color(red)
        green, sphere1_green_error['text'] = check_color(green)
        blue, sphere1_blue_error['text'] = check_color(blue)
    else:
        red = entry_sphere2_red.get()
        green = entry_sphere2_green.get()
        blue = entry_sphere2_blue.get()
        red, sphere2_red_error['text'] = check_color(red)
        green, sphere2_green_error['text'] = check_color(green)
        blue, sphere2_blue_error['text'] = check_color(blue)
    return red, green, blue


def check_sphere_visibility(observer, sphere_center, radius_m, w_m, h_m):
    """Проверяет, что сфера целиком помещается в область видимости наблюдателя"""

    # Проверяем, что наблюдатель не внутри сферы
    observer_to_center = vec_sub(observer, sphere_center)
    distance_to_center = vec_len(observer_to_center)

    if distance_to_center <= radius_m:
        return False, "Наблюдатель находится внутри или на поверхности сферы"

    # Проверяем, что сфера полностью перед наблюдателем
    if sphere_center[2] + radius_m >= observer[2]:
        return False, "Сфера находится выше наблюдателя"

    obs_x, obs_y, obs_z = observer

    # Проектируем сферу на плоскость z=0 (плоскость изображения)
    # Используем подобие треугольников
    t = -obs_z / (sphere_center[2] - obs_z)

    # Проекция центра сферы
    proj_center_x = obs_x + t * (sphere_center[0] - obs_x)
    proj_center_y = obs_y + t * (sphere_center[1] - obs_y)

    # Радиус проекции (подобие треугольников)
    proj_radius = radius_m * abs(t) / distance_to_center

    # Границы области видимости на плоскости z=0
    left = -w_m / 2
    right = w_m / 2
    bottom = -h_m / 2
    top = h_m / 2

    # Проверяем, что проекция сферы полностью внутри прямоугольника
    if (proj_center_x - proj_radius < left or
            proj_center_x + proj_radius > right or
            proj_center_y - proj_radius < bottom or
            proj_center_y + proj_radius > top):
        return False, "Проекция сферы выходит за границы видимой области"

    # Также проверяем, что сфера не слишком близко к границам
    margin = min(w_m, h_m) * 0.05  # 5% отступ

    if (proj_center_x - proj_radius < left + margin or
            proj_center_x + proj_radius > right - margin or
            proj_center_y - proj_radius < bottom + margin or
            proj_center_y + proj_radius > top - margin):
        return False, "Сфера слишком близко к границе видимой области"

    return True, ""


def check_lights(observer, light1, light2, sphere_center, radius_m):
    """Проверяет, что источники света не находятся внутри сферы или за ней"""

    # Проверяем для каждого источника
    lights = [light1, light2]
    light_names = ["1", "2"]

    for light_idx, light in enumerate(lights):
        # Вектор от наблюдателя к источнику света
        dir_to_light = vec_norm(vec_sub(light, observer))

        # Проверяем пересечение со сферой
        intersection = intersection_with_sphere(observer, dir_to_light, sphere_center, radius_m)
        if intersection is not None:
            # Проверяем, находится ли источник за сферой
            dist_to_intersection = vec_len(vec_sub(intersection, observer))
            dist_to_light = vec_len(vec_sub(light, observer))
            if dist_to_intersection < dist_to_light - 1e-6:
                sphere_name = "сферой 1" if sphere_idx == 0 else "сферой 2"
                return False, f"Источник света {light_names[light_idx]} находится в тени {sphere_name}"

        # Проверяем, что источники не внутри проверяемой сферы
        dist_to_sphere = vec_len(vec_sub(light, sphere_center))
        if dist_to_sphere <= radius_m:
            return False, f"Источник света {light_names[light_idx]} находится внутри сферы"

    return True, ""


def convert_in_xz(vector):
    return vector[0], vector[2], vector[1]


def convert_in_yz(vector):
    return vector[2], vector[1], vector[0]


def calculate(type):
    """Основной метод расчета"""
    global root, img, lm

    # === Получение параметров ===
    h, w = get_image_size()
    if h == INT_MIN or w == INT_MIN:
        print("Ошибка размера изображения")
        return

    h_res, w_res = get_image_resolution(h, w)
    resolution_error["text"] = ""
    if h_res == INT_MIN or w_res == INT_MIN:
        print("Ошибка разрешения изображения")
        return
    elif h_res == -2 or w_res == -2:
        print("Разрешение не соответствует размерам")
        resolution_error["text"] = "Разрешение не соответствует размерам"
        return

    source_x1, source_y1, source_z1 = get_coordinates(1)
    source_x2, source_y2, source_z2 = get_coordinates(2)
    if min(source_x1, source_y1, source_z1) == INT_MIN or min(source_x2, source_y2, source_z2) == INT_MIN:
        print("Ошибка координат источника света")
        return

    observer_z = get_observer()
    if observer_z == INT_MIN:
        print("Ошибка координат наблюдателя")
        return

    center1_x, center1_y, center1_z = get_coordinates(3)
    center2_x, center2_y, center2_z = get_coordinates(4)
    if min(center1_x, center1_y, center1_z) == INT_MIN or min(center2_x, center2_y, center2_z) == INT_MIN:
        print("Ошибка координат центра сферы")
        return

    radius1 = get_radius(1)
    radius2 = get_radius(2)
    if min(radius1, radius2) == INT_MIN:
        print("Ошибка радиуса сферы")
        return

    intensity1 = get_intensity(1)
    intensity2 = get_intensity(2)
    if min(intensity1, intensity2) == INT_MIN:
        print("Ошибка силы излучения")
        return

    kd = get_kd()
    if kd == INT_MIN:
        print("Ошибка диффузного отражения")
        return

    ks = get_ks()
    if ks == INT_MIN:
        print("Ошибка зеркального отражения")
        return

    shininess = get_shininess()
    if shininess == INT_MIN:
        print("Ошибка блеска")
        return

    source1_color = get_color(1)
    if min(source1_color) == INT_MIN:
        print("Ошибка цвета источника 1")
        return

    source2_color = get_color(2)
    if min(source2_color) == INT_MIN:
        print("Ошибка цвета источника 2")
        return

    sphere1_color = get_color(3)
    if min(sphere1_color) == INT_MIN:
        print("Ошибка цвета сферы 1")
        return

    sphere2_color = get_color(4)
    if min(sphere2_color) == INT_MIN:
        print("Ошибка цвета сферы 2")
        return

    # === Подготовка данных ===
    # координаты наблюдателя и центры сфер
    observer = (0.0, 0.0, float(observer_z) * MM_TO_M)

    sphere1_center = (float(center1_x) * MM_TO_M, float(center1_y) * MM_TO_M, float(center1_z) * MM_TO_M)
    sphere2_center = (float(center2_x) * MM_TO_M, float(center2_y) * MM_TO_M, float(center2_z) * MM_TO_M)

    # источники
    light1 = (float(source_x1) * MM_TO_M, float(source_y1) * MM_TO_M, float(source_z1) * MM_TO_M)
    light2 = (float(source_x2) * MM_TO_M, float(source_y2) * MM_TO_M, float(source_z2) * MM_TO_M)

    if type == "xz":
        sphere1_center = convert_in_xz(sphere1_center)
        sphere2_center = convert_in_xz(sphere2_center)
        light1 = convert_in_xz(light1)
        light2 = convert_in_xz(light2)
    elif type == "yz":
        sphere1_center = convert_in_yz(sphere1_center)
        sphere2_center = convert_in_yz(sphere2_center)
        light1 = convert_in_yz(light1)
        light2 = convert_in_yz(light2)

    # радиусы в м
    radius1_m = radius1 * MM_TO_M
    radius2_m = radius2 * MM_TO_M

    # размеры области в м
    w_m = w * MM_TO_M
    h_m = h * MM_TO_M

    # Очищаем сообщения об ошибке
    sphere_visible_error["text"] = ""
    lights_error["text"] = ""

    # === Проверка для двух сфер ===
    # Проверяем первую сферу
    is_sphere1_visible, sphere1_error_msg = check_sphere_visibility(observer, sphere1_center, radius1_m, w_m, h_m)
    if not is_sphere1_visible:
        sphere_visible_error["text"] = f"Сфера 1: {sphere1_error_msg}"
        print("Ошибка! Сфера 1 не помещается целиком в область видимости")
        return

    # Проверяем вторую сферу
    is_sphere2_visible, sphere2_error_msg = check_sphere_visibility(observer, sphere2_center, radius2_m, w_m, h_m)
    if not is_sphere2_visible:
        sphere_visible_error["text"] = f"Сфера 2: {sphere2_error_msg}"
        print("Ошибка! Сфера 2 не помещается целиком в область видимости")
        return

    # Проверяем, что сферы не пересекаются
    distance_between_centers = vec_len(vec_sub(sphere1_center, sphere2_center))
    if distance_between_centers <= radius1_m + radius2_m:
        sphere_visible_error["text"] = "Сферы пересекаются или касаются"
        print("Ошибка! Сферы пересекаются")
        return

    # Проверяем источники света для обеих сфер
    # Проверка для первой сферы
    are_lights_ok1, lights_error_msg1 = check_lights(observer, light1, light2, sphere1_center, radius1_m)
    if not are_lights_ok1:
        lights_error["text"] = f"Для сферы 1: {lights_error_msg1}"
        print(f"Ошибка источников для сферы 1: {lights_error_msg1}")
        return

    # Проверка для второй сферы
    are_lights_ok2, lights_error_msg2 = check_lights(observer, light1, light2, sphere2_center, radius2_m)
    if not are_lights_ok2:
        lights_error["text"] = f"Для сферы 2: {lights_error_msg2}"
        print(f"Ошибка источников для сферы 2: {lights_error_msg2}")
        return

    # === Подсчёт цвета ===
    colors = [[[0.0, 0.0, 0.0] for _ in range(w_res)] for _ in range(h_res)]
    x_centers, y_centers = grid_centers(w_m, h_m, w_res, h_res)

    for i in range(h_res):
        y = y_centers[i]
        for j in range(w_res):
            x = x_centers[j]

            plane_point = (float(x), float(y), 0.0)
            ray_dir = vec_norm(vec_sub(plane_point, observer))

            # Проверяем пересечение со сферами
            intersection1 = intersection_with_sphere(observer, ray_dir, sphere1_center, radius1_m)
            intersection2 = intersection_with_sphere(observer, ray_dir, sphere2_center, radius2_m)

            def calc_color(intersection, sphere_center, sphere_color, other_sphere, other_radius):
                """Вычисляет цвет в точке пересечения с моделью Блинн-Фонга"""
                if intersection is None:
                    return [0.0, 0.0, 0.0]

                # Находим нормаль
                n = vec_norm(vec_sub(intersection, sphere_center))

                # Вектор к наблюдателю (от точки к наблюдателю)
                v = vec_norm(vec_sub(observer, intersection))

                # Инициализируем итоговый цвет
                result = [0.0, 0.0, 0.0]

                # Обрабатываем каждый источник света
                for light_idx, (light, intensity, light_color) in enumerate([
                    (light1, intensity1, source1_color),
                    (light2, intensity2, source2_color)
                ]):
                    # Вектор от точки к источнику света
                    l_vec = vec_norm(vec_sub(light, intersection))
                    distance_to_light = vec_len(vec_sub(light, intersection))

                    # Проверяем тень от другой сферы
                    in_shadow = False
                    shadow_intersection = intersection_with_sphere(intersection, l_vec, other_sphere, other_radius)
                    if shadow_intersection is not None:
                        dist_to_shadow = vec_len(vec_sub(shadow_intersection, intersection))
                        if 0 < dist_to_shadow < distance_to_light:
                            in_shadow = True

                    if not in_shadow:
                        # Диффузная компонента: kd * max(0, n·l)
                        cos_theta = max(0.0, vec_dot(n, l_vec))
                        diffuse = kd * cos_theta

                        # Зеркальная компонента Блинн-Фонга: ks * max(0, n·h)^shininess
                        # h - половинный вектор между l и v
                        h = vec_norm(vec_add(l_vec, v))
                        cos_alpha = max(0.0, vec_dot(n, h))
                        specular = ks * (cos_alpha ** shininess)

                        # Общая освещенность от этого источника
                        illumination = intensity * (diffuse + specular)

                        # Добавляем вклад этого источника света с учетом его цвета
                        for channel in range(3):
                            result[channel] += illumination * light_color[channel]

                # Умножаем на цвет сферы (диффузный цвет материала)
                for channel in range(3):
                    result[channel] *= sphere_color[channel]

                    # Ограничиваем значение (но не обрезаем слишком рано - нормализация будет позже)
                    result[channel] = max(0.0, result[channel])

                return result

            # Определяем, какую сферу видим
            if intersection1 is not None and intersection2 is not None:
                len1 = vec_len(vec_sub(observer, intersection1))
                len2 = vec_len(vec_sub(observer, intersection2))
                if len1 < len2:
                    colors[i][j] = calc_color(intersection1, sphere1_center, sphere1_color,
                                              sphere2_center, radius2_m)
                else:
                    colors[i][j] = calc_color(intersection2, sphere2_center, sphere2_color,
                                              sphere1_center, radius1_m)
            elif intersection1 is not None:
                colors[i][j] = calc_color(intersection1, sphere1_center, sphere1_color,
                                          sphere2_center, radius2_m)
            elif intersection2 is not None:
                colors[i][j] = calc_color(intersection2, sphere2_center, sphere2_color,
                                          sphere1_center, radius1_m)

    # === Нормализация и формирование изображения ===
    # Находим максимальное значение по всем каналам и пикселям
    max_color = 0.0
    for i in range(h_res):
        for j in range(w_res):
            max_color = max(max_color, colors[i][j][0], colors[i][j][1], colors[i][j][2])

    # Нормализуем по максимальному значению (как требует задание)
    if max_color > 0:
        for i in range(h_res):
            for j in range(w_res):
                for channel in range(3):
                    colors[i][j][channel] = colors[i][j][channel] / max_color

    # Формируем изображение
    image = Image.new(mode="RGB", size=(w_res, h_res))
    for i in range(h_res):
        for j in range(w_res):
            # Преобразуем из [0, 1] в [0, 255]
            r = int(colors[i][j][0] * 255)
            g = int(colors[i][j][1] * 255)
            b = int(colors[i][j][2] * 255)
            image.putpixel((j, i), (r, g, b))

    img = image

    # Показать в canvas
    frame = ttk.Frame(root)
    frame.grid(row=0, column=9, rowspan=lm.max_row(), padx=20, pady=10)
    canvas = tk.Canvas(frame, height=800, width=800, name="image_canvas")
    scrollbar = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    photo = ImageTk.PhotoImage(image)
    canvas.image = photo
    canvas.create_image(0, 0, anchor='nw', image=photo)
    canvas.configure(scrollregion=canvas.bbox("all"))
    canvas.grid(row=0, column=0, sticky="nsew")
    scrollbar.grid(row=0, column=1, sticky="ns")


def save():
    """Сохранение полученного изображение в файл"""
    global img
    if img is None:
        print("Нечего сохранять")
        return

    file_path = filedialog.asksaveasfilename(defaultextension=".png",
                                             filetypes=[("PNG files", "*.png"),
                                                        ("JPEG files", "*.jpg;*.jpeg"),
                                                        ("BMP files", "*.bmp")])
    if file_path:
        img.save(file_path)
        print(f"Изображение сохранено как {file_path}")


def insert_default_values():
    """Значения по умолчанию при запуске приложения"""
    entry_h.insert(0, "800")
    entry_w.insert(0, "800")
    entry_h_res.insert(0, "800")
    entry_w_res.insert(0, "800")

    entry_x1.insert(0, "-300")
    entry_y1.insert(0, "-300")
    entry_z1.insert(0, "500")

    entry_x2.insert(0, "400")
    entry_y2.insert(0, "0")
    entry_z2.insert(0, "100")

    entry_intensity1.insert(0, "500")
    entry_intensity2.insert(0, "400")

    entry_observer.insert(0, "1000")

    entry_x_center1.insert(0, "0")
    entry_y_center1.insert(0, "0")
    entry_z_center1.insert(0, "100")

    entry_x_center2.insert(0, "100")
    entry_y_center2.insert(0, "150")
    entry_z_center2.insert(0, "200")

    entry_radius1.insert(0, "100")
    entry_radius2.insert(0, "80")

    entry_kd.insert(0, "1")
    entry_ks.insert(0, "1")
    entry_shininess.insert(0, "100")

    entry_source1_red.insert(0, "1")
    entry_source1_green.insert(0, "0.2")
    entry_source1_blue.insert(0, "0.3")

    entry_source2_red.insert(0, "0.4")
    entry_source2_green.insert(0, "1")
    entry_source2_blue.insert(0, "0.3")

    entry_sphere1_red.insert(0, "0.4")
    entry_sphere1_green.insert(0, "0.6")
    entry_sphere1_blue.insert(0, "1")

    entry_sphere2_red.insert(0, "0.8")
    entry_sphere2_green.insert(0, "0.2")
    entry_sphere2_blue.insert(0, "0.1")


# Создаем основное окно
root = tk.Tk()
root.title("Lab3")

# Получаем размеры экрана
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# Устанавливаем размер окна равным размеру экрана
root.geometry(f"{screen_width}x{screen_height}+0+0")
root.state('zoomed')

lm = LayoutManager()

# Подпись студента
student = tk.Label(root, text="Силинцев Владислав P3314")
student.grid(row=lm.get_row(), column=0, columnspan=2, pady=10)

# Разделитель перед следующим блоком
student_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
student_sep.grid(row=lm.next_row(), column=0, columnspan=2, sticky="ew", pady=20)

# === Ввод размера области изображения ===
label_img_size = tk.Label(root, text="Размер области изображения (от 100 до 10000 мм)")
label_img_size.grid(row=lm.next_row(), column=0, padx=10, pady=5, columnspan=2)

label_h = tk.Label(root, text="Высота (H):")
label_h.grid(row=lm.next_row(), column=0, padx=10, pady=5)
entry_h = tk.Entry(root)
entry_h.grid(row=lm.get_row(), column=1, padx=10, pady=5)
h_error = tk.Label(root, text="")
h_error.grid(row=lm.get_row(), column=2, padx=10, pady=5)

label_w = tk.Label(root, text="Ширина (W):")
label_w.grid(row=lm.next_row(), column=0, padx=10, pady=5)
entry_w = tk.Entry(root)
entry_w.grid(row=lm.get_row(), column=1, padx=10, pady=5)
w_error = tk.Label(root, text="")
w_error.grid(row=lm.get_row(), column=2, padx=10, pady=5)

# Разделитель перед следующим блоком
img_size_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
img_size_sep.grid(row=lm.next_row(), column=0, columnspan=2, sticky="ew", pady=20)

# === Ввод разрешения изображения ===
label_img_res = tk.Label(root, text="Разрешение изображения (от 200 до 800 пикселей)")
label_img_res.grid(row=lm.next_row(), column=0, padx=10, pady=5, columnspan=2)

label_h_res = tk.Label(root, text="Высота (Hres):")
label_h_res.grid(row=lm.next_row(), column=0, padx=10, pady=5)
entry_h_res = tk.Entry(root)
entry_h_res.grid(row=lm.get_row(), column=1, padx=10, pady=5)
h_res_error = tk.Label(root, text="")
h_res_error.grid(row=lm.get_row(), column=2, padx=10, pady=5)

label_w_res = tk.Label(root, text="Ширина (Wres):")
label_w_res.grid(row=lm.next_row(), column=0, padx=10, pady=5)
entry_w_res = tk.Entry(root)
entry_w_res.grid(row=lm.get_row(), column=1, padx=10, pady=5)
w_res_error = tk.Label(root, text="")
w_res_error.grid(row=lm.get_row(), column=2, padx=10, pady=5)

resolution_error = tk.Label(root, text="")
resolution_error.grid(row=lm.next_row(), column=0, padx=10, pady=5, columnspan=2)

# Разделитель перед следующим блоком
img_res_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
img_res_sep.grid(row=lm.next_row(), column=0, columnspan=2, sticky="ew", pady=20)

# === Координаты источника света ===
label_coordinates1 = tk.Label(root, text="Координаты 1 источника света (мм)")
label_coordinates1.grid(row=lm.next_row(), column=0, padx=10, pady=5, columnspan=2)

label_x1 = tk.Label(root, text="X (от -10000 до 10000):")
label_x1.grid(row=lm.next_row(), column=0, padx=10, pady=5)
entry_x1 = tk.Entry(root)
entry_x1.grid(row=lm.get_row(), column=1, padx=10, pady=5)
x1_error = tk.Label(root, text="")
x1_error.grid(row=lm.get_row(), column=2, padx=10, pady=5)

label_y1 = tk.Label(root, text="Y (от -10000 до 10000):")
label_y1.grid(row=lm.next_row(), column=0, padx=10, pady=5)
entry_y1 = tk.Entry(root)
entry_y1.grid(row=lm.get_row(), column=1, padx=10, pady=5)
y1_error = tk.Label(root, text="")
y1_error.grid(row=lm.get_row(), column=2, padx=10, pady=5)

label_z1 = tk.Label(root, text="Z (от 100 до 10000):")
label_z1.grid(row=lm.next_row(), column=0, padx=10, pady=5)
entry_z1 = tk.Entry(root)
entry_z1.grid(row=lm.get_row(), column=1, padx=10, pady=5)
z1_error = tk.Label(root, text="")
z1_error.grid(row=lm.get_row(), column=2, padx=10, pady=5)

# Разделитель перед следующим блоком
coordinates1_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
coordinates1_sep.grid(row=lm.next_row(), column=0, columnspan=2, sticky="ew", pady=20)

label_coordinates2 = tk.Label(root, text="Координаты 2 источника света (мм)")
label_coordinates2.grid(row=lm.next_row(), column=0, padx=10, pady=5, columnspan=2)

label_x2 = tk.Label(root, text="X (от -10000 до 10000):")
label_x2.grid(row=lm.next_row(), column=0, padx=10, pady=5)
entry_x2 = tk.Entry(root)
entry_x2.grid(row=lm.get_row(), column=1, padx=10, pady=5)
x2_error = tk.Label(root, text="")
x2_error.grid(row=lm.get_row(), column=2, padx=10, pady=5)

label_y2 = tk.Label(root, text="Y (от -10000 до 10000):")
label_y2.grid(row=lm.next_row(), column=0, padx=10, pady=5)
entry_y2 = tk.Entry(root)
entry_y2.grid(row=lm.get_row(), column=1, padx=10, pady=5)
y2_error = tk.Label(root, text="")
y2_error.grid(row=lm.get_row(), column=2, padx=10, pady=5)

label_z2 = tk.Label(root, text="Z (от 100 до 10000):")
label_z2.grid(row=lm.next_row(), column=0, padx=10, pady=5)
entry_z2 = tk.Entry(root)
entry_z2.grid(row=lm.get_row(), column=1, padx=10, pady=5)
z2_error = tk.Label(root, text="")
z2_error.grid(row=lm.get_row(), column=2, padx=10, pady=5)

# Разделитель перед следующим блоком
coordinates_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
coordinates_sep.grid(row=lm.next_row(), column=0, columnspan=2, sticky="ew", pady=20)

# === Интенсивность излучения ===
label_intensity_head = tk.Label(root, text="Интенсивность излучения (Вт/ср.)")
label_intensity_head.grid(row=lm.next_row(), column=0, padx=10, pady=5, columnspan=2)

label_intensity1 = tk.Label(root, text="I1 (от 0.01 до 10000):")
label_intensity1.grid(row=lm.next_row(), column=0, padx=10, pady=5)
entry_intensity1 = tk.Entry(root)
entry_intensity1.grid(row=lm.get_row(), column=1, padx=10, pady=5)
intensity1_error = tk.Label(root, text="")
intensity1_error.grid(row=lm.get_row(), column=2, padx=10, pady=5)

label_intensity2 = tk.Label(root, text="I2 (от 0.01 до 10000):")
label_intensity2.grid(row=lm.next_row(), column=0, padx=10, pady=5)
entry_intensity2 = tk.Entry(root)
entry_intensity2.grid(row=lm.get_row(), column=1, padx=10, pady=5)
intensity2_error = tk.Label(root, text="")
intensity2_error.grid(row=lm.get_row(), column=2, padx=10, pady=5)

# Разделитель перед следующим блоком
intensity_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
intensity_sep.grid(row=lm.next_row(), column=0, columnspan=2, sticky="ew", pady=20)

# === Координаты наблюдателя ===
observer_head = tk.Label(root, text="Координаты наблюдателя")
observer_head.grid(row=lm.next_row(), column=0, padx=10, pady=5, columnspan=2)

label_observer = tk.Label(root, text="z:")
label_observer.grid(row=lm.next_row(), column=0, padx=10, pady=5)
entry_observer = tk.Entry(root)
entry_observer.grid(row=lm.get_row(), column=1, padx=10, pady=5)
observer_error = tk.Label(root, text="")
observer_error.grid(row=lm.get_row(), column=2, padx=10, pady=5)

# Разделитель перед следующим блоком
observer_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
observer_sep.grid(row=lm.next_row(), column=0, columnspan=2, sticky="ew", pady=20)

lm.clear()

# Разделитель перед следующим блоком
new_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
new_sep.grid(row=lm.next_row(), column=3, columnspan=2, sticky="ew", pady=20)

# === Координаты центра первой сферы ===
label_center1 = tk.Label(root, text="Координаты центра сферы 1 (мм)")
label_center1.grid(row=lm.next_row(), column=3, padx=10, pady=5, columnspan=2)

label_x_center1 = tk.Label(root, text="X (от -10000 до 10000):")
label_x_center1.grid(row=lm.next_row(), column=3, padx=10, pady=5)
entry_x_center1 = tk.Entry(root)
entry_x_center1.grid(row=lm.get_row(), column=4, padx=10, pady=5)
x_center1_error = tk.Label(root, text="")
x_center1_error.grid(row=lm.get_row(), column=5, padx=10, pady=5)

label_y_center1 = tk.Label(root, text="Y (от -10000 до 10000):")
label_y_center1.grid(row=lm.next_row(), column=3, padx=10, pady=5)
entry_y_center1 = tk.Entry(root)
entry_y_center1.grid(row=lm.get_row(), column=4, padx=10, pady=5)
y_center1_error = tk.Label(root, text="")
y_center1_error.grid(row=lm.get_row(), column=5, padx=10, pady=5)

label_z_center1 = tk.Label(root, text="Z (от 100 до 10000):")
label_z_center1.grid(row=lm.next_row(), column=3, padx=10, pady=5)
entry_z_center1 = tk.Entry(root)
entry_z_center1.grid(row=lm.get_row(), column=4, padx=10, pady=5)
z_center1_error = tk.Label(root, text="")
z_center1_error.grid(row=lm.get_row(), column=5, padx=10, pady=5)

# Разделитель перед следующим блоком
coordinates_center1_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
coordinates_center1_sep.grid(row=lm.next_row(), column=3, columnspan=2, sticky="ew", pady=20)

# === Координаты центра второй сферы ===
label_center2 = tk.Label(root, text="Координаты центра сферы 2 (мм)")
label_center2.grid(row=lm.next_row(), column=3, padx=10, pady=5, columnspan=2)

label_x_center2 = tk.Label(root, text="X (от -10000 до 10000):")
label_x_center2.grid(row=lm.next_row(), column=3, padx=10, pady=5)
entry_x_center2 = tk.Entry(root)
entry_x_center2.grid(row=lm.get_row(), column=4, padx=10, pady=5)
x_center2_error = tk.Label(root, text="")
x_center2_error.grid(row=lm.get_row(), column=5, padx=10, pady=5)

label_y_center2 = tk.Label(root, text="Y (от -10000 до 10000):")
label_y_center2.grid(row=lm.next_row(), column=3, padx=10, pady=5)
entry_y_center2 = tk.Entry(root)
entry_y_center2.grid(row=lm.get_row(), column=4, padx=10, pady=5)
y_center2_error = tk.Label(root, text="")
y_center2_error.grid(row=lm.get_row(), column=5, padx=10, pady=5)

label_z_center2 = tk.Label(root, text="Z (от 100 до 10000):")
label_z_center2.grid(row=lm.next_row(), column=3, padx=10, pady=5)
entry_z_center2 = tk.Entry(root)
entry_z_center2.grid(row=lm.get_row(), column=4, padx=10, pady=5)
z_center2_error = tk.Label(root, text="")
z_center2_error.grid(row=lm.get_row(), column=5, padx=10, pady=5)

# Разделитель перед следующим блоком
coordinates_center2_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
coordinates_center2_sep.grid(row=lm.next_row(), column=3, columnspan=2, sticky="ew", pady=20)

# === Радиусы сферы ===
label_radius_head = tk.Label(root, text="Радиусы сфер (мм)")
label_radius_head.grid(row=lm.next_row(), column=3, padx=10, pady=5, columnspan=2)

label_radius1 = tk.Label(root, text="R1 (от 0.01 до 10000):")
label_radius1.grid(row=lm.next_row(), column=3, padx=10, pady=5)
entry_radius1 = tk.Entry(root)
entry_radius1.grid(row=lm.get_row(), column=4, padx=10, pady=5)
radius1_error = tk.Label(root, text="")
radius1_error.grid(row=lm.get_row(), column=5, padx=10, pady=5)

label_radius2 = tk.Label(root, text="R2 (от 0.01 до 10000):")
label_radius2.grid(row=lm.next_row(), column=3, padx=10, pady=5)
entry_radius2 = tk.Entry(root)
entry_radius2.grid(row=lm.get_row(), column=4, padx=10, pady=5)
radius2_error = tk.Label(root, text="")
radius2_error.grid(row=lm.get_row(), column=5, padx=10, pady=5)

# Разделитель перед следующим блоком
radius_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
radius_sep.grid(row=lm.next_row(), column=3, columnspan=2, sticky="ew", pady=20)

# === Диффузное отражение ===
label_kd_head = tk.Label(root, text="Диффузное отражение")
label_kd_head.grid(row=lm.next_row(), column=3, padx=10, pady=5, columnspan=2)

label_kd = tk.Label(root, text="k_d (от 0 до 1):")
label_kd.grid(row=lm.next_row(), column=3, padx=10, pady=5)
entry_kd = tk.Entry(root)
entry_kd.grid(row=lm.get_row(), column=4, padx=10, pady=5)
kd_error = tk.Label(root, text="")
kd_error.grid(row=lm.get_row(), column=5, padx=10, pady=5)

# Разделитель перед следующим блоком
kd_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
kd_sep.grid(row=lm.next_row(), column=3, columnspan=2, sticky="ew", pady=10)

# === Зеркальное отражение ===
label_ks_head = tk.Label(root, text="Зеркальное отражение")
label_ks_head.grid(row=lm.next_row(), column=3, padx=10, pady=5, columnspan=2)

label_ks = tk.Label(root, text="k_s (от 0 до 1):")
label_ks.grid(row=lm.next_row(), column=3, padx=10, pady=5)
entry_ks = tk.Entry(root)
entry_ks.grid(row=lm.get_row(), column=4, padx=10, pady=5)
ks_error = tk.Label(root, text="")
ks_error.grid(row=lm.get_row(), column=5, padx=10, pady=5)

# Разделитель перед следующим блоком
kd_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
kd_sep.grid(row=lm.next_row(), column=3, columnspan=2, sticky="ew", pady=10)

# === Блеск ===
label_shininess_head = tk.Label(root, text="Блеск")
label_shininess_head.grid(row=lm.next_row(), column=3, padx=10, pady=5, columnspan=2)

label_shininess = tk.Label(root, text="shininess (от 0 до 10000):")
label_shininess.grid(row=lm.next_row(), column=3, padx=10, pady=5)
entry_shininess = tk.Entry(root)
entry_shininess.grid(row=lm.get_row(), column=4, padx=10, pady=5)
shininess_error = tk.Label(root, text="")
shininess_error.grid(row=lm.get_row(), column=5, padx=10, pady=5)

# Разделитель перед следующим блоком
button_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
button_sep.grid(row=lm.next_row(), column=3, columnspan=2, sticky="ew", pady=10)

# Кнопка для вычислений
button = tk.Button(root, text="Рассчитать", command=lambda: calculate("xy"), width=15, height=2)
button.grid(row=lm.next_row(), column=3, padx=10, pady=5)

# Кнопка для сохранения
button = tk.Button(root, text="Сохранить", command=lambda: save(), width=15, height=2)
button.grid(row=lm.get_row(), column=4, padx=10, pady=5)

# Кнопка для xz
button = tk.Button(root, text="Спереди (XZ)", command=lambda: calculate("xz"), width=15, height=2)
button.grid(row=lm.next_row(), column=3, padx=10, pady=5)

# Кнопка для yz
button = tk.Button(root, text="Сбоку (YZ)", command=lambda: calculate("yz"), width=15, height=2)
button.grid(row=lm.get_row(), column=4, padx=10, pady=5)

sphere_visible_error = tk.Label(root, text="")
sphere_visible_error.grid(row=lm.next_row(), column=3, padx=10, pady=5, columnspan=2)

lights_error = tk.Label(root, text="")
lights_error.grid(row=lm.next_row(), column=3, padx=10, pady=5, columnspan=2)

lm.clear()

# Разделитель перед следующим блоком
third_column_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
third_column_sep.grid(row=lm.next_row(), column=6, columnspan=2, sticky="ew", pady=10)

# === Цвет первого источника ===
source1_color_head = tk.Label(root, text="Цвет первого источника (RGB)")
source1_color_head.grid(row=lm.next_row(), column=6, padx=10, pady=5, columnspan=2)

label_source1_red = tk.Label(root, text="RED (от 0 до 1):")
label_source1_red.grid(row=lm.next_row(), column=6, padx=10, pady=5)
entry_source1_red = tk.Entry(root)
entry_source1_red.grid(row=lm.get_row(), column=7, padx=10, pady=5)
source1_red_error = tk.Label(root, text="")
source1_red_error.grid(row=lm.get_row(), column=8, padx=10, pady=5)

label_source1_green = tk.Label(root, text="GREEN (от 0 до 1):")
label_source1_green.grid(row=lm.next_row(), column=6, padx=10, pady=5)
entry_source1_green = tk.Entry(root)
entry_source1_green.grid(row=lm.get_row(), column=7, padx=10, pady=5)
source1_green_error = tk.Label(root, text="")
source1_green_error.grid(row=lm.get_row(), column=8, padx=10, pady=5)

label_source1_blue = tk.Label(root, text="BLUE (от 0 до 1):")
label_source1_blue.grid(row=lm.next_row(), column=6, padx=10, pady=5)
entry_source1_blue = tk.Entry(root)
entry_source1_blue.grid(row=lm.get_row(), column=7, padx=10, pady=5)
source1_blue_error = tk.Label(root, text="")
source1_blue_error.grid(row=lm.get_row(), column=8, padx=10, pady=5)

# Разделитель перед следующим блоком
source1_color_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
source1_color_sep.grid(row=lm.next_row(), column=6, columnspan=2, sticky="ew", pady=10)

# === Цвет второго источника ===
source2_color_head = tk.Label(root, text="Цвет второго источника (RGB)")
source2_color_head.grid(row=lm.next_row(), column=6, padx=10, pady=5, columnspan=2)

label_source2_red = tk.Label(root, text="RED (от 0 до 1):")
label_source2_red.grid(row=lm.next_row(), column=6, padx=10, pady=5)
entry_source2_red = tk.Entry(root)
entry_source2_red.grid(row=lm.get_row(), column=7, padx=10, pady=5)
source2_red_error = tk.Label(root, text="")
source2_red_error.grid(row=lm.get_row(), column=8, padx=10, pady=5)

label_source2_green = tk.Label(root, text="GREEN (от 0 до 1):")
label_source2_green.grid(row=lm.next_row(), column=6, padx=10, pady=5)
entry_source2_green = tk.Entry(root)
entry_source2_green.grid(row=lm.get_row(), column=7, padx=10, pady=5)
source2_green_error = tk.Label(root, text="")
source2_green_error.grid(row=lm.get_row(), column=8, padx=10, pady=5)

label_source2_blue = tk.Label(root, text="BLUE (от 0 до 1):")
label_source2_blue.grid(row=lm.next_row(), column=6, padx=10, pady=5)
entry_source2_blue = tk.Entry(root)
entry_source2_blue.grid(row=lm.get_row(), column=7, padx=10, pady=5)
source2_blue_error = tk.Label(root, text="")
source2_blue_error.grid(row=lm.get_row(), column=8, padx=10, pady=5)

# Разделитель перед следующим блоком
source2_color_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
source2_color_sep.grid(row=lm.next_row(), column=6, columnspan=2, sticky="ew", pady=10)

# === Цвет первой сферы ===
sphere1_color_head = tk.Label(root, text="Цвет первой сферы (RGB)")
sphere1_color_head.grid(row=lm.next_row(), column=6, padx=10, pady=5, columnspan=2)

label_sphere1_red = tk.Label(root, text="RED (от 0 до 1):")
label_sphere1_red.grid(row=lm.next_row(), column=6, padx=10, pady=5)
entry_sphere1_red = tk.Entry(root)
entry_sphere1_red.grid(row=lm.get_row(), column=7, padx=10, pady=5)
sphere1_red_error = tk.Label(root, text="")
sphere1_red_error.grid(row=lm.get_row(), column=8, padx=10, pady=5)

label_sphere1_green = tk.Label(root, text="GREEN (от 0 до 1):")
label_sphere1_green.grid(row=lm.next_row(), column=6, padx=10, pady=5)
entry_sphere1_green = tk.Entry(root)
entry_sphere1_green.grid(row=lm.get_row(), column=7, padx=10, pady=5)
sphere1_green_error = tk.Label(root, text="")
sphere1_green_error.grid(row=lm.get_row(), column=8, padx=10, pady=5)

label_sphere1_blue = tk.Label(root, text="BLUE (от 0 до 1):")
label_sphere1_blue.grid(row=lm.next_row(), column=6, padx=10, pady=5)
entry_sphere1_blue = tk.Entry(root)
entry_sphere1_blue.grid(row=lm.get_row(), column=7, padx=10, pady=5)
sphere1_blue_error = tk.Label(root, text="")
sphere1_blue_error.grid(row=lm.get_row(), column=8, padx=10, pady=5)

# Разделитель перед следующим блоком
sphere1_color_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
sphere1_color_sep.grid(row=lm.next_row(), column=6, columnspan=2, sticky="ew", pady=10)

# === Цвет второй сферы ===
sphere2_color_head = tk.Label(root, text="Цвет второй сферы (RGB)")
sphere2_color_head.grid(row=lm.next_row(), column=6, padx=10, pady=5, columnspan=2)

label_sphere2_red = tk.Label(root, text="RED (от 0 до 1):")
label_sphere2_red.grid(row=lm.next_row(), column=6, padx=10, pady=5)
entry_sphere2_red = tk.Entry(root)
entry_sphere2_red.grid(row=lm.get_row(), column=7, padx=10, pady=5)
sphere2_red_error = tk.Label(root, text="")
sphere2_red_error.grid(row=lm.get_row(), column=8, padx=10, pady=5)

label_sphere2_green = tk.Label(root, text="GREEN (от 0 до 1):")
label_sphere2_green.grid(row=lm.next_row(), column=6, padx=10, pady=5)
entry_sphere2_green = tk.Entry(root)
entry_sphere2_green.grid(row=lm.get_row(), column=7, padx=10, pady=5)
sphere2_green_error = tk.Label(root, text="")
sphere2_green_error.grid(row=lm.get_row(), column=8, padx=10, pady=5)

label_sphere2_blue = tk.Label(root, text="BLUE (от 0 до 1):")
label_sphere2_blue.grid(row=lm.next_row(), column=6, padx=10, pady=5)
entry_sphere2_blue = tk.Entry(root)
entry_sphere2_blue.grid(row=lm.get_row(), column=7, padx=10, pady=5)
sphere2_blue_error = tk.Label(root, text="")
sphere2_blue_error.grid(row=lm.get_row(), column=8, padx=10, pady=5)

# Разделитель перед следующим блоком
sphere2_color_sep = ttk.Separator(root, orient=tk.HORIZONTAL)
sphere2_color_sep.grid(row=lm.next_row(), column=6, columnspan=2, sticky="ew", pady=10)

# Ввести значения по умолчанию
insert_default_values()

# Основной цикл
root.mainloop()
