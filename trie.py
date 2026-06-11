class TrieNode:

    def __init__(self):
        self.children = {}
        self.end = False


class Trie:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):

        node = self.root

        for ch in word:

            if ch not in node.children:
                node.children[ch] = TrieNode()

            node = node.children[ch]

        node.end = True

    def search(self, word):

        node = self.root

        for ch in word:

            if ch not in node.children:
                return False

            node = node.children[ch]

        return node.end


# Create Trie
trie = Trie()

# Insert words
trie.insert("machine")
trie.insert("machinery")
trie.insert("machinelearning")

# Search
print(trie.search("machine"))          # True
print(trie.search("machinery"))        # True
print(trie.search("machinelearning"))  # True
print(trie.search("google"))           # False