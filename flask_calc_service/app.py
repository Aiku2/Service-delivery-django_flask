from abc import ABC, abstractmethod
from flask import Flask, jsonify, request

app = Flask(__name__)

class BaseDelivery(ABC):
    @abstractmethod
    def calculate_cost(self, distance: float) -> float:
        pass

class FootDelivery(BaseDelivery):
    def calculate_cost(self, distance: float) -> float:
        return round(150.0 + (distance * 20.0), 2)

class CarDelivery(BaseDelivery):
    def calculate_cost(self, distance: float) -> float:
        return round(200.0 + (distance * 45.0), 2)

class ExpressDelivery(BaseDelivery):
    def calculate_cost(self, distance: float) -> float:
        return round((250.0 + (distance * 50.0)) * 1.5, 2)

DELIVERY_STRATEGIES = {
    'foot': FootDelivery,
    'car': CarDelivery,
    'express': ExpressDelivery,
}

@app.route('/api/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    if not data or 'delivery_type' not in data or 'distance' not in data:
        return jsonify({'error': 'Необходимо передать delivery_type и distance'}), 400
    delivery_type = data['delivery_type']
    try:
        distance = float(data['distance'])
        if distance < 0:
            raise ValueError
    except ValueError:
        return jsonify({'error': 'Расстояние должно быть положительным числом'}), 400
    delivery_class = DELIVERY_STRATEGIES.get(delivery_type)
    if not delivery_class:
        return jsonify({'error': f'Неизвестный тип доставки: {delivery_type}'}), 400
    calculator: BaseDelivery = delivery_class()
    cost = calculator.calculate_cost(distance)
    return jsonify({'delivery_type': delivery_type, 'distance': distance, 'cost': cost}), 200

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5001, debug=True)
