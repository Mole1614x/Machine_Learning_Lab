import sqlite3
import sys
sys.path.append(r"C:\Users\DBDA52\Desktop\Machine_Learning")

conn = sqlite3.connect("vijay.db")
cursor = conn.cursor()

# cursor.execute("""
#                 Create table if not exists model(
#                x Integer,
#                y Float
#                )                
# """)

# cursor.execute("DELETE FROM model")

# data = [
#     (1,1.2),
#     (2,1.8),
#     (3,2.6),
#     (4,3.2),
#     (5,3.8)
# ]

# cursor.executemany(
#     "Insert Into model(x,y) values(?,?)",data
# )

# # cursor.execute("select * from model")
# # rows = cursor.fetchall()

# # for row in rows:
# #     print(row, end="")





# conn.commit()
# conn.close()

from main2 import Linear_Regression
import pandas as pd

df = pd.read_sql("select * from model",conn)
conn.commit()

# print(df)

c1 = Linear_Regression()
x = df['x']
y = df['y']
print(x)
print(y)