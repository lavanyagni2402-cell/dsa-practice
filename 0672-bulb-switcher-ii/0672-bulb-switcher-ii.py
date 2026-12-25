class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(n, 3)

        states = set()

        for mask in range(16):
            if bin(mask).count('1') > presses:
                continue

            if (presses - bin(mask).count('1')) % 2 != 0:
                continue

            state = [1] * n

            for i in range(n):
                if mask & 1:
                    state[i] ^= 1
                if mask & 2 and i % 2 == 0:
                    state[i] ^= 1
                if mask & 4 and i % 2 == 1:
                    state[i] ^= 1
                if mask & 8 and i % 3 == 0:
                    state[i] ^= 1

            states.add(tuple(state))

        return len(states)