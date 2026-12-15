# Conversa: Regressão Linear Bayesiana

> Baseada no arquivo `IAD_004_L04_RegLinBayes_ParteI.pdf`  
> Disciplina: IAD-004 — Aprendizado de Máquinas 1

---

## Pergunta 1 — O que significa a variável θ no item 4?

### Resposta

No item 4 (linhas 777–1060 do PDF), o símbolo **θ** (theta) representa o **parâmetro desconhecido que se deseja estimar** — nesse contexto específico, o **ROAS (Retorno Incremental sobre Investimento em Anúncios)**.

---

### O que é θ no item 4?

Conforme o enunciado:

> *"Imagine que estamos tentando estimar o verdadeiro valor de um parâmetro θ que representa o **Retorno Incremental sobre o Investimento em Anúncios (ROAS)** de uma nova campanha — ou seja, **quantos milhares de reais em vendas são gerados para cada milhar de reais investidos**."*

Portanto, θ é um **número real contínuo** (podendo assumir qualquer valor entre −∞ e +∞) que captura o efeito causal da campanha sobre as vendas.

---

### Por que θ é tratado como variável aleatória?

Na abordagem Bayesiana, os parâmetros **não são constantes fixas** — eles são tratados como **variáveis aleatórias**, cujo grau de incerteza é modelado por uma **distribuição de probabilidade**.

Assim, θ passa a ter três "identidades" ao longo do exercício:

| Etapa | Notação | Significado de θ |
|---|---|---|
| **Priori** | `p(θ) ~ N(0, 1)` | Nossa crença *antes* dos dados: θ provavelmente é zero (campanha sem impacto), mas com incerteza alta (σ²=1) |
| **Verossimilhança** | `p(y\|θ) ~ N(θ, 0.25)` | θ é o *valor verdadeiro* da campanha; o dado observado y=3 tem ruído ao redor dele |
| **Posteriori** | `p(θ\|y) ~ N(2.4, 0.2)` | Nossa crença *após* o dado: θ provavelmente vale ~2,4, com incerteza menor (σ²=0.2) |

---

### Intuição prática

Ao final da atualização Bayesiana, a estimativa de θ=2,4 significa:

> *"Após combinar nossa postura inicial cética (campanha com impacto zero) com o resultado observado no experimento (y=3), nossa melhor estimativa é que **cada R$1.000 investidos na campanha gera aproximadamente R$2.400 em vendas**."*

O fato de o resultado ser 2,4 (e não 3) reflete o **cabo de guerra** entre a Priori e o dado: como a Priori tinha maior incerteza (variância=1) e o experimento tinha maior precisão (variância=0,25), o dado puxou θ fortemente em sua direção, mas não totalmente, pois a crença inicial ainda exerceu alguma influência.

---

## Pergunta 2 — Como se lê a notação p(y|θ)?

### Resposta

A notação **p(y|θ)** é lida como:

> **"A probabilidade de y *dado* θ"**

ou, mais formalmente:

> **"A probabilidade (ou densidade de probabilidade) de y, *condicionada* ao valor de θ"**

---

### O que significa o símbolo "|"?

A barra vertical **|** é o símbolo de **condicional** em probabilidade. Ela separa duas coisas:

| Lado | Elemento | Significa |
|---|---|---|
| **Esquerdo** | `y` | A variável cuja probabilidade estamos calculando |
| **Direito** | `θ` | A condição — o valor que *assumimos como conhecido/fixo* |

A ideia central é: **"assumindo que θ tem um determinado valor, qual é a probabilidade de observarmos y?"**

---

### Exemplo concreto do item 4

No contexto do exercício:

```
p(y|θ) ~ N(θ, 0.25)
```

Lê-se: *"A probabilidade de observar o resultado y, dado que o verdadeiro ROAS da campanha é θ."*

Quando o experimento retornou **y = 3** (R$3.000 em vendas para R$1.000 investidos), a função de verossimilhança `L(θ|y=3)` responde à pergunta inversa:

> *"Agora que y=3 está fixo como um fato observado — qual valor de θ melhor explica esse resultado?"*

---

### Diferença sutil: p(y|θ) vs L(θ|y)

Essa mesma expressão matemática pode ser "lida em dois sentidos", dependendo do que está variando:

| Notação | O que varia | Pergunta respondida |
|---|---|---|
| **p(y\|θ)** — Distribuição | `y` varia, θ é fixo | "Dado esse θ, quais valores de y são prováveis?" |
| **L(θ\|y)** — Verossimilhança | `θ` varia, y é fixo | "Dado esse y observado, quais valores de θ são mais compatíveis?" |

Como o próprio documento explica:

> *"Quando você substitui o dado real (y=3)... o y deixa de ser uma variável e vira uma constante fixa. Agora, a única coisa que está variando na fórmula é o θ. Para indicar essa inversão de perspectiva, os matemáticos mudam a letra de **p** para **L** e invertem a ordem: **L(θ|y)**."*

---

## Pergunta 3 — No gráfico do exercício, p(θ) = 0.4 quando θ = 0. Por quê?

### Resposta

Isso é uma propriedade da **distribuição Normal (Gaussiana)**.

---

### Por que p(θ) ≈ 0.4 quando θ = 0?

A Priori do exercício é:

```
θ ~ N(μ₀ = 0, σ² = 1)
```

O valor no pico de uma Gaussiana é dado pela fórmula da **função densidade de probabilidade (FDP)**:

$$p(\theta) = \frac{1}{\sqrt{2\pi\sigma^2}} \exp\left(-\frac{(\theta - \mu)^2}{2\sigma^2}\right)$$

No ponto de máximo, que ocorre exatamente em **θ = μ = 0**, o termo exponencial se anula (e⁰ = 1), e a fórmula se reduz a:

$$p(0) = \frac{1}{\sqrt{2\pi\sigma^2}} = \frac{1}{\sqrt{2\pi \cdot 1}} = \frac{1}{\sqrt{6.2832}} \approx \frac{1}{2.507} \approx 0.399$$

---

### Resumo intuitivo

| Parâmetro | Valor |
|---|---|
| Média (μ₀) | 0 — pico da curva está em zero |
| Variância (σ²) | 1 — determina a "largura" da curva |
| **Altura do pico** | **≈ 0.4** — consequência direta de σ²=1 |

A constante `1/√(2π)` é justamente o fator de normalização da Gaussiana padrão — ela garante que a **área total sob a curva seja igual a 1** (100%). Como a curva precisa "caber" inteira dentro dessa área, quanto **mais larga** ela for (maior σ²), **mais baixo** será seu pico, e vice-versa.

> 💡 **Importante:** p(θ) = 0.4 **não é uma probabilidade** de θ=0 acontecer. É uma **densidade** — o valor só ganha significado quando integrado em um intervalo. A probabilidade de θ assumir *exatamente* um único ponto em uma distribuição contínua é sempre zero.
