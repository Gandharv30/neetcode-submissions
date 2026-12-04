class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position,speed),reverse=True)
        st = []
        for pos,sp in cars:
            time = (target - pos) / sp

            if not st or st[-1] < time:
                st.append(time)
        return len(st)
        