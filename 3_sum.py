def three_sum(arr,target):
    l1 = []
    arr.sort()
    for i in range(len(arr)-2):
        if i>0 and arr[i]==arr[i-1]:
            continue
        if arr[i]>0:
            break
        l = i+1
        r = len(arr)-1
        while l<r:
            
            sum = arr[i]+arr[r]+arr[l]
            if sum == target:
                l1.append([arr[i],arr[l],arr[r]])
                l+=1
                r-=1
                while l<r and arr[l]==arr[l-1]:
                    l+=1
                while l<r and r<len(arr)-1 and arr[r]==arr[r+1]:
                    r-=1
            
            elif sum < target:
                l+=1
            else:
                r-=1
    return l1

arr = [-1,0,1,2,-1,-4]
target = 0
print(three_sum(arr,target))
