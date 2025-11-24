import re
from collections import defaultdict


# SAMPLE TEXT GENERATOR 

sample_text1 = (
    """
Technology has become an essential part of modern society, shaping the way people communicate, work, and learn.
From artificial intelligence to cloud computing, digital systems continue to evolve at an unprecedented pace.
This document explores various aspects of technological development, highlighting the importance of innovation
and collaboration among researchers, engineers, and developers. The role of data analysis has also become crucial
as organizations rely on large datasets to guide decision-making processes. Furthermore, the ethical concerns
surrounding technology have sparked global debates on privacy, transparency, and responsibility. As more devices
become interconnected, cybersecurity risks continue to grow, requiring proactive measures to protect sensitive
information. The future of technology promises even faster advancements, with fields like quantum computing,
bioinformatics, robotics, and machine learning pushing the boundaries of what is possible. Students, professionals,
and researchers must stay informed about these developments to contribute effectively to the digital world.
"""
    * 10
)

sample_text2 = (
    """
Information retrieval is a core area of computer science focused on finding relevant information within large
collections of data. Search engines, digital libraries, and recommendation systems all depend on information
retrieval techniques to operate efficiently. This document examines indexing, ranking models, evaluation metrics,
and query processing methods used in modern retrieval systems. The inverted index is one of the most fundamental
structures for text search, mapping each term to a list of documents in which it appears. Advanced retrieval
techniques incorporate natural language processing, machine learning, and semantic analysis to improve search
accuracy. Researchers continue to explore deep learning methods to better understand user intent and document
relationships. As digital content continues to grow exponentially, scalable retrieval systems are more important
than ever. Students studying advanced information retrieval must understand concepts like TF-IDF, BM25, and vector
space models to design efficient systems. Evaluation processes such as precision, recall, and MAP help determine
how well a retrieval system performs. The future of IR lies in personalization and context-aware search.
"""
    * 10
)

sample_text3 = (
    """
Computer science education has transformed significantly over the past decades. Universities now emphasize
problem-solving, creativity, and hands-on experience through practical projects. This document discusses learning
strategies, curriculum design, and the importance of algorithms and data structures. Students often begin with
programming fundamentals before moving on to topics like operating systems, networks, artificial intelligence, and
distributed computing. These foundational subjects prepare learners for real-world challenges in software engineering
and system design. As the tech industry evolves, new courses in cybersecurity, data engineering, cloud platforms, and
machine learning have emerged. Educators also stress the importance of ethical reasoning and social responsibility in
the development of technology. Group projects and research activities foster collaboration, communication skills, and
innovation. With rapid technological growth, continuous learning has become essential for students, professionals, and
researchers alike. The future of computer science education will likely include more personalized learning pathways,
AI-driven tutoring systems, and immersive simulations to enhance understanding.
"""
    * 10
)


# Write documents
with open("doc1.txt", "w", encoding="utf-8") as f:
    f.write(sample_text1)

with open("doc2.txt", "w", encoding="utf-8") as f:
    f.write(sample_text2)

with open("doc3.txt", "w", encoding="utf-8") as f:
    f.write(sample_text3)


# B-TREE IMPLEMENTATION

class BTreeNode:
    def __init__(self, t, leaf=False):
        self.t = t
        self.keys = []
        self.children = []
        self.leaf = leaf

    def insert_non_full(self, key):
        i = len(self.keys) - 1

        if self.leaf:
            self.keys.append(key)
            self.keys.sort()
        else:
            while i >= 0 and key < self.keys[i]:
                i -= 1
            i += 1

            if len(self.children[i].keys) == 2 * self.t - 1:
                self.split_child(i)
                if key > self.keys[i]:
                    i += 1

            self.children[i].insert_non_full(key)

    def split_child(self, i):
        t = self.t
        y = self.children[i]
        z = BTreeNode(t, y.leaf)

        self.children.insert(i + 1, z)
        self.keys.insert(i, y.keys[t - 1])

        z.keys = y.keys[t: (2 * t - 1)]
        y.keys = y.keys[0: t - 1]

        if not y.leaf:
            z.children = y.children[t: (2 * t)]
            y.children = y.children[0: t]


class BTree:
    def __init__(self, t=3):
        self.t = t
        self.root = BTreeNode(t, True)

    def insert(self, key):
        root = self.root

        if len(root.keys) == 2 * self.t - 1:
            new_root = BTreeNode(self.t, False)
            new_root.children.append(root)
            new_root.split_child(0)
            self.root = new_root

            i = 0
            if key > new_root.keys[0]:
                i = 1

            new_root.children[i].insert_non_full(key)

        else:
            root.insert_non_full(key)

    def inorder(self, node=None):
        if node is None:
            node = self.root

        result = []

        if node.leaf:
            return node.keys.copy()

        for i in range(len(node.keys)):
            result.extend(self.inorder(node.children[i]))
            result.append(node.keys[i])

        result.extend(self.inorder(node.children[-1]))

        return result


# INVERTED INDEX IMPLEMENTATION

def tokenize(text):
    text = text.lower()
    return re.findall(r"[a-zA-Z]+", text)


def build_inverted_index(files):
    inverted_index = defaultdict(lambda: defaultdict(int))
    dictionary_tree = BTree(t=3)

    for doc_id, file in enumerate(files):
        with open(file, "r", encoding="utf-8") as f:
            text = f.read()

        tokens = tokenize(text)

        for word in tokens:
            inverted_index[word][doc_id] += 1
            dictionary_tree.insert(word)

    return inverted_index, dictionary_tree


# MAIN PROGRAM

def main():
    files = ["doc1.txt", "doc2.txt", "doc3.txt"]
    inverted_index, dictionary_tree = build_inverted_index(files)

    print("\n==================== STANDARD INVERTED INDEX ====================\n")
    for term in sorted(inverted_index.keys()):
        print(f"{term}: {dict(inverted_index[term])}")

    print("\n==================== DICTIONARY (B-TREE INORDER) ====================\n")
    terms = dictionary_tree.inorder()
    print(terms)


if __name__ == "__main__":
    main()
