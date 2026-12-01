from threading import Lock
class Logger:
    instance=None #these are cls level variables
    lock=Lock()
    def __new__(cls):
        if(cls.instance is None): #to makesure lock acquired at first time(instance created time) only
            with cls.lock:
                if(cls.instance is None):
                    cls.instance = super().__new__(cls)
        return cls.instance

    def __init__(self):
        if not hasattr(self,"initialized"):#class varibale can also accessed with self
            self.log=""
            self.initialized=True #updating class variable
a_log=Logger()
b_log=Logger()
a_log.log+="a wrote some logic"
b_log.log+="\n and b wrote other"

print(b_log.log)

    