class payment:
    def start(self):
        pass
class UPI(payment):
    def start(self):
        print("UPI method")
class Creditcard(payment):
    def start(self):
        print("Creditcard method")
class Debitcard(payment):
    def start(self):
        print("Debitcard method")
c = UPI()
c.start()

d = Creditcard()
d.start()

b = Debitcard()
b.start()