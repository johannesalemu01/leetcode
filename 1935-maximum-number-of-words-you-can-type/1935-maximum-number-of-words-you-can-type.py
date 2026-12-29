class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        list_text=text.split()
        broken_set=set(brokenLetters)

        count=0

        for word in list_text:
            if not (set(word) &  broken_set):
                count+=1

        return count        