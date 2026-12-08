from enum import StrEnum, auto

class TaskStatus(StrEnum):
  planned = "planned"
  in_progress = auto()
  finished = "finished"
  
TaskStatus.finished

print(TaskStatus.planned)
print(TaskStatus.in_progress)
print(TaskStatus)