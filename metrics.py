"""Independent, artificial data for validating the dashboard runtime."""
import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor


def evaluate(seed=734):
    rng=np.random.default_rng(seed)
    frames=[]
    for season in range(1,5):
        n=20
        ref=rng.uniform(40,70,n)
        air=rng.uniform(12,32,n)
        grip=rng.uniform(.25,.95,n)
        actual=ref+2.6-.06*(air-20)-1.9*grip+rng.normal(0,.35,n)
        frames.append(pd.DataFrame({'season':season,'event':[f'Sim-{season}-{i+1:02}' for i in range(n)],'reference':ref,'temperature':air,'grip':grip,'actual':actual}))
    all_rows=pd.concat(frames,ignore_index=True)
    features=['reference','temperature','grip']
    train=all_rows[all_rows.season<=2]
    test=all_rows[all_rows.season>2].copy()
    model=GradientBoostingRegressor(n_estimators=100,max_depth=2,random_state=42)
    model.fit(train[features],train.actual)
    test['prediction']=model.predict(test[features])
    train_gap=(train.actual-train.reference).mean()
    test['baseline']=test.reference+train_gap
    for col in ['prediction','baseline']:
        test[col+'_ape']=100*(test[col]-test.actual).abs()/test.actual
    return test
