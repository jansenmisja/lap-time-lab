import streamlit as st
from metrics import evaluate

st.set_page_config(page_title='Lap Time Lab | Synthetic demo', layout='wide')
st.title('Lap Time Lab')
st.info('SYNTHETIC DEMO — independently generated fictional events and timings. No real racing data, production model or credentials.')
rows=evaluate()
season=st.selectbox('Simulated season',['All',3,4])
if season!='All':
    rows=rows[rows.season==season]
c1,c2,c3=st.columns(3)
c1.metric('Fictional events',len(rows))
c2.metric('Demo ML mean APE',f'{rows.prediction_ape.mean():.2f}%')
c3.metric('Demo baseline mean APE',f'{rows.baseline_ape.mean():.2f}%')
st.line_chart(rows.set_index('event')[['prediction_ape','baseline_ape']])
st.caption('All displayed results are generated solely for this demo; they are not evidence of real-world forecast performance.')
st.dataframe(rows[['event','actual','prediction','baseline','prediction_ape','baseline_ape']],hide_index=True)
st.download_button('Download synthetic evaluation CSV',rows.assign(data_origin='independent_synthetic_demo').to_csv(index=False),'synthetic_evaluation.csv','text/csv')
