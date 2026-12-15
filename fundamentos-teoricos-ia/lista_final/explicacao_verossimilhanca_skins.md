# Estratégia para prever quantas skins serão obtidas na próxima sessão

Em um campeonato de e-sports, podemos modelar a obtenção de uma skin ao abrir uma caixa como um experimento com dois resultados possíveis:

- **sucesso**: a skin é obtida;
- **fracasso**: a skin não é obtida.

Assim, cada abertura pode ser representada por uma variável de **Bernoulli** com probabilidade de sucesso \(p\). Se em uma sessão são abertas 10 caixas, então o número de skins obtidas nessa sessão pode ser modelado por uma distribuição **Binomial**:

\[
X \mid p \sim \text{Binomial}(10, p)
\]

onde:

- \(X\) = número de skins obtidas na sessão;
- \(p\) = probabilidade de drop da skin em uma única caixa.

## 1. Uso da verossimilhança

Suponha que, nas 3 sessões de 10 caixas, foram observados:

- \(x_1\) skins na sessão 1;
- \(x_2\) skins na sessão 2;
- \(x_3\) skins na sessão 3.

O total de sucessos é:

\[
s = x_1 + x_2 + x_3
\]

em um total de:

\[
n = 30
\]

aberturas.

A **função de verossimilhança** para \(p\), dado o total observado, é:

\[
L(p \mid s) \propto p^s(1-p)^{30-s}
\]

Essa função indica quais valores de \(p\) são mais compatíveis com os dados observados.

Se quisermos apenas uma estimativa pontual de \(p\) por **máxima verossimilhança**, usamos:

\[
\hat{p}_{MV} = \frac{s}{30}
\]

Logo, a previsão esperada para a próxima sessão de 10 caixas seria:

\[
E[X_{\text{próx}}] = 10 \hat{p}_{MV} = 10 \cdot \frac{s}{30}
\]

## 2. Atualização de crenças com abordagem Bayesiana

Como há suspeita de que a taxa de drop possa não ser perfeitamente conhecida, é natural adotar uma abordagem Bayesiana.

Escolhe-se uma distribuição **a priori** para \(p\), tipicamente uma distribuição Beta:

\[
p \sim \text{Beta}(\alpha, \beta)
\]

Essa distribuição representa a crença inicial sobre a probabilidade de drop antes de observar os dados.

Exemplo:

- \(\text{Beta}(1,1)\): prior uniforme, quando não se quer privilegiar nenhum valor de \(p\);
- outros valores de \(\alpha\) e \(\beta\): quando existe conhecimento prévio sobre a chance de drop.

Depois de observar \(s\) sucessos em 30 tentativas, a distribuição **a posteriori** de \(p\) é:

\[
p \mid \text{dados} \sim \text{Beta}(\alpha + s, \beta + 30 - s)
\]

Essa é a etapa de **atualização de crenças**: a crença inicial é combinada com a evidência observada.

## 3. Previsão da próxima sessão

A previsão para a próxima sessão de 10 caixas deve usar a distribuição posterior de \(p\), e não apenas um valor fixo.

O valor esperado de \(p\) após a observação dos dados é:

\[
E[p \mid \text{dados}] = \frac{\alpha + s}{\alpha + \beta + 30}
\]

Portanto, o número esperado de skins na próxima sessão é:

\[
E[X_{\text{próx}} \mid \text{dados}] = 10 \cdot \frac{\alpha + s}{\alpha + \beta + 30}
\]

Se for usada uma prior uniforme \(\text{Beta}(1,1)\), então:

\[
E[X_{\text{próx}} \mid \text{dados}] = 10 \cdot \frac{1+s}{32}
\]

## 4. Exemplo numérico

Suponha que nas 3 sessões tenham sido obtidas:

- sessão 1: 2 skins;
- sessão 2: 1 skin;
- sessão 3: 3 skins.

Então:

\[
s = 2 + 1 + 3 = 6
\]

### 4.1. Pela máxima verossimilhança

\[
\hat{p}_{MV} = \frac{6}{30} = 0{,}2
\]

A previsão para a próxima sessão é:

\[
10 \cdot 0{,}2 = 2
\]

Ou seja, espera-se **2 skins**.

### 4.2. Pela abordagem Bayesiana com prior \(\text{Beta}(1,1)\)

A posterior é:

\[
p \mid \text{dados} \sim \text{Beta}(7, 25)
\]

A média posterior é:

\[
E[p \mid \text{dados}] = \frac{7}{32} \approx 0{,}21875
\]

Assim, a previsão para a próxima sessão é:

\[
E[X_{\text{próx}} \mid \text{dados}] = 10 \cdot 0{,}21875 \approx 2{,}19
\]

Portanto, a previsão continua sendo de aproximadamente **2 skins**, mas agora incorporando a incerteza sobre o valor real de \(p\).

## 5. E se cada servidor tiver uma taxa ligeiramente diferente?

O enunciado sugere que diferentes servidores podem ter probabilidades de drop ligeiramente distintas. Nesse caso, um modelo mais realista é um **modelo hierárquico**.

Podemos supor que cada sessão \(j\) possui sua própria taxa \(p_j\):

\[
X_j \mid p_j \sim \text{Binomial}(10, p_j)
\]

e que essas taxas são geradas de uma distribuição comum:

\[
p_j \sim \text{Beta}(\alpha, \beta)
\]

Nesse cenário:

- existe uma taxa média global de drop;
- cada servidor ou sessão pode variar em torno dessa média;
- a previsão da próxima sessão deve considerar tanto a média global quanto a variabilidade entre sessões.

## 6. Estratégia recomendada

Uma estratégia adequada para o problema seria:

1. **Modelar** cada abertura como Bernoulli e cada sessão como Binomial;
2. **Construir a verossimilhança** com base nos dados observados nas 30 caixas;
3. **Escolher uma prior Beta** para representar a crença inicial sobre a taxa de drop;
4. **Atualizar a crença** usando a posterior \(\text{Beta}(\alpha+s, \beta+30-s)\);
5. **Prever a próxima sessão** usando o valor esperado da distribuição posterior;
6. **Se houver evidência de diferenças entre servidores**, considerar um modelo hierárquico com uma probabilidade específica para cada sessão ou servidor.

## 7. Conclusão

A ideia central é usar a **verossimilhança** para medir quais valores da probabilidade de drop são mais compatíveis com os dados observados e, em seguida, usar a **atualização de crenças** para combinar essas observações com uma crença inicial.

Assim, a previsão para a próxima sessão não depende apenas da frequência observada até agora, mas de uma estimativa atualizada da probabilidade de sucesso. Em termos práticos, isso permite fazer previsões mais robustas sobre quantas skins devem aparecer nas próximas 10 caixas, especialmente quando existe incerteza sobre a taxa real de drop ou suspeita de variação entre servidores.