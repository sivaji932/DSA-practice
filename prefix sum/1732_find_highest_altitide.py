"""
LeetCode 1732 Find the Highest Altitude
Difficulty: Easy

Problem: A biker starts a road trip at altitude 0. Given an integer array gain,
where gain[i] represents the net gain in altitude between points i and i + 1, return the
highest altitude reached during the trip.


"""


def largestAltitude(gain):
    max_altitude= 0
    current_altitude= 0
    
    for num in gain:
        current_altitude+= num
        max_altitude= max(current_altitude, max_altitude)
        
    return max_altitude


test_cases = [
    ([-5, 1, 5, 0, -7], 1),
    ([-4, -3, -2, -1, 4, 3, 2], 0),
    ([1, 2, 3, 4, 5], 15),
    ([-1, -2, -3], 0),
    ([3, -2, 5, -1, 2], 7),
]

passed = 0

for i, (gain, expected) in enumerate(test_cases, 1):
    actual = largestAltitude(gain)

    if actual == expected:
        print(f"Test Case {i}: PASSED")
        passed += 1
    else:
        print(f"Test Case {i}: FAILED | Expected: {expected}, Got: {actual}")

print(f"\n{passed}/{len(test_cases)} PASSED")