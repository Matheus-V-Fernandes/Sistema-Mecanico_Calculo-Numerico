''' 
Código da Equipe 11:
        Gabriel Phelippe Prado             15453730            
        Ana Luiza Lasta Kodama             14651204
        Matheus Vieira Fernandes           14615993
        Renan Sawaya Sacamoto Calusa       13672280
        Sandy da Costa Dutra               12544570
'''
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, RadioButtons
import pandas as pd
import sys

# Carregamento dos Dados (CSV)
try:
    df = pd.read_csv('dados_item3_simulacao.csv')
    df_ramo1 = df[df['ramo'] == 'Ramo 1'].reset_index(drop=True)
    df_ramo2 = df[df['ramo'] == 'Ramo 2'].reset_index(drop=True)
except FileNotFoundError:
    print("Erro: Arquivo CSV não encontrado na pasta atual.")
    sys.exit()

# Parâmetros do Mecanismo
L1 = 10.0 # Base fixa l1
L2 = 13.0 # Manivela l2
L3 = 8.0  # Acopladora l3
L4 = 10.0 # Entrada l4

O2 = np.array([0.0, 0.0])
O4 = np.array([L1, 0.0])

# Configuração da Interface Gráfica
fig, ax = plt.subplots(figsize=(10, 6))
plt.subplots_adjust(left=0.1, bottom=0.35)

ax.set_aspect('equal')
ax.set_xlim(-15, 25)
ax.set_ylim(-15, 15)
ax.set_title("Simulador Guiado por CSV (Topologia Fixa)")
ax.grid(True, linestyle='--', alpha=0.6)

# Trajetórias radiais
circulo_l2 = plt.Circle(O2, L2, fill=False, linestyle='--', color='gray', alpha=0.5, label='Trajetória de A')
circulo_l4 = plt.Circle(O4, L4, fill=False, linestyle='--', color='gray', alpha=0.5, label='Trajetória de B')
ax.add_patch(circulo_l2)
ax.add_patch(circulo_l4)

# Elementos gráficos do mecanismo
linha_base, = ax.plot([O2[0], O4[0]], [O2[1], O4[1]], 'k-', lw=4, label='Base (l1)')
linha_l2, = ax.plot([], [], 'r-', lw=3, label='Manivela l2 (alpha)')
linha_l3, = ax.plot([], [], 'g-', lw=3, label='Acopladora l3')
linha_l4, = ax.plot([], [], 'b-', lw=3, label='Entrada l4 (beta)')
pontos_juntas, = ax.plot([], [], 'ko', markersize=8)

texto_alerta = ax.text(5, 12, '', fontsize=12, color='red', weight='bold', ha='center')
ax.legend(loc='upper right')

# Função de Atualização (Leitura do CSV)
def update(val):
    idx = int(slider_idx.val)
    
    if radio_ramo.value_selected == 'Ramo 1 (Aberto)':
        data_df = df_ramo1
    else:
        data_df = df_ramo2
        
    # Proteção de índice caso os dataframes tenham tamanhos diferentes
    if idx >= len(data_df):
        idx = len(data_df) - 1
        
    row = data_df.iloc[idx]
    beta_graus = row['beta_graus']
    alpha_graus = row['x_graus']
    
    slider_idx.valtext.set_text(f'Linha do CSV: {idx} ($\\beta \\approx {beta_graus:.1f}^\\circ$) ($\\alpha \\approx {alpha_graus:.1f}^\\circ$)')
    
    beta_rad = np.radians(beta_graus)
    Bx = O4[0] + L4 * np.cos(beta_rad)
    By = O4[1] + L4 * np.sin(beta_rad)
    
    if pd.isna(alpha_graus):
        # ZONA MORTA
        texto_alerta.set_text(f'Zona Morta em $\\beta = {beta_graus:.1f}^\\circ$')
        
        theta_apontamento = np.arctan2(By - O2[1], Bx - O2[0])
        Ax = O2[0] + L2 * np.cos(theta_apontamento)
        Ay = O2[1] + L2 * np.sin(theta_apontamento)
        
        linha_l2.set_data([O2[0], Ax], [O2[1], Ay])
        linha_l4.set_data([O4[0], Bx], [O4[1], By])
        linha_l3.set_data([], [])
        
        pontos_juntas.set_data([O2[0], Ax, Bx, O4[0]], [O2[1], Ay, By, O4[1]])
    else:
        # GEOMETRIA VÁLIDA
        texto_alerta.set_text('')
        alpha_rad = np.radians(alpha_graus)
        
        Ax = O2[0] + L2 * np.cos(alpha_rad)
        Ay = O2[1] + L2 * np.sin(alpha_rad)
        
        linha_l2.set_data([O2[0], Ax], [O2[1], Ay])
        linha_l3.set_data([Ax, Bx], [Ay, By])
        linha_l4.set_data([O4[0], Bx], [O4[1], By])
        
        pontos_juntas.set_data([O2[0], Ax, Bx, O4[0]], [O2[1], Ay, By, O4[1]])
    
    fig.canvas.draw_idle()

# Controles (Widgets)
ax_slider = plt.axes([0.15, 0.15, 0.65, 0.03])
max_idx = len(df_ramo1) - 1
slider_idx = Slider(ax=ax_slider, label='Avanço', valmin=0, valmax=max_idx, valinit=0, valstep=1)

ax_radio = plt.axes([0.15, 0.02, 0.3, 0.1])
radio_ramo = RadioButtons(ax_radio, ('Ramo 1 (Aberto)', 'Ramo 2 (Cruzado)'))

slider_idx.on_changed(update)
radio_ramo.on_clicked(update)

update(None)
plt.show()
