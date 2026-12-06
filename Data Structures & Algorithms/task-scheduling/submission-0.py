class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        import heapq
        count_task = {}
        for task in tasks:
            count_task[task] = count_task.get(task, 0) + 1

        max_heap = [(-count, task) for task, count in count_task.items()]


        heapq.heapify(max_heap)
        i = 0
        priority_queue = []
        heapq.heapify(priority_queue)
        current_time = 0
        while max_heap or priority_queue:
            while priority_queue and current_time >= priority_queue[0][0]:
                item = heapq.heappop(priority_queue)
                heapq.heappush(max_heap, item[1])
            if max_heap:
                current = heapq.heappop(max_heap)
                count, task = current[0], current[1]
                if count + 1 < 0:
                    heapq.heappush(priority_queue, ((current_time + n + 1), (count+1, task)))


            current_time += 1
            

            # if i == 5:
            #     break
            # i+=1
        return current_time

