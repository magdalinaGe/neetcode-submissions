class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        dic={}
        #buckets for frequencies 
        freq=[[] for i in range(len(nums)+1) ]

        #value + frequency
        for i in nums:
            dic[i]=dic.get(i,0)+1
        for i, f in dic.items():
            freq[f].append(i)

        res=[]
        for i in range(len(freq)-1,0,-1):
            for n in freq[i]:
                res.append(n)
                if len(res)==k:
                    return res


        #sorted_dic=sorted(dic.items(),key=lambda x: x[1],reverse=True)
        #return [x[0] for x in sorted_dic[:k]]
        #return sorted(dic,key=dic.get, reverse=True)[:k] 
        
            
    