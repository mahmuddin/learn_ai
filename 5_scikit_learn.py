from sklearn.model_selection import train_test_split

# 80% data → training
# 20% data → testing
# random_state = supaya hasil selalu sama
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)