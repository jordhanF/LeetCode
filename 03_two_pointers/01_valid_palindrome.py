"""
🎯 VALID PALINDROME (LeetCode #125)
===================================
Dificuldade: 🟢 Fácil
Tópicos: Two Pointers, String

📝 PROBLEMA
-----------
Uma frase é um PALÍNDROMO se, após converter todas as letras maiúsculas 
para minúsculas e remover todos os caracteres não-alfanuméricos, ela 
se lê igual de frente para trás.

Dada uma string `s`, retorne True se é um palíndromo, False caso contrário.

📌 EXEMPLOS
-----------
Exemplo 1:
    Input: s = "A man, a plan, a canal: Panama"
    Output: True
    Explicação: "amanaplanacanalpanama" é palíndromo

Exemplo 2:
    Input: s = "race a car"
    Output: False
    Explicação: "raceacar" não é palíndromo

Exemplo 3:
    Input: s = " "
    Output: True

💡 DICAS
--------
1. Use dois ponteiros: um no início, um no fim

2. Pule caracteres não-alfanuméricos

3. Compare ignorando maiúsculas/minúsculas

⏱️ COMPLEXIDADE ESPERADA
------------------------
- Tempo: O(n)
- Espaço: O(1) - não cria nova string!
"""

def is_palindrome(s: str) -> bool:
    """
    Verifica se a string é um palíndromo válido.
    """
    # 🚀 SEU CÓDIGO AQUI
    # Dica: Use s[i].isalnum() para verificar se é alfanumérico
    pass


# ============================================================================
# 🧪 TESTES
# ============================================================================

def test_is_palindrome():
    assert is_palindrome("A man, a plan, a canal: Panama") == True
    assert is_palindrome("race a car") == False
    assert is_palindrome(" ") == True
    assert is_palindrome("Was it a car or a cat I saw?") == True
    assert is_palindrome("0P") == False
    
    print("✅ Todos os testes passaram!")


if __name__ == "__main__":
    test_is_palindrome()


# ============================================================================
# 📚 SOLUÇÃO
# ============================================================================
"""
def is_palindrome_solution(s: str) -> bool:
    left, right = 0, len(s) - 1
    
    while left < right:
        # Pula caracteres não-alfanuméricos
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        
        # Compara (ignorando case)
        if s[left].lower() != s[right].lower():
            return False
        
        left += 1
        right -= 1
    
    return True
"""
