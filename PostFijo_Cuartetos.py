def infijo_a_postfijo(expresion):
    # Definición de precedencias (a mayor valor, mayor prioridad)
    precedencia = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    asociatividad_derecha = {'^'}
    
    pila = []   # Almacena operadores y paréntesis
    salida = [] # Resultado en notación postfijo
    
    # Remover espacios en blanco para procesar caracteres limpios
    tokens = expresion.replace(" ", "")
    
    for token in tokens:
        # Caso 1: El token es un operando (Letra o Número)
        if token.isalnum():
            salida.append(token)
        
        # Caso 2: Paréntesis de apertura
        elif token == '(':
            pila.append(token)
        
        # Caso 3: Paréntesis de cierre
        elif token == ')':
            while pila and pila[-1] != '(':
                salida.append(pila.pop())
            if pila and pila[-1] == '(':
                pila.pop() # Eliminar el '(' residual
        
        # Caso 4: El token es un operador
        elif token in precedencia:
            while (pila and pila[-1] != '(' and
                   (precedencia[pila[-1]] > precedencia[token] or
                    (precedencia[pila[-1]] == precedencia[token] and token not in asociatividad_derecha))):
                salida.append(pila.pop())
            pila.append(token)
    
    # Vaciar los elementos restantes de la pila
    while pila:
        salida.append(pila.pop())
    return "".join(salida)

def postfijo_a_cuartetos(postfijo):
    operadores = "+-*/^"
    cuartetos = []
    pila = []

    for token in postfijo:
        if token in operadores:
            op2 = pila.pop()
            op1 = pila.pop()
            resultado = "R" + str(len(cuartetos) + 1)
            cuartetos.append((token, op1, op2, resultado))
            pila.append((resultado, len(cuartetos)))
        else:
            pila.append((token, 0))

    return cuartetos, pila[-1]


def mostrar(operando):
    if operando[1] == 0:
        return operando[0]
    return f"F[{operando[1]},4] -> {operando[0]}"


def imprimir_cuartetos(cuartetos):
    print("N | Operador | Operando1 | Operando2 | Resultado")
    numero = 1
    for c in cuartetos:
        print(f"{numero} | {c[0]} | {mostrar(c[1])} | {mostrar(c[2])} | {c[3]}")
        numero = numero + 1


# Pruebas de ejecución
if __name__ == "__main__":
    ejemplo = "A + B * C ^ D - E"
    postfijo = infijo_a_postfijo(ejemplo)
    cuartetos, ultimo = postfijo_a_cuartetos(postfijo)
    print(f"Infijo: {ejemplo} -> Postfijo: {postfijo}")
    imprimir_cuartetos(cuartetos)
