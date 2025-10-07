# friends = ['Oana', 'Andreea', 'Cojo']
# print(friends[0])
# print(friends[-1])
# print(friends[0:2])

# friends.append("Claudiu")
# print(friends)
# friends[0:0] = ["Andrei"]
# print(friends)
# friends.remove('Claudiu')
# print(friends)

friends = ["Oana", "Andreea", "Cojo", "Andrei", "Mara"]

# nums = [4, 42, 78, 1, 5]
# nums.reverse()
# print(nums)
# nums.sort()
# print(nums)
# print(sorted(nums, reverse=True))

# nums = [10, 20, 30, 40]
# print(nums)
# numscopy = nums.copy()
# print(numscopy)
# mynums = list(nums)
# print(nums)
# mycopy = nums[:]
# print(mycopy)
# mycopy.sort()
# print(mycopy)
# print(sorted(mycopy, reverse=True))


friends = ["Oana", "Andreea", "Paula"]
print(friends)
print(type(friends))

mytuple = tuple(friends)
print(mytuple)
print(type(mytuple))

newlist = list(mytuple)
newlist.append("Ana")
print(newlist)
print(type(newlist))
