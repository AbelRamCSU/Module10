def main():
    from todo import Todo

    todo = Todo()
    todo.addTask("Make the bed")
    todo.addTask("Do homework")
    todo.addTask("check email")
    print(repr(todo))

    from schooltask import SchoolTasks
    school = SchoolTasks()
    school.addTask("11/4/2025", "Write Essay")
    school.addTask("12/23/2025", "Fail Final")
    school.addTask("12/25/2025", "Fight santa")
    print(repr(school))
    print(school)

    from tasktracker import TaskTracker
    tracker = TaskTracker("Workout for the day")
    tracker.addTask("11/01/2025", "lift 5 tons warm-up")
    tracker.addTask("11/01/2025", "run 500 miles", "11/01/2025")
    tracker.addTask("11/05/2025", "Swim the entire Pacific Sea")
    tracker.addTask("11/05/2025", "batmitton training", "11/05/2025")
    print(repr(tracker))
    tracker.removeTask("lift 5 tons warm-up")
    print(repr(tracker))
    print(str(tracker))

    generate_list(todo)
    generate_list(school)
    generate_list(tracker)

def generate_list(t):
    from todo import Todo
    if not isinstance(t, Todo):
        print("Not Todo List")
        return NotImplemented
    print("generate List function")
    print(t)


main()