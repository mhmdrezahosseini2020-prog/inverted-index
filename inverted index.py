import re
from collections import defaultdict


# SAMPLE TEXT GENERATOR (3 DOCUMENTS)

sample_text1 = """
Technology has become deeply woven into the fabric of modern society, influencing nearly every aspect of daily life. In the past, tools and machines were designed primarily to solve simple, repetitive problems, but today technology shapes how people communicate, learn, work, and entertain themselves. One of the most significant changes brought by technology is the speed at which information travels. News, research, and personal messages can move across the world in seconds. This rapid exchange of information has created new opportunities for global collaboration, allowing teams in different countries to design products, write software, and conduct scientific research together in real time.
The rise of artificial intelligence has further accelerated technological progress. AI systems now assist with tasks that once required human judgment, such as analyzing medical images, reviewing financial transactions, and recommending personalized content. While many people welcome the convenience AI provides, others worry about issues related to privacy, fairness, and accountability. These concerns highlight the importance of ethical guidelines governing how AI models are trained and deployed. For example, organizations must ensure that the data used to train AI systems is accurate, diverse, and free from harmful biases.
Another major technological advancement is cloud computing, which allows individuals and businesses to store large amounts of data on remote servers rather than on personal devices. Cloud services enable users to access files, applications, and computing resources from virtually anywhere. This flexibility has transformed industries such as education, healthcare, and entertainment. For example, students can collaborate on shared documents, doctors can review patient records during emergencies, and viewers can stream high-quality videos without worrying about storage limitations.
Cybersecurity has become a critical area of focus as digital systems grow more interconnected. Criminals increasingly target sensitive information such as credit card numbers, passwords, and identity documents. To counter these threats, companies are investing in encryption technologies, intrusion detection systems, and employee training programs. Individuals are also encouraged to follow best practices such as using strong passwords, enabling two-factor authentication, and avoiding suspicious links. Despite these efforts, security breaches remain a major challenge, demonstrating that cybersecurity must evolve alongside technological development.
The future of technology promises even more dramatic changes. Quantum computing, for example, has the potential to revolutionize fields like cryptography, materials science, and weather prediction. Biotechnology and genetic engineering are opening new possibilities in medical treatment and agriculture. Meanwhile, advancements in robotics may lead to safer workplaces by automating dangerous tasks such as construction, mining, and disaster response. These innovations underscore the importance of preparing future generations with strong technical skills and an understanding of digital systems.
Ultimately, the impact of technology depends on how people choose to use it. When applied thoughtfully, technology can enrich lives, expand opportunities, and solve complex global problems. However, it also requires responsibility, awareness, and cooperation among governments, companies, and individuals. As society moves forward, balancing innovation with ethical considerations will remain essential for ensuring that technology serves the common good.
"""


sample_text2 = """
Information retrieval is a foundational discipline in computer science that focuses on locating relevant information within large collections of documents, databases, and digital archives. The goal of an information retrieval system is not only to store data efficiently but also to return meaningful results in response to user queries. One of the most widely used structures in this field is the inverted index, which maps each term to the documents where it appears. This structure enables extremely fast searching because the system does not need to scan entire files in order to find matching words.
Search engines such as Google, Bing, and DuckDuckGo rely heavily on information retrieval principles. When a user enters a query, the system first tokenizes the text, removes stopwords, and applies stemming or lemmatization to normalize the words. It then compares the processed query terms against the inverted index. The result is a list of documents ranked by relevance. Ranking models such as TF-IDF, BM25, and neural retrieval methods estimate relevance by considering factors like term frequency, document length, and semantic similarity.
Evaluation is an essential part of designing retrieval systems. Metrics such as precision, recall, F1-score, and mean average precision help researchers measure how accurately a system identifies relevant documents. High precision indicates that most returned documents are useful, while high recall shows that the system does not overlook many relevant items. Depending on the application, designers may need to balance these metrics differently. For example, a medical retrieval system prioritizes high recall to ensure that important information is not missed, while an e-commerce search engine may focus more on precision to present relevant products quickly.
Modern information retrieval incorporates techniques from natural language processing and machine learning to improve search quality. Word embeddings, such as Word2Vec and GloVe, represent words as vectors in a semantic space, allowing systems to recognize relationships between similar terms. More advanced models like BERT and GPT can understand context, enabling them to interpret complex queries more effectively. These models help search engines handle ambiguous or conversational language, such as questions phrased in everyday speech.
Another important area in retrieval is personalization. Systems can adapt search results based on user preferences, past behavior, or location. For example, a user interested in sports may receive different news recommendations compared to someone who follows technology trends. While personalization improves user experience, it also raises concerns about privacy and filter bubbles. Designers must strike a balance between tailored results and diverse, unbiased information exposure.
As digital content continues to expand at an exponential rate, scalability becomes a major challenge. Distributed indexing frameworks like Elasticsearch and Apache Solr are widely used to manage massive datasets. These systems support real-time indexing, fault tolerance, and load balancing across clusters. Cloud-based retrieval solutions further enhance scalability by allocating resources dynamically as data grows.
Looking ahead, the future of information retrieval lies in multimodal search, where users can search using images, audio, or video instead of text. Another emerging area is context-aware retrieval, where systems consider user intent, environment, and task to deliver highly relevant results. With ongoing research in deep learning and human-computer interaction, information retrieval will remain a vital and rapidly evolving field.
"""


