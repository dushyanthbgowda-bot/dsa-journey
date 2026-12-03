
# LeetCode 636 - Exclusive Time of Functions
# Topic: Stack

class Solution:
    def exclusiveTime(self, n: int, logs: list[str]) -> list[int]:

        # Stores exclusive execution time of each function
        result = [0] * n

        # Tracks currently executing functions
        stack = []

        # First timestamp that has not been counted yet
        prev_time = 0

        for log in logs:
            fid, action, timestamp = log.split(":")
            fid = int(fid)
            timestamp = int(timestamp)

            if action == "start":

                # If another function is running,
                # count its time until the new function starts
                if stack:
                    result[stack[-1]] += timestamp - prev_time

                # Start the new function
                stack.append(fid)
                prev_time = timestamp

            else:
                # Function ends: include the ending timestamp
                result[stack.pop()] += timestamp - prev_time + 1

                # Next function resumes from the next timestamp
                prev_time = timestamp + 1

        return result


# Example
n = 2
logs = [
    "0:start:0",
    "1:start:2",
    "1:end:5",
    "0:end:6"
]

# Output: [3, 4]


# Time Complexity: O(L)
# L = number of logs

# Auxiliary Space: O(n + D)
# D = maximum depth of nested function calls
