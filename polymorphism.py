class Canada():
    def capital(self):
        print("Ottawa is the capital of Canada")

    def language(self):
        print("English and French are the official languages of Canada")

    def type(self):
        print("Canada is a developed country")

class Bangladesh():
    def capital(self):
        print("Dhaka is the capital of Bangladesh") 

    def language(self):
        print("Bangla is the official languages of Canada")

    def type(self):
        print("Bangladesh is a developing country")

obj_canada = Canada()
obj_bangladesh = Bangladesh()

for country in (obj_canada, obj_bangladesh):
    country.capital()
    country.language()
    country.type()
    print()
                   