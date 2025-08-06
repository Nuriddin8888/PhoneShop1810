class PhoneShop:
    def __init__(self, name, location, admin):
        self.name = name
        self.location = location
        self.admin = admin
        phones = {}

    def add_phone(self, phone):
        if phone not in self.phones:
            self.phones[phone] = phone
            print(f"{phone} do'konga qo'shildi")        
        else:
            print(f"Bunday {phone} do'konda mavjud")


    def delete_phone(self, phone):
        if phone in self.phones:
            del self.phones[phone]
            print(f"{phone} do'kondan olib tashlandi")
        else:
            print(f"{phone} do'konda mavjud emas")

    
    def show_phone(self):
        if self.phones:
            print("Do'kondagi smartfonlar:")
            for phone in self.phones.values():
                print(f"{phone}")
        else:
            print("Do'konda smartfonlar mavjud emas")


    def update_price(self, phone, new_price):
        if phone in self.phones:
            self.phones[phone].price = new_price
            print(f"{phone} narxi yangilandi: {new_price}")
        else:
            print(f"{phone} Do'konda mavjud emas")      



class PhoneAdmin(PhoneShop):

    def admin_menu(self):
        while True:
            print("Admin Menu\n\n")
            print("1. Telefon ko'rish\n")
            print("2. Telefon Qo'shish\n")
            print("3. Telefon O'chirish\n")
            print("4. Telefon Narxini yangilash\n")

            admin_choice = input("Bo'limni tanlang: ")

            if admin_choice == "1":
                self.show_phone()
            elif admin_choice == "2":
                phone_name = input("Qo'shmoqchi bo'lgan telefon nomini kiriting: ")
                phone_price = float(input("Telefon narxini kiriting: "))
                
                self.add_phone({"name": phone_name, "price": phone_price})
            
            elif admin_choice == "3":
                phone_name = input("Olib tashlanadigan telefon nomini kiriting: ")

                self.delete_phone(phone_name)

            elif admin_choice == "4":
                phone_name = input("Narxini yangilash uchun telefon nomini kiriting: ")
                new_price = float(input("Yangi narxni kiriting: "))

                self.update_price(phone_name, new_price)

            elif admin_choice == "5":
                print("Tizimdan chiqdingiz")
                break
            else:
                print("!Noto'g'ri tanlov!")


    def check_admin(login, password, admin_login, admin_password):
        if password == admin_password and login == admin_login:
            print("Admin tizimga kirdi")
        else:
            print("Siz admin emassiz")



shop = PhoneShop(input("Do'kon nomini kiriting: "), input("Do'kon manzilini kiriting: "))





"""
    Uyga vazifa dasturni User qismini menulari bilan tayyorlab kelish
"""