sample_text3 = """
Computer science education has undergone significant transformation in recent decades as technology continues to influence nearly every aspect of human life. Traditional teaching methods focused heavily on lectures and theoretical concepts, but modern programs emphasize hands-on learning, creativity, and real-world problem solving. Students are encouraged to experiment, write code, and build projects from the early stages of their academic journey. This shift reflects the growing demand for practical skills in the technology industry, where employers seek individuals who can design, implement, and maintain complex systems.
A strong foundation in algorithms and data structures remains central to computer science education. These concepts help students understand how information is organized, manipulated, and optimized within software systems. Sorting algorithms, graph traversal, and hashing techniques are more than academic exercises—they are tools that power search engines, databases, network routing, and security protocols. Mastery of these fundamentals enables students to solve advanced computational problems and develop efficient applications.
Programming languages also play a key role in shaping a student’s educational experience. Introductory courses often use languages like Python or Java due to their readability and widespread use. As students progress, they may explore systems programming in C or C++, web development with JavaScript, or data science using specialized libraries. Exposure to multiple programming paradigms—including procedural, object-oriented, and functional programming—helps students think critically about software design and choose appropriate tools for different tasks.
Beyond technical skills, computer science education increasingly emphasizes ethical reasoning and social responsibility. Topics such as data privacy, algorithmic bias, digital security, and environmental sustainability are now integrated into curricula. Educators recognize that technology can have profound societal impacts, both positive and negative. Students must therefore learn how to evaluate the consequences of their work and make informed decisions when designing systems that affect millions of people.
Collaboration and communication are also essential components of modern computer science programs. Group projects mirror industry environments, where teams work together to solve complex challenges. These experiences teach students how to manage workloads, resolve conflicts, and deliver cohesive results. Participation in research projects, hackathons, and internships further enhances their problem-solving abilities and professional readiness.
The future of computer science education is likely to involve more personalized and adaptive learning experiences. AI-powered tutoring systems can analyze individual learning patterns and recommend tailored exercises. Virtual and augmented reality tools offer immersive environments for exploring abstract concepts like computer architecture or network protocols. Online platforms and remote collaboration tools make high-quality education accessible to students around the world, breaking down barriers related to geography or resources.
As technology continues to evolve, lifelong learning becomes essential. Computer science graduates must stay updated with new programming languages, frameworks, and methodologies. The rapid pace of innovation means that tools used today may become obsolete within a few years. Educational programs that promote curiosity, adaptability, and continuous self-improvement will best prepare students for successful and meaningful careers in the digital age.
"""


# Write sample documents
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

        z.keys = y.keys[t:(2 * t - 1)]
        y.keys = y.keys[0:t - 1]

        if not y.leaf:
            z.children = y.children[t:(2 * t)]
            y.children = y.children[0:t]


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



# INVERTED INDEX FUNCTIONS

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
