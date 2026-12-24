import random


def simulate_variant1_two_dice(n_trials=100000, seed=42):
    """
    Блок 2. Варіант 1: Дві гральні кістки (класична ймовірність, операції над подіями).
    Простір елементарних подій Omega = 36 рівноможливих пар (1..6, 1..6).
    Подія A: сума = 8 -> {(2,6), (3,5), (4,4), (5,3), (6,2)}, P(A) = 5/36
    Подія B: максимум >= 5 -> P(B) = 20/36
    Перетин A ∩ B: сума = 8 і max >= 5 -> {(2,6), (3,5), (5,3), (6,2)}, P(A ∩ B) = 4/36
    Об'єднання A ∪ B: P(A ∪ B) = 21/36
    Доповнення ¬A: P(¬A) = 31/36
    Використовується лише стандартна бібліотека random.
    """
    rng = random.Random(seed)

    count_a = 0
    count_b = 0
    count_a_and_b = 0
    count_a_or_b = 0
    count_not_a = 0

    for _ in range(n_trials):
        d1 = rng.randint(1, 6)
        d2 = rng.randint(1, 6)

        is_a = (d1 + d2 == 8)
        is_b = (max(d1, d2) >= 5)

        if is_a:
            count_a += 1
        else:
            count_not_a += 1

        if is_b:
            count_b += 1

        if is_a and is_b:
            count_a_and_b += 1

        if is_a or is_b:
            count_a_or_b += 1

    p_theor = {
        "P(A)": 5 / 36,
        "P(B)": 20 / 36,
        "P(A ∩ B)": 4 / 36,
        "P(A ∪ B)": 21 / 36,
        "P(¬A)": 31 / 36,
    }

    p_stat = {
        "P(A)": count_a / n_trials,
        "P(B)": count_b / n_trials,
        "P(A ∩ B)": count_a_and_b / n_trials,
        "P(A ∪ B)": count_a_or_b / n_trials,
        "P(¬A)": count_not_a / n_trials,
    }

    return p_theor, p_stat


def solve_block4_variant1(total_runs=5000, errors=75):
    """
    Блок 4. Варіант 1: Надійність сервісу.
    Протягом 5000 запусків сервісу 75 завершилися помилкою.
    """
    p_error = errors / total_runs
    p_success = 1.0 - p_error
    return p_error, p_success


if __name__ == "__main__":
    N = 100000
    theor, stat = simulate_variant1_two_dice(n_trials=N)
    print(f"=== Блок 2: Варіант 1 (Дві гральні кістки), N = {N} ===")
    print(f"{'Подія':<12} | {'Теоретична':<12} | {'Статистична':<12} | {'Похибка Δ':<12}")
    print("-" * 56)
    for k in theor:
        t_val = theor[k]
        s_val = stat[k]
        err = abs(s_val - t_val)
        print(f"{k:<12} | {t_val:<12.5f} | {s_val:<12.5f} | {err:<12.5f}")

    check_compl = abs((stat["P(A)"] + stat["P(¬A)"]) - 1.0)
    print(f"\nПеревірка властивості P(¬A) = 1 - P(A): |P(A) + P(¬A) - 1| = {check_compl:.6f}")

    p_err, p_succ = solve_block4_variant1()
    print(f"\n=== Блок 4: Варіант 1 (Надійність сервісу) ===")
    print(f"P(помилки) = 75 / 5000 = {p_err:.4f} ({p_err * 100:.2f}%)")
    print(f"P(успіху)  = 1 - 0.015 = {p_succ:.4f} ({p_succ * 100:.2f}%)")
