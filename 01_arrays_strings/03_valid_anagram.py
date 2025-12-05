"""
🎯 VALID ANAGRAM (LeetCode #242)
================================
Dificuldade: 🟢 Fácil
Tópicos: Hash Table, String, Sorting

📝 PROBLEMA
-----------
Dadas duas strings `s` e `t`, retorne True se `t` é um anagrama de `s`, 
e False caso contrário.

Um ANAGRAMA é uma palavra formada rearranjando as letras de outra palavra,
usando todas as letras originais exatamente uma vez.

📌 EXEMPLOS
-----------
Exemplo 1:
    Input: s = "anagram", t = "nagaram"
    Output: True

Exemplo 2:
    Input: s = "rat", t = "car"
    Output: False

Exemplo 3:
    Input: s = "listen", t = "silent"
    Output: True

🚧 RESTRIÇÕES
-------------
- 1 <= s.length, t.length <= 5 * 10^4
- s e t consistem apenas de letras minúsculas

💡 DICAS
--------
1. Se duas strings são anagramas, o que elas têm em comum?
   - Mesmas letras, mesma quantidade de cada letra!

2. Abordagem 1: Ordenar ambas e comparar. O(n log n)

3. Abordagem 2: Contar frequência de cada letra. O(n)

4. Se os tamanhos são diferentes, já pode retornar False!

🎨 VISUALIZAÇÃO
---------------
s = "anagram"    t = "nagaram"

Contagem de s:          Contagem de t:
a: 3                    a: 3
n: 1                    n: 1
g: 1                    g: 1
r: 1                    r: 1
m: 1                    m: 1

São iguais? SIM! → True

⏱️ COMPLEXIDADE ESPERADA
------------------------
- Tempo: O(n) - uma passada por cada string
- Espaço: O(1) - máximo 26 letras no alfabeto (constante)
"""

def is_anagram(s: str, t: str) -> bool:
    """
    Verifica se t é um anagrama de s.
    
    Args:
        s: Primeira string
        t: Segunda string
        
    Returns:
        True se são anagramas, False caso contrário
    """
    # 🚀 SEU CÓDIGO AQUI
    # Dica: Use um dicionário para contar letras
    pass


# ============================================================================
# 🧪 TESTES
# ============================================================================

def test_is_anagram():
    # Teste 1: Anagramas válidos
    assert is_anagram("anagram", "nagaram") == True, "Teste 1 falhou"
    
    # Teste 2: Não são anagramas
    assert is_anagram("rat", "car") == False, "Teste 2 falhou"
    
    # Teste 3: Outro anagrama válido
    assert is_anagram("listen", "silent") == True, "Teste 3 falhou"
    
    # Teste 4: Tamanhos diferentes
    assert is_anagram("a", "ab") == False, "Teste 4 falhou"
    
    # Teste 5: Strings iguais
    assert is_anagram("abc", "abc") == True, "Teste 5 falhou"
    
    # Teste 6: String vazia
    assert is_anagram("", "") == True, "Teste 6 falhou"
    
    # Teste 7: Letras repetidas diferentes quantidades
    assert is_anagram("aacc", "ccac") == False, "Teste 7 falhou"
    
    print("✅ Todos os testes passaram! Parabéns! 🎉")


if __name__ == "__main__":
    test_is_anagram()


# ============================================================================
# 📚 SOLUÇÃO
# ============================================================================
"""
# Solução 1: Com Counter (mais Pythonica)
from collections import Counter

def is_anagram_v1(s: str, t: str) -> bool:
    return Counter(s) == Counter(t)


# Solução 2: Com dicionário manual (mais didática)
def is_anagram_v2(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    
    count = {}
    
    # Conta letras de s (adiciona)
    for char in s:
        count[char] = count.get(char, 0) + 1
    
    # Desconta letras de t (subtrai)
    for char in t:
        if char not in count:
            return False
        count[char] -= 1
        if count[char] < 0:
            return False
    
    return True


# Solução 3: Ordenando
def is_anagram_v3(s: str, t: str) -> bool:
    return sorted(s) == sorted(t)  # O(n log n)


💭 ANÁLISE:
- Solução 1 e 2: O(n) tempo, O(k) espaço (k = caracteres únicos)
- Solução 3: O(n log n) tempo, O(n) espaço

🔑 PADRÃO APRENDIDO:
"Preciso comparar frequência/contagem de elementos"
→ Use Hash Map para contar ocorrências

PROBLEMAS SIMILARES:
- Group Anagrams (agrupar strings que são anagramas)
- Find All Anagrams in a String
- Permutation in String
"""
