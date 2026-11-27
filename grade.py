def grade_answers(answer_key: list[int], student_answers: list[int]) -> dict:
    correct = 0
    wrong_items = []

    for idx, (ans, stu) in enumerate(zip(answer_key, student_answers), start=1):
        if ans == stu:
            correct += 1
        else:
            wrong_items.append(idx)

    total = len(answer_key)
    score = round((correct / total) * 100, 1) if total else 0
    return {
        "correct": correct,
        "total": total,
        "score": score,
        "wrong_items": wrong_items,
    }


if __name__ == "__main__":
    key = [1, 3, 2, 4, 5, 2, 1, 3, 4, 2]
    student = [1, 3, 4, 4, 5, 1, 1, 3, 2, 2]
    print(grade_answers(key, student))
