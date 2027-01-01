import numpy as np
import matplotlib.pyplot as plt
from general import parameters as param

""" Plotting of SMEAGOL output _TRC.agr by filename"""

plotting_colors = ['r', 'g', 'b', 'm', 'grey', 'orange', 'y']
plotting_colors_2 = ['b', 'orange', 'm', 'grey',  'g', 'r']
n = 1

# Plot Au wire solvated
# xlim = [-2, 3]
xlim = [-5, 4]
# ylim = [0.0, 2.2]
ylim = [-0.1, 3]
ylim_log = [0.008, 1.2]
ylim_dos = [0, 300]
labels = ['0 fs dummy water', '50 fs dummy water', '100 fs dummy water', '150 fs dummy water', '200 fs dummy water']
fermi = np.zeros(len(labels))
folder = [
    '/Volumes/ELEMENTS/Storage/Postdoc/Data/Work/Postdoc/Work/calculations/transport/2023/au-wire-ismael/jad/calculations/single-points/snapshots/restart-auto-long_au-frozen/md_dft_long_LINEAR_P_dummy/jobs/step-2301/V-0/output',
    '/Volumes/ELEMENTS/Storage/Postdoc/Data/Work/Postdoc/Work/calculations/transport/2023/au-wire-ismael/jad/calculations/single-points/snapshots/restart-auto-long_au-frozen/md_dft_long_LINEAR_P_dummy/jobs/step-2301_test/V-0/output',
    '/Volumes/ELEMENTS/Storage/Postdoc/Data/Work/Postdoc/Work/calculations/transport/2023/au-wire-ismael/jad/calculations/single-points/snapshots/restart-auto-long_au-frozen/md_dft_long_LINEAR_P_dummy/jobs/step-2301_transm-2000/V-0/output',
]
plotting_colors = ['r', 'g', 'k', 'm', 'grey', 'orange', 'y']
folder_cp2k_negf = []
fermi_cp2k_negf = 0
plot_lengend = True

file_1 = []
file_2 = []
file_3 = []
file_4 = []
file_5 = []
for i in range(len(folder)):
    file_1.append(np.genfromtxt('{}/G0-S0.out'.format(folder[i]), skip_header=2, skip_footer=3) * n)
    file_2.append(np.genfromtxt('{}/G1-S0.out'.format(folder[i]), skip_header=2, skip_footer=3) * n)
    file_3.append(np.genfromtxt('{}/G1-S2.out'.format(folder[i]), skip_header=2, skip_footer=3) * n)
    file_4.append(np.genfromtxt('{}/G2-S0.out'.format(folder[i]), skip_header=2, skip_footer=3) * n)
    file_5.append(np.genfromtxt('{}/G3-S0.out'.format(folder[i]), skip_header=2, skip_footer=1) * n)
print('number of SMEAGOL files', len(folder))

file_1_negf = []
file_4_negf = []
for i in range(len(folder_cp2k_negf)):
    file_1_negf.append(np.genfromtxt('{}/G0-S0.out'.format(folder_cp2k_negf[i]), skip_header=2, skip_footer=3) * n)
    file_4_negf.append(np.genfromtxt('{}/G2-S0.out'.format(folder_cp2k_negf[i]), skip_header=2, skip_footer=3) * n)
print('number of CP2K-NEGF files', len(folder_cp2k_negf))

# Transmission
fig_plot_1, ax_plot_1 = plt.subplots()
for i in range(len(folder_cp2k_negf)):
    ax_plot_1.plot((file_1_negf[i][:, 0] - fermi_cp2k_negf[i]) * param.hartree_to_ev, file_1_negf[i][:, 1], color=plotting_colors_2[i], label=labels_cp2k_negf[i])
for i in range(len(folder)):
    ax_plot_1.plot(file_1[i][:, 0] - fermi[i], file_1[i][:, 1], color=plotting_colors[i], label=labels[i])
ax_plot_1.set_xlim([xlim[0], xlim[1]])
ax_plot_1.set_ylim([ylim[0], ylim[1]])
ax_plot_1.legend(frameon=False)
ax_plot_1.set_xlabel(r'E-E$_{\mathrm{F}}$ (eV)')
ax_plot_1.set_ylabel('Transmission')
fig_plot_1.tight_layout()
for i in range(len(folder_cp2k_negf)):
    fig_plot_1.savefig('{}/compare-transmission.png'.format(folder_cp2k_negf[i]), dpi=param.save_dpi)
for i in range(len(folder)):
    fig_plot_1.savefig('{}/compare-transmission.png'.format(folder[i]), dpi=param.save_dpi)

