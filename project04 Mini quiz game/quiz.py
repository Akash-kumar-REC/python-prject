import random
import time

quiz_question = [
    {
        "question": "Which language is used to create web pages?",
        "options": ["python", "HTML", "c++", "java"],
        "answer": "HTML"
    },
    {
        "question": "Which data structure uses FIFO?",
        "options": ["stack", "queue", "linkedlist", "array"],
        "answer": "queue"
    },
    {
        "question": "Which data structure uses LIFO?",
        "options": ["queue", "stack", "array", "tree"],
        "answer": "stack"
    },
    {
        "question": "What is the time complexity of binary search?",
        "options": ["O(n)", "O(n^2)", "O(log n)", "O(1)"],
        "answer": "O(log n)"
    },
    {
        "question": "Which data structure is used for BFS traversal of a graph?",
        "options": ["stack", "queue", "heap", "array"],
        "answer": "queue"
    },
    {
        "question": "Which data structure is used for DFS traversal (iterative)?",
        "options": ["queue", "heap", "stack", "hash table"],
        "answer": "stack"
    },
    {
        "question": "What is the worst case time complexity of bubble sort?",
        "options": ["O(n)", "O(n log n)", "O(log n)", "O(n^2)"],
        "answer": "O(n^2)"
    },
    {
        "question": "Which data structure stores data as key-value pairs with average O(1) lookup?",
        "options": ["hash table", "linked list", "stack", "binary tree"],
        "answer": "hash table"
    },
    {
        "question": "In a linked list, each node contains data and a ...",
        "options": ["index", "pointer to the next node", "hash value", "stack"],
        "answer": "pointer to the next node"
    },
    {
        "question": "What is the time complexity of accessing an array element by index?",
        "options": ["O(1)", "O(n)", "O(log n)", "O(n^2)"],
        "answer": "O(1)"
    },
    {
        "question": "Which sorting algorithm has the best average time complexity of O(n log n) and uses divide and conquer?",
        "options": ["bubble sort", "selection sort", "merge sort", "insertion sort"],
        "answer": "merge sort"
    },
    {
        "question": "In a binary tree, the maximum number of children a node can have is ...",
        "options": ["1", "2", "3", "4"],
        "answer": "2"
    },
    {
        "question": "Which traversal of a Binary Search Tree gives sorted order?",
        "options": ["preorder", "postorder", "inorder", "level order"],
        "answer": "inorder"
    },
    {
        "question": "Which data structure is used to implement recursion internally?",
        "options": ["queue", "stack", "graph", "heap"],
        "answer": "stack"
    },
    {
        "question": "What is the time complexity of inserting an element at the beginning of a singly linked list?",
        "options": ["O(n)", "O(log n)", "O(1)", "O(n^2)"],
        "answer": "O(1)"
    },
    {
        "question": "Which data structure is used to implement a priority queue?",
        "options": ["heap", "stack", "linked list", "hash table"],
        "answer": "heap"
    },
    {
        "question": "Which algorithm finds the shortest path from a source in a weighted graph with non-negative edges?",
        "options": ["DFS", "Kruskal", "Dijkstra", "Binary search"],
        "answer": "Dijkstra"
    },
    {
        "question": "What is the space complexity of an array with n elements?",
        "options": ["O(1)", "O(n)", "O(log n)", "O(n^2)"],
        "answer": "O(n)"
    },
    {
        "question": "Which of these is NOT a linear data structure?",
        "options": ["array", "stack", "queue", "tree"],
        "answer": "tree"
    },
    {
        "question": "What is the worst case time complexity of quick sort?",
        "options": ["O(n log n)", "O(n^2)", "O(n)", "O(log n)"],
        "answer": "O(n^2)"
    },
    {
        "question": "A complete graph with n vertices has how many edges (undirected)?",
        "options": ["n", "n-1", "n(n-1)/2", "n^2"],
        "answer": "n(n-1)/2"
    },
    {
        "question": "Which data structure is best suited to check balanced parentheses in an expression?",
        "options": ["queue", "stack", "array", "heap"],
        "answer": "stack"
    },
]


def run_quiz():
    print("🧠 Welcome to the quiz game!")
    time.sleep(1)
    name = input("🤔 What is your name? ")
    print(f"\nHey {name}! 😂 Let's test your knowledge.\n")
    time.sleep(1)

    score = 0
    total = len(quiz_question)

    random.shuffle(quiz_question)

    for i, q in enumerate(quiz_question, start=1):
        print("---------------------")
        print(f"🎉 Question {i} of {total}")
        print(q["question"])

        # options print karo
        for idx, option in enumerate(q["options"], start=1):
            print(f"{idx}. {option}")

        # user input (options loop ke bahar)
        try:
            choice = int(input("Enter your answer (1-4): "))
            selected = q["options"][choice - 1]
            if choice < 1:
                raise IndexError
        except (ValueError, IndexError):
            print("Invalid input! Let's move to the next one.\n")
            time.sleep(1)
            continue

        # check answer
        if selected.lower() == q["answer"].lower():
            print("💫 Correct! Nice one! 🎯\n")
            score = score + 1
        else:
            print(f"❌ Oops! The correct answer is: {q['answer']}\n")

    # result summary (loop ke bahar)
    print("================================")
    print(f"Quiz Finished, {name}!")
    print(f"Your final score: {score}/{total}\n")

    # feedback message
    if score == total:
        print("Outstanding! You nailed every question")
    elif score >= total * 0.8:
        print("Great job! You clearly know your stuff.")
    elif score >= total * 0.5:
        print("Not bad! Keep practising and you will get even better")
    else:
        print("Looks like you need a bit more practice. Don't give up!")


if __name__ == "__main__":
    run_quiz()