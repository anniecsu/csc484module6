# import beautifulsoup, nltk, and matplotlit and wordcloud libraries
import requests
from bs4 import BeautifulSoup

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# this helps identify which stopwords to remove
nltk.download('stopwords')
nltk.download('punkt')
nltk.download('punkt_tab')

import matplotlib.pyplot as plt
from wordcloud import WordCloud

# get html from python.org
response = requests.get("https://python.org/")
html_content = response.content

# parse through the site
soup = BeautifulSoup(html_content, "html.parser")

# get all text on the webpage
text = soup.get_text()

# put extracted text into txt file
with open("site_contents.txt", "w", encoding="utf-8") as file:
    file.write(text)

# lowercase the text and separate each word, remove punctuation
tokens = word_tokenize(text.lower())
clean_tokens = [t for t in tokens if t.isalnum()]

# remove stop words
stop_words = set(stopwords.words('english'))
filtered_tokens = [word for word in clean_tokens if word not in stop_words]

# initiate empty dictionary for wordcloud
word_cloud_dict = {}

# count frequencies of each word and add to dict
for word in filtered_tokens:
    word_cloud_dict[word] = word_cloud_dict.get(word, 0) + 1

# create wordcloud and plot from dictionary
wordcloud = WordCloud(width = 1000, height = 500).generate_from_frequencies(word_cloud_dict)

# show the plot, remove axis for cleaner plot
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')

# save file as png
plt.savefig('wordcloud.png', bbox_inches='tight', dpi=300)
plt.close()