# Transmission log
fig_plot_1_2, ax_plot_1_2 = plt.subplots()
for i in range(len(folder)):
    ax_plot_1_2.plot(file_1[i][:, 0]+fermi[i], file_1[i][:, 1], color=plotting_colors[i], label=labels[i])
ax_plot_1_2.set_xlim([xlim[0], xlim[1]])
ax_plot_1_2.set_ylim([ylim_log[0], ylim_log[1]])
ax_plot_1_2.set_yscale('log')
ax_plot_1_2.set_xlabel(r'E-E$_{\mathrm{F}}$ (eV)')
ax_plot_1_2.set_ylabel('Transmission')
ax_plot_1_2.legend(frameon=False)
fig_plot_1_2.tight_layout()
for i in range(len(folder)):
    fig_plot_1_2.savefig('{}/compare-transmission_log.png'.format(folder[i]), dpi=param.save_dpi)

# Plot transmission and transmission log
# rows, cols = 2, 1
# fig1_3, ax1_3 = plt.subplots(rows, cols, sharex='col', sharey='row', figsize=(6, 8))
# for i in range(len(folder)):
#     ax1_3[0].plot(file_1[i][:, 0]+fermi[i], file_1[i][:, 1], color=plotting_colors[i], label=labels[i])
# ax1_3[0].set_xlim([xlim[0], xlim[1]])
# ax1_3[0].set_ylim([ylim[0], ylim[1]])
# ax1_3[0].legend(frameon=False)
# ax1_3[0].set_ylabel('Transmission')
# for i in range(len(folder)):
#     ax1_3[1].plot(file_1[i][:, 0]+fermi[i], file_1[i][:, 1], color=plotting_colors[i], label=labels[i])
# ax1_3[1].set_xlim([xlim[0], xlim[1]])
# ax1_3[1].set_ylim([ylim_log[0], ylim_log[1]])
# ax1_3[1].legend(frameon=False)
# ax1_3[1].set_yscale('log')
# ax1_3[1].set_xlabel(r'E-E$_{\mathrm{F}}$ (eV)')
# ax1_3[1].set_ylabel('Log transmission')
# fig1_3.tight_layout()
# for i in range(len(folder)):
#     fig1_3.savefig('{}/compare_transmission_log_all.png'.format(folder[i]), dpi=param.save_dpi)

# Plot EM DOS
fig_plot_2, ax_plot_2 = plt.subplots()
for i in range(len(folder_cp2k_negf)):
    ax_plot_2.plot((file_4_negf[i][:, 0] - fermi_cp2k_negf[i]) * param.hartree_to_ev, file_4_negf[i][:, 1] / dos_norm_cp2k_negf, color=plotting_colors_2[i], label=labels_cp2k_negf[i])
for i in range(len(folder)):
    ax_plot_2.plot(file_4[i][:, 0] + fermi[i], file_4[i][:, 1], color=plotting_colors[i], label=labels[i])
ax_plot_2.set_xlim([xlim[0], xlim[1]])
ax_plot_2.set_ylim([ylim_dos[0], ylim_dos[1]])
ax_plot_2.legend(frameon=False)
ax_plot_2.set_xlabel(r'E-E$_{\mathrm{F}}$ (eV)')
# ax_plot_2.set_ylabel('Density of states (a.u.)')
ax_plot_2.set_ylabel(r'Density of states (atom$^{-1}$ eV$^{-1}$)')
fig_plot_2.tight_layout()
# fig_trans_dos.subplots_adjust(hspace=0)
for i in range(len(folder_cp2k_negf)):
    fig_plot_2.savefig('{}/compare-em_dos.png'.format(folder_cp2k_negf[i]), dpi=param.save_dpi)
for i in range(len(folder)):
    fig_plot_2.savefig('{}/compare-em_dos.png'.format(folder[i]), dpi=param.save_dpi)
    
# Plot transmission and EM DOS
rows, cols = 2, 1
fig_trans_dos, ax_trans_dos = plt.subplots(rows, cols, sharex='col', sharey='row', figsize=(5, 8))
for i in range(len(folder_cp2k_negf)):
    ax_trans_dos[0].plot((file_1_negf[i][:, 0] - fermi_cp2k_negf[i]) * param.hartree_to_ev, file_1_negf[i][:, 1], color=plotting_colors_2[i], label=labels_cp2k_negf[i])
for i in range(len(folder)):
    ax_trans_dos[0].plot(file_1[i][:, 0]+fermi[i], file_1[i][:, 1], color=plotting_colors[i], label=labels[i])
