''' 
Código da Equipe 11:
        Gabriel Phelippe Prado             15453730            
        Ana Luiza Lasta Kodama             14651204
        Matheus Vieira Fernandes           14615993
        Renan Sawaya Sacamoto Calusa       13672280
        Sandy da Costa Dutra               12544570
'''
import math
import csv
import numpy as np
import matplotlib.pyplot as plt

# Funções globais
LADOS = [10, 13, 8, 10]

def calcular_k(lados):
    l1, l2, l3, l4 = lados
    return (l1**2 + l2**2 - l3**2 + l4**2) / (2 * l2 * l4)

def freudenstein_f(x, beta, lados, k_const):
    l1, l2, l3, l4 = lados
    return ((l1 / l2) * math.cos(beta) - (l1 / l4) * math.cos(x) - math.cos(beta - x) + k_const)

def freudenstein_df(x, beta, lados):
    l1, l2, l3, l4 = lados
    return (l1 / l4) * math.sin(x) - math.sin(beta - x)

def newton_raphson(f, df, x0, tol=1e-6, max_iter=50): 
    x = x0
    for i in range(1, max_iter + 1):
        fx = f(x)
        dfx = df(x)
        if abs(dfx) < 1e-12:
            return None, i  # Falha: derivada nula
        x_next = x - fx / dfx
        if abs(x_next - x)/ max(1e-12, abs(x_next)) < tol and abs(f(x_next)) < tol:
            return x_next, i
        x = x_next
    return None, max_iter  # Falha: limite de iterações


# Função item 2: rastreio de movimento sem memória
def simular_item_2_estatico(lados, passos=60):
    k_const = calcular_k(lados)
    valores_beta = np.linspace(0, 2 * math.pi, passos)
    #valores_beta = np.linspace(0, 5 * math.pi/6, passos)
    
    chutes_iniciais = [-0.1, 2 * math.pi / 3]
    
    dados_csv = []
    dados_plot = {chute: {"beta": [], "x": [], "iters": [], "convergiu": []} for chute in chutes_iniciais}

    for beta in valores_beta:
        beta_graus = math.degrees(beta)
        f_atual = lambda x: freudenstein_f(x, beta, lados, k_const)
        df_atual = lambda x: freudenstein_df(x, beta, lados)

        for x0 in chutes_iniciais:
            raiz, iters = newton_raphson(f_atual, df_atual, x0)
            
            dados_plot[x0]["beta"].append(beta_graus)
            dados_plot[x0]["iters"].append(iters)

            if raiz is not None:
                raiz_norm = raiz % (2 * math.pi)
                raiz_graus = math.degrees(raiz_norm)
                
                dados_csv.append([x0, beta_graus, raiz_graus, iters, "Sim"])
                dados_plot[x0]["x"].append(raiz_graus)
                dados_plot[x0]["convergiu"].append(True)
            else:
                dados_csv.append([x0, beta_graus, "NaN", iters, "Não"])
                dados_plot[x0]["x"].append(np.nan)
                dados_plot[x0]["convergiu"].append(False)
                
    return dados_csv, dados_plot

# Função item 3: rastreio de movimento com memória de raiz anterior
def simular_item_3_continuo(lados, passos=120):
    k_const = calcular_k(lados)
    valores_beta = np.linspace(0, 2 * math.pi, passos)
    
    qtd_chute = 8
    chutes_multistart = [i * (2 * math.pi) / qtd_chute for i in range(qtd_chute)]
    
    prev_r1 = None 
    prev_r2 = None
    
    dados = {
        "Ramo 1": {"beta": [], "x": [], "iters": [], "convergiu": []},
        "Ramo 2": {"beta": [], "x": [], "iters": [], "convergiu": []}
    }
    
    for beta in valores_beta:
        f_atual = lambda x: freudenstein_f(x, beta, lados, k_const)
        df_atual = lambda x: freudenstein_df(x, beta, lados)
        
        # Modo reancoragem (sem raiz anteior, o que acontece no início e após a zona de divergência)
        if prev_r1 is None or np.isnan(prev_r1):
            raizes_encontradas = []
            for x0 in chutes_multistart:
                raiz, _ = newton_raphson(f_atual, df_atual, x0)
                if raiz is not None:
                    raiz_norm = raiz % (2 * math.pi)
                    if not any(math.isclose(raiz_norm, r, abs_tol=1e-4) for r in raizes_encontradas):
                        raizes_encontradas.append(raiz_norm)
            
            if len(raizes_encontradas) >= 2:
                raizes_encontradas.sort()
                prev_r1, prev_r2 = raizes_encontradas[0], raizes_encontradas[1]
            else:
                prev_r1, prev_r2 = np.nan, np.nan

        # Modo continuação (recupera da iteração raiz anterior, tendo assim um chute inicial altamente confiável)
        if prev_r1 is not None and not np.isnan(prev_r1):
            raiz1, iter1 = newton_raphson(f_atual, df_atual, prev_r1)
            raiz2, iter2 = newton_raphson(f_atual, df_atual, prev_r2)
            
            if raiz1 is not None and raiz2 is not None:
                dados["Ramo 1"]["beta"].append(beta); dados["Ramo 1"]["x"].append(raiz1); dados["Ramo 1"]["iters"].append(iter1); dados["Ramo 1"]["convergiu"].append(True)
                dados["Ramo 2"]["beta"].append(beta); dados["Ramo 2"]["x"].append(raiz2); dados["Ramo 2"]["iters"].append(iter2); dados["Ramo 2"]["convergiu"].append(True)
                prev_r1, prev_r2 = raiz1, raiz2
            else:
                dados["Ramo 1"]["beta"].append(beta); dados["Ramo 1"]["x"].append(np.nan); dados["Ramo 1"]["iters"].append(50); dados["Ramo 1"]["convergiu"].append(False)
                dados["Ramo 2"]["beta"].append(beta); dados["Ramo 2"]["x"].append(np.nan); dados["Ramo 2"]["iters"].append(50); dados["Ramo 2"]["convergiu"].append(False)
                prev_r1, prev_r2 = np.nan, np.nan
        else:
            for ramo in ["Ramo 1", "Ramo 2"]:
                dados[ramo]["beta"].append(beta); dados[ramo]["x"].append(np.nan); dados[ramo]["iters"].append(50); dados[ramo]["convergiu"].append(False)

    return dados


