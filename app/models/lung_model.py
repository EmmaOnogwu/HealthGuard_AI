import numpy as np
from sklearn.linear_model import LogisticRegression

# Dummy trained model (for MVP)
lung_model = LogisticRegression()

# Fake training for structure
X = np.array([
    [45,1,20,1,1,1,1,1],
    [30,0,0,0,0,0,0,0],
    [60,1,30,1,1,1,1,1],
    [25,0,0,0,0,0,0,0],
])

y = np.array([1,0,1,0])

lung_model.fit(X,y)
