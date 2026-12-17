from pathlib import Path

import numpy as np


class Layer:
    def __init__(self):
        self.input = None
        self.output = None

    def forward_propagation(self, input):
        raise NotImplementedError

    def backward_propagation(self, output_error, learning_rate):
        raise NotImplementedError


class FCLayer(Layer):
    def __init__(self, input_size, output_size):
        self.weights = np.random.rand(input_size, output_size) - 0.5
        self.bias = np.random.rand(1, output_size) - 0.5

    def forward_propagation(self, input_data):
        self.input = input_data
        self.output = np.dot(self.input, self.weights) + self.bias
        return self.output

    def backward_propagation(self, output_error, learning_rate):
        input_error = np.dot(output_error, self.weights.T)
        weights_error = np.dot(self.input.T, output_error)

        self.weights -= learning_rate * weights_error
        self.bias -= learning_rate * output_error
        return input_error


class ActivationLayer(Layer):
    def __init__(self, activation, activation_prime):
        self.activation = activation
        self.activation_prime = activation_prime

    def forward_propagation(self, input_data):
        self.input = input_data
        self.output = self.activation(self.input)
        return self.output

    def backward_propagation(self, output_error, learning_rate):
        return self.activation_prime(self.input) * output_error


def tanh(x):
    return np.tanh(x)


def tanh_prime(x):
    return 1-np.tanh(x)**2


def sigmoid(x):
    return 1/(1 + np.exp(-x))


def sigmoid_prime(x):
    return (np.exp(-x))/(1+np.exp(-x))**2


def relu(x):
    return np.maximum(0, x)


def relu_prime(x):
    return np.where(x > 0, 1, 0)


def mse(y_true, y_pred):
    return np.mean(np.power(y_true-y_pred, 2))


def mse_prime(y_true, y_pred):
    return 2*(y_pred-y_true)/y_true.size


class Network:
    def __init__(self):
        self.layers = []
        self.loss = None
        self.loss_prime = None

    def add(self, layer):
        self.layers.append(layer)

    def use(self, loss, loss_prime):
        self.loss = loss
        self.loss_prime = loss_prime

    def predict(self, input_data):
        samples = len(input_data)
        result = []

        for i in range(samples):
            output = input_data[i]
            for layer in self.layers:
                output = layer.forward_propagation(output)
            result.append(output)

        return result

    def fit(self, x_train, y_train, epochs, learning_rate):
        samples = len(x_train)

        for i in range(epochs):
            err = 0
            for j in range(samples):
                output = x_train[j]
                for layer in self.layers:
                    output = layer.forward_propagation(output)

                err += self.loss(y_train[j], output)

                error = self.loss_prime(y_train[j], output)
                for layer in reversed(self.layers):
                    error = layer.backward_propagation(error, learning_rate)

            err /= samples
            print('epoch %d/%d   error=%f' % (i+1, epochs, err))


def to_categorical(y, num_classes=None):
    y = np.array(y, dtype='int')
    if num_classes is None:
        num_classes = np.max(y) + 1
    categorical = np.zeros((y.shape[0], num_classes))
    categorical[np.arange(y.shape[0]), y] = 1
    return categorical


KATALOG_DANYCH = Path(__file__).resolve().parent / "data"
LICZBA_TRENINGOWYCH_MNIST = 60000


def load_data():
    plik_mat = KATALOG_DANYCH / "mnist-original.mat"
    plik_npz = KATALOG_DANYCH / "mnist.npz"
    if plik_mat.exists():
        from scipy.io import loadmat
        mnist = loadmat(plik_mat)
        return mnist["data"].T, mnist["label"][0].astype(int)
    if not plik_npz.exists():
        from sklearn.datasets import fetch_openml
        data, labels = fetch_openml("mnist_784", version=1, return_X_y=True, as_frame=False, parser="liac-arff")
        KATALOG_DANYCH.mkdir(exist_ok=True)
        np.savez_compressed(plik_npz, data=data.astype(np.uint8), labels=labels.astype(int))
    mnist = np.load(plik_npz)
    return mnist["data"], mnist["labels"]


def przygotuj(data, labels):
    data = data.reshape(data.shape[0], 1, 28 * 28).astype('float32') / 255
    return data, to_categorical(labels, 10)


def podzial_danych(liczba_walidacyjnych=4000, ziarno_walidacji=0):
    data, labels = load_data()
    rng = np.random.RandomState(ziarno_walidacji)
    trening = np.arange(LICZBA_TRENINGOWYCH_MNIST)
    test = np.arange(LICZBA_TRENINGOWYCH_MNIST, len(labels))

    walidacja = np.concatenate([
        rng.choice(trening[labels[trening] == klasa], liczba_walidacyjnych // 10, replace=False)
        for klasa in range(10)
    ])
    pula = np.setdiff1d(trening, walidacja)
    return {
        "dane": data, "etykiety": labels, "pula": pula,
        "walidacja": przygotuj(data[walidacja], labels[walidacja]),
        "test": przygotuj(data[test], labels[test]),
    }


def zbior_treningowy(podzial, liczba, ziarno):
    rng = np.random.RandomState(ziarno)
    pula, etykiety = podzial["pula"], podzial["etykiety"]
    klasy = etykiety[pula]
    udzialy = np.array([np.sum(klasy == k) for k in range(10)]) * liczba / len(pula)
    liczebnosci = np.floor(udzialy).astype(int)
    for k in np.argsort(-(udzialy - liczebnosci))[:liczba - liczebnosci.sum()]:
        liczebnosci[k] += 1
    wybrane = np.concatenate([
        rng.choice(pula[klasy == k], liczebnosci[k], replace=False) for k in range(10)
    ])
    wybrane = wybrane[rng.permutation(len(wybrane))]
    return przygotuj(podzial["dane"][wybrane], etykiety[wybrane])


def dokladnosc(net, x, y):
    wyjscie = net.predict(x.reshape(1, -1, 28 * 28))[0]
    return float(np.mean(np.argmax(wyjscie, axis=1) == np.argmax(y, axis=1)))


FUNKCJE_AKTYWACJI = {
    "tanh": (tanh, tanh_prime),
    "sigmoid": (sigmoid, sigmoid_prime),
    "relu": (relu, relu_prime),
}


def zbuduj_siec(liczba_neuronow, funkcja_aktywacji, ziarno):
    np.random.seed(ziarno)
    net = Network()
    net.add(FCLayer(28*28, liczba_neuronow))
    net.add(ActivationLayer(*FUNKCJE_AKTYWACJI[funkcja_aktywacji]))
    net.add(FCLayer(liczba_neuronow, 10))
    net.add(ActivationLayer(tanh, tanh_prime))
    net.use(mse, mse_prime)
    return net


if __name__ == "__main__":
    podzial = podzial_danych()
    x_train, y_train = zbior_treningowy(podzial, 56000, ziarno=1)

    net = zbuduj_siec(50, "tanh", ziarno=1)
    net.fit(x_train, y_train, epochs=30, learning_rate=0.1)

    print(f"Dokładność na zbiorze walidacyjnym: {dokladnosc(net, *podzial['walidacja']):.2%}")
    print(f"Dokładność na zbiorze testowym: {dokladnosc(net, *podzial['test']):.2%}")
