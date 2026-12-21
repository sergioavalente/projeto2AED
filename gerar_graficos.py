import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Ler os dados reais do CSV
df = pd.read_csv('benchmark_results.csv')

# 1. grafico_escalabilidade.png
mds = df[df['Topology'] == 'ER_Scaling'].sort_values('V')
mwds = df[df['Topology'] == 'ER_Scaling_W'].sort_values('V')

plt.figure(figsize=(8, 5))
plt.plot(mds['V'], mds['TimeMS'], marker='o', linewidth=2, color='#1f77b4', label='MDS (Cardinalidade Mínima)')
plt.plot(mwds['V'], mwds['TimeMS'], marker='s', linewidth=2, color='#ff7f0e', label='MWDS (Peso Mínimo)')
plt.yscale('log')
plt.xlabel('Número de Vértices (V)')
plt.ylabel('Tempo de Execução (ms) — escala logarítmica')
plt.title('Escalabilidade Temporal: MDS vs. MWDS (Erdős–Rényi, p = 0.25)')
plt.xticks(mds['V'])
plt.grid(True, which='both', linestyle='--', alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig('grafico_escalabilidade.png', dpi=300)
plt.close()

# 2. grafico_densidade.png
dens = df[df['Topology'] == 'ER_Density'].sort_values('EdgeProb')

fig, ax1 = plt.subplots(figsize=(8, 5))
color1 = '#1f77b4'
ax1.set_xlabel('Probabilidade de Aresta (p)')
ax1.set_ylabel('Tempo de Execução (ms)', color=color1)
l1 = ax1.plot(dens['EdgeProb'], dens['TimeMS'], marker='o', linewidth=2, color=color1, label='Tempo MDS (ms)')
ax1.tick_params(axis='y', labelcolor=color1)
ax1.set_xticks(dens['EdgeProb'])
ax1.grid(True, linestyle='--', alpha=0.5)

ax2 = ax1.twinx()
color2 = '#d62728'
ax2.set_ylabel('Cardinalidade Ótima |D|', color=color2)
l2 = ax2.plot(dens['EdgeProb'], dens['OptSize'], marker='s', linewidth=2, linestyle='--', color=color2, label='Cardinalidade Ótima |D|')
ax2.tick_params(axis='y', labelcolor=color2)

lines = l1 + l2
labels = [l.get_label() for l in lines]
ax1.legend(lines, labels, loc='center right')
plt.title('Impacto da Densidade de Arestas no Tempo e Cardinalidade (V = 14)')
fig.tight_layout()
plt.savefig('grafico_densidade.png', dpi=300)
plt.close()

# 3. grafico_topologias.png
topos_order = ['Star', 'Cycle', 'Path', 'Complete', 'Grid_3x4']
topo = df[df['Topology'].isin(topos_order)].copy()
topo['order'] = topo['Topology'].apply(lambda x: topos_order.index(x))
topo = topo.sort_values('order')

x = np.arange(len(topo))
width = 0.35

fig, ax1 = plt.subplots(figsize=(8, 5))
color_t = '#1f77b4'
color_d = '#2ca02c'

bars1 = ax1.bar(x - width/2, topo['TimeMS'], width, color=color_t, label='Tempo (ms)')
ax1.set_ylabel('Tempo de Execução (ms)', color=color_t)
ax1.tick_params(axis='y', labelcolor=color_t)
ax1.set_xticks(x)
ax1.set_xticklabels(topo['Topology'])
ax1.grid(True, axis='y', linestyle='--', alpha=0.5)

ax2 = ax1.twinx()
bars2 = ax2.bar(x + width/2, topo['OptSize'], width, color=color_d, label='Cardinalidade Ótima |D|')
ax2.set_ylabel('Cardinalidade Ótima |D|', color=color_d)
ax2.tick_params(axis='y', labelcolor=color_d)
ax2.set_ylim(0, max(topo['OptSize']) + 1.5)

for b in bars1:
    h = b.get_height()
    ax1.text(b.get_x() + b.get_width()/2, h + 0.02, f'{h:.2f}', ha='center', va='bottom', fontsize=8, color=color_t)
for b in bars2:
    h = b.get_height()
    ax2.text(b.get_x() + b.get_width()/2, h + 0.08, f'{int(h)}', ha='center', va='bottom', fontsize=8, color=color_d)

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left')

plt.title('Cardinalidade Ótima e Tempo de Execução por Topologia (V = 12)')
fig.tight_layout()
plt.savefig('grafico_topologias.png', dpi=300)
plt.close()

print("Gráficos atualizados com sucesso!")