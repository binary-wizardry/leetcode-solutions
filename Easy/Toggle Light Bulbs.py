class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        counter = Counter(bulbs)
        return sorted(bulb for bulb, count in counter.items() if count % 2)
