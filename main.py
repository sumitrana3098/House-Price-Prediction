import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import messagebox

# =========================
# 1. LOAD DATA
# =========================

data = pd.read_csv("data.csv")

print("Dataset Preview:")
print(data.head())

# =========================
# 2. DEFINE FEATURES
# =========================

X = data[['area', 'bedrooms', 'bathrooms']]
y = data['price']

# =========================
# 3. SPLIT DATA
# =========================

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# =========================
# 4. TRAIN MODEL
# =========================

model = LinearRegression()
model.fit(X_train, y_train)

# =========================
# 5. PREDICT
# =========================

predictions = model.predict(X_test)

# =========================
# 6. SHOW RESULTS
# =========================

print("\nActual Prices:", y_test.values)
print("Predicted Prices:", predictions)

# =========================
# 7. USER INPUT
# =========================

# while True:
#     print("\n--- Enter House Details ---")
    
#     area = float(input("Enter area (sq ft): "))
#     bedrooms = int(input("Enter number of bedrooms: "))
#     bathrooms = int(input("Enter number of bathrooms: "))
    
#     # result = model.predict([[area, bedrooms, bathrooms]])
#     input_data = pd.DataFrame([[area, bedrooms, bathrooms]],
#                           columns=['area', 'bedrooms', 'bathrooms'])

#     result = model.predict(input_data)
    
#     print("Estimated Price:", int(result[0]))
    
#     cont = input("Do you want to continue? (yes/no): ")
#     if cont.lower() != 'yes':
#         break

# =========================
# 8. VISUALIZATION
# =========================

plt.scatter(data['area'], data['price'])
plt.xlabel("Area")
plt.ylabel("Price")
plt.title("Area vs Price")
# plt.show()

# =========================
#  GUI PART
# =========================

def predict_price():
    try:
        area = float(entry_area.get())
        bedrooms = int(entry_bedrooms.get())
        bathrooms = int(entry_bathrooms.get())

        input_data = pd.DataFrame([[area, bedrooms, bathrooms]],
                                  columns=['area', 'bedrooms', 'bathrooms'])

        result = model.predict(input_data)

        label_result.config(text=f"Estimated Price: ₹ {int(result[0])}")

    except:
        messagebox.showerror("Error", "Please enter valid numbers")

# Create window
window = tk.Tk()
window.title("House Price Prediction")
window.geometry("400x300")

# Labels & Inputs
tk.Label(window, text="Area (sq ft)").pack()
entry_area = tk.Entry(window)
entry_area.pack()

tk.Label(window, text="Bedrooms").pack()
entry_bedrooms = tk.Entry(window)
entry_bedrooms.pack()

tk.Label(window, text="Bathrooms").pack()
entry_bathrooms = tk.Entry(window)
entry_bathrooms.pack()

# Button
tk.Button(window, text="Predict Price", command=predict_price).pack(pady=10)

# Result Label
label_result = tk.Label(window, text="")
label_result.pack()

# Run app
window.mainloop()