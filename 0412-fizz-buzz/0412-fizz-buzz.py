class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        # SC: O(N)
        # TC: O(N)
        value_to_str = {
            3: "Fizz",
            5: "Buzz"
        }
        res = []
        for i in range(1, n + 1):
            part = ""
            if i % 3 == 0:
                part += value_to_str[3]
            if i % 5 == 0:
                part += value_to_str[5]
            if i % 5 != 0 and i % 3 != 0:
                part += str(i)
            res.append(part)
        return res