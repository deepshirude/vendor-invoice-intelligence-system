from sklearn.linear_model import LinearRegression


def train_freight_model(X_train, y_train):
    """
    Train Linear Regression model.
    """

    model = LinearRegression()

    model.fit(X_train, y_train)

    return model