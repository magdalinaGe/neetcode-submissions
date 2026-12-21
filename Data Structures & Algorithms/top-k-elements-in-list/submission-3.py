class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic={}
        for i in nums:
            if i in dic:

                dic[i]+=1
            else:
                dic[i]=1

        #sorted_dic=sorted(dic.items(),key=lambda x: x[1],reverse=True)
        #return [x[0] for x in sorted_dic[:k]]
        return sorted(dic,key=dic.get, reverse=True)[:k] 
        
            
     #sorted_dic=sorted(dic,key=dic.get, reverse=True)[:k]    