try:
    with open("best_brain.json", "r") as f:
        brain_data = json.load(f)

    for i, car in enumerate(player_car):
        car.brain = NeuralNetwork.from_dict(brain_data)
        if i != 0:
            NeuralNetwork.mutate(car.brain, 0.2)
except FileNotFoundError:
    print("best_bra