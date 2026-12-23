class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        first_cap=word.title()
        all_cap=word.upper()
        all_lower=word.lower()

        if word == first_cap or word == all_cap or word == all_lower:
            return True

        return False    
        