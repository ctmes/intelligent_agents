from collections import deque

def get_neighbors(word, word_set):
    neighbors = []
    for i in range(len(word)):
        for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
            if c != word[i]:
                new_word = word[:i] + c + word[i+1:]
                if new_word in word_set:
                    neighbors.append(new_word)
    return neighbors

def find_path(start_word, end_word, word_list):
    word_set = set(word.upper() for word in word_list if len(word) == len(start_word))
    start_word = start_word.upper()
    end_word = end_word.upper()
    if start_word == end_word:
        return [start_word]
    queue = deque([[start_word]])
    visited = set([start_word])
    while queue:
        path = queue.popleft()
        current_word = path[-1]
        for neighbor in get_neighbors(current_word, word_set):
            if neighbor == end_word:
                return path + [end_word]
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])


    return None
