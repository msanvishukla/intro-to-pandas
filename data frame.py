import pandas as pd
import numpy as np
exam_date = {"Name":["Anvi","Sam","Rhino","Peter","sky"],
             "Score":[12.5,9.5,8.5,12.6,8.9],
             "Attempts":[1,3,2,1,2]}
Labels = ["a","b","c","d","e"]
df = pd.DataFrame(exam_date, index=Labels)
print(df)
print(df.info())