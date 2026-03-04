# pos_checkout.py
# DATA 4000 Assignment 5 — Exercise 1

def compute_seed(student_key: str) -> int:
    return sum(ord(ch) for ch in student_key.strip())

def prompt_nonempty(prompt_text: str) -> str:
    while True:
        value = input(prompt_text).strip()
        if value == "":
            continue
        return value

def prompt_positive_float(prompt_text: str) -> float:
    while True:
        raw = input(prompt_text)
        try:
            value = float(raw)
            if value <= 0:
                continue
            return value
        except ValueError:
            continue

def prompt_int_at_least(prompt_text: str, minimum: int) -> int:
    while True:
        raw = input(prompt_text)
        try:
            value = int(raw)
            if value < minimum:
                continue
            return value
        except ValueError:
            continue

def main():
    student_key = input("Student key: ")
    seed = compute_seed(student_key)

    subtotal = 0.0
    total_units = 0

    while True:
        item_name = input("Item name: ").strip()
        if item_name.upper() == "DONE":
            break
        if item_name == "":
            continue

        unit_price = prompt_positive_float("Unit price: ")
        quantity = prompt_int_at_least("Quantity: ", 1)

        subtotal += unit_price * quantity
        total_units += quantity

    # Discount logic
    discount_percent = 10 if (total_units >= 10 or subtotal >= 100) else 0
    discount_amount = subtotal * (discount_percent / 100.0)
    after_discount = subtotal - discount_amount

    # Seed-based perk
    perk_applied = "YES" if (seed % 2 == 1) else "NO"
    total = after_discount - 3.0 if (seed % 2 == 1) else after_discount
    if total < 0:
        total = 0.0

    # Output (exact labels + formatting)
    print(f"Seed: {seed}")
    print(f"Units: {total_units}")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Discount: {discount_percent}%")
    print(f"Perk applied: {perk_applied}")
    print(f"Total: ${total:.2f}")

if __name__ == "__main__":
    main()