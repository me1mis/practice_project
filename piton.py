import turtle

screen = turtle.Screen()
screen.title("🎨 Turtle Drawing Challenge")
screen.bgcolor("green")

t = turtle.Turtle()
t.shape("turtle")
t.speed(2)

print("🎯 Welcome to the Turtle Drawing Challenge!")
print("You can draw: square, triangle, circle, or star.")
print("Type 'exit' to quit.\n")

def draw_shape(shape):
    t.pendown()
    if shape == "square":
        t.color("black")
        for _ in range(4):
            t.forward(100)
            t.right(90)

    elif shape == "triangle":
        t.color("lightblue")
        for _ in range(3):
            t.forward(100)
            t.right(120)

    elif shape == "circle":
        t.color("blue")
        t.circle(50)

    elif shape == "star":
        t.color("gold")
        for _ in range(5):
            t.forward(100)
            t.right(144)

    else:
        print("❌ Unknown shape. Try again!")

    t.penup()
    t.home()

while True:
    user_choice = input("Enter a shape (square/triangle/circle/star): ").strip().lower()
    if user_choice == "exit":
        print("👋 Goodbye!")
        break
    else:
        draw_shape(user_choice)

turtle.done()
