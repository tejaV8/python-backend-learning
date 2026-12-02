students_db = {}
next_student_id = 1


def create_student_record(student_data: dict):
    global next_student_id

    student_id = next_student_id
    next_student_id += 1

    students_db[student_id] = student_data

    return student_id, student_data

def get_all_students():
    return [
        {"id": student_id, **student_data}
        for student_id, student_data in students_db.items()
    ]


def get_student_by_id(student_id: int):
    return students_db.get(student_id)


def update_student_record(student_id: int, student_data: dict):
    if student_id not in students_db:
        return None

    students_db[student_id] = student_data

    return {"id": student_id, **student_data}


def patch_student_record(student_id: int, updated_data: dict):
    if student_id not in students_db:
        return None

    students_db[student_id].update(updated_data)

    return {"id": student_id, **students_db[student_id]}


def delete_student_record(student_id: int):
    return students_db.pop(student_id, None)
