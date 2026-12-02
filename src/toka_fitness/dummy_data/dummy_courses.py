import random

COURSE_TYPES = {
    "pilates",
    "crossfit",
    "yoga",
    "weightlifting",
    "jogging",
    "boxing",
    "dance fitness",
    "calisthenics",
}
COURSE_DESC_STARTS = {
    "In this course, we will learn {}.",
    "This course focuses on {}.",
    "This course is about {}.",
    "This is a course about {}.",
    "This course should teach you {}.",
}
COURSE_DIFFICULTY_LEVEL = {"beginner", "easy", "intermediate", "hard", "advanced"}
COURSE_DIFFICULTY_SENTENCES = {
    "The difficulty rating for this course is {}.",
    "This course is rated {} difficulty.",
}
SEGMENT_DESC_STARTS = ("This is segment {}.", "Segment {}.")


def generate_dummy_course_data():
    courses = []

    for course_type in COURSE_TYPES:
        for course_desc_start in COURSE_DESC_STARTS:
            for course_difficulty_sentence in COURSE_DIFFICULTY_SENTENCES:
                for course_difficulty in COURSE_DIFFICULTY_LEVEL:
                    course_desc = " ".join(
                        (
                            course_desc_start.format(course_type),
                            course_difficulty_sentence.format(course_difficulty),
                        )
                    )
                    courses.append(
                        {
                            "description": course_desc,
                            "title": f"{course_type} - {course_difficulty}".title(),
                        }
                    )

    random.shuffle(courses)
    for course in courses:
        _populate_segments(course)

    return courses


def _populate_segments(course):
    course["segments"] = []
    for i in range(random.randint(3, 10)):
        segment = " ".join((random.choice(SEGMENT_DESC_STARTS).format(i + 1),))
        course["segments"].append({"description": segment})
