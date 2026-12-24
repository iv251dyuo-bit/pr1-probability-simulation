import math
import os
import random


def simulate_block1(p_true=0.3, n_values=None, seed=42):
    """
    Блок 1: Випробування Бернуллі та перевірка Закону великих чисел (ЗВЧ).
    Використовується лише стандартна бібліотека random.
    """
    if n_values is None:
        n_values = [10, 100, 1000, 10000, 100000, 1000000]

    rng = random.Random(seed)
    results = []
    for n in n_values:
        m = 0
        for _ in range(n):
            if rng.random() < p_true:
                m += 1
        w = m / n
        delta = abs(w - p_true)
        results.append((n, m, w, delta))
    return results


def simulate_block3(n_values=None, seed=42):
    """
    Блок 3: Геометрична ймовірність методом Монте-Карло (оцінка числа pi).
    Використовуються лише стандартні бібліотеки random та math.
    """
    if n_values is None:
        n_values = [10, 100, 1000, 10000, 100000, 1000000]

    rng = random.Random(seed)
    results = []
    for n in n_values:
        inside = 0
        for _ in range(n):
            x = rng.uniform(-1.0, 1.0)
            y = rng.uniform(-1.0, 1.0)
            if x * x + y * y <= 1.0:
                inside += 1
        pi_est = 4.0 * inside / n
        delta = abs(pi_est - math.pi)
        results.append((n, inside, pi_est, delta))
    return results


