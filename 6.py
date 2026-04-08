class Appliance:
    def start(self):
        pass
class Fan(Appliance):
    def start(self):
        print("Fan cost is 34000")
class AC(Appliance):
    def start(self):
        print("AC cost is 780000")
class Washingmachine(Appliance):
    def start(self):
        print("Washing machine is 255000" )

c = Fan()
c.start()

d = AC()
d.start()

b = Washingmachine()
b.start()