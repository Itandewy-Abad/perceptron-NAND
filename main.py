# Fecha: Viernes 20 de marzo de 2026
# Materia: Inteligencia Artificial
# EXAMEN UNIDAD I
# Alumno: Itandewy Yamileth Abad Alvarado

# Importación de librerías a utilizar
import random #El random es para que nos pueda generar valores aleatorios


###########################################################
#      FASE DE DEFINICIÓN DE VARIABLES Y DEL MODELO       #
###########################################################
class Perceptron:
    def __init__(self):
        # Recordemos que nuestro resultado va a estar dado por: (x1*w1) + (x2*w2) + bias
        self.w1 = random.uniform(-1, 1)
        self.w2 = random.uniform(-1, 1)
        self.bias = random.uniform(-1, 1)
        
    # Ahora vamos a hacer la predicción con la siguiente función
    def prediccion(self, x1, x2): #siempre que escribamos una función dentro de una clase llevará 'self'
        # Calculamos la salida de 0 o 1
        resultado = self.w1 * x1 + self.w2 * x2 + self.bias
        
        if resultado >= 0:
            return 1
        else:
            return 0
        
# Vamos a definir los datos de entrada y salida
# Con esta predicción vamos a establecer una línea en una gráfica, en la que el espaciado será el margen de error
def train(perceptron, tablaNand, rango_de_aprendizaje = 0.1, generaciones = 20): #el rango de aprendizaje lo podemos ajustar a nuestro gusto
    print("Pesos iniciales: ")
    print("w1: ", round(perceptron.w1, 2), #el '2' lo podemos cambiar para especificar la cantidad de decimales que queremos que nos muestre
            "w2: ", round(perceptron.w2, 2),
            "bias: ", round(perceptron.bias, 2) #Este será nuestro primer resultado, la primera tabla que genere
    )
    
    
#######################################################
#               FASE DE ENTRENAMIENTO                 #
#######################################################   
    for generacion in range(generaciones): #Esta función realizará un entrenamiento por generaciones
        # Vamos a recorrer nuestras 20 generaciones, vamos a recorrer cada caso (recorremos la tablaNand)
        for x1, x2, y_real in tablaNand: # 'y_real' es el resultado al que vamos a llegar
            y_prediccion = perceptron.prediccion(x1, x2) # realiza la operación del perceptrón
            error = y_real - y_prediccion
            
            # Vamos a ajustar el valor del peso
            perceptron.w1 += rango_de_aprendizaje * error * x1
            perceptron.w2 += rango_de_aprendizaje * error * x2
            perceptron.bias += rango_de_aprendizaje * error
            
        # Vamos a imprimir para ver qué pesos está tomando
        print(f"Generación {generacion + 1}: "
                f"w1 = {round(perceptron.w1, 2)}: "
                f"w2 = {round(perceptron.w2, 2)}: "
                f"bias = {round(perceptron.bias, 2)}: "
        )
    
#############################################################
#                       FASE DE PRUEBA                      #
#############################################################        
def prueba(perceptron, tablaNand):
    print("Resultados finales") # Aquí se imprimirá la tabla de verdad
    
    for x1, x2, _ in tablaNand: # el guión bajo indica que el tercer parámetro quedó en el olvido
        resultado = perceptron.prediccion(x1, x2)
        print(f"{x1} AND {x2} = {resultado}") # la 'f' indica que hacemos un Template String


# Este es un estándar para cuando trabajamos con python. Para que lo pueda ejecutar/correr
def main():
    tablaNand = [
        (0, 0, 1),
        (0, 1, 1),
        (1, 0, 1),
        (1, 1, 0)
    ]
    
    perceptron = Perceptron() # Es necesario crear una instancia a la clase Perceptron
    
    train(perceptron, tablaNand, rango_de_aprendizaje = 0.1, generaciones = 20)
    
    prueba(perceptron, tablaNand)
    

if __name__ == "__main__": # Va a venir con un nombre para ejecutar cada archivo. Solo cuando 
    main()
