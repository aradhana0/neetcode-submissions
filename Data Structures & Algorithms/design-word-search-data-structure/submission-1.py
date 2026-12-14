class TrieNode:
    def __init__(self):
        self.children = {}
        self.wordEnd = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for w in word:
            if w not in curr.children:
                curr.children[w] = TrieNode()
            curr = curr.children[w]
        curr.wordEnd = True
        

    def search(self, word: str) -> bool:
        def helper(word, root): 
            curr = root
            if not word:
                return curr.wordEnd

            for idx, w in enumerate(word):
                if w == ".":
                    for c in curr.children:
                        if helper(word[idx+1:], curr.children[c]):
                            return True
                    return False
                else:
                    if w in curr.children:  
                        curr = curr.children[w]
                    else:
                        return False
            return curr.wordEnd
        return helper(word, self.root)