class Todo:
    def __init__(self):
        self._task_list = list()
    def addTask(self, task):
        self._task_list.append(task)
    def removeTask(self, task): #Abstract class
        raise NotImplementedError
    def __repr__(self):
        return f"Task list: {self._task_list}"
