def climbStairs(self, n: int) -> int:
    dp = [0]*(n+1)
    dp[0]=1
    dp[1]=1
    for i in range(2,n+1):
        dp[i] = dp[i-1]+dp[i-2]
    return dp[n]
#x=climbStairs(1,3)
#print(x)

def mySqrt(self, x: int) -> int:
    # if x == 1 or x==2:
    #     return 1
    # y=int(x/2)
    z=1
    for i in range(1,x):
        if i*i > x:
            z=i-1
            break
    return z
# print(mySqrt(1,8))
# print(4//2)

import re
text = "你的名字。（8.4）"
score = re.search(r'（(\d+\.+\d+)）',text)
name = text.split('（')[0]
# print(score.group(1))
# print(name)

text = "你的名字。（8.4）"
match = re.search(r'(\d+\.\d+)', text)
if match:
    result = match.group(1)
    # print(result)  # 输出: 8.4

text = '1234&'
number = re.match(r'\d+',text)
print(number.group())