import pandas as pd

df = pd.DataFrame([sample1])

prediction = model.predict(df)[0]

probability = model.predict_proba(df)[0].max()

print(prediction)
print(probability)
