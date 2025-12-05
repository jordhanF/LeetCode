"""
🎯 CONTAINS DUPLICATE (LeetCode #217)
=====================================
Dificuldade: 🟢 Fácil
Tópicos: Array, Hash Table, Sorting

📝 PROBLEMA
-----------
Dado um array de inteiros `nums`, retorne True se algum valor aparecer 
pelo menos duas vezes no array, e False se cada elemento for único.

📌 EXEMPLOS
-----------
Exemplo 1:
    Input: nums = [1, 2, 3, 1]
    Output: True

Exemplo 2:
    Input: nums = [1, 2, 3, 4]
    Output: False

Exemplo 3:
    Input: nums = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]
    Output: True

💡 DICAS
--------
1. Força bruta: comparar cada par de elementos. O(n²)

2. Set/Hash: o que acontece se você tenta adicionar um elemento que já existe?

3. Um set só guarda elementos únicos. Compare o tamanho!

⏱️ COMPLEXIDADE ESPERADA
------------------------
- Tempo: O(n)
- Espaço: O(n)
"""

from typing import List


def contains_duplicate(nums: List[int]) -> bool:
    """
    Verifica se há elementos duplicados no array.
    """
    # 🚀 SEU CÓDIGO AQUI
    pass


# ============================================================================
# 🧪 TESTES
# ============================================================================

def test_contains_duplicate():
    assert contains_duplicate([1, 2, 3, 1]) == True
    assert contains_duplicate([1, 2, 3, 4]) == False
    assert contains_duplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]) == True
    assert contains_duplicate([1]) == False
    assert contains_duplicate([]) == False
    
    print("✅ Todos os testes passaram!")


if __name__ == "__main__":
    test_contains_duplicate()


# ============================================================================
# 📚 SOLUÇÃO
# ============================================================================
"""
# Solução 1: Usando Set
def contains_duplicate_v1(nums: List[int]) -> bool:
    return len(nums) != len(set(nums))

# Solução 2: Verificando durante iteração (early exit)
def contains_duplicate_v2(nums: List[int]) -> bool:
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

💭 A solução 2 pode ser mais rápida se a duplicata estiver no início!
"""
