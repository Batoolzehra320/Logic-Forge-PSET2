def min_cancelled_bookings(intervals):
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[1]) #acc. to the constraints itss better to sort by the end time
    removal = 0
    last_end = intervals[0][1]
    # scanout the  intervals
    for i in range(1, len(intervals)):
        start,end = intervals[i]
        if start < last_end: #overlapping condition
         removal += 1
        else:
            # No overlap so just keep it
            last_end = end
    return removal
print(min_cancelled_bookings([[1,2], [2,3], [3,4], [1,3], [1,4]]))