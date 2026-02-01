import WikiObject as wiki
import pandas as pd

scraper = wiki.WikiObject()
scraper.count_words('PS001')
scraper.analyze_relative_word_frequency(chart=True)

tabela = pd.DataFrame({'a':[1,2], 'b':[5,3]}, index = [1,0])

for i in tabela:
    for j in tabela[i]:
        print(j)


from itertools import *
import wordfreq as W

top_words = W.top_n_list('en', 100)  # returns a list of words sorted by frequency
print(top_words)

# Optionally, include their frequencies
top_words_with_freq = [W.word_frequency(word, 'en') for word in top_words] 
s = 0
for i in top_words_with_freq:
    s = s + i

print(s)

x ={'a':[1,2], 'b':[5,3]}
print([i for i in x.values()])