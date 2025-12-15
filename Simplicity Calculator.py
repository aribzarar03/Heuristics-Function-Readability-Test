import ch1text

def count_total_syllables(words):
    count = 0

    for word in words:
        word_count = count_syllables(word)  
        count = count + word_count

    return count


def count_syllables(word):
    count = 0

    if not word:
        return 0  

    endings = '.;!?'
    last_char = word[-1]

    if last_char in endings:
        processed_word = word[0:-1]
    else:
        processed_word = word

    if len(processed_word) <= 3:
        return 1

    if processed_word[-1] in 'eE':
        processed_word = processed_word[0:-1]

    vowels = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
    prev_was_vowel = False

    for char in processed_word:
        if char in vowels:
            if not prev_was_vowel:      
                count = count + 1
            prev_was_vowel = True
        else:
            prev_was_vowel = False

    if processed_word[-1] in 'yY':
        count = count + 1

    return count


def count_sentences(text):
    count = 0

    terminals = '.;!?'   
    for char in text:
        if char in terminals:
            count = count + 1

    return count


def output_return(score):
    if score >= 90:
        print('Reading level of 5th grade')
    elif score >= 80:
        print('Reading level of 6th grade')
    elif score >= 70:
        print('Reading level of 7th grade')
    elif score >= 60:
        print('Reading level of 8-9th grade')
    elif score >= 50:
        print('Reading level of 10-12th grade')
    elif score >= 30:
        print('Reading level of a College student')
    else:
        print('Reading level of a College graduate student')


def compute_readibility(text):
    words = text.split()
    total_words = len(words)
    total_syllables = count_total_syllables(words) 
    total_sentences = count_sentences(text)

    score = (206.835 - 1.015 * (total_words / total_sentences)
             - 84.6 * (total_syllables / total_words))

    print('Sentences:', total_sentences)
    print('Words:', total_words)
    print('Syllables:', total_syllables)
    print('Flesch Reading Ease Score:', round(score, 2))

    output_return(score)  


compute_readibility(ch1text.text)
