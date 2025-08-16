
# Linear Regression From Scratch


# Sample Data
x = [1, 2, 3, 4, 5]
y = [2, 4, 5, 4, 5]

x_mean = sum(x)/len(x)
y_mean = sum(y)/len(y)

#basically fit y = mx+c, where m is slope and intercept
nume = 0
deno = 0

for i in range(len(x)):

    nume += ((x[i]-x_mean) * (y[i]-y_mean))
    deno += (x[i]-x_mean)**2


m = nume/deno

c = y_mean - (m * x_mean)

print(f'Slope (m): {m}')
print(f'Intercept (c): {c}')

# Prediction function
def predict(x):
    return m*x + c


#Test Predictions
x_test = 6
y_pred = predict(x_test)
print(f'Prediction for x_test: {y_pred}')