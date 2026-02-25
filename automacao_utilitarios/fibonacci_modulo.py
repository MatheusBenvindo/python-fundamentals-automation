"""
Módulo de Fibonacci
Contém a função recursiva para cálculo da sequência de Fibonacci.
Importado pelo script fibonacci.py.
"""


def fibonacci_recursivo(n: int) -> int:
    """
    Calcula o n-ésimo número da sequência de Fibonacci de forma recursiva.

    Args:
        n (int): Posição na sequência (0-indexado). Deve ser >= 0.

    Returns:
        int: O valor de Fibonacci na posição n.

    Exemplo:
        fibonacci_recursivo(7) -> 13  (sequência: 0,1,1,2,3,5,8,13...)
    """
    if n <= 1:
        return n
    return fibonacci_recursivo(n - 1) + fibonacci_recursivo(n - 2)
