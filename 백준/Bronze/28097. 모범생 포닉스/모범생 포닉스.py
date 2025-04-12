Plan_N = int(input()) # 공부 계획의 수
Sum_Stuy = list(map(int, input().split()))

Rest_time = (Plan_N - 1) * 8
Sum_Stuy.append(Rest_time)
Sum_time = sum(Sum_Stuy)
if Plan_N == 1:
    print(0, Sum_time)
else:
    day = Sum_time//24
    time = Sum_time % 24
    print(day, time)