# Execução principal e plotagem (posição alfa e beta + iterações)
if __name__ == "__main__":
    print("Iniciando bateria de simulações...")
    
    print("Processando Item 2 (Abordagem Estática)...")
    csv_item2, plot_item2 = simular_item_2_estatico(LADOS)
    
    with open("dados_item2a.csv", mode='w', newline='', encoding='utf-8') as f:
        escritor = csv.writer(f)
        escritor.writerow(["Chute_Inicial_rad", "Beta_graus", "Raiz_Alpha_graus", "Iteracoes", "Convergiu"])
        escritor.writerows(csv_item2)
        
    fig2, (ax2_pos, ax2_iter) = plt.subplots(2, 1, figsize=(10, 8), sharex=True, gridspec_kw={'height_ratios': [2, 1]})
    cores_item2 = {-0.1: 'blue', 2 * math.pi / 3: 'orange'}
    
    for x0, dados in plot_item2.items():
        beta_arr = np.array(dados["beta"])
        x_arr = np.array(dados["x"])
        iters_arr = np.array(dados["iters"])
        convergiu_arr = np.array(dados["convergiu"])
        
        # Máscaras de sucesso e falha
        idx_sucesso = np.where(convergiu_arr)[0]
        idx_falha = np.where(~convergiu_arr)[0]
        
        # Gráfico Superior (Posição)
        with np.errstate(invalid='ignore'):
            diferencas = np.abs(np.diff(x_arr))
            saltos = np.where(diferencas > 180)[0]
        x_arr_linhas = x_arr.copy()
        x_arr_linhas[saltos] = np.nan 
        
        label_nome = f"Chute $x_0 = {x0:.2f}$ rad"
        ax2_pos.scatter(beta_arr[idx_sucesso], x_arr[idx_sucesso], label=label_nome, color=cores_item2[x0], s=30, alpha=0.8, edgecolor='k')
        ax2_pos.plot(beta_arr, x_arr_linhas, color=cores_item2[x0], alpha=0.3)
        
        # Desenha o X na base do gráfico superior onde houve falha
        if len(idx_falha) > 0:
            ax2_pos.scatter(beta_arr[idx_falha], [-10]*len(idx_falha), color='red', marker='x', s=40, zorder=5)

        # Gráfico Inferior (Iterações)
        ax2_iter.plot(beta_arr, iters_arr, color=cores_item2[x0], alpha=0.5, linewidth=1.5)
        ax2_iter.scatter(beta_arr[idx_sucesso], iters_arr[idx_sucesso], color=cores_item2[x0], s=15)
        if len(idx_falha) > 0:
            ax2_iter.scatter(beta_arr[idx_falha], iters_arr[idx_falha], color='red', marker='x', s=40, zorder=5, label='Divergência/Trava' if x0 == -0.1 else "")

    ax2_pos.set_title("Item 2: Solver Estático")
    ax2_pos.set_ylabel(r"Ângulo de Saída $\alpha$ (Graus)")
    ax2_pos.set_ylim(-20, 370)
    ax2_pos.grid(True, linestyle='--', alpha=0.6)
    ax2_pos.legend(loc='center right')

    ax2_iter.set_ylabel("Nº Iterações")
    ax2_iter.set_xlabel(r"Ângulo de Entrada $\beta$ (Graus)")
    ax2_iter.axhline(y=50, color='red', linestyle='--', alpha=0.3) # Linha do max_iter
    ax2_iter.grid(True, linestyle='--', alpha=0.6)
    handles, labels = ax2_iter.get_legend_handles_labels()
    if labels: ax2_iter.legend()
    
    plt.xlim(0, 360)
    #plt.xlim(0, 160)
    plt.xticks(np.arange(0, 361, 30))
    #plt.xticks(np.arange(0, 161, 30))
    plt.tight_layout()
    plt.show()

    # ---------------------------------------------------------
    # ITEM 3: PLOTAGEM DUPLA (Posição + Iterações)
    # ---------------------------------------------------------
    print("Processando Item 3 (Método de Continuação)...")
    dados_item3 = simular_item_3_continuo(LADOS)
    
    with open("dados_item3_simulacao.csv", mode='w', newline='', encoding='utf-8') as f:
        escritor = csv.writer(f)
        escritor.writerow(["ramo", "beta_graus", "x_graus", "iteracoes_nr"])
        for ramo, dados in dados_item3.items():
            for i in range(len(dados["beta"])):
                beta_g = math.degrees(dados["beta"][i])
                x_g = math.degrees(dados["x"][i] % (2 * math.pi)) if not math.isnan(dados["x"][i]) else "NaN"
                escritor.writerow([ramo, beta_g, x_g, dados["iters"][i]])
                
    fig3, (ax3_pos, ax3_iter) = plt.subplots(2, 1, figsize=(10, 8), sharex=True, gridspec_kw={'height_ratios': [2, 1]})
    cores_item3 = {"Ramo 1": "orange", "Ramo 2": "blue"}
    labels_item3 = {"Ramo 1": "Montagem Aberta", "Ramo 2": "Montagem Cruzada"}
    
    for ramo, dados in dados_item3.items():
        beta_graus = np.degrees(dados["beta"])
        iters_arr = np.array(dados["iters"])
        convergiu_arr = np.array(dados["convergiu"])
        
        # Arrays para posição
        x_bruto = np.array(dados["x"])
        x_arr = np.degrees(x_bruto % (2 * math.pi))
        
        idx_sucesso = np.where(convergiu_arr)[0]
        idx_falha = np.where(~convergiu_arr)[0]
        
        # Gráfico Superior (Posição)
        x_arr_linhas = x_arr.copy()
        with np.errstate(invalid='ignore'):
            diferencas = np.abs(np.diff(x_arr))
            saltos = np.where(diferencas > 180)[0]
            x_arr_linhas[saltos] = np.nan
        
        ax3_pos.plot(beta_graus, x_arr_linhas, label=labels_item3[ramo], color=cores_item3[ramo], linewidth=2.5, alpha=0.8)
        ax3_pos.scatter(beta_graus[idx_sucesso], x_arr[idx_sucesso], color=cores_item3[ramo], s=10, edgecolor='k', alpha=0.5)
        
        if len(idx_falha) > 0:
            ax3_pos.scatter(beta_graus[idx_falha], [-10]*len(idx_falha), color='red', marker='x', s=40, zorder=5)

        # Gráfico Inferior (Iterações)
        ax3_iter.plot(beta_graus, iters_arr, color=cores_item3[ramo], alpha=0.5, linewidth=1.5)
        ax3_iter.scatter(beta_graus[idx_sucesso], iters_arr[idx_sucesso], color=cores_item3[ramo], s=10)
        if len(idx_falha) > 0:
            ax3_iter.scatter(beta_graus[idx_falha], iters_arr[idx_falha], color='red', marker='x', s=40, zorder=5, label='Zona Morta' if ramo == "Ramo 1" else "")

    ax3_pos.set_title("Item 3: Simulação (\"Método de Continuação\")")
    ax3_pos.set_ylabel(r"Ângulo de Saída $\alpha$ (Graus)")
    ax3_pos.set_ylim(-20, 370)
    ax3_pos.grid(True, linestyle='--', alpha=0.6)
    ax3_pos.legend(loc='center right')

    ax3_iter.set_ylabel("Nº Iterações")
    ax3_iter.set_xlabel(r"Ângulo de Entrada $\beta$ (Graus)")
    ax3_iter.axhline(y=50, color='red', linestyle='--', alpha=0.3)
    ax3_iter.grid(True, linestyle='--', alpha=0.6)
    handles, labels = ax3_iter.get_legend_handles_labels()
    if labels: ax3_iter.legend()
    
    plt.xlim(0, 360)
    plt.xticks(np.arange(0, 361, 30))
    plt.tight_layout()
    plt.show()
    
    print("Processo finalizado. Arquivos CSV gerados com sucesso.")
