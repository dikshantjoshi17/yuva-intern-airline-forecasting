# %% 01 Fundamentals
import pandas as pd
import numpy as np
import sqlite3

def change(new, old):
    if old <= 0:
        raise ValueError("Expected a positive base")
    return 100 * (new / old - 1)

sample = [112, 118, 132]
print(np.mean(sample), np.median(sample), np.std(sample, ddof=1), change(118,112))
assert round(change(118,112),2) == 5.36

# %% 02 Data lab
raw = pd.read_csv("raw.csv")
dates = pd.date_range("1949-01", periods=144, freq="MS")
print(raw.dtypes, raw.isna().sum(), raw.duplicated().sum())
assert len(raw)==144 and not raw.isna().any().any()
assert np.allclose(raw.time, dates.year+(dates.month-1)/12, rtol=0, atol=1e-7)
assert raw.time.is_unique
s = pd.Series(pd.to_numeric(raw.value).to_numpy(), index=dates, name="thousands")
assert (s>0).all()
df = s.to_frame().assign(year=dates.year, month=dates.month)
annual = df.groupby("year").thousands.sum()
first=s.loc["1949"]
print(annual, first.idxmax(),first[first==first.max()])
df.to_csv("clean.csv", index_label="date")

# %% 03 Exploration
q1,q3 = s.quantile([.25,.75])
flags = s[abs(s-(q1+q3)/2)>2*(q3-q1)]
print(s.describe(), flags, s.autocorr(12), s.diff(12).describe())
print(df.groupby("month").thousands.mean().round(1))

# %% 04 SQL reconciliation
with sqlite3.connect(":memory:") as db:
    df.to_sql("traffic",db,index=False)
    check=pd.read_sql_query("SELECT year, SUM(thousands) AS total, COUNT(*) AS n FROM traffic GROUP BY year ORDER BY year", db, index_col="year")
print(check)
assert check.total.equals(annual.rename("total")) and check.n.eq(12).all()
check.to_csv("audit.csv")

# %% 05 Planning
last = s.loc["1960"]
print(change(annual[1960],annual[1959]), last.mean(), last.nlargest(3),last.nsmallest(3),last.nlargest(3).sum()/last.sum())
print(df.groupby("year").thousands.agg(["min","max"]))

# %% 06 Forecast evaluation
def forecast(year):
    train = annual[annual.index<year]
    factor = (train.iloc[-1]/train.iloc[-4])**(1/3)
    base = s.loc[str(year-1)].to_numpy()
    test = s.loc[str(year)]
    return pd.DataFrame(dict(actual=test, repeat=base, adjusted=base*factor))

def scores(f):
    errors=f[["repeat","adjusted"]].sub(f.actual,axis=0)
    return pd.DataFrame(dict(MAE=errors.abs().mean(), RMSE=np.sqrt((errors**2).mean()), bias=errors.mean(), MAPE=100*errors.abs().div(f.actual,axis=0).mean()))
for year in range(1956,1961):
    f=forecast(year)
    print(year,scores(f).round(2))
f["error"]=f.adjusted-f.actual
print(f.round(1),f.sum())
f.to_csv("forecast.csv")

# %% Charts
import matplotlib.pyplot as plt
plt.rcParams.update({"axes.spines.top":False,"axes.spines.right":False,"axes.spines.left":False,"font.size":11,"text.color":"#16324a","axes.prop_cycle":plt.cycler(color=["#007c78","#cd5727","#384e74"])})
for i,frame in enumerate([s.loc["1949"],s,annual,last,f[["actual","adjusted","repeat"]],f.error]):
    fig,ax=plt.subplots(figsize=(9,3.25),layout="constrained")
    if len(frame)==12:
        frame=frame.copy()
        frame.index=frame.index.strftime("%b") if i!=2 else frame.index
    frame.plot(ax=ax,kind="bar" if i in (0,2,3,5) else "line",rot=0,lw=2)
    ax.set_xlabel("")
    ax.set_ylabel("Passengers (thousands)" if i!=5 else "Forecast minus actual (000s)")
    ax.grid(axis="y",alpha=.25)
    ax.set_axisbelow(True)
    fig.savefig(f"chart{i}.png",dpi=160)
    plt.close(fig)
