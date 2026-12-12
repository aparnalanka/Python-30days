print("Day05 Coding (Part a) ")
print('-'*50)
print("Response Time Statistics \n")

times = [1.2, 0.4, 3.1, 0.9, 2.5]

if not times:
    print("No data")
else:
    times_sort = sorted(times, reverse = True)
    

    # print number of readings (length)
    times_length = len(times)
    print(f"Readings: {times_length}")

    # print the fastest time
    print(f"Fastest: {times_sort[-1]}")

    # print the slowest time
    print(f"Slowest: {times_sort[0]}")

    # print average of all the times to 2 decimal places

    total = 0
    for i in times_sort:
        total += i
    print(f"Average: {total/times_length:.2f}")

    # print the two slowest times with the slowest first

    print(f"Two Slowest: {times_sort[0:2]}")

    # print original
    print(f"Original: {times}")