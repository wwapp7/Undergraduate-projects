import numpy as np
from scipy.io import loadmat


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


def load_data(file):
    mnist = loadmat(file)
    data = mnist["data"].T
    labels = mnist["label"][0]

    return data, labels


def balanced_datasplit(train_size):
    data, labels = load_data("mnist-original.mat")

    unique, counts = np.unique(labels, return_counts=True)
    min_count = counts.min()

    train_count_per_class = int(min_count * train_size)

    balanced_data, balanced_labels = [], []
    remaining_data, remaining_labels = [], []

    for label in unique:
        label_indices = np.where(labels == label)[0]

        sampled_indices = np.random.choice(label_indices, train_count_per_class, replace=False)

        remaining_indices = np.setdiff1d(label_indices, sampled_indices)

        balanced_data.append(data[sampled_indices])
        balanced_labels.append(labels[sampled_indices])

        remaining_data.append(data[remaining_indices])
        remaining_labels.append(labels[remaining_indices])

    balanced_data = np.concatenate(balanced_data)
    balanced_labels = np.concatenate(balanced_labels)

    shuffle_train_indices = np.random.permutation(len(balanced_labels))
    balanced_data = balanced_data[shuffle_train_indices]
    balanced_labels = balanced_labels[shuffle_train_indices]

    test_data = np.concatenate(remaining_data)
    test_labels = np.concatenate(remaining_labels)

    shuffle_test_indices = np.random.permutation(len(test_labels))
    test_data = test_data[shuffle_test_indices]
    test_labels = test_labels[shuffle_test_indices]

    balanced_data = balanced_data.reshape(balanced_data.shape[0], 1, 28 * 28)
    balanced_data = balanced_data.astype('float32')
    balanced_data /= 255

    balanced_labels = to_categorical(balanced_labels)

    test_data = test_data.reshape(test_data.shape[0], 1, 28 * 28)
    test_data = test_data.astype('float32')
    test_data /= 255
    test_labels = to_categorical(test_labels)

    return balanced_data, balanced_labels, test_data, test_labels


x_train, y_train, x_test, y_test = balanced_datasplit(0.8)

net = Network()
net.add(FCLayer(28*28, 50))
net.add(ActivationLayer(tanh, tanh_prime))
net.add(FCLayer(50, 10))
net.add(ActivationLayer(tanh, tanh_prime))

net.use(mse, mse_prime)
net.fit(x_train, y_train, epochs=30, learning_rate=0.1)

correct_predictions = 0
total_predictions = len(x_test)

for i in range(total_predictions):
    output = net.predict(x_test[i:i+1])[0]
    predicted_label = np.argmax(output)
    true_label = np.argmax(y_test[i])
    if predicted_label == true_label:
        correct_predictions += 1
print(f"Dokładność na zbiorze testowym: {correct_predictions / total_predictions:.2%}")
