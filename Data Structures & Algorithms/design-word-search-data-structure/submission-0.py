class TreeNode:
    def __init__(self):
        self.children={}
        self.isword=False

class WordDictionary:

    def __init__(self):
        self.root=TreeNode()

    def addWord(self, word: str) -> None:
        node=self.root

        for char in word:
            if char not in node.children:
                node.children[char]=TreeNode()
            
            node=node.children[char]
        node.isword=True

    def search(self, word: str) -> bool:
        def dfs(j,root):
            node=root

            for i in range(j,len(word)):
                c=word[i]
                if c==".":
                    for c in node.children.values():
                        if dfs(i+1,c):
                            return True
                    return False
                else:
                    if c not in node.children:
                        return False
                    node=node.children[c]
            return node.isword

        return dfs(0,self.root)
    