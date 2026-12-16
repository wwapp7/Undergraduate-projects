import numpy as np
import math
from ray import Ray


def midpoint(a, b):
    return 0.5 * (a + b)


def interval_radius(a, b):
    return 0.5 * (b - a)


def affine_addition(x, y):
    return np.array([x[0] + y[0], x[1] + y[1], x[2] + y[2]])


def affine_subtraction(x, y):
    return np.array([x[0] - y[0], x[1] - y[1], x[2] + y[2]])


def affine_multiplication(x, y):
    x0, x1, ex = x
    y0, y1, ey = y
    u = abs(x1)
    v = abs(y1)
    new_x0 = x0 * y0 + 0.5 * x1 * y1
    new_x1 = x0 * y1 + y0 * x1
    new_ex = ex * ey + ey * (abs(x0) + u) + ex * (abs(y0) + v) + u * v - 0.5 * abs(x1 * y1)
    return np.array([new_x0, new_x1, new_ex])


def affine_interval(x):
    return np.array([x[0] - abs(x[1]) - x[2], x[0] + abs(x[1]) + x[2]])


def affine_constant(c):
    return np.array([c, 0.0, 0.0])


def affine_form(tmin, tmax):
    center = midpoint(tmin, tmax)
    radius = interval_radius(tmin, tmax)
    return np.array([center, radius, 0.0])


def affine_cell_form(amin, amax):
    return np.array([midpoint(amin, amax), 0.0, interval_radius(amin, amax)])


def function(x, y, z):
    xx = affine_multiplication(x, x)
    yy = affine_multiplication(y, y)
    zz = affine_multiplication(z, z)
    affine_sum = affine_addition(affine_addition(xx, yy), zz)
    return affine_subtraction(affine_sum, affine_constant(1.0))


def affine_function(origin, direction, interval, funkcja=function):
    t_affine = affine_form(interval[0], interval[1])
    x = affine_addition(affine_constant(origin[0]), affine_multiplication(t_affine, affine_constant(direction[0])))
    y = affine_addition(affine_constant(origin[1]), affine_multiplication(t_affine, affine_constant(direction[1])))
    z = affine_addition(affine_constant(origin[2]), affine_multiplication(t_affine, affine_constant(direction[2])))
    return funkcja(x, y, z)


def contains_root(ray, tmin, tmax, eps, funkcja=function):
    lo, hi = min(tmin, tmax) - eps, max(tmin, tmax) + eps
    fmin, fmax = affine_interval(affine_function(ray.origin, ray.direction, (lo, hi), funkcja))
    return fmin <= 0 <= fmax


def ray_intersect(ray, tmin, tmax, eps=1e-5, funkcja=function):
    f = affine_function(ray.origin, ray.direction, (tmin, tmax), funkcja)
    t_affine = affine_form(tmin, tmax)
    fmin, fmax = affine_interval(f)
    if fmin > 0 or fmax < 0:
        return None
    f0, f1, ef = f
    t0, t1, et = t_affine
    if f1 == 0:
        tmin_pruned, tmax_pruned = tmin, tmax
    else:
        t_central = t0 - t1 * f0 / f1
        delta = ef * abs(t1 / f1)
        tmin_pruned = max(tmin, t_central - delta)
        tmax_pruned = min(tmax, t_central + delta)
    if (tmax_pruned - tmin_pruned) < eps:
        if contains_root(ray, tmin_pruned, tmax_pruned, eps, funkcja):
            return (tmin_pruned + tmax_pruned) / 2.0
        return None
    tmid = (tmin_pruned + tmax_pruned) / 2.0
    left = ray_intersect(ray, tmin_pruned, tmid, eps, funkcja)
    if left is not None:
        return left
    right = ray_intersect(ray, tmid, tmax_pruned, eps, funkcja)
    return right


def ray_cell_interval(ray, cell_min, cell_max):
    tmin, tmax = 0.0, float('inf')
    for a in range(3):
        o = ray.origin[a]
        d = ray.direction[a]
        if d == 0:
            if o < cell_min[a] or o > cell_max[a]:
                return None
            continue
        t1 = (cell_min[a] - o) / d
        t2 = (cell_max[a] - o) / d
        tmin = max(tmin, min(t1, t2))
        tmax = min(tmax, max(t1, t2))
    if tmax < tmin:
        return None
    return tmin, tmax


