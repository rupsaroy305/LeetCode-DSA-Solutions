class Solution:
    def findRightInterval(self, intervals):
        starts=[]
        n=len(intervals)
        for i in range(n):
            starts.append([intervals[i][0],i])
        starts.sort()
        result=[]
        for i in range(n):
            target=intervals[i][1]
            left=0
            right=n-1
            ans=-1
            while left<=right:
                mid=(left+right)//2
                if starts[mid][0]>=target:
                    ans=starts[mid][1]
                    right=mid-1
                else:
                    left=mid+1
            result.append(ans)
        return result