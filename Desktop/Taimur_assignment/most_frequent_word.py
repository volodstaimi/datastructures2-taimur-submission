from collections import Counter

def findMostFrequentWord(inputList1: list[str], inputList2: list[str]) -> str:
    excluded_words = set(inputList2)
    
    word_counts = Counter()
    for word in inputList1:
        if word not in excluded_words:
            word_counts[word] += 1
    
    if not word_counts:
        return ""
    
    most_frequent = max(word_counts.items(), key=lambda x: x[1])
    return most_frequent[0]


def findMostFrequentFollower(inputList: list[str], targetWord: str) -> str:
    follower_counts = Counter()
    last_positions = {}
    
    for i in range(len(inputList) - 1):
        if inputList[i] == targetWord:
            follower = inputList[i + 1]
            follower_counts[follower] += 1
            last_positions[follower] = i + 1
    
    if not follower_counts:
        return ""
    
    max_freq = max(follower_counts.values())
    
    candidates = [word for word, count in follower_counts.items() if count == max_freq]
    
    if len(candidates) == 1:
        return candidates[0]
    
    return max(candidates, key=lambda word: last_positions[word])


def test_functions():
    print("=" * 50)
    print("Testing findMostFrequentWord")
    print("=" * 50)
    
    a1 = ["apple", "banana", "apple", "orange", "banana", "apple", "grape"]
    a2 = ["banana", "grape"]
    result = findMostFrequentWord(a1, a2)
    print(f"Array 1: {a1}")
    print(f"Array 2: {a2}")
    print(f"Most frequent word not in Array 2: {result}")
    print(f"Expected: 'apple' (appears 3 times)\n")
    
    a1 = ["hello", "world", "hello", "python", "world", "world"]
    a2 = ["world"]
    result = findMostFrequentWord(a1, a2)
    print(f"Array 1: {a1}")
    print(f"Array 2: {a2}")
    print(f"Most frequent word not in Array 2: {result}")
    print(f"Expected: 'hello' (appears 2 times)\n")
    
    print("=" * 50)
    print("Testing findMostFrequentFollower")
    print("=" * 50)
    
    sentence = "This is the way. The way is shut. The door is the end.".split()
    
    target = "the"
    result = findMostFrequentFollower(sentence, target)
    print(f"Sentence: {' '.join(sentence)}")
    print(f"Target word: '{target}'")
    print(f"Most frequent follower: '{result}'")
    print(f"Expected: 'way' (appears 2 times after 'the')\n")
    
    target = "is"
    result = findMostFrequentFollower(sentence, target)
    print(f"Target word: '{target}'")
    print(f"Most frequent follower: '{result}'")
    print(f"Expected: 'the' (appears 2 times after 'is')\n")
    
    target = "door"
    result = findMostFrequentFollower(sentence, target)
    print(f"Target word: '{target}'")
    print(f"Most frequent follower: '{result}'")
    print(f"Expected: 'is' (appears 1 time after 'door')\n")
    
    test_list = ["a", "b", "a", "c", "a", "d", "a", "c"]
    target = "a"
    result = findMostFrequentFollower(test_list, target)
    print(f"Test list: {test_list}")
    print(f"Target word: '{target}'")
    print(f"Most frequent follower: '{result}'")
    print(f"Expected: 'c' (both 'c' and 'b' appear 2 times, but 'c' appears last)")

if __name__ == "__main__":
    test_functions()