def ray_intersect_with_cell_culling(ray, cell_min, cell_max, max_depth=5, eps=1e-5, funkcja=function):
    interval = ray_cell_interval(ray, cell_min, cell_max)
    if interval is None:
        return None
    tmin, tmax = interval
    x = affine_cell_form(cell_min[0], cell_max[0])
    y = affine_cell_form(cell_min[1], cell_max[1])
    z = affine_cell_form(cell_min[2], cell_max[2])
    f = funkcja(x, y, z)
    fmin, fmax = affine_interval(f)
    if fmin > 0 or fmax < 0:
        return None
    if max_depth == 0:
        return ray_intersect(ray, tmin, tmax, eps, funkcja)
    mid = (np.array(cell_min) + np.array(cell_max)) / 2.0
    children = []
    for dx_i in [0, 1]:
        for dy_i in [0, 1]:
            for dz_i in [0, 1]:
                sub_min = [cell_min[0] + dx_i * (mid[0] - cell_min[0]),
                           cell_min[1] + dy_i * (mid[1] - cell_min[1]),
                           cell_min[2] + dz_i * (mid[2] - cell_min[2])]
                sub_max = [mid[0] + dx_i * (cell_max[0] - mid[0]),
                           mid[1] + dy_i * (cell_max[1] - mid[1]),
                           mid[2] + dz_i * (cell_max[2] - mid[2])]
                sub_interval = ray_cell_interval(ray, sub_min, sub_max)
                if sub_interval is not None:
                    children.append((sub_interval[0], sub_min, sub_max))
    children.sort(key=lambda c: c[0])
    for _, sub_min, sub_max in children:
        result = ray_intersect_with_cell_culling(ray, sub_min, sub_max, max_depth - 1, eps, funkcja)
        if result is not None:
            return result
    return None


def ray_intersect_gpu(ray, t_min, t_max, eps=1e-5, funkcja=function):
    def length(v):
        return math.sqrt(sum(c * c for c in v))

    f = affine_function(ray.origin, ray.direction, (t_min, t_max), funkcja)
    fmin, fmax = affine_interval(f)
    if fmin > 0.0 or fmax < 0.0:
        return None

    dlast = int(math.log2(max((t_max - t_min) * length(ray.direction) / eps, 1.0)))
    if dlast > 32:
        dlast = 32
    stack = [None] * 33
    stack[0] = (t_min, t_max)
    d = 0
    mask = 0

    while True:
        lo, hi = stack[d]
        mid = midpoint(lo, hi)
        interval = (lo, mid) if (mask & 1) == 0 else (mid, hi)

        model = affine_function(ray.origin, ray.direction, interval, funkcja)
        fmin, fmax = affine_interval(model)
        if fmin <= 0.0 <= fmax:
            t0 = midpoint(interval[0], interval[1])
            t1 = 0.5 * (interval[1] - interval[0])
            f0, f1, ef = model
            if f1 == 0:
                tmin1, tmax1 = interval[0], interval[1]
            else:
                tmin1 = max(t0 - f0 * t1 / f1 - t1 * abs(ef / f1), interval[0])
                tmax1 = min(t0 - f0 * t1 / f1 + t1 * abs(ef / f1), interval[1])
            if d == dlast or (tmax1 - tmin1) < eps:
                if contains_root(ray, tmin1, tmax1, eps, funkcja):
                    return tmin1
            else:
                d += 1
                mask <<= 1
                stack[d] = (tmin1, tmax1)
                continue

        while (mask & 1) == 1:
            mask >>= 1
            d -= 1
            if d < 0:
                return None
        mask += 1


if __name__ == "__main__":
    ray = Ray([0, 0, -3], [0, 0, 1])

    def print_intersection(method_name, t):
        if t is None:
            print(f"{method_name}: No intersection found")
        else:
            point = ray.origin + t * ray.direction
            print(f"{method_name}: Intersection at t = {t:.6f}, point = {point}")

    print("Ray:", ray.origin, "->", ray.direction)
    print("Function: f(x,y,z) = x^2 + y^2 + z^2 - 1")

    print("\nBase Recursive:")
    t = ray_intersect(ray, 0.0, 5.0)
    print_intersection("Base Recursive", t)

    print("\nCell Culling:")
    t = ray_intersect_with_cell_culling(ray, [-2, -2, -2], [2, 2, 2], max_depth=4)
    print_intersection("Cell Culling", t)

    print("\nGPU-like Stackless:")
    t = ray_intersect_gpu(ray, 0.0, 5.0)
    print_intersection("GPU-like Stackless", t)
