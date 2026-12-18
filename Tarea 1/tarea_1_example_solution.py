"""Tarea 1 - MT-7003 Microprocesadores y microcontroladores.

Contiene dos funciones que devuelven siempre un codigo de estado y un
resultado:
    operation_selector: aplica una operacion entre dos enteros.
    calculo_promedio: calcula el promedio de una lista de numeros.

Codigos de retorno:
     0 -> exito
   -50 -> num1 o num2 no son enteros
   -60 -> op no es un string
   -70 -> op es un string pero no es +, -, * ni &
   -80 -> la lista contiene un elemento que no es numero
   -90 -> la lista tiene mas de 10 elementos
"""

# Codigos de estado (constantes para evitar "numeros magicos")
EXITO = 0
ERROR_OPERANDO = -50
ERROR_OP_TIPO = -60
ERROR_OP_INVALIDO = -70
ERROR_ELEMENTO = -80
ERROR_TAMANO = -90

# Operaciones permitidas
OPERACIONES_VALIDAS = ("+", "-", "*", "&")

# Tamano maximo permitido para la lista del promedio
MAX_ELEMENTOS = 10


def es_entero(valor):
    """Indica si un valor es un entero real.

    En Python bool es una subclase de int, por lo que True y False
    se rechazan de forma explicita.

    Parametros:
        valor: cualquier objeto a verificar.
    Retorna:
        True si es int y no es bool; False en caso contrario.
    """
    return isinstance(valor, int) and not isinstance(valor, bool)


def es_numero(valor):
    """Indica si un valor es un numero (entero o decimal, no bool).

    Parametros:
        valor: cualquier objeto a verificar.
    Retorna:
        True si es int o float y no es bool; False en caso contrario.
    """
    return isinstance(valor, (int, float)) and not isinstance(valor, bool)


def operation_selector(num1, num2, op):
    """Aplica una operacion entre dos enteros segun el caracter op.

    Parametros:
        num1 (int): primer operando.
        num2 (int): segundo operando.
        op (str): operacion a realizar: "+", "-", "*" o "&" (AND logico).
    Retorna:
        tupla (codigo, resultado). Si hay error, resultado es None.
    """
    # Validacion de los operandos: ambos deben ser enteros
    if not es_entero(num1) or not es_entero(num2):
        return ERROR_OPERANDO, None

    # Validacion del tipo del operador
    if not isinstance(op, str):
        return ERROR_OP_TIPO, None

    # Validacion de que el operador sea uno de los permitidos
    if op not in OPERACIONES_VALIDAS:
        return ERROR_OP_INVALIDO, None

    # Se aplica la operacion correspondiente
    if op == "+":
        resultado = num1 + num2
    elif op == "-":
        resultado = num1 - num2
    elif op == "*":
        resultado = num1 * num2
    else:
        # Unico caso restante: "&" (AND bit a bit)
        resultado = num1 & num2

    return EXITO, resultado


def calculo_promedio(lista_valores):
    """Calcula el promedio de los valores de una lista.

    Parametros:
        lista_valores (list): lista de numeros (positivos, negativos o
            decimales) con un maximo de 10 elementos.
    Retorna:
        tupla (codigo, resultado). Si hay error, resultado es None.
    """
    # Si no es una lista o esta vacia no hay promedio que calcular
    if not isinstance(lista_valores, list) or len(lista_valores) == 0:
        return ERROR_ELEMENTO, None

    # Validacion del tamano maximo de la lista
    if len(lista_valores) > MAX_ELEMENTOS:
        return ERROR_TAMANO, None

    # Validacion de que todos los elementos sean numeros
    for valor in lista_valores:
        if not es_numero(valor):
            return ERROR_ELEMENTO, None

    # Promedio = suma de los valores / cantidad de valores
    promedio = sum(lista_valores) / len(lista_valores)
    return EXITO, promedio
