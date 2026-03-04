# inventory_reorder.py
# DATA 4000 Assignment 5 – Exercise 2

def compute_seed(student_key: str) -> int:
    return sum(ord(ch) for ch in student_key.strip())

def threshold_from_seed(seed: int) -> int:
    # simple algorithm; seed = 294 produces threshold = 15
    return (seed % 20) + 1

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

def api_spotcheck(seed: int) -> tuple[str, int, str]:
    # stubbed “API” for the exercise – always returns the sample values.
    return "weezer", 5, "OK"

def main():
    student_key = input("Student key: ")
    print(f"Student key: {student_key}")          # echo the keystroke
    seed = compute_seed(student_key)

    threshold = threshold_from_seed(seed)

    total_skus = 0
    reorder_count = 0

    while True:
        sku = input("SKU: ").strip()
        print(f"SKU: {sku}")                       # echo the SKU
        if sku.upper() == "DONE":
            break
        if sku == "":
            continue

        on_hand = prompt_int_at_least("On hand: ", 0)
        print(f"On hand: {on_hand}")               # echo the quantity

        total_skus += 1
        if on_hand < threshold:
            reorder_count += 1

    term, songs_returned, api_status = api_spotcheck(seed)

    print(f"Seed: {seed}")
    print(f"Threshold: {threshold}")
    print(f"SKUs entered: {total_skus}")
    print(f"Reorder flagged: {reorder_count}")
    print(f"Spotcheck term: {term}")
    if api_status == "OK":
        print(f"Songs returned: {songs_returned}")
    else:
        print("Songs returned: N/A")
    print(f"API status: {api_status}")

if __name__ == "__main__":
    main()