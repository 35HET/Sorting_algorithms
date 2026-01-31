import random

class BubbleSort:
    def __init__(self):
        self.reset()

    def reset(self):
        self.i = 0
        self.j = 0
        self.done = False
        self.active = []
        self.steps = 0

    def step(self, nums):

        self.active = []
        
        if self.done: 
            return
        
        self.steps += 1
        
        self.active = [self.j, self.j + 1]
        
        if nums[self.j] > nums[self.j+1]:
            nums[self.j], nums[self.j+1] = nums[self.j+1], nums[self.j]

        self.j += 1
        
        if self.j >= len(nums) - self.i - 1:
            self.j = 0
            self.i += 1
        
        if self.i >= len(nums) - 1:
            self.done = True

class InsertionSort:
    def __init__(self):
        self.reset()

    def reset(self):
        self.i = 1
        self.j = 0
        self.key = None
        self.done = False
        self.active = []
        self.steps = 0

    def step(self, nums):

        if self.done:
            return
        
        self.steps += 1
        
        if self.key is None:
            self.key = nums[self.i]
            self.j = self.i - 1
            self.active = [self.i]
            return
        
        if self.j >= 0 and nums[self.j] > self.key:
            nums[self.j+1] = nums[self.j]
            self.active = [self.j, self.j + 1]
            self.j -= 1
            return
        
        nums[self.j+1] = self.key
        self.active = [self.j + 1]
        self.key = None
        self.i += 1

        if self.i >= len(nums):
            self.done = True

class SelectionSort:
    def __init__(self):
        self.reset()

    def reset(self):
        self.i = 0
        self.k = self.i + 1
        self.done = False
        self.min_idx = self.i
        self.active = []
        self.steps = 0

    def step(self, nums):

        self.active = []

        if self.done:
            return
        
        self.steps += 1
        
        if self.k < len(nums):
            self.active = [self.i, self.k, self.min_idx]

            if nums[self.k] < nums[self.min_idx]:
                self.min_idx = self.k

            self.k += 1
            return
        
        self.active = [self.i, self.min_idx]
        nums[self.i], nums[self.min_idx] = nums[self.min_idx], nums[self.i]

        self.i += 1

        if self.i >= len(nums) - 1:
            self.done = True
            return
        
        self.min_idx = self.i; self.k = self.i + 1

class ShellSort:
    def __init__(self):
        self.reset()

    def reset(self):
        self.gap = None
        self.i = 0
        self.j = 0
        self.temp = None
        self.done = False
        self.active = []
        self.steps = 0

    def step(self, nums):

        self.active = []

        if self.done:
            return
        
        self.steps += 1
        
        if self.gap is None:
            self.gap = len(nums) // 2
            self.i = self.gap
            return
        
        if self.gap <= 0:
            self.done = True
            return
        
        if self.i < len(nums):
            if self.temp is None:
                self.temp = nums[self.i]
                self.j = self.i
                self.active = [self.i]
                return   
            
        
            if self.j >= self.gap and nums[self.j - self.gap] > self.temp:
                self.active = [self.j, self.j - self.gap]
                nums[self.j] = nums[self.j - self.gap]
                self.j -= self.gap
                return
            
            nums[self.j] = self.temp
            self.temp = None
            self.i += 1
            self.active = [self.j]
            return

        if self.i >= len(nums):
            self.gap //= 2
            self.i = self.gap
            self.temp = None

class MergeSort:
    def __init__(self):
        self.reset()

    def reset(self):
        self.width = 1
        self.left = 0
        self.i = self.j = self.k = 0
        self.temp = []
        self.done = False
        self.active = []
        self.steps = 0
        self.phase = "init"

    def step(self, nums):
        if self.done:
            return

        self.steps += 1
        n = len(nums)

        if self.width >= n:
            self.done = True
            return

        if self.phase == "init":
            self.left = 0
            self.phase = "merge"
            return

        mid = min(self.left + self.width, n)
        right = min(self.left + 2 * self.width, n)

        if self.phase == "merge":
            self.i = self.left
            self.j = mid
            self.temp = []
            self.phase = "compare"
            return

        if self.phase == "compare":
            if self.i < mid and self.j < right:
                self.active = [self.i, self.j]
                if nums[self.i] <= nums[self.j]:
                    self.temp.append(nums[self.i]); self.i += 1
                else:
                    self.temp.append(nums[self.j]); self.j += 1
                return

            if self.i < mid:
                self.active = [self.i]
                self.temp.append(nums[self.i]); self.i += 1
                return

            if self.j < right:
                self.active = [self.j]
                self.temp.append(nums[self.j]); self.j += 1
                return

            self.k = 0
            self.phase = "write"
            return

        if self.phase == "write":
            self.active = [self.left + self.k]
            nums[self.left + self.k] = self.temp[self.k]
            self.k += 1

            if self.k >= len(self.temp):
                self.left += 2 * self.width
                self.phase = "merge" if self.left < n else "next"
            return

        if self.phase == "next":
            self.width *= 2
            self.phase = "init"

