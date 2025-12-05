"""
🎯 TWO SUM (LeetCode #1)
========================
Dificuldade: 🟢 Fácil
Tópicos: Array, Hash Table

📝 PROBLEMA
-----------
Dado um array de inteiros `nums` e um inteiro `target`, retorne os ÍNDICES 
dos dois números que somam ao target.

Você pode assumir que cada input tem EXATAMENTE uma solução, e você não 
pode usar o mesmo elemento duas vezes.

📌 EXEMPLOS
-----------
Exemplo 1:
    Input: nums = [2, 7, 11, 15], target = 9
    Output: [0, 1]
    Explicação: nums[0] + nums[1] = 2 + 7 = 9

Exemplo 2:
    Input: nums = [3, 2, 4], target = 6
    Output: [1, 2]

Exemplo 3:
    Input: nums = [3, 3], target = 6
    Output: [0, 1]

🚧 RESTRIÇÕES
-------------
- 2 <= nums.length <= 10^4
- -10^9 <= nums[i] <= 10^9
- -10^9 <= target <= 10^9
- Apenas UMA resposta válida existe

💡 DICAS (revele uma por vez)
-----------------------------
1. A solução mais simples é O(n²) - dois loops. Funciona, mas não é ideal.

2. Pense: se você está procurando dois números que somam X, e você tem um 
   número A, qual número B você precisa? (B = X - A)

3. Como você pode verificar rapidamente se B existe no array? 🤔

4. Hash Map! Armazene os números que você já viu e seus índices.

🎨 VISUALIZAÇÃO
---------------
nums = [2, 7, 11, 15], target = 9

Passo 1: Olho para 2. Preciso de 9-2=7. Não tenho no meu "visto". Guardo {2:0}
Passo 2: Olho para 7. Preciso de 9-7=2. TENHO o 2 no índice 0! Retorno [0, 1]

⏱️ COMPLEXIDADE ESPERADA
------------------------
- Tempo: O(n) - uma passada pelo array
- Espaço: O(n) - hash map com até n elementos
"""

from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    """
    Encontra dois números que somam ao target e retorna seus índices.
    
    Args:
        nums: Lista de inteiros
        target: Soma desejada
        
    Returns:
        Lista com os dois índices [i, j] onde nums[i] + nums[j] = target
    """
    # 🚀 SEU CÓDIGO AQUI
    # Dica: Use um dicionário para guardar {número: índice}
    pass


# ============================================================================
# 🧪 TESTES - Não modifique abaixo desta linha
# ============================================================================

def test_two_sum():
    # Teste 1: Caso básico
    assert sorted(two_sum([2, 7, 11, 15], 9)) == [0, 1], "Teste 1 falhou"
    
    # Teste 2: Elementos não adjacentes
    assert sorted(two_sum([3, 2, 4], 6)) == [1, 2], "Teste 2 falhou"
    
    # Teste 3: Elementos iguais
    assert sorted(two_sum([3, 3], 6)) == [0, 1], "Teste 3 falhou"
    
    # Teste 4: Números negativos
    assert sorted(two_sum([-1, -2, -3, -4, -5], -8)) == [2, 4], "Teste 4 falhou"
    
    # Teste 5: Mistura positivos e negativos
    assert sorted(two_sum([1, -2, 3, 0, 5], 3)) == [2, 3], "Teste 5 falhou"
    
    print("✅ Todos os testes passaram! Parabéns! 🎉")


if __name__ == "__main__":
    test_two_sum()


# ============================================================================
# 📚 SOLUÇÃO (Só olhe depois de tentar!)
# ============================================================================
"""
def two_sum_solution(nums: List[int], target: int) -> List[int]:
    seen = {}  # número -> índice
    
    for i, num in enumerate(nums):
        complement = target - num
        
        if complement in seen:
            return [seen[complement], i]
        
        seen[num] = i
    
    return []  # Não deveria chegar aqui se input válido

💭 ANÁLISE DA SOLUÇÃO:
- Usamos um dicionário para O(1) lookup
- Uma única passada pelo array
- Tempo: O(n), Espaço: O(n)

🔑 PADRÃO APRENDIDO:
"Preciso encontrar um par com propriedade X" 
→ Use hash map para busca rápida do complemento
"""
