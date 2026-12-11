class Solution:
    def topKFrequent(self, nums, k):
        count = {}
        for n in nums:
            count[n] = count.get(n, 0) + 1                         # count each number
        ordered = sorted(count, key=count.get, reverse=True) # sort by count; key=count.get means "compare each number by its count"; biggest first 
        return ordered[:k]                      # first k numbers