class QuickSort:
    def __init__(self):
        self.reset()

    def reset(self):
        self.stack = []
        self.low = self.high = 0
        self.i = self.j = 0
        self.pivot = None
        self.phase = "init"
        self.done = False
        self.active = []
        self.steps = 0

    def step(self, nums):
        if self.done:
            return

        self.steps += 1

        if self.phase == "init":
            self.stack = [(0, len(nums) - 1)]
            self.phase = "pop"
            return

        if self.phase == "pop":
            if not self.stack:
                self.done = True
                return
            self.low, self.high = self.stack.pop()
            self.pivot = nums[self.high]
            self.i = self.low - 1
            self.j = self.low
            self.phase = "partition"
            return

        if self.phase == "partition":
            if self.j < self.high:
                self.active = [self.j, self.high]
                if nums[self.j] <= self.pivot:
                    self.i += 1
                    nums[self.i], nums[self.j] = nums[self.j], nums[self.i]
                self.j += 1
                return

            nums[self.i + 1], nums[self.high] = nums[self.high], nums[self.i + 1]
            p = self.i + 1

            if p - 1 > self.low:
                self.stack.append((self.low, p - 1))
            if p + 1 < self.high:
                self.stack.append((p + 1, self.high))

            self.phase = "pop"

class HeapSort:
    def __init__(self):
        self.reset()

    def reset(self):
        self.n = 0
        self.i = 0
        self.root = 0
        self.phase = "build"
        self.done = False
        self.active = []
        self.steps = 0

    def step(self, nums):
        if self.done:
            return

        self.steps += 1

        if self.n == 0:
            self.n = len(nums)
            self.i = self.n // 2 - 1
            return

        if self.phase == "build":
            if self.i < 0:
                self.phase = "sort"
                return
            self.root = self.i
            self.phase = "heapify"
            return

        if self.phase == "heapify":
            largest = self.root
            l = 2 * self.root + 1
            r = 2 * self.root + 2

            if l < self.n and nums[l] > nums[largest]:
                largest = l
            if r < self.n and nums[r] > nums[largest]:
                largest = r

            self.active = [self.root, largest]

            if largest != self.root:
                nums[self.root], nums[largest] = nums[largest], nums[self.root]
                self.root = largest
                return

            self.i -= 1
            self.phase = "build"
            return

        if self.phase == "sort":
            if self.n <= 1:
                self.done = True
                return
            nums[0], nums[self.n - 1] = nums[self.n - 1], nums[0]
            self.n -= 1
            self.root = 0
            self.phase = "heapify"

class RadixSort:
    def __init__(self):
        self.reset()

    def reset(self):
        self.exp = 1
        self.i = 0
        self.count = [0] * 10
        self.output = []
        self.phase = "count"
        self.done = False
        self.active = []
        self.steps = 0

    def step(self, nums):
        if self.done:
            return

        self.steps += 1
        n = len(nums)

        if self.phase == "count":
            if self.i < n:
                digit = (nums[self.i] // self.exp) % 10
                self.count[digit] += 1
                self.active = [self.i]
                self.i += 1
                return

            for i in range(1, 10):
                self.count[i] += self.count[i - 1]
            self.output = [0] * n
            self.i = n - 1
            self.phase = "build"
            return

        if self.phase == "build":
            if self.i >= 0:
                digit = (nums[self.i] // self.exp) % 10
                self.output[self.count[digit] - 1] = nums[self.i]
                self.count[digit] -= 1
                self.active = [self.i]
                self.i -= 1
                return

            self.i = 0
            self.phase = "copy"
            return

        if self.phase == "copy":
            if self.i < n:
                nums[self.i] = self.output[self.i]
                self.active = [self.i]
                self.i += 1
                return

            self.exp *= 10
            self.count = [0] * 10
            self.i = 0

            if max(nums) // self.exp == 0:
                self.done = True
            else:
                self.phase = "count"
