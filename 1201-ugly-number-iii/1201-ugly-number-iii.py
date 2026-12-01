class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def gcd(x,y):
            while y!=0:
                x,y=y, x%y
            return x
        
        def lcm(x,y):
            return (x*y)//gcd(x,y)
        ab=lcm(a,b)
        bc=lcm(b,c)
        ca=lcm(c,a)
        abc=lcm(ab,c)
        low,high=1,2*10**9
        ans=-1
        while low<=high:
            mid=low+(high-low)//2
            count=(mid//a + mid//b + mid//c - mid//ab - mid//bc - mid//ca + mid//abc)
            if count>=n:
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans