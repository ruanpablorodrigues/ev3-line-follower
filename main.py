#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor, TouchSensor, ColorSensor, InfraredSensor
from pybricks.parameters import Port, Stop, Direction, Button, Color
from pybricks.tools import wait, StopWatch
from pybricks.robotics import DriveBase
#from util import define_color




# Constants.
BASE_SPEED			= 160
DISTANCE_STOP		= 15
DISTANCE_MANEUVER	= 20

# Initialize the EV3 brick.
ev3 				= EV3Brick()

# Inicialize the motors.
left_motor			= Motor(Port.B)
right_motor			= Motor(Port.C)

# Initialize sensors.
left_color_sensor	= ColorSensor(Port.S1)
right_color_sensor	= ColorSensor(Port.S4)
distance_sensor		= InfraredSensor(Port.S2)

# Define colors.
#BLACK = define_color(ev3, left_color_sensor)
#WHITE = define_color(ev3, right_color_sensor)
BLACK				= 8
WHITE				= 40
THRESHOLD			= (BLACK + WHITE) / 2

robot = DriveBase(left_motor, right_motor, wheel_diameter=50, axle_track=95)

# PID factors.
KP					= 4.0	# Proportional gain
KI					= 0.002	# Integral gain
KD					= 0.06	# Derivative gain

# Variables.
error				= 0
integral			= 0
previous_error		= 0
tick				= 0
variable_speed		= 0




while True:
	
	# Obstacle avoidance
	if distance_sensor.distance() < DISTANCE_STOP:
		# Go back to a safe maneuvering distance.
		while distance_sensor.distance() < DISTANCE_MANEUVER:
			robot.drive(-BASE_SPEED, 0)
			wait(10)
			
		# Vira à direita
		robot.turn(90)
		
		# Faz uma curva gradual em volta do obstáculo até encontrar a linha
		# O tick é usado para evitar que o robô pare na linha de onde saiu
		while ((left_color_sensor.reflection() > THRESHOLD/2 and 
			   right_color_sensor.reflection() > THRESHOLD/2) or tick < 50):
			robot.drive(BASE_SPEED, -40)	# Ajuste o valor de turn_rate para controlar a curva
			tick += 1
			wait(10)
		tick = 0
		
		# Após encontrar a linha, alinha-se a ela. Anda um pouco para frente para garantir que as rodas estejam na linha.
		# Depois vira à direita até que o sensor esquerdo encontre a linha, garantindo que o robô esteja alinhado com ela.
		# O tick é usado garantir que o robô vire caso o sensor esquerdo esteja encima da linha.
		robot.straight(60)
		while left_color_sensor.reflection() > THRESHOLD or tick < 25:
			robot.drive(0, 80)  # turn in place continuously
			tick += 1
			wait(10)
		tick = 0
		
		integral		= 0
		previous_error	= 0
	
	
	#TODO: Implementar um controle de velocidade que acelera nas retas e desacelera nas curvas.
	
	
	# Line following
	error		= left_color_sensor.reflection() - right_color_sensor.reflection()
	integral   += error
	derivative	= error - previous_error
	
	turn_rate	= (KP * error) + (KI * integral) + (KD * derivative)
	robot.drive(BASE_SPEED + variable_speed, turn_rate)
	previous_error = error	
	
	ev3.screen.print("Prev Error: ", previous_error)
	wait(10)
	
	
	
