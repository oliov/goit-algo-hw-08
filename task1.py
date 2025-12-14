import heapq


def calc_connections_cost(cables, is_from_min=True):
    sign = 1 if is_from_min else -1 # Знак для створення maxheap (з версії 3.14 можна використати heapify_max)
    heap = [sign * cable for cable in cables] # Буфер для обробки даних
    heapq.heapify(heap) # Ініціалізуємо кучу з буферу
    # Зберігає ціну з'єдання двох кабелів. Ініціалізуємо довжиною першого кабеля
    cables_connection_sum = heapq.heappop(heap) 
    total_cost = 0 # Вартість з'єднання загальна
    # Поки в купі є кабелі з'єднуємо їх з рештою кабелів, 
    # та додаємо вартість з'єдання до загальної вартості
    while heap:
        cables_connection_sum += heapq.heappop(heap) 
        total_cost += cables_connection_sum
    return sign * total_cost



cables = [10, 15, 25, 5, 3]

print(f"Cost if connects shortes first: {calc_connections_cost(cables)}")

print(f"Cost if connects longest first: {calc_connections_cost(cables, is_from_min=False)}")