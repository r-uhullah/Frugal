from collections import defaultdict

STOP_WORDS = {
    # Articles & Determiners
    "a", "an", "the", "this", "that", "these", "those", "such", "each", "every",
    "either", "neither", "some", "any", "no", "none", "both", "few", "more",
    "most", "other", "another", "much", "many", "all",

    # Pronouns
    "i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your",
    "yours", "yourself", "yourselves", "he", "him", "his", "himself", "she",
    "her", "hers", "herself", "it", "its", "itself", "they", "them", "their",
    "theirs", "themselves", "what", "which", "who", "whom", "whose",

    # Auxiliary & Common Verbs
    "am", "is", "are", "was", "were", "be", "been", "being", "have", "has",
    "had", "having", "do", "does", "did", "doing", "will", "would", "shall",
    "should", "can", "could", "may", "might", "must", "ought",

    # Prepositions
    "about", "above", "across", "after", "against", "along", "amid", "among",
    "around", "as", "at", "before", "behind", "below", "beneath", "beside",
    "between", "beyond", "but", "by", "concerning", "considering", "despite",
    "down", "during", "except", "for", "from", "in", "inside", "into", "like",
    "near", "of", "off", "on", "onto", "out", "outside", "over", "past",
    "regarding", "round", "since", "through", "throughout", "till", "to",
    "toward", "towards", "under", "underneath", "unlike", "until", "up", "upon",
    "with", "within", "without",

    # Conjunctions
    "and", "or", "nor", "so", "yet", "although", "because", "if", "once",
    "than", "though", "unless", "when", "whenever", "where", "whereas",
    "wherever", "whether", "while",

    # Adverbs & Filler
    "again", "almost", "already", "also", "always", "anywhere", "back",
    "even", "ever", "everywhere", "far", "further", "here", "how", "however",
    "just", "least", "less", "never", "now", "often", "only", "otherwise",
    "perhaps", "quite", "rather", "really", "seldom", "sometimes", "soon",
    "still", "then", "there", "therefore", "thus", "together", "too", "very",
    "well", "why",

    # Common Web / HTML Text Noise
    "http", "https", "www", "com", "org", "net", "html", "php", "asp",
    "cookie", "cookies", "privacy", "policy", "terms", "copyright", "reserved",
    "rights", "click", "menu", "skip", "content", "navigation", "login", "sign"
}


def data_tokenizer(text):
    tokens = [token for token in text.split() if token not in STOP_WORDS or len(token) > 1]
    return tokens

def indexer(page_data):
    inverted_index = defaultdict(lambda : defaultdict(int))
    for url, data in page_data.items():
        full_text = f"{data['title']}{data["content"]}"
        tokens = data_tokenizer(full_text)
        
        for word in tokens:
            inverted_index[word][url] += 1
    
    return {word: dict(urls) for word, urls in inverted_index.items()}
            
        