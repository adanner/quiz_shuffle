"""
Shuffle questions in a quiz.

A.Danner Dec 2026
"""

from random import shuffle


def main():
    """
    Main function to demonstrate the shuffling of questions.
    """
    pool = 20
    questions_per_list = 5
    nstudents = 15

    shuffled_lists = make_lists(pool, questions_per_list, nstudents)
    
    for i, student_list in enumerate(shuffled_lists):
        print(f"Student {i + 1:2d}: {format_list(student_list)}")

    if not test_correctness(shuffled_lists):
        print("Test failed.")


def make_lists(pool, questions_per_list, nstudents):
    """
    Shuffle questions in a quiz and return a list of lists.

    :param pool: Number of questions in the pool (must be > 0)
    :param questions_per_list: Number of questions per list (must be <= pool).
    :param nstudents: Number of students (assume > 0)
    :return: List of lists containing shuffled questions.
    """

    if pool <= 0:
        raise ValueError("Pool size must be greater than 0.")
    
    if questions_per_list > pool:
        raise ValueError("Number of questions per list cannot exceed the pool size.")

    if nstudents <= 0:
        raise ValueError("Number of students must be greater than 0.")
    
    # Create a list of questions
    qnums = list(range(1, pool + 1))
    shuffle(qnums)  # Shuffle the pool of questions

    current_list = qnums.copy()
    student_lists = []
    while len(student_lists) < nstudents:
        if len(current_list) < questions_per_list:
            # If there are not enough questions left, add another shuffled copy of the pool
            # make sure next questions_per_list questions are unique
            current_list = extend_list(current_list, qnums, questions_per_list)
        
        # Take the next set of questions for the student
        student_lists.append(current_list[:questions_per_list])
        current_list = current_list[questions_per_list:]
    
    return student_lists

def extend_list(lst, pool, window_size):
    """
    Extend a list of questions to ensure it has enough questions.

    :param lst: subset of pool questions.
    :param pool: full list of pool questions.
    :param window_size: first window size questions of new list must be unique
    :return: Extended list of questions such that 
    """
    old = lst.copy()
    #pull old questions from the pool to fill last of old list
    first = pool.copy()
    for item in old:
        first.remove(item)
    shuffle(first)
    needed = window_size - len(lst)
    lst.extend(first[:needed])
    rest = first[needed:] + old
    shuffle(rest)
    lst.extend(rest)
    return lst

def format_list(lst):
    """
    Format a list of questions into a string representation.

    :param lst: List of questions.
    :return: String representation of the list.
    """
    return ', '.join(f"{q:3d}" for q in sorted(lst))

def test_correctness(qlists):
    """
    Test the correctness of the generated question lists.

    :param qlists: List of lists containing shuffled questions.
    :return: True if all tests pass, False otherwise.
    """
    for qlist in qlists:
        if len(qlist) != len(set(qlist)):
            print("Duplicate questions found in a student's list.")
            return False

    print("All student lists have unique questions.")

    counts = {}
    for qlist in qlists:
        for question in qlist:
            counts[question] = counts.get(question, 0) + 1
    mincount = min(counts.values())
    maxcount = max(counts.values())

    for keys in sorted(counts.keys()):
        print(f"Question {keys:3d} assigned {counts[keys]:2d} times.")

    if maxcount - mincount > 1:
        print("Some questions are over-assigned.")
        return False

    return True


main()