def save_svg_plots(b1_res, b3_res, svg_path="graphics/simulation_results.svg"):
    """
    Побудова графіків збіжності (у логарифмічній шкалі по осі N) засобами чистого Python
    у векторному форматі SVG без використання сторонніх бібліотек.
    """
    os.makedirs(os.path.dirname(svg_path), exist_ok=True)

    width, height = 960, 420
    pad_l, pad_r, pad_t, pad_b = 65, 30, 50, 55
    plot_w = (width // 2) - pad_l - pad_r
    plot_h = height - pad_t - pad_b

    def render_panel(offset_x, title, n_vals, y_vals, y_true, y_label, line_color):
        all_y = list(y_vals) + [y_true]
        span = max(all_y) - min(all_y)
        margin = span * 0.18 if span > 0 else 0.05
        y_min = min(all_y) - margin
        y_max = max(all_y) + margin

        elems = []
        elems.append(
            f'<text x="{offset_x + pad_l + plot_w / 2}" y="28" text-anchor="middle" '
            f'font-family="sans-serif" font-size="14" font-weight="bold">{title}</text>'
        )
        elems.append(
            f'<text x="{offset_x + pad_l + plot_w / 2}" y="{height - 12}" text-anchor="middle" '
            f'font-family="sans-serif" font-size="12">Кількість випробувань N (log-шкала)</text>'
        )
        elems.append(
            f'<text x="{offset_x + 18}" y="{pad_t + plot_h / 2}" text-anchor="middle" '
            f'font-family="sans-serif" font-size="12" '
            f'transform="rotate(-90 {offset_x + 18},{pad_t + plot_h / 2})">{y_label}</text>'
        )

        elems.append(
            f'<rect x="{offset_x + pad_l}" y="{pad_t}" width="{plot_w}" height="{plot_h}" '
            f'fill="#ffffff" stroke="#333333" stroke-width="1"/>'
        )

        for i in range(6):
            val = y_min + (y_max - y_min) * i / 5
            py = pad_t + plot_h - (i / 5) * plot_h
            elems.append(
                f'<line x1="{offset_x + pad_l}" y1="{py:.1f}" x2="{offset_x + pad_l + plot_w}" '
                f'y2="{py:.1f}" stroke="#e0e0e0" stroke-dasharray="3,3"/>'
            )
            elems.append(
                f'<text x="{offset_x + pad_l - 8}" y="{py + 4:.1f}" text-anchor="end" '
                f'font-family="sans-serif" font-size="10">{val:.3f}</text>'
            )

        log_min = math.log10(min(n_vals))
        log_max = math.log10(max(n_vals))
        for n in n_vals:
            lx = (math.log10(n) - log_min) / (log_max - log_min)
            px = offset_x + pad_l + lx * plot_w
            elems.append(
                f'<line x1="{px:.1f}" y1="{pad_t}" x2="{px:.1f}" y2="{pad_t + plot_h}" '
                f'stroke="#e0e0e0" stroke-dasharray="3,3"/>'
            )
            exp = int(round(math.log10(n)))
            elems.append(
                f'<text x="{px:.1f}" y="{pad_t + plot_h + 18}" text-anchor="middle" '
                f'font-family="sans-serif" font-size="10">10^{exp}</text>'
            )

        ty = pad_t + plot_h - ((y_true - y_min) / (y_max - y_min)) * plot_h
        elems.append(
            f'<line x1="{offset_x + pad_l}" y1="{ty:.1f}" x2="{offset_x + pad_l + plot_w}" '
            f'y2="{ty:.1f}" stroke="#d62728" stroke-width="1.8" stroke-dasharray="6,4"/>'
        )

        pts = []
        for n, yv in zip(n_vals, y_vals):
            lx = (math.log10(n) - log_min) / (log_max - log_min)
            px = offset_x + pad_l + lx * plot_w
            py = pad_t + plot_h - ((yv - y_min) / (y_max - y_min)) * plot_h
            pts.append(f"{px:.1f},{py:.1f}")
        elems.append(
            f'<polyline fill="none" stroke="{line_color}" stroke-width="2.2" points="{" ".join(pts)}"/>'
        )
        for pt in pts:
            cx, cy = pt.split(",")
            elems.append(f'<circle cx="{cx}" cy="{cy}" r="4" fill="{line_color}"/>')

        leg_x = offset_x + pad_l + plot_w - 175
        leg_y = pad_t + 14
        elems.append(
            f'<rect x="{leg_x - 6}" y="{leg_y - 10}" width="170" height="38" '
            f'fill="#ffffff" fill-opacity="0.92" stroke="#cccccc"/>'
        )
        elems.append(
            f'<line x1="{leg_x}" y1="{leg_y}" x2="{leg_x + 20}" y2="{leg_y}" '
            f'stroke="{line_color}" stroke-width="2.2"/>'
        )
        elems.append(
            f'<text x="{leg_x + 26}" y="{leg_y + 4}" font-family="sans-serif" font-size="10">Експеримент</text>'
        )
        elems.append(
            f'<line x1="{leg_x}" y1="{leg_y + 18}" x2="{leg_x + 20}" y2="{leg_y + 18}" '
            f'stroke="#d62728" stroke-width="1.8" stroke-dasharray="5,3"/>'
        )
        elems.append(
            f'<text x="{leg_x + 26}" y="{leg_y + 22}" font-family="sans-serif" font-size="10">'
            f'Теорія ({y_true:.4f})</text>'
        )
        return "\n  ".join(elems)

    n1 = [r[0] for r in b1_res]
    w1 = [r[2] for r in b1_res]
    n3 = [r[0] for r in b3_res]
    pi3 = [r[2] for r in b3_res]

    p1 = render_panel(0, "Блок 1: Закон великих чисел (P=0.3)", n1, w1, 0.3, "Частота W(A)", "#1f77b4")
    p2 = render_panel(width // 2, "Блок 3: Оцінка π (Монте-Карло)", n3, pi3, math.pi, "Оцінка π", "#2ca02c")

    svg_content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">\n'
        f'  <rect width="100%" height="100%" fill="#fafafa"/>\n'
        f'  {p1}\n'
        f'  {p2}\n'
        f'</svg>\n'
    )

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)


if __name__ == "__main__":
    b1 = simulate_block1(p_true=0.3)
    print("=== Блок 1: Перевірка ЗВЧ (P(A) = 0.3) ===")
    print(f"{'N':<10} | {'M':<10} | {'W(A)':<12} | {'Δ = |W - P|':<12}")
    print("-" * 52)
    for n, m, w, d in b1:
        print(f"{n:<10} | {m:<10} | {w:<12.6f} | {d:<12.6f}")

    b3 = simulate_block3()
    print("\n=== Блок 3: Оцінка π методом Монте-Карло ===")
    print(f"{'N':<10} | {'M_circle':<10} | {'π_est':<12} | {'Δ = |π_est - π|':<15}")
    print("-" * 55)
    for n, m, pi_e, d in b3:
        print(f"{n:<10} | {m:<10} | {pi_e:<12.6f} | {d:<15.6f}")

    save_svg_plots(b1, b3)
    print("\nВекторний графік збережено у graphics/simulation_results.svg")
