"""
🎯 FIRST UNIQUE CHARACTER (LeetCode #387)
=========================================
Dificuldade: 🟢 Fácil
Tópicos: Hash Table, String, Counting

📝 PROBLEMA
-----------
Dada uma string `s`, encontre o PRIMEIRO caractere que não se repete 
e retorne seu índice. Se não existir, retorne -1.

📌 EXEMPLOS
-----------
Exemplo 1:
    Input: s = "leetcode"
    Output: 0
    Explicação: 'l' é o primeiro caractere único

Exemplo 2:
    Input: s = "loveleetcode"
    Output: 2
    Explicação: 'v' é o primeiro único (índice 2)

Exemplo 3:
    Input: s = "aabb"
    Output: -1

💡 DICAS
--------
1. Primeiro, conte a frequência de cada caractere

2. Depois, percorra a string novamente encontrando o primeiro com count = 1

3. Duas passadas, ainda é O(n)!

⏱️ COMPLEXIDADE ESPERADA
------------------------
- Tempo: O(n)
- Espaço: O(1) - máximo 26 letras
"""

def first_uniq_char(s: str) -> int:
    """
    Encontra o índice do primeiro caractere único na string.
    """
    # 🚀 SEU CÓDIGO AQUI
    pass


# ============================================================================
# 🧪 TESTES
# ============================================================================

def test_first_uniq_char():
    assert first_uniq_char("leetcode") == 0
    assert first_uniq_char("loveleetcode") == 2
    assert first_uniq_char("aabb") == -1
    assert first_uniq_char("a") == 0
    assert first_uniq_char("aadadaad") == -1
    
    print("✅ Todos os testes passaram!")


if __name__ == "__main__":
    test_first_uniq_char()


# ============================================================================
# 📚 SOLUÇÃO
# ============================================================================
"""
from collections import Counter

def first_uniq_char_solution(s: str) -> int:
    # Conta frequência de cada caractere
    count = Counter(s)
    
    # Encontra o primeiro com frequência 1
    for i, char in enumerate(s):
        if count[char] == 1:
            return i
    
    return -1
"""
