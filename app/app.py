#ThreatMatrix AI - one-page Streamlit app.

import io
import sys
import importlib.util
import traceback
from pathlib import Path

import streamlit as st

# -------- JOBLIB DIAGNOSTIC --------
st.write("### ThreatMatrix AI - Environment Diagnostic")

st.write("Python version:", sys.version)
st.write("Python executable:", sys.executable)

try:
    spec = importlib.util.find_spec("joblib")

    if spec is None:
        st.error("JOBLIB NOT FOUND: Python cannot locate joblib.")
        st.write("Python paths:", sys.path)
        st.stop()

    st.success("JOBLIB FOUND!")
    st.write("Joblib location:", spec.origin)

    import joblib

    st.success("JOBLIB IMPORTED SUCCESSFULLY!")
    st.write("Joblib version:", joblib.__version__)

except Exception:
    st.error("JOBLIB IMPORT FAILED!")
    st.code(traceback.format_exc())
    st.stop()

# -------- OTHER IMPORTS --------
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from sklearn.metrics import accuracy_score, f1_score


st.set_page_config(page_title="ThreatMatrix AI", page_icon="🛡️", layout="wide", initial_sidebar_state="collapsed")
LEVELS = ["Low", "Medium", "High"]
LEVEL_COLOR = {"Low": "#6a9a5b", "Medium": "#d9a13b", "High": "#a8293a"}

