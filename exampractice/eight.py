import threading
import time

def salary():
    time.sleep(2)
    print("salary report generated")
    print(threading.current_thread().name)

def attendence():
    time.sleep(4)
    print("attendence generated")
    print(threading.current_thread().name)

t=threading.Thread(target=salary,name="salary")
t2=threading.Thread(target=attendence,name="attendence")

t.start()
t2.start()
t.join()
t2.join()
print("completed")