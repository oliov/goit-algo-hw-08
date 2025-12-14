import heapq

def merge_k_lists(lists):
    merged = []
    for list_ in lists:
        merged.extend(list_)
    heapq.heapify(merged) 
    return [heapq.heappop(merged) for _ in range(len(merged))]


lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
merged_list = merge_k_lists(lists)
print("Відсортований список:", merged_list)