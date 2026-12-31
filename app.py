import streamlit as st, pandas as pd, matplotlib.pyplot as plt
from pathlib import Path
st.set_page_config(page_title="Student Performance Analytics",page_icon="🎓",layout="wide")
from ui_theme import apply_theme
apply_theme()
DATA=Path(__file__).parent/"data"/"student_scores.csv"
st.title("Student Performance Analytics")
st.caption("Exploratory analysis of study patterns, attendance and academic outcomes.")
df=pd.read_csv(DATA)
with st.sidebar:
    st.header("Analysis filters")
    min_hours,max_hours=float(df.study_hours_per_week.min()),float(df.study_hours_per_week.max())
    hours=st.slider("Weekly study hours",min_value=min_hours,max_value=max_hours,value=(min_hours,max_hours))
    min_att=st.slider("Minimum attendance (%)",0,100,0)
filtered=df[df.study_hours_per_week.between(*hours)&(df.attendance_rate>=min_att)]
st.caption(f"Showing {len(filtered)} of {len(df)} illustrative records.")
c1,c2,c3,c4=st.columns(4)
c1.metric("Students",len(filtered)); c2.metric("Average exam score",f"{filtered.exam_score.mean():.1f}" if len(filtered) else "—")
c3.metric("Average attendance",f"{filtered.attendance_rate.mean():.1f}%" if len(filtered) else "—")
c4.metric("Average study hours",f"{filtered.study_hours_per_week.mean():.1f}" if len(filtered) else "—")
if len(filtered):
    left,right=st.columns(2)
    with left:
        st.subheader("Study time vs exam score")
        fig,ax=plt.subplots(); ax.scatter(filtered.study_hours_per_week,filtered.exam_score,alpha=.75); ax.set(xlabel="Study hours per week",ylabel="Exam score",title="Study time and outcomes"); st.pyplot(fig)
    with right:
        st.subheader("Score distribution")
        fig,ax=plt.subplots(); ax.hist(filtered.exam_score,bins=10,edgecolor="white"); ax.set(xlabel="Exam score",ylabel="Students"); st.pyplot(fig)
    st.subheader("Correlation analysis")
    corr=filtered.select_dtypes("number").drop(columns=["student_id"],errors="ignore").corr()
    st.dataframe(corr.style.background_gradient(cmap="Blues").format("{:.2f}"),use_container_width=True)
    st.subheader("Data explorer")
    st.dataframe(filtered,use_container_width=True,hide_index=True)
    st.download_button("Download filtered data",filtered.to_csv(index=False).encode(), "student_analysis_export.csv","text/csv")
else: st.warning("No records match the selected filters.")
st.info("Dataset note: these are synthetic demonstration records, not real student data. Correlation does not establish causation.")
