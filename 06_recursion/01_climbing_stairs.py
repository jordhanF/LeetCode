"""
🎯 CLIMBING STAIRS (LeetCode #70)
=================================
Dificuldade: 🟢 Fácil
Tópicos: Dynamic Programming, Recursion, Memoization

📝 PROBLEMA
-----------
Você está subindo uma escada que tem `n` degraus. A cada passo você pode 
subir 1 OU 2 degraus.

De quantas formas DISTINTAS você pode chegar ao topo?

📌 EXEMPLOS
-----------
Exemplo 1:
    Input: n = 2
    Output: 2
    Explicação: 
        1. 1 degrau + 1 degrau
        2. 2 degraus

Exemplo 2:
    Input: n = 3
    Output: 3
    Explicação:
        1. 1 + 1 + 1
        2. 1 + 2
        3. 2 + 1

Exemplo 3:
    Input: n = 4
    Output: 5
    Explicação:
        1. 1 + 1 + 1 + 1
        2. 1 + 1 + 2
        3. 1 + 2 + 1
        4. 2 + 1 + 1
        5. 2 + 2

🎨 VISUALIZAÇÃO
---------------
Para chegar ao degrau n, você pode vir de:
- Degrau n-1 (dando 1 passo)
- Degrau n-2 (dando 2 passos)

Então: formas(n) = formas(n-1) + formas(n-2)

Isso é a SEQUÊNCIA DE FIBONACCI! 🐇

    n = 1  →  1 forma
    n = 2  →  2 formas
    n = 3  →  3 formas (2 + 1)
    n = 4  →  5 formas (3 + 2)
    n = 5  →  8 formas (5 + 3)

💡 DICAS
--------
1. Pense recursivamente: de onde você pode vir para chegar ao degrau n?

2. Recursão pura é O(2^n) - muito lento! Por quê? Recalcula subproblemas.

3. Use MEMOIZAÇÃO para guardar resultados já calculados → O(n)

4. Ou use abordagem bottom-up (iterativa) → O(n) tempo, O(1) espaço!

⏱️ COMPLEXIDADE ESPERADA
------------------------
- Tempo: O(n)
- Espaço: O(1) com solução iterativa
"""

def climb_stairs(n: int) -> int:
    """
    Calcula o número de formas de subir n degraus.
    """
    # 🚀 SEU CÓDIGO AQUI
    # Tente primeiro com recursão, depois otimize!
    pass


# ============================================================================
# 🧪 TESTES
# ============================================================================

def test_climb_stairs():
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2
    assert climb_stairs(3) == 3
    assert climb_stairs(4) == 5
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89
    
    print("✅ Todos os testes passaram!")


if __name__ == "__main__":
    test_climb_stairs()


# ============================================================================
# 📚 SOLUÇÕES
# ============================================================================
"""
# Solução 1: Recursão Pura (LENTA - O(2^n))
def climb_stairs_recursive(n: int) -> int:
    if n <= 2:
        return n
    return climb_stairs_recursive(n-1) + climb_stairs_recursive(n-2)


# Solução 2: Recursão com Memoização (O(n) tempo e espaço)
def climb_stairs_memo(n: int, memo={}) -> int:
    if n <= 2:
        return n
    if n in memo:
        return memo[n]
    
    memo[n] = climb_stairs_memo(n-1, memo) + climb_stairs_memo(n-2, memo)
    return memo[n]


# Solução 3: Iterativa Bottom-Up (O(n) tempo, O(1) espaço) ⭐ MELHOR
def climb_stairs_optimal(n: int) -> int:
    if n <= 2:
        return n
    
    prev, curr = 1, 2  # formas para n=1 e n=2
    
    for _ in range(3, n + 1):
        prev, curr = curr, prev + curr
    
    return curr


💭 PROGRESSÃO DE APRENDIZADO:
1. Recursão pura → entenda o problema
2. Memoização → elimine recálculos
3. Bottom-up → elimine overhead de recursão

🔑 PADRÃO APRENDIDO:
"Quantas formas de fazer X" ou "Resultado depende de subproblemas"
→ Programação Dinâmica (Fibonacci-like pattern)
"""
