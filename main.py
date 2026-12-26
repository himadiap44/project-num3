class TaskScheduler:
    def __init__(self):
        self.heap = []

    def insert(self, name, priority):
        self.heap.append((priority, name))
        i = len(self.heap) - 1

        # ارفع المهمة طالما أولويتها أكبر من أولوية الأب
        while i > 0:
            parent = (i - 1) // 2

            if self.heap[parent][0] >= self.heap[i][0]:
                break

            self.heap[i], self.heap[parent] = (
                self.heap[parent], self.heap[i]
            )
            i = parent

    def extract_max(self):
        if not self.heap:
            return None

        highest = self.heap[0]
        last = self.heap.pop()

        if self.heap:
            self.heap[0] = last
            i = 0

            # نزّل المهمة لحد ما ترجع خاصية Max-Heap
            while True:
                largest = i
                left = 2 * i + 1
                right = 2 * i + 2

                if left < len(self.heap) and self.heap[left][0] > self.heap[largest][0]:
                    largest = left

                if right < len(self.heap) and self.heap[right][0] > self.heap[largest][0]:
                    largest = right

                if largest == i:
                    break

                self.heap[i], self.heap[largest] = (
                    self.heap[largest], self.heap[i]
                )
                i = largest

        return highest


scheduler = TaskScheduler()

scheduler.insert("Task A", 3)
scheduler.insert("Task B", 10)
scheduler.insert("Task C", 5)

print("Execution order:")

while True:
    task = scheduler.extract_max()

    if task is None:
        break

    priority, name = task
    print(f"{name} - Priority: {priority}")
