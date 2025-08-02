from turtle import Screen
from car_manager import CarManager
from player import Player
from scoreboard import Scoreboard
import time

screen = Screen()
screen.setup(height=600, width=600)
screen.tracer(0)
car_manager = CarManager()
player = Player()
scoreboard = Scoreboard()
screen.listen()

screen.onkeypress(fun= player.move_forward, key= "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    car_manager.create_car()
    car_manager.move_cars()

    # Detect Collision with Cars
    for car in car_manager.all_cars:
        if car.distance(player) < 22:
            game_is_on = False
            scoreboard.game_over()

    # Detect When player reach finish line
    if player.finish_line():
        player.goto_start()
        car_manager.increase_car_speed()    # Increase Car Speed
        scoreboard.level_up()               # Refresh Score Board

screen.exitonclick()
