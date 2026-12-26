from pathlib import Path
import tkinter as tk
from tkinter import ttk
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
BASE=Path(__file__).resolve().parent
def load_data():
    return pd.read_csv(BASE/'Cleaned_Data.csv',parse_dates=['date'])
def main():
    d=load_data(); root=tk.Tk(); root.title('Environmental Air Quality Analytics'); root.geometry('1000x700')
    city=tk.StringVar(value='Beijing'); view=tk.StringVar(value='Monthly trend')
    ttk.Label(root,text='Environmental Air Quality Analytics',font=('Arial',20)).pack(pady=10)
    bar=ttk.Frame(root); bar.pack(); ttk.Combobox(bar,textvariable=city,values=sorted(d.city.unique()),state='readonly').pack(side='left'); ttk.Combobox(bar,textvariable=view,values=['Monthly trend','Weather correlation','Distribution','Weekend comparison','PCA'],state='readonly').pack(side='left')
    label=ttk.Label(root); label.pack(pady=8); fig=Figure(figsize=(9,5)); canvas=FigureCanvasTkAgg(fig,master=root); canvas.get_tk_widget().pack(fill='both',expand=True)
    def draw(*args):
        g=d[d.city==city.get()]; s=g.PM_observed.dropna(); label.config(text=f'{city.get()} | Observed mean: {s.mean():.2f} µg/m³ | Observations: {len(s):,}')
        fig.clear(); ax=fig.add_subplot(111); v=view.get()
        if v=='Monthly trend': g.set_index('date').PM_observed.resample('MS').mean().plot(ax=ax); ax.set_ylabel('PM2.5 (µg/m³)')
        elif v=='Weather correlation': g[['PM_observed','TEMP','DEWP','HUMI','PRES','Iws','precipitation']].corr().PM_observed.drop('PM_observed').plot.bar(ax=ax); ax.set_ylabel('Pearson r')
        elif v=='Distribution': ax.hist(s,bins=50); ax.set_xlabel('PM2.5 (µg/m³)')
        elif v=='Weekend comparison':
            t=pd.read_csv(BASE/'results/tests.csv').set_index('city').loc[city.get()]; ax.bar(['Workday','Weekend'],[t.work_mean,t.weekend_mean]); ax.set_title(f'Adjusted p = {t.adjusted_p:.3f}')
        else:
            q=pd.read_csv(BASE/'results/pca_scores.csv');
            for name,h in q.groupby('city'): ax.scatter(h.PC1,h.PC2,label=name,alpha=.85 if name==city.get() else .25)
            ax.legend(); ax.set_xlabel('PC1'); ax.set_ylabel('PC2')
        fig.tight_layout(); canvas.draw()
    city.trace_add('write',draw); view.trace_add('write',draw); draw(); root.mainloop()
if __name__=='__main__': main()
