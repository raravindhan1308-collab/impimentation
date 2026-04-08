class salary:
    def start(self):
        pass
class Developer(salary):
    def start(self):
        print("developer salary is 340000")
class Manager(salary):
    def start(self):
        print("Manager salary is 450000")

c = Developer()
c.start()

d = Manager()
d.start()