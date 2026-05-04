import re

def extract_features(text):
    features = {}

    # URL count
    urls = re.findall(r'http[s]?://\S+', text)
    features['url_count'] = len(urls)

    # Suspicious keywords
    keywords = ['win', 'free', 'urgent', 'click', 'offer', 'bank', 'password']
    features['keyword_count'] = sum(word in text.lower() for word in keywords)

    # Email length
    features['length'] = len(text)

    # Number of digits
    features['digits'] = sum(c.isdigit() for c in text)

    return features