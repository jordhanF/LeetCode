# 📦 Módulo 06 - Recursão

## O que é Recursão?

Uma função que **chama a si mesma** para resolver subproblemas menores.

## Anatomia de uma Função Recursiva

```python
def recursiva(problema):
    # 1. CASO BASE - quando parar
    if problema_pequeno_demais:
        return solucao_direta
    
    # 2. PASSO RECURSIVO - dividir e conquistar
    subproblema = reduzir(problema)
    resultado_sub = recursiva(subproblema)
    
    # 3. COMBINAR - juntar resultados
    return combinar(resultado_sub)
```

## Visualizando a Call Stack

```
factorial(4)
  = 4 * factorial(3)
          = 3 * factorial(2)
                  = 2 * factorial(1)
                          = 1  ← CASO BASE!
                  = 2 * 1 = 2
          = 3 * 2 = 6
  = 4 * 6 = 24
```

## Dicas para Pensar Recursivamente

1. **Confie na recursão** - assuma que a chamada recursiva funciona
2. **Identifique o caso base** - quando o problema é trivial?
3. **Reduza o problema** - como chegar mais perto do caso base?
4. **Combine os resultados** - como usar a resposta do subproblema?

## Exercícios

| # | Problema | Tipo |
|---|----------|------|
| 1 | Climbing Stairs | Recursão básica / DP |
| 2 | Generate Parentheses | Backtracking |
| 3 | Subsets | Backtracking |
