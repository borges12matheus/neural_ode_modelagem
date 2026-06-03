# Arquitetura do Modelo — Neural ODE

Este repositório apresenta um experimento com notebooks que exploram a aplicação de Neural ODEs na modelagem de sistemas dinâmicos. O objetivo é investigar como diferentes integradores numéricos (como `odeint`, Euler, Heun e RK4) afetam a aprendizagem de uma rede neural que representa a dinâmica do sistema.

As **Neural Ordinary Differential Equations (Neural ODEs)** representam uma abordagem contínua para modelagem dinâmica, em que a evolução temporal de um sistema é descrita por uma rede neural que aprende sua taxa de variação.

Diferentemente de redes neurais tradicionais, que aprendem uma transformação discreta entre entrada e saída, a Neural ODE modela a dinâmica como:

$$
\frac{dx(t)}{dt} = f_{\theta}(x(t), t)
$$

onde:
- $x(t)$ representa o estado do sistema no tempo;
- $f_{\theta}$ é uma rede neural parametrizada pelos pesos $\theta$;
- a trajetória do sistema é obtida por integração numérica.

Nesse contexto, o método numérico deixa de ser apenas uma ferramenta de solução e passa a compor o próprio processo de aprendizado do modelo.

---

# Preparação dos Dados de Treinamento

Para o treinamento do modelo, foram gerados dados sintéticos a partir da solução analítica do modelo de crescimento logístico, permitindo controle total sobre a dinâmica real do sistema.

Os dados consistem em:
- vetor temporal discretizado;
- estados reais correspondentes à solução analítica;
- condição inicial do sistema.

Essa abordagem permite avaliar com precisão a capacidade do modelo em aprender a dinâmica conhecida e comparar os resultados obtidos com diferentes métodos de integração numérica.

---

# Arquitetura do Modelo

O modelo adotado consiste em uma rede neural multicamadas (**MLP - Multi-Layer Perceptron**) utilizada para aproximar a dinâmica do sistema.

A rede recebe como entrada:
- estado atual do sistema;
- instante temporal.

E retorna:
- estimativa da derivada do sistema naquele ponto.

Essa estrutura permite que a rede aprenda diretamente a função dinâmica que governa a evolução temporal do problema.

---

# Treinamento, Avaliação e Métricas

O treinamento foi realizado minimizando o erro entre a trajetória prevista pelo modelo e a solução real do sistema.

Durante o processo de otimização, foram utilizados algoritmos de treinamento iterativo para ajuste dos pesos da rede neural, buscando minimizar a função de perda.

A avaliação dos modelos foi realizada por meio das seguintes métricas:

- **RMSE (Root Mean Squared Error):** mede o erro quadrático médio, penalizando discrepâncias maiores;
- **MAE (Mean Absolute Error):** mede o erro absoluto médio entre valores previstos e reais;
- **Tempo computacional:** utilizado para análise do custo de treinamento e inferência.

Essas métricas permitem comparar precisão, robustez e eficiência computacional entre os diferentes métodos.

---

# Implementação dos Modelos

## Neural ODE com odeint

Nesta abordagem, utilizou-se o solver `odeint`, amplamente empregado em Neural ODEs modernas.

O método realiza integração numérica adaptativa, ajustando automaticamente o tamanho do passo temporal para controlar o erro numérico durante a solução.

Essa abordagem serve como referência por oferecer alta precisão e robustez computacional.

---

## Neural ODE com Método de Euler

Nesta implementação, a integração da dinâmica aprendida pela rede neural é realizada utilizando o Método de Euler.

Por se tratar do método mais simples, ele utiliza apenas a derivada estimada no ponto atual para avançar no tempo.

Embora computacionalmente eficiente, apresenta maior propensão ao acúmulo de erro numérico.

---

## Neural ODE com Método de Heun

Nesta versão, a integração é realizada com o Método de Heun, também conhecido como Euler Melhorado.

O método utiliza uma etapa preditiva seguida de correção baseada na média entre inclinações, proporcionando maior precisão que Euler com custo computacional moderado.

---

## Neural ODE com Método RK4

Nesta implementação, a integração utiliza o método Runge-Kutta de 4ª ordem.

O modelo realiza múltiplas estimativas intermediárias da derivada dentro de cada passo temporal, reduzindo significativamente o erro acumulado e aumentando a fidelidade da trajetória prevista.

Essa abordagem oferece maior precisão, embora com maior custo computacional.

---

# Comparativos entre Modelos

Os diferentes modelos foram comparados com o objetivo de avaliar o impacto da escolha do integrador numérico sobre o processo de aprendizado da Neural ODE.

A comparação considera:

- fidelidade da trajetória aprendida;
- aproximação da dinâmica real;
- estabilidade numérica;
- erro acumulado;
- custo computacional.

Essa análise permite identificar como diferentes estratégias de discretização influenciam a qualidade do modelo final.

---

# Avaliação e Testes dos Modelos

Após o treinamento, os modelos foram submetidos a diferentes cenários de avaliação para análise de desempenho.

Os testes incluem:

- comparação direta com a solução analítica;
- análise visual das trajetórias previstas;
- comparação entre os campos dinâmicos aprendidos;
- avaliação quantitativa por métricas de erro;
- testes de extrapolação temporal;
- análise de robustez frente a diferentes discretizações temporais.

Esses experimentos permitem avaliar não apenas a capacidade de ajuste aos dados observados, mas também a generalização e consistência dinâmica dos modelos.

---

# Autoria

- **Matheus Borges**
- Mestrando em Modelagem e Otimização - PPMGO/UFCAT
- LinkedIn: [matheusborges12](https://www.linkedin.com/in/matheusborges12/)
- Email: [borgesmatheus1201@gmail.com](mailto:borgesmatheus1201@gmail.com)