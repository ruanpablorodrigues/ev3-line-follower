#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import (Motor, TouchSensor, ColorSensor,
                                 InfraredSensor, UltrasonicSensor, GyroSensor)
from pybricks.parameters import Port, Stop, Direction, Button, Color
from pybricks.tools import wait, StopWatch
from pybricks.robotics import DriveBase
from util import define_color




# Constants
SPEED  				= 160
DISTANCE_STOP		= 10
DISTANCE_SAFE		= 30




# Initialize the EV3 brick.
ev3 = EV3Brick()

# Inicialize the motors.
left_motor  = Motor(Port.B)
right_motor = Motor(Port.C)

# Initialize sensors.
left_color_sensor  = ColorSensor(Port.S1)
right_color_sensor = ColorSensor(Port.S4)
infrared_sensor	   = InfraredSensor(Port.S2)

#BLACK = define_color(ev3, left_color_sensor)
#WHITE = define_color(ev3, right_color_sensor)
BLACK  = 8
WHITE  = 40

robot = DriveBase(left_motor, right_motor, wheel_diameter=50, axle_track=95)

# PID factors
KP					= 4.2	# Proportional gain
KI					= 0.002	# Integral gain
KD					= 0.04	# Derivative gain

# Variables
error				= 0
integral			= 0
previous_error		= 0




# Follow Line
while True:
	
	# TODO: Obstacle avoidance
	
	
	error		= left_color_sensor.reflection() - right_color_sensor.reflection()
	integral   += error
	derivative	= error - previous_error
	
	turn_rate  = ((KP * error) + (KI * integral) + (KD * derivative))
	
	robot.drive(SPEED, turn_rate)
	
	previous_error = error
	wait(10)
	
	
	
