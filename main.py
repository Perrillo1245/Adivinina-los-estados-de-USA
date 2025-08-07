import turtle
from operator import truediv

import pandas as pd

screen = turtle.Screen()
screen.title("U.S States Game")
imagen = "blank_states_img.gif"
contador = 0

#Agregamos la imagen del mapa de estados unidos
screen.addshape(imagen)
turtle.shape(imagen)






#Para poder saber las cordenadas con un click para poder colocar de mejor manera los nombres
#def get_mouse_click_coor(x,y):
#    print(x,y)
#
#turtle.onscreenclick(get_mouse_click_coor)
#
#turtle.mainloop()

#Agregamos el cuadro de texto


data = pd.read_csv('50_states.csv')
all_states = data.state.to_list()
guessed_states = []
print(data)




while len(guessed_states)< 50:
    repuesta = screen.textinput(title=f"Estados Correctos: {contador}/50 ", prompt="Coloca el nombre del estado:").title()

#Condicional para poder terminas el bucle y salir del juego
    if repuesta == 'Exit':
        missing_states = []
        #Funciona para guardar en una lista los estados que no adivinaste y crea un csv para que puedas repasarlos
        for state in all_states:
            missing_states.append(state)
        df = pd.DataFrame(missing_states)
        df.to_csv('Estados_Estudiar.csv')
        break

    if repuesta in all_states:
        guessed_states.append(repuesta)
        #Creamos una tortuga para poder colocar los nombres en el mapa respecto a sus posiciones
        t = turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == repuesta]
        t.goto(state_data.x.item(), state_data.y.item())
        t.write(repuesta)
        #Sumar un punto a contador cada que este bien el estado
        contador += 1



