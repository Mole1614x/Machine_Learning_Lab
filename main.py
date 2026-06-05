class Person():
    def __init__(self,name,city,age):
        self.name = name
        self.city = city
        self.age = age
    def __lt__(self,other):
        return self.age < other.age

    def show(self):
        print(self.name,self.city,self.age)
    def __str__(self):
        return "%s-%s-%s" %(self.name,self.city,self.age)
    
P1 = Person(name="ravi",city="blr",age=21)
P2 = Person(name="nsnathan",city="chn",age=58)
P3 = Person(name="Anshul_Tailor", city="Hyd", age=31)
P4 = Person(name="Naman", city="mum", age=30)
# P1.show()
# P2.show()
# P3.show()
# P4.show()
# data = ["ravi=21","nsnathan=58","Anshul_Tailor=31","Naman=30"]
# #data.sort(key=lambda x:(x.split("=")[1]))
# #print("\n".join(data))


arr = [P1,P2,P3,P4]
#arr.sort(key=lambda x:x.age)
arr.sort()       
for elem in arr:
    elem.show()




        per = (np.sum(self.groundtruth)-((np.sum(self.groundtruth))- (np.sum(prdc)))/np.sum(self.groundtruth))*100
        print(per)