st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&family=Dancing+Script:wght@600;700&display=swap');
html, body, [class*="st-"] { font-family:'DM Sans',sans-serif; }
/* keep Streamlit's own icon font, otherwise icons show up as words such as 'upload' */
[data-testid="stIconMaterial"], [data-testid="stIconMaterial"] * { font-family:'Material Symbols Rounded' !important; }
[data-testid="stFileUploader"] button { border-radius:10px; border:1px solid #e3c8b0; background:#fff; color:#5a3020; font-weight:600; }
.stApp { background: radial-gradient(700px 420px at 100% 0%,#f6dcc4aa,transparent 65%), radial-gradient(600px 400px at 0% 100%,#f0d5bd88,transparent 65%), linear-gradient(160deg,#fbf3ec,#f3e3d6); }
[data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"], footer, #MainMenu, .stAppDeployButton { display:none !important; }
header[data-testid="stHeader"] { background:transparent; }
.block-container { max-width:1320px; padding-top:.6rem; padding-bottom:2rem; }
h1,h2,h3 { font-family:'Playfair Display',serif !important; color:#3a2418; }
.nav { display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px; padding:14px 22px; border-radius:18px;
  background:radial-gradient(400px 120px at 0% 0%,#b8794a55,transparent 70%),linear-gradient(110deg,#4a2c1d,#2b1810); box-shadow:0 14px 30px rgba(58,32,22,.28); }
.brand { display:flex; align-items:center; gap:12px; } .brand-mark { width:40px; height:40px; border-radius:12px; display:grid; place-items:center; background:linear-gradient(135deg,#c88b58,#8c5232); }
.brand b { font-family:'Playfair Display',serif; font-size:20px; color:#fff; display:block; line-height:1.1; } .brand small { color:#cdb29d; font-size:12px; }
.pill { padding:7px 14px; border-radius:999px; background:#e4eedd; color:#3f6a3a; font-size:12.5px; font-weight:700; }
.hero { display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:14px; margin:26px 0 20px; }
.hero h2 { margin:0; font-size:34px; font-weight:500; line-height:1.15; } .script { font-family:'Dancing Script',cursive; font-weight:700; font-size:44px; color:#a0643c; }
.hero p { margin:6px 0 0; color:#8a6f60; max-width:62ch; }
.chip { display:inline-block; margin:0 6px 6px 0; padding:8px 14px; border-radius:999px; background:#ffffffcc; border:1px solid #efdfd1; color:#5a3020; font-size:13px; font-weight:500; }
div[class*="st-key-card"] { background:#ffffffcc; border:1px solid #f0e2d6; border-radius:20px; padding:20px 22px; box-shadow:0 1px 2px rgba(58,36,24,.04),0 14px 32px rgba(120,72,40,.1); }
.t { margin:0 0 4px; font-size:15.5px; font-weight:600; color:#3a2418; } .s { margin:0 0 12px; font-size:12.5px; color:#8a6f60; }
.step { display:flex; gap:14px; align-items:flex-start; } .step i { flex-shrink:0; width:38px; height:38px; border-radius:12px; display:grid; place-items:center; font-style:normal; font-weight:700; color:#fff; background:linear-gradient(135deg,#c88b58,#8c5232); }
.step b { display:block; font-size:15px; color:#3a2418; } .step span { font-size:13px; color:#8a6f60; }
.kpi { padding:18px; border-radius:18px; background:#ffffffdd; border:1px solid #f0e2d6; border-top:4px solid var(--c); box-shadow:0 12px 28px rgba(120,72,40,.09); }
.kpi-top { display:flex; align-items:center; gap:10px; color:#8a6f60; font-size:13px; font-weight:500; }
.kpi-ic { width:36px; height:36px; border-radius:11px; display:grid; place-items:center; color:var(--c); background:#f6ece3; }
.kpi b { display:block; font-size:27px; margin:10px 0 2px; color:#3a2418; } .kpi small { color:#8a6f60; font-size:12px; }
.ok { padding:11px 16px; border-radius:12px; background:#e4eedd; color:#3f6a3a; font-size:14px; margin:14px 0 4px; }
.tbl-wrap { overflow-x:auto; } table.tbl { width:100%; border-collapse:collapse; font-size:14px; }
.tbl th { text-align:left; font-weight:600; color:#8a6f60; font-size:12.5px; padding:10px 12px; background:#f8efe7; white-space:nowrap; }
.tbl td { padding:12px; border-bottom:1px solid #eddccf; white-space:nowrap; color:#3a2418; }
.badge { display:inline-block; padding:4px 11px; border-radius:999px; font-size:12px; font-weight:600; }
.b-Low { background:#e4eedd; color:#456b3c; } .b-Medium { background:#fcf0d2; color:#8a5d00; } .b-High { background:#f6dcdc; color:#8f1f31; }
.meter { display:inline-block; width:90px; height:8px; border-radius:999px; background:#efe3d8; vertical-align:middle; overflow:hidden; } .meter div { height:100%; border-radius:999px; }
.foot { margin-top:26px; padding:22px 26px; border-radius:20px; background:#2b1810; color:#c9ad98; font-size:13px; text-align:center; }
.foot b { color:#fff; }
.stButton > button[kind="primary"], .stDownloadButton > button[kind="primary"] { background:linear-gradient(90deg,#b8794a,#8c5232); border:0; color:#fff; border-radius:10px; font-weight:600; box-shadow:0 8px 18px rgba(120,72,40,.28); }
[data-testid="stFileUploader"] section { border:2px dashed #dcbfa6; border-radius:14px; background:#fdf8f3; }
</style>""", unsafe_allow_html=True)

ICONS = {"total": "M4 19V5M4 19h16M8 15v-4M12 15V8M16 15v-6", "normal": "M5 12l4 4 10-10", "attack": "M12 3l9 16H3zM12 10v4M12 17h.01",
         "high": "M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5zM12 8v4M12 15h.01", "risk": "M12 3a9 9 0 100 18 9 9 0 000-18zM12 7v5l3 2"}

def html(s: str) -> None:
    st.markdown("".join(line.strip() for line in s.splitlines()), unsafe_allow_html=True)

def esc(s) -> str:
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def kpi(label, value, note, icon, color="#a0643c") -> str:
    return (f'<div class="kpi" style="--c:{color}"><div class="kpi-top"><span class="kpi-ic"><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{ICONS[icon]}"/></svg></span>{label}</div><b>{value}</b><small>{note}</small></div>')

def chart(fig, h=260) -> None:
    fig.update_layout(height=h, margin=dict(l=0, r=0, t=6, b=0), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", showlegend=False, font=dict(color="#8a6f60"))
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})

# ---------------- load the model saved by your training notebook ----------------
MODEL_FILE = "network_intrusion_model.joblib"

def find_model():
    here = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    for folder in (Path.cwd() / "models", here.parent / "models", Path.cwd(), here, Path("/content"), Path("/content/drive/MyDrive")):
        if (folder / MODEL_FILE).exists():
            return folder / MODEL_FILE
    return None

@st.cache_resource
def load_from_path(path: str):
    return joblib.load(path)

@st.cache_resource
def load_from_bytes(data: bytes):
    return joblib.load(io.BytesIO(data))

_here = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
SAMPLE = next((p for p in (Path.cwd() / "data" / "sample_traffic.csv", _here.parent / "data" / "sample_traffic.csv", Path.cwd() / "sample_traffic.csv", _here / "sample_traffic.csv") if p.exists()), None)  # optional demo file

model_path = find_model()
if model_path is not None:
    pkg = load_from_path(str(model_path))
elif "model_bytes" in st.session_state:                     # model was uploaded earlier in this session
    pkg = load_from_bytes(st.session_state.model_bytes)
else:                                                        # only shown until the model is loaded, then it disappears
    st.warning(f"{MODEL_FILE} was not found next to app.py, in /content or in your Google Drive. Upload it once below.")
    model_upload = st.file_uploader("Model file: network_intrusion_model.joblib", type=["joblib", "pkl"], key="model_uploader")
    if model_upload is None:
        st.stop()
    st.session_state.model_bytes = model_upload.getvalue()
    try:
        Path(MODEL_FILE).write_bytes(st.session_state.model_bytes)   # keep a copy so the app finds it next time
    except Exception:
        pass
    st.rerun()

model, imputer, le, features = pkg["model"], pkg["imputer"], pkg["label_encoder"], list(pkg["feature_names"])
classes = [str(c) for c in le.classes_]
nc = pkg["normal_class"]  # your notebook saves an index number; a class name also works
normal_idx = int(nc) if isinstance(nc, (int, np.integer)) else next((i for i, c in enumerate(classes) if c.strip().lower() == str(nc).strip().lower()), 0)
normal_label = classes[normal_idx]
algo = pkg.get("best_model_name") or type(model).__name__

def analyze(data: pd.DataFrame) -> dict:
    data = data.copy()
    data.columns = data.columns.astype(str).str.strip().str.replace(r"\s+", " ", regex=True)  # same cleaning as training
    data = data.loc[:, ~data.columns.duplicated()]
    missing = [f for f in features if f not in data.columns]
    if missing:
        raise ValueError(f"{len(missing)} model features are missing from this CSV, for example: {', '.join(missing[:6])}")
    X = data[features].apply(pd.to_numeric, errors="coerce").replace([np.inf, -np.inf], np.nan)
    X = imputer.transform(X)
    proba = model.predict_proba(X)
    mc = np.asarray(getattr(model, "classes_", np.arange(proba.shape[1])))
    labels = np.array(classes)[mc[proba.argmax(axis=1)].astype(int)]
    risk = (1 - proba[:, int(np.where(mc == normal_idx)[0][0])]) * 100       # total probability of every attack class
    level = np.select([risk < 30, risk < 70], LEVELS[:2], LEVELS[2])          # same thresholds as your notebook
    res = pd.DataFrame({"#": np.arange(1, len(data) + 1)})
    for c in ("Destination Port", "Protocol"):
        if c in data.columns:
            res[c] = data[c].to_numpy()
    res["Predicted Attack"], res["Risk Score (%)"], res["Risk Level"] = labels, risk.round(2), level
    out = dict(res=res, attacks=int((labels != normal_label).sum()), avg=float(risk.mean()), accuracy=None, csv=res.to_csv(index=False).encode("utf-8"))
    if "Label" in data.columns:
        y = data["Label"].astype(str).str.strip().to_numpy()
        ok = np.isin(y, classes)
        if ok.any():
            out.update(accuracy=accuracy_score(y[ok], labels[ok]), n_labeled=int(ok.sum()),
                       f1=f1_score(y[ok], labels[ok], average="macro", labels=sorted(set(y[ok])), zero_division=0))
    return out

# ---------------- page ----------------
html(f"""<div class="nav"><div class="brand"><div class="brand-mark"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2"><path d="M12 2l8 3v6c0 5-3.5 9-8 11-4.5-2-8-6-8-11V5z"/></svg></div>
  <div><b>ThreatMatrix AI</b><small>Network Security Platform</small></div></div><span class="pill">● MODEL READY</span></div>
  <div class="hero"><div><h2>Welcome to <span class="script">ThreatMatrix AI</span></h2><p>Upload network traffic and find cyber attacks with machine learning. Every record gets a 0 to 100 risk score.</p></div>
  <div><span class="chip">Algorithm: {esc(algo)}</span><span class="chip">{len(features)} input features</span><span class="chip">{len(classes)} traffic classes</span></div></div>""")

with st.container(key="card_upload"):
    html('<p class="t">Upload network traffic</p><p class="s">A CIC-IDS2017 style CSV. Include the Label column to also see accuracy and macro-F1.</p>')
    up = st.file_uploader("CSV file", type=["csv"], label_visibility="collapsed")
    c1, c2 = st.columns([1, 3])
    limit = c2.number_input("Maximum rows to analyze (0 = all rows)", min_value=0, value=50000, step=10000)
    c1.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
    go_upload = c1.button("Analyze traffic", type="primary", disabled=up is None, width="stretch")
    go_sample = SAMPLE is not None and c1.button("Use sample data", width="stretch", help="Try the app with the small sample file included in the project")
    if go_upload or go_sample:
        try:
            with st.spinner("Analyzing traffic…"):
                st.session_state.A = analyze(pd.read_csv(SAMPLE if go_sample else up, nrows=int(limit) or None, low_memory=False, encoding_errors="replace"))
                st.session_state.name = SAMPLE.name if go_sample else up.name
            st.toast("Analysis complete", icon="✅")
        except Exception as e:
            st.session_state.pop("A", None)
            st.error(f"Analysis error: {e}")

A = st.session_state.get("A")
if A is None:
    st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
    cols = st.columns(3, gap="medium")
    for col, (n, t, d) in zip(cols, [("1", "Upload a CSV", "Drop a network traffic file into the box above."), ("2", "Analyze", "The model classifies every record and scores its risk."),
                                     ("3", "Review", "See attack types, risk levels and the highest-risk detections.")]):
        with col, st.container(key=f"card_step{n}"):
            html(f'<div class="step"><i>{n}</i><div><b>{t}</b><span>{d}</span></div></div>')
    st.stop()

res = A["res"]
total, attacks = len(res), A["attacks"]
avg_level = "High" if A["avg"] >= 70 else "Medium" if A["avg"] >= 30 else "Low"
st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
cols = st.columns(5, gap="medium")
for col, args in zip(cols, [("Records analyzed", f"{total:,}", esc(st.session_state.name), "total", "#a0643c"), ("Normal traffic", f"{total - attacks:,}", f"{(total - attacks) / total * 100:.1f}% of records", "normal", "#6a9a5b"),
                            ("Detected attacks", f"{attacks:,}", f"{attacks / total * 100:.1f}% of records", "attack", "#cf6a2e"), ("High-risk records", f"{(res['Risk Level'] == 'High').sum():,}", "Risk score 70% or more", "high", "#a8293a"),
                            ("Average risk", f"{A['avg']:.2f}%", f"{avg_level} overall", "risk", LEVEL_COLOR[avg_level])]):
    col.markdown(kpi(*args), unsafe_allow_html=True)
if A["accuracy"] is not None:
    html(f'<div class="ok">On the {A["n_labeled"]:,} rows with known labels: <b>accuracy {A["accuracy"] * 100:.2f}%</b> · <b>macro-F1 {A["f1"]:.3f}</b></div>')

st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
g1, g2, g3 = st.columns([1, 1.5, 1], gap="medium")
with g1, st.container(key="card_gauge"):
    html('<p class="t">Overall risk score</p><p class="s">Average attack probability</p>')
    chart(go.Figure(go.Indicator(mode="gauge+number", value=round(A["avg"], 1), number=dict(suffix="%", font=dict(size=38, color="#3a2418")), gauge=dict(
        axis=dict(range=[0, 100], tickcolor="#dcc7b6"), bar=dict(color=LEVEL_COLOR[avg_level], thickness=.3), bgcolor="#f6ece3", borderwidth=0,
        steps=[dict(range=[0, 30], color="#e4eedd"), dict(range=[30, 70], color="#fcf0d2"), dict(range=[70, 100], color="#f6dcdc")]))), 230)
with g2, st.container(key="card_attacks"):
    html('<p class="t">Attack category distribution</p><p class="s">Most common predicted attack types</p>')
    ac = res.loc[res["Predicted Attack"] != normal_label, "Predicted Attack"].value_counts().head(8)
    if len(ac):
        chart(go.Figure(go.Bar(x=ac.values[::-1], y=ac.index[::-1], orientation="h", marker=dict(color="#a0643c"), hovertemplate="%{y}: %{x:,}<extra></extra>")), 230)
    else:
        st.info("No attacks detected in this upload.")
with g3, st.container(key="card_levels"):
    html('<p class="t">Risk levels</p><p class="s">Low under 30, Medium under 70, High 70+</p>')
    lv = res["Risk Level"].value_counts().reindex(LEVELS, fill_value=0)
    chart(go.Figure(go.Pie(labels=lv.index, values=lv.values, hole=.65, sort=False, textinfo="value", marker=dict(colors=[LEVEL_COLOR[x] for x in LEVELS], line=dict(color="#fffaf5", width=3)))), 230)

st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
h1, h2 = st.columns([1, 1.6], gap="medium")
with h1, st.container(key="card_feat"):
    html('<p class="t">Features the model relies on most</p><p class="s">From the model&rsquo;s own feature importance</p>')
    fi = getattr(model, "feature_importances_", None)
    if fi is not None:
        top = pd.Series(fi, index=features).nlargest(8)[::-1]
        chart(go.Figure(go.Bar(x=top.values, y=top.index, orientation="h", marker=dict(color="#c88b58"), hovertemplate="%{y}: %{x:.3f}<extra></extra>")), 300)
    else:
        st.caption("This model does not provide feature importances.")
with h2, st.container(key="card_top"):
    html('<p class="t">Highest-risk detections</p><p class="s">The eight riskiest attack predictions</p>')
    worst = res[res["Predicted Attack"] != normal_label].nlargest(8, "Risk Score (%)")
    if worst.empty:
        st.info("No attacks were detected, so there is nothing to rank.")
    else:
        extra = [c for c in ("Destination Port", "Protocol") if c in res.columns]
        head = "<th>Record</th>" + "".join(f"<th>{c}</th>" for c in extra) + "<th>Predicted attack</th><th>Risk score</th><th>Level</th>"
        rows = "".join(f'<tr><td>#{r["#"]}</td>' + "".join(f"<td>{esc(r[c])}</td>" for c in extra) + f'<td>{esc(r["Predicted Attack"])}</td>'
                       f'<td><span class="meter"><div style="width:{r["Risk Score (%)"]:.0f}%;background:{LEVEL_COLOR[r["Risk Level"]]}"></div></span> <b style="margin-left:8px">{r["Risk Score (%)"]:.1f}</b></td>'
                       f'<td><span class="badge b-{r["Risk Level"]}">{r["Risk Level"]}</span></td></tr>' for _, r in worst.iterrows())
        html(f'<div class="tbl-wrap"><table class="tbl"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')

st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
with st.container(key="card_table"):
    html('<p class="t">All detections</p><p class="s">Filter the results, then download the full prediction report.</p>')
    f1c, f2c = st.columns(2)
    cat = f1c.selectbox("Attack type", ["All"] + sorted(res["Predicted Attack"].unique()))
    lvl = f2c.multiselect("Risk level", LEVELS, default=LEVELS)
    view = res[res["Risk Level"].isin(lvl)]
    if cat != "All":
        view = view[view["Predicted Attack"] == cat]
    st.caption(f"{len(view):,} matching records (showing the first 2,000)")
    tint = lambda v: {"Low": "background-color:#e4eedd;color:#456b3c", "Medium": "background-color:#fcf0d2;color:#8a5d00", "High": "background-color:#f6dcdc;color:#8f1f31"}.get(v, "")
    shown = view.head(2000)
    try:
        shown = shown.style.map(tint, subset=["Risk Level"]) if hasattr(shown.style, "map") else shown.style.applymap(tint, subset=["Risk Level"])
    except Exception:
        pass
    st.dataframe(shown, width="stretch", hide_index=True, height=380,
                 column_config={"Risk Score (%)": st.column_config.ProgressColumn("Risk score", format="%.1f%%", min_value=0, max_value=100)})
    st.download_button("Download prediction report (CSV)", data=A["csv"], file_name="ThreatMatrix_AI_Report.csv", mime="text/csv", type="primary")

html('<div class="foot"><b>ThreatMatrix AI</b> · CS-451 Final Project · Dataset: CIC-IDS2017, Canadian Institute for Cybersecurity, UNB<br>Risk scores are model-based indicators, not guarantees. This tool supports security review and does not block traffic.</div>')
