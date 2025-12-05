"""
🎯 REVERSE LINKED LIST (LeetCode #206)
======================================
Dificuldade: 🟢 Fácil
Tópicos: Linked List, Recursion

📝 PROBLEMA
-----------
Dada a head de uma linked list, inverta a lista e retorne a nova head.

📌 EXEMPLOS
-----------
Exemplo 1:
    Input: head = [1, 2, 3, 4, 5]
    Output: [5, 4, 3, 2, 1]

Exemplo 2:
    Input: head = [1, 2]
    Output: [2, 1]

Exemplo 3:
    Input: head = []
    Output: []

🎨 VISUALIZAÇÃO
---------------
Original:    1 → 2 → 3 → 4 → 5 → None

Passo a passo (iterativo):
    prev = None, curr = 1
    
    1. Salva next: next_temp = 2
       Inverte: 1.next = None (prev)
       Move: prev = 1, curr = 2
       
       None ← 1    2 → 3 → 4 → 5 → None
       
    2. Salva next: next_temp = 3
       Inverte: 2.next = 1 (prev)
       Move: prev = 2, curr = 3
       
       None ← 1 ← 2    3 → 4 → 5 → None
       
    ... continua até curr = None

Resultado:  None ← 1 ← 2 ← 3 ← 4 ← 5

💡 DICAS
--------
1. Você precisa de 3 ponteiros: prev, curr, next_temp

2. A cada passo: salve o próximo, inverta o ponteiro, avance

3. Também pode ser feito recursivamente!

⏱️ COMPLEXIDADE ESPERADA
------------------------
- Tempo: O(n)
- Espaço: O(1) iterativo, O(n) recursivo (call stack)
"""

from typing import Optional


# Definição do nó da lista
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    Inverte uma linked list.
    
    Args:
        head: Primeiro nó da lista
        
    Returns:
        Nova head (antigo último nó)
    """
    # 🚀 SEU CÓDIGO AQUI
    pass


# ============================================================================
# 🛠️ FUNÇÕES AUXILIARES PARA TESTES
# ============================================================================

def list_to_linked(arr):
    """Converte array para linked list."""
    if not arr:
        return None
    head = ListNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    return head


def linked_to_list(head):
    """Converte linked list para array."""
    result = []
    while head:
        result.append(head.val)
        head = head.next
    return result


# ============================================================================
# 🧪 TESTES
# ============================================================================

def test_reverse_list():
    # Teste 1: Lista normal
    head = list_to_linked([1, 2, 3, 4, 5])
    result = reverse_list(head)
    assert linked_to_list(result) == [5, 4, 3, 2, 1], "Teste 1 falhou"
    
    # Teste 2: Dois elementos
    head = list_to_linked([1, 2])
    result = reverse_list(head)
    assert linked_to_list(result) == [2, 1], "Teste 2 falhou"
    
    # Teste 3: Lista vazia
    result = reverse_list(None)
    assert result is None, "Teste 3 falhou"
    
    # Teste 4: Um elemento
    head = list_to_linked([1])
    result = reverse_list(head)
    assert linked_to_list(result) == [1], "Teste 4 falhou"
    
    print("✅ Todos os testes passaram!")


if __name__ == "__main__":
    test_reverse_list()


# ============================================================================
# 📚 SOLUÇÃO
# ============================================================================
"""
# Solução Iterativa
def reverse_list_iterative(head: Optional[ListNode]) -> Optional[ListNode]:
    prev = None
    curr = head
    
    while curr:
        next_temp = curr.next  # Salva o próximo
        curr.next = prev       # Inverte o ponteiro
        prev = curr            # Move prev
        curr = next_temp       # Move curr
    
    return prev  # prev é a nova head


# Solução Recursiva
def reverse_list_recursive(head: Optional[ListNode]) -> Optional[ListNode]:
    # Caso base
    if not head or not head.next:
        return head
    
    # Recursão: inverte o resto da lista
    new_head = reverse_list_recursive(head.next)
    
    # Inverte o ponteiro atual
    head.next.next = head
    head.next = None
    
    return new_head

💭 ANÁLISE:
Iterativa: Mais eficiente em espaço (O(1))
Recursiva: Mais elegante, mas usa O(n) de stack
"""
