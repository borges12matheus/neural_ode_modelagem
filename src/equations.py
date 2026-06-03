import matplotlib.pyplot as plt
from pathlib import Path

OUT = Path('/home/matheus/Documentos/Mestrado/Modelagem Computacional/Seminario/neural_ode_numerical/src/equations')

formulas = [
    r'$\frac{dx}{dt} = r x \left(1 - \frac{x}{K}\right)$',

    r'$x(t) = \frac{K}{1+\left(\frac{K-x_0}{x_0}\right)e^{-rt}}$',

    r'$x_{n+1} = x_n + h f(t_n, x_n)$',

    r'$\tilde{x}_{n+1} = x_n + h f(t_n, x_n)$' "\n"
    r'$x_{n+1} = x_n + \frac{h}{2} \left[f(t_n, x_n) + f(t_{n+1}, \tilde{x}_{n+1})\right]$',

    r'$k_1 = f(t_n, x_n)$' "\n"
    r'$k_2 = f\left(t_n+\frac{h}{2}, x_n+ \frac{h}{2}k_1\right)$' "\n"
    r'$k_3 = f\left(t_n+\frac{h}{2}, x_n+ \frac{h}{2}k_2\right)$' "\n"
    r'$k_4 = f(t_n+h, x_n+h k_3)$' "\n"
    r'$x_{n+1} = x_n + \frac{h}{6}(k_1 + 2k_2 + 2k_3 + k_4)$',

    r'$m\ddot{x} + c\dot{x} + k x + \alpha\, x^3 + \beta\, \dot{x}\left|\dot{x}\right| = u(t)$',

    r'$x_1 = x$',

    r'$x_2 = \dot{x}$',

    r'$\dot{x}_1 = x_2$',

    r'$\dot{x}_2 = \frac{-k x_1 - c x_2 - \alpha\, x_1^3 - \beta\, x_2 \left|x_2\right| + u(t)}{m}$',
    r'$u(t) = 0.5\sin(1.5t)$',
    
    r"""$m = 1.0$

    $c = 0.4$

    $k = 2.0$

    $\alpha = 0.8$

    $\beta = 0.2$

    $u(t) = 0.5\sin(1.5t)$""",

    r'$\dot{x}_1 = x_2$',

    r'$\dot{x}_2 = -2x_1 - 0.4x_2 - 0.8x_1^3 - 0.2x_2\left|x_2\right| + 0.5\sin(1.5t)$',
    r'$\frac{dx(t)}{dt} = f_{\theta}(x(t), t)$'
    ]
for i in range(len(formulas)):
    formulas[i] = formulas[i].replace(' ', '')
    fig = plt.figure(figsize=(8, 1.5))
    plt.text(0.5, 0.5, formulas[i], fontsize=28,color='white', ha='center', va='center')
    plt.axis('off')

    plt.savefig(
        OUT / f'equacao{i+1}.svg',
        dpi=300,
        transparent=True,
        bbox_inches='tight',
        pad_inches=0.1
    )