from jenkins_assignment.app import add

assert add(10, 20) == 30
assert add(5, 5) == 10
assert add(-5, 5) == 0

print("All test cases passed successfully")