#!/usr/bin/env python3

DEFAULT_PRODUCTS = [
    {"name": "Laptop", "price": 89990, "discount": 10},
    {"name": "Mouse", "price": 2490, "discount": 15},
    {"name": "Keyboard", "price": 5490, "discount": 0},
    {"name": "Monitor", "price": 27990, "discount": 25},
]

def enrich_products(products: list):
    """
    Добавляет поле final_price к каждому товару

    :param products: список словарей с товарами
    :return: новый список словарей с добавленным полем final_price
    """
    # **p распаковывает словарь (создает копию), чтобы не менять оригинал.
    add_final = lambda p: {
        **p,
        "final_price": round(p["price"] * (100 - p["discount"]) / 100, 2)
    }
    return list(map(add_final, products))


def merge_sort(items: list):
    """
    Сортирует список словарей

    :param items: список словарей для сортировки
    :return: новый отсортированный список
    """
    if len(items) <= 1:
        return items

    mid = len(items) // 2
    left_half = merge_sort(items[:mid])
    right_half = merge_sort(items[mid:])

    return merge(left_half, right_half)


def merge(left: list, right: list):
    """
    Сливает два отсортированных списка в один

    :param left: левая половина списка
    :param right: правая половина списка
    :return: объединенный отсортированный список
    """
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i]["final_price"] <= right[j]["final_price"]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


if __name__ == "__main__":
    user_products = []
    while True:
        raw = input("Товар (Название Цена Скидка) или enter для завершения: ").strip()
        if not raw:
            break
        try:
            name, price_str, discount_str = raw.rsplit(maxsplit=2)
            user_products.append({
                "name": name,
                "price": float(price_str),
                "discount": float(discount_str)
            })
        except ValueError:
            print("Не пошло. Введите: Название Цена Скидка")

    if not user_products:
        products = DEFAULT_PRODUCTS
    else:
        products = user_products

    enriched = enrich_products(products)
    print(enriched)

    sorted_items = merge_sort(enriched)
    print(sorted_items)
