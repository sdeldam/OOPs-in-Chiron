#!/usr/bin/python3
# -*- coding: utf-8 -*-
# Chiron Hooks for extending interpreter behavior

class ChironHooks:
    """Abstract base class for Chiron interpreter hooks."""
    params = None

    def __init__(self):
        pass

    def ChironStartHook(self, interpreterObj):
        """Hook called when the interpreter starts executing."""
        pass

    def ChironEndHook(self, interpreterObj):
        """Hook called when the interpreter finishes executing."""
        pass


class ConcreteChironHooks(ChironHooks):
    """Concrete implementation of Chiron hooks with visual effects."""

    def __init__(self):
        # Initialize with default settings
        super().__init__()

    def ChironStartHook(self, interpreterObj):
        """
        Start hook that draws a house (Kachuapur) in the corner of the screen.
        """
        tur = interpreterObj.trtl
        tur.hideturtle()
        tur.speed(100)
        
        # Save current settings
        curr_color = tur.color()
        curr_pos = tur.pos()
        curr_pen = tur.isdown()
        
        # Draw the house
        tur.color(curr_color[0], 'yellow')
        tur.begin_fill()
        tur.penup()
        tur.goto(250, 200)
        tur.pendown()
        tur.goto(250, 300)
        tur.goto(300, 350)
        tur.goto(350, 300)
        tur.goto(350, 200)
        tur.goto(250, 200)
        tur.end_fill()
        
        # Add labels
        tur.penup()
        tur.goto(170, 200)
        tur.write("(250, 200)", font=("Verdana", 10, "bold"))
        tur.goto(170, 300)
        tur.write("(250, 300)", font=("Verdana", 10, "bold"))
        tur.goto(270, 360)
        tur.write("(300, 350)", font=("Verdana", 10, "bold"))
        tur.goto(370, 300)
        tur.write("(350, 300)", font=("Verdana", 10, "bold"))
        tur.goto(370, 200)
        tur.write("(350, 200)", font=("Verdana", 10, "bold"))
        tur.goto(260, 175)
        tur.write("Kachuapur", font=("Arial", 10, "bold"))
        
        # Restore settings
        tur.goto(0, 0)
        tur.pendown() if curr_pen else tur.penup()
        tur.speed(1)
        tur.color(*curr_color)
        tur.showturtle()

    def ChironEndHook(self, interpreterObj):
        """
        End hook that shows an image if the turtle is inside the house.
        """
        pos = interpreterObj.trtl.pos()
        x, y = pos[0], pos[1]
        
        # Check if turtle is inside the house using inequalities that define the boundaries
        in_house = (
            (100 * x - 35000 <= 0) and     # Left boundary
            (100 * y - 20000 >= 0) and     # Bottom boundary
            (-100 * x + 25000 <= 0) and    # Right boundary
            (50 * x - 50 * y + 2500 >= 0) and  # Top-left boundary
            (50 * x + 50 * y - 32500 <= 0)     # Top-right boundary
        )
        
        # Show celebration image if turtle reaches the house
        if in_house:
            try:
                interpreterObj.t_screen.bgpic('./ChironHooks/tenor.gif')
            except Exception as e:
                print(f"Could not load celebration image: {e}")
