class TreeNode:
    def __init__(self):
        self.child={}
        self.isword=False

class PrefixTree:

    def __init__(self):
        self.root=TreeNode()
        
    def insert(self, word: str) -> None:
        node=self.root
        for char in word:
            if char not in node.child:
                node.child[char]=TreeNode()

            node=node.child[char]
        node.isword=True


    def search(self, word: str) -> bool:

        node=self.root
        for char in word:
            if char not in node.child:
                return False
            node = node.child[char]

        return node.isword
        

    def startsWith(self, prefix: str) -> bool:

        node=self.root
        for char in prefix:
            if char not in node.child:
                return False
            node = node.child[char]

        return True
        
        