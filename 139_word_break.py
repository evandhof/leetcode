# dynamic programming (prefix tree / trie is probably faster but more complex than necessary)

    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s) + 1)
        # pos i == True -> substring of length i is segmentable

        dp[0] = True

        for i in range(1, len(s) + 1):
            for word in wordDict:
                if len(word) <= i and s[:i].endswith(word) and dp[i - len(word)]:
                    dp[i] = True
                    break

        return dp[-1] 
