import random
from utils import lerp

class NeuralNetwork:
    def __init__(self, neuroncount):
        self.levels = []
        for i in range(len(neuroncount) - 1):
            self.levels.append(Level(neuroncount[i], neuroncount[i + 1]))

    def feedforward(self, inputs):
        for level in self.levels:
            inputs = level.feedforward(inputs)
        return inputs

    @staticmethod
    def mutate( network, amount=1):
        for level in network.levels:
            for i in range(len(level.weights)):
                for j in range(len(level.weights[i])):
                    level.weights[i][j] = lerp(
                        level.weights[i][j],
                        random.uniform(-1, 1),
                        amount
                    )
            for i in range(len(level.biases)):
                level.biases[i] = lerp(
                    level.biases[i],
                    random.uniform(-1, 1),
                    amount
                )

    def to_dict(self):
        return {
            "levels": [
                {
                    "inputcount": len(level.inputs),
                    "outputcount": len(level.outputs),
                    "weights": level.weights,
                    "biases": level.biases
                }
                for level in self.levels
            ]
        }
    @staticmethod
    def from_dict(data):
        nn = NeuralNetwork([])  # Create an empty one
        nn.levels = []

        for level_data in data["levels"]:
            level = Level(level_data["inputcount"], level_data["outputcount"])
            level.weights = [list(w) for w in level_data["weights"]]
            level.biases = list(level_data["biases"])
            nn.levels.append(level)

        return nn


class Level:
    def __init__(self, inputcount, outputcount):
        self.inputs = [0] * inputcount
        self.outputs = [0] * outputcount
        self.biases = [random.uniform(-1, 1) for _ in range(outputcount)]
        self.weights = [
            [random.uniform(-1, 1) for _ in range(outputcount)]
            for _ in range(inputcount)
        ]

    def feedforward(self, inputs):
        self.inputs = inputs
        for i in range(len(self.outputs)):
            total = 0
            for j in range(len(self.inputs)):
                total += self.inputs[j] * self.weights[j][i]
            self.outputs[i] = 1 if total > self.biases[i] else 0
        return self.outputs
