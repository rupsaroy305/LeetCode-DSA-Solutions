class SnapshotArray:
    def __init__(self, length):
        self.snap_id=0
        self.arr=[[] for _ in range(length)]
    def set(self, index, val):
        self.arr[index].append([self.snap_id,val])
    def snap(self):
        self.snap_id+=1
        return self.snap_id-1
    def get(self, index, snap_id):
        values=self.arr[index]
        left=0
        right=len(values)-1
        ans=0
        while left<=right:
            mid=(left+right)//2
            if values[mid][0]<=snap_id:
                ans=values[mid][1]
                left=mid+1
            else:
                right=mid-1
        return ans