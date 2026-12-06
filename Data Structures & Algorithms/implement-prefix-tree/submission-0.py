class PrefixTree:
    class Node:
        def __init__(self):
            self.char_list = [None] * 26
            self.endWord = False
    def __init__(self):
        self.root = self.Node()

    def insert(self, word: str) -> None:
        current = self.root
        for c in word:
            pos = ord(c) - ord("a")

            if current.char_list[pos] is None:
                current.char_list[pos] = self.Node()
            current = current.char_list[pos]
            # else:
        current.endWord = True

    def search(self, word: str) -> bool:
        current = self.root
        for c in word:
            pos = ord(c) - ord("a")

            if current.char_list[pos]:
                current = current.char_list[pos]
                # print(c)
                # print(current.char_list)
                # print(current.endWord)
            else:
                return False
        
        return current.endWord
        

    def startsWith(self, prefix: str) -> bool:
        current = self.root
        for c in prefix:
            pos = ord(c) - ord("a")

            if current.char_list[pos]:
                # current.char_list[pos] = self.Node()
                current = current.char_list[pos]
            else:
                return False
        return True
        
        