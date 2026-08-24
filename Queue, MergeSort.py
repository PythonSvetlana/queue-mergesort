class Queue:
    def __init__(self):
        self.items = []
    
    def enqueue(self, item):
        """Добавляет элемент в конец очереди"""
        self.items.append(item)
    
    def dequeue(self):
        """Удаляет и возвращает первый элемент очереди"""
        if self.is_empty():
            raise IndexError("Очередь пуста")
        return self.items.pop(0)
    
    def is_empty(self):
        """Проверяет, пуста ли очередь"""
        return len(self.items) == 0
    
    def peek(self):
        """Возвращает первый элемент без удаления"""
        if self.is_empty():
            raise IndexError("Очередь пуста")
        return self.items[0]
    
    def size(self):
        """Возвращает размер очереди"""
        return len(self.items)

# Моделирование обработки задач

class Task:
    def __init__(self, name, duration):
        self.name = name
        self.duration = duration

def process_tasks(tasks):
    task_queue = Queue()
    current_time = 0
    
    # Добавляем задачи в очередь
    for task in tasks:
        task_queue.enqueue(task)
    
    print("Обработка задач:")
    while not task_queue.is_empty():
        current_task = task_queue.dequeue()
        current_time += current_task.duration
        print(f"Задача {current_task.name} завершена в момент времени {current_time}")

# Пример использования
tasks = [
    Task("Задача 1", 5),
    Task("Задача 2", 3),
    Task("Задача 3", 8)
]

# Реализация MergeSort

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    # Разделение массива
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]
    
    # Рекурсивная сортировка
    left = merge_sort(left)
    right = merge_sort(right)
    
    # Слияние
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Пример использования
arr = [38, 27, 43, 3, 9, 82, 10]
sorted_arr = merge_sort(arr)
print("Отсортированный массив:", sorted_arr)


# Анализ производительности и визуализация

import time
import random
import matplotlib.pyplot as plt

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def measure_time(sort_func, data):
    start = time.perf_counter()
    sort_func(data.copy())
    end = time.perf_counter()
    return end - start

sizes = [10, 100, 1000]
merge_sort_times = []
bubble_sort_times = []

for size in sizes:
    data = random.sample(range(10000), size)
    merge_sort_times.append(measure_time(merge_sort, data))
    bubble_sort_times.append(measure_time(bubble_sort, data))

# Визуализация результатов
plt.figure(figsize=(10, 6))
plt.plot(sizes, merge_sort_times, marker='o', label='Сортировка слиянием')
plt.plot(sizes, bubble_sort_times, marker='s', label='Сортировка пузырьком')

plt.title('Сравнение времени выполнения сортировок')
plt.xlabel('Размер массива')
plt.ylabel('Время выполнения (секунды)')
plt.xscale('log')  # Логарифмическая шкала для лучшей визуализации
plt.yscale('log')  # Логарифмическая шкала для лучшей визуализации
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()