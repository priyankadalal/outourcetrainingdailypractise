class instagram:
    __password="Akshay1234"
    __followers=500

    def change_password(self,old,new):
        if old==self.__password:
            self.__password=new
            print("password changed successfully")
        else:
            print("wrong password")

    def add_followers(self):
        self.__followers +=1
        print(f'new followers {self.__followers}')

    def get_followers(self):
        print(f'followers {self.__followers}')

acc=instagram()
acc.change_password("Akshay1234","rahul@123")
acc.add_followers()
acc.get_followers()

#direct access
#print(acc.__password)
#print(acc.__followers)



#example code
class mobile:
    __battery=100
    def check_battery(self):
        print(self.__battery)

m=mobile()
m.check_battery()