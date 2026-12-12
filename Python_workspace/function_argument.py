def zomato_delivers():
    print("Zomato")

def swiggy_delivers():
    print("Swiggy")


def food_delivers(app):
    app()


food_delivers(zomato_delivers)
