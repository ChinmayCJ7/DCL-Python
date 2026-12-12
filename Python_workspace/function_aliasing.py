def display():
    print("Friday")


show = display #function aliasing

print(display is show)

display()

show()
