
# Metaclass ka use karke class ke methods ke naam ko uppercase me convert karna
#UPPERMETA CLASS INHERIT KRR RHA H TYPE CLASS SE 
#Roz-marra ke coding mein metaclass ki zaroorat nahi hoti. Yeh sirf tab kaam aata hai jab tumhe "class define hote hi kuch automatic ho jaaye" chahiye ho — aur normal tareekon se woh possible na ho.
class UpperMeta(type):
    def __new__(cls, name, bases, dct):
        new_dct = {}
        for key, value in dct.items():
            if callable(value) and not key.startswith("__"):
                new_dct[key.upper()] = value
            else:
                new_dct[key] = value
        return super().__new__(cls, name, bases, new_dct)

class Dog(metaclass=UpperMeta):
    def bark(self):
        print("Woof")

d = Dog()
d.BARK()  # kaam karega, kyunki naam badal diya gaya



# CASE 2 

class ValidateMeta(type):
    def __new__(cls, name, bases, dct):
        if "name" not in dct:
            raise TypeError(f"{name} class mein 'name' attribute hona zaroori hai!")
        return super().__new__(cls, name, bases, dct)

class Dog(metaclass=ValidateMeta):
    name = "Dog"   # yeh hona chahiye, warna error aayega

# CASE 3

registry = []

class AutoRegisterMeta(type):
    def __new__(cls, name, bases, dct):
        new_class = super().__new__(cls, name, bases, dct)
        registry.append(new_class)   # class ko list mein daal do
        return new_class

class Dog(metaclass=AutoRegisterMeta):
    pass

class Cat(metaclass=AutoRegisterMeta):
    pass

print(registry)   # [<class 'Dog'>, <class 'Cat'>]


########                               CALLABLE ###########################
Chalo callable ko bhi ekdum simple tareeke se samjhte hain.

callable ka matlab kya hai

callable matlab: "kya is cheez ko () lagakar chalaya (call kiya) ja sakta hai?"

Agar haan → woh callable hai
Agar nahi → woh callable nahi hai


def greet():
    print("Hello")

print(callable(greet))   # True
greet ek function hai — greet() likh kar chala sakte ho, isliye True aaya.

x = 5
print(callable(x))   # False
x sirf ek number hai. x() likhoge toh error aayega: