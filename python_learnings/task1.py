# def singleNumber(nums):
#     result = 0
#     for num in nums:
#         result ^= num   
#     return result

# print(singleNumber([4, 1, 2, 1, 2])) 



def singleNumber(nums):
    for num in nums:
        if nums.count(num) == 1:  
            return num


print(singleNumber([4, 1, 2, 1, 2])) 

