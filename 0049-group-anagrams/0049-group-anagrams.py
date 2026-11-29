class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # ana_list =  []
        
        # for word in strs:
        #     if len(ana_list)==0:
        #         ana_list.append([word])
        #     else:
                
        #         for anagrams in ana_list:
        #             found= False
        #             if len(anagrams):
        #                 ana = {}
        #                 if len(anagrams[0])!= len(word):
        #                     continue
        #                 for s in anagrams[0]:
        #                     ana[s]= ana.get(s,0)+1
        #                 for t in word:
        #                     if t not in ana:
        #                         continue
        #                     ana[t] -=1
        #                     if ana[t]<0:
        #                         continue
        #                 anagrams.append(word)
        #                 found = True
        #                 break
        #         if not found:
        #             ana_list.append([word])
        # return ana_list

        ana_list = []
        
        for word in strs:
            if len(ana_list)==0:
                ana_list.append([word])
            else:
                for anagrms in ana_list:
                    found= False
                    if len(anagrms[0])!= len(word):
                        continue
                    if sorted(anagrms[0]) != sorted(word):
                        continue
                    anagrms.append(word)
                    found=True
                    break
                if not found:
                    ana_list.append([word])
        return ana_list