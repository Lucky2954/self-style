text = 'efgh34ijk'
# print(text.upper().title())

y = 15
def my_func():
    y =25
    # print(y)
my_func()
# print(y)

text = "enjoy coding python"
# print(text.replace('o','#',2))

# print(len("abcd")==4)
# print(5 in [1,2,3,4])
# print(4>=3)
# print('x' in 'abc')

d = {1:"x", 2:"y",3:"z"}
# d[3]=5
# print(list(d))

def romanToInt(self, s: str) -> int:
    sum = 0
    n = len(s)
    for index,value in enumerate(s):
        next_value = s[index+1] if index+1<n else None
        match value:
            case 'I':
                if next_value == 'V' or next_value == 'X' :
                    sum -=1
                else:
                    sum +=1
            case 'V':
                sum +=5
            case 'X':
                if next_value == 'L' or next_value == 'C':
                    sum -= 10
                else:
                    sum += 10
            case 'L':
                sum += 50
            case 'C':
                if next_value == 'D' or next_value == 'M':
                    sum -= 100
                else:
                    sum += 100
            case 'D':
                sum += 500
            case 'M':
                sum += 1000
    return sum

s = romanToInt('','MCMXCIV')
# print(s)

def romanToInt2(self,s:str):
    sum_all = 0
    n = len(s)
    roman_value = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
    for index, value in enumerate(s):
        if index +1 < n and roman_value[value]<roman_value[s[index+1]]:
            sum_all -= roman_value[value]
        else:
            sum_all += roman_value[value]
    return sum_all
s1 = romanToInt2('','MCMXCIV')
# print(s1)

def isValid(self, s: str) -> bool:
    total = []
    left_right = {'(':')','[':']','{':'}'}
    right_left = {v:k for k,v in left_right.items()}
    for i in s:
        if i in left_right:
            total.append(i)
        else:
            if total != [] and right_left[i] == total[-1]:
                total.pop()
            else:
                total.append(i)
    if total == []:
        return True
    else:
        return False
# print(isValid('',']'))

from typing import List
def threeSum(self, nums: List[int]) -> List[List[int]]:
    array_list = []
    n = len(nums)
    nums.sort()
    for i in range(n-2):
        x = nums[i]
        if i>0 and x == nums[i-1]:
            continue
        if x + nums[i+1] + nums[i+2]>0:
            break
        if x + nums[-1] + nums[-2]<0:
            continue
        j = i+1
        k = n-1
        while j<k:
            s = x+ nums[j]+nums[k]
            if s > 0:
                k -= 1
            elif s < 0:
                j +=1
            else:
                temp_list = [x,nums[j],nums[k]]
                array_list.append(temp_list)
                j+=1
                while j<k and nums[j] ==nums[j-1]:
                    j+=1
                k-=1
                while j<k and nums[k] == nums[k-1]:
                    k -= 1
    return array_list

def threeSum2(self, nums: List[int]) -> List[List[int]]:
    array_list = []
    n = len(nums)
    for index,value in enumerate(nums):
        for i in range(index+1,n):
            for j in range(i+1,n):
                if nums[index]+nums[i]+nums[j] == 0:
                    temp_list = [nums[index], nums[i], nums[j]]
                    temp_list.sort()
                    if temp_list not in array_list:
                        array_list.append(temp_list)
            if n-index <=2:
                break
    return array_list
# print(threeSum2('',[0,0,0]))

def threeSumClosest(self, nums: List[int], target: int) -> int:
    sum_set = set()
    n = len(nums)
    nums.sort()
    for i in range(n - 2):
        x = nums[i]
        j = i + 1
        k = n - 1
        while j < k:
            s = x + nums[j] + nums[k]
            sum_set.add(s)
            k -= 1
            if j == k:
                j += 1
                k = n - 1
    reduce_list = [abs(target - x) for x in array_list]
    x = min(reduce_list)
    x_index = reduce_list.index(x)
    return array_list[x_index]

print(threeSumClosest('',[-1,2,1,-4],1))

# print(threeSumClosest('',[-13,592,-501,770,-952,-675,322,-829,-246,657,608,485,-112,967,-30,182,-969,559,-286,-64,24,365,-158,701,535,-429,-217,28,948,-114,-536,-711,693,23,-958,-283,-700,-672,311,314,-712,-594,-351,658,747,949,70,888,166,495,244,-380,-654,454,-281,-811,-168,-839,-106,877,-216,523,-234,-8,289,-175,920,-237,-791,-976,-509,-4,-3,298,-190,194,-328,265,150,210,285,-176,-646,-465,-97,-107,668,892,612,-54,-272,-910,557,-212,-930,-198,38,-365,-729,-410,932,4,-565,-329,-456,224,443,-529,-428,-294,191,229,112,-867,-163,-979,236,-227,-388,-209,984,188,-549,970,951,-119,-146,801,-554,564,-769,334,-819,-356,-724,-219,527,-405,-27,-759,722,-774,758,394,146,517,870,-208,742,-782,336,-364,-558,-417,663,-914,536,293,-818,
#                           847,-322,408,876,-823,827,167],7175))

def threeSum3(self, nums: List[int], target: int) -> int:
    reduce_list = [abs(target-x) for x in nums]
    reduce_list2 = list(reduce_list)
    print(nums)
    print(reduce_list)
    x = min(reduce_list2)
    print('x:'+ str(x))
    x_index = reduce_list.index(x)
    print(x_index)

    reduce_list2.remove(x)
    y = min(reduce_list2)
    print('y:'+ str(y))
    y_index = reduce_list.index(y)
    print(y_index)

    reduce_list2.remove(y)
    z = min(reduce_list2)
    z_index = reduce_list.index(z)

    print(nums[x_index],nums[y_index],nums[z_index])
    return nums[x_index]+nums[y_index]+nums[z_index]

# print(threeSum3('',[1,1,-1],0))

    n = len(nums)
    nums.sort()
    temp_value = 0
    for i in range(n-2):
        x = nums[i]
        j = i + 1
        k = n - 1
        while j < k:
            if temp_value ==0:
                min_value = x + nums[j] + nums[k]
                temp_value +=1
            s = x + nums[j] + nums[k]
            if min_value > s:
                min_value = s
            # print(x,nums[j],nums[k])
            # array_list.append(s)
            k-=1
            if j == k:
                j+=1
                k= n-1
    return min_value