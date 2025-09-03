def word_frequency_counter(text):
    # Step 1: Converting text to lower case then spliting it with space to have list of words.
    words = text.lower().split()

    # Step 2: Remove punctuation from words
    cleaned_words = []
    for word in words:
        cleaned_words.append(word.strip(".,!?:;"))
    words = cleaned_words   

    # Step 3: Use dictionary (HashMap) to count
    count_dict = {}
    for word in words:
        count_dict[word] = count_dict.get(word, 0) + 1

    # Step 4: Sort by frequency (descending) then alphabetically
    sorted_words = sorted(count_dict.items(), key=lambda x: (-x[1], x[0]))

    # Step 5: Print top 3 frequent words
    print("Top 3 most frequent words are:")
    for word, count in sorted_words[:3]:
        print(f"{word} -> {count}")

text = input("Enter a paragraph:")
word_frequency_counter(text)
