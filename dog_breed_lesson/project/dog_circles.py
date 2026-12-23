"""The circle experiment from the video. Change 'relu' to None and watch the score fall. ASCII only."""
from sklearn.datasets import make_circles
import keras
from keras import layers

keras.utils.set_random_seed(1)
X, y = make_circles(300, noise=0.1, factor=0.45, random_state=3)

for name, hidden, act in (('one straight line', [], None), ('two layers, no bend', [16, 16], None), ('two layers with ReLU', [16, 16], 'relu')):
    model = keras.Sequential([keras.Input((2,))] + [layers.Dense(n, activation=act) for n in hidden] + [layers.Dense(1, activation='sigmoid')])
    model.compile(optimizer=keras.optimizers.Adam(0.02), loss='binary_crossentropy', metrics=['accuracy'])
    model.fit(X[:210], y[:210], epochs=300, verbose=0)
    print('%-22s %3.0f%% on new dots' % (name, 100 * model.evaluate(X[210:], y[210:], verbose=0)[1]))
