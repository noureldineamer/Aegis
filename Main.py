import os
from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

path = os.path.join(os.getcwd(), "test_folder")
target_file = path + "/test.txt"
print(target_file)

class AegisHandler(FileSystemEventHandler):
    def __init__(self, target_file):
        self.target_file = target_file

    def on_modified(self, event):
        if self.target_file == event.src_path:
            print("File modified: ", self.target_file)
            print(f"event.vars(): {vars(event)}")
            print(f"dir(event): {dir(event)}")

event_handler = AegisHandler(target_file)
observer = Observer()
observer.schedule(event_handler=event_handler,
                  path=path,
                    recursive=True)
observer.start()




try:
    while observer.is_alive():
        observer.join(1)
finally:
    observer.stop()
    observer.join()