ax_trans_dos[0].set_xlim([xlim[0], xlim[1]])
# ax_trans_dos[0].set_ylim([ylim[0], ylim[1]])
ax_trans_dos[0].set_ylabel('Transmission')
if plot_lengend: ax_trans_dos[0].legend(frameon=False)
for i in range(len(folder_cp2k_negf)):
    ax_trans_dos[1].plot((file_4_negf[i][:, 0] - fermi_cp2k_negf[i]) * param.hartree_to_ev, file_4_negf[i][:, 1] / dos_norm_cp2k_negf, color=plotting_colors_2[i], label=labels_cp2k_negf[i])
for i in range(len(folder)):
    ax_trans_dos[1].plot(file_4[i][:, 0] + fermi[i], file_4[i][:, 1], color=plotting_colors[i], label=labels[i])
ax_trans_dos[1].set_xlim([xlim[0], xlim[1]])
# ax_trans_dos[1].set_ylim([ylim_dos[0], ylim_dos[1]])
if plot_lengend: ax_trans_dos[1].legend(frameon=False)
ax_trans_dos[1].set_xlabel(r'E-E$_{\mathrm{F}}$ (eV)')
# ax_trans_dos[1].set_ylabel('Density of states (a.u.)')
ax_trans_dos[1].set_ylabel(r'Density of states (atom$^{-1}$ eV$^{-1}$)')
fig_trans_dos.tight_layout()
# fig_trans_dos.subplots_adjust(hspace=0)
for i in range(len(folder_cp2k_negf)):
    fig_trans_dos.savefig('{}/compare-transmission.png'.format(folder_cp2k_negf[i]), dpi=param.save_dpi)
for i in range(len(folder)):
    fig_trans_dos.savefig('{}/compare-transmission_emdos.png'.format(folder[i]), dpi=param.save_dpi)

# Plot all
rows, cols = 2, 2
fig_plot_all, ax_plot_all = plt.subplots(rows, cols, figsize=(10, 8))
# fig_plot_all, ax_plot_all = plt.subplots(rows, cols, sharex='col', sharey='row', figsize=(10, 8))
for i in range(len(folder)):
    ax_plot_all[0, 0].plot(file_1[i][:, 0]+fermi[i], file_1[i][:, 1], color=plotting_colors[i], label=labels[i])
ax_plot_all[0, 0].set_xlim([xlim[0], xlim[1]])
ax_plot_all[0, 0].set_ylim([ylim[0], ylim[1]])
ax_plot_all[0, 0].legend(frameon=False)
# ax_plot_all[0, 0].set_xlabel(r'E-E$_{\mathrm{F}}$ (eV)')
ax_plot_all[0, 0].set_ylabel('Transmission')
for i in range(len(folder)):
    ax_plot_all[0, 1].plot(file_2[i][:, 0]+fermi[i], file_2[i][:, 1], color=plotting_colors[i], label=labels[i])
ax_plot_all[0, 1].set_xlim([xlim[0], xlim[1]])
ax_plot_all[0, 1].legend(frameon=False)
# ax_plot_all[0, 1].set_xlabel(r'E-E$_{\mathrm{F}}$ (eV)')
ax_plot_all[0, 1].set_ylabel('Number of channels')
for i in range(len(folder)):
    ax_plot_all[1, 0].plot(file_4[i][:, 0]+fermi[i], file_4[i][:, 1], color=plotting_colors[i], label=labels[i])
ax_plot_all[1, 0].set_xlim([xlim[0], xlim[1]])
ax_plot_all[1, 0].legend(frameon=False)
ax_plot_all[1, 0].set_xlabel(r'E-E$_{\mathrm{F}}$ (eV)')
ax_plot_all[1, 0].set_ylabel('EM DOS')
# for i in range(len(folder)):
#     ax_plot_all[1, 1].plot(file_5[i][:, 0]+fermi[i], file_5[i][:, 1], color=plotting_colors[i], label=labels[i])
# ax_plot_all[1, 1].set_xlim([xlim[0], xlim[1]])
# ax_plot_all[1, 1].legend(frameon=False)
# ax_plot_all[1, 1].set_xlabel(r'E-E$_{\mathrm{F}}$ (eV)')
# ax_plot_all[1, 1].set_ylabel('Leads DOS')
fig_plot_all.tight_layout()
# fig_plot_all.subplots_adjust(hspace=0)
for i in range(len(folder)):
    fig_plot_all.savefig('{}/compare-plot_all.png'.format(folder[i]), dpi=param.save_dpi)

if __name__ == "__main__":
    print('Finished.')
    plt.show()
