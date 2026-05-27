
# ⚛️ Quantum AI Agent

A fully functional **Quantum-Classical Hybrid AI Agent** with ChatGPT-like capabilities, powered by real quantum computing frameworks (Qiskit + PennyLane) and artificial intelligence.

## 🚀 Features

### Core Capabilities
- **🧠 Chat Interface** - Natural language processing with quantum-enhanced reasoning
- **🔮 Quantum Optimization** - QAOA (Quantum Approximate Optimization Algorithm) for combinatorial problems
- **🧬 Quantum Machine Learning** - Quantum Neural Networks (QNN) with variational circuits
- **💼 Portfolio Optimization** - Quantum-enhanced investment strategy optimization
- **🌐 Multi-Agent System** - Hybrid quantum-classical agent orchestration
- **📊 Quantum Feature Mapping** - Map classical data to quantum Hilbert space
- **⚛️ Quantum Kernels** - Quantum-inspired similarity measures

### Architecture
```
┌─────────────────────────────────────────────────────────┐
│                    USER INTERFACE                         │
│              (Web UI / API / CLI)                        │
├─────────────────────────────────────────────────────────┤
│              AGENT ORCHESTRATOR                          │
│         (Task Router + Multi-Agent System)               │
├──────────────┬──────────────┬───────────────────────────┤
│   Quantum    │   Classical  │      Hybrid Agent         │
│    Agent     │    Agent     │  (Quantum + Classical)     │
├──────────────┼──────────────┼───────────────────────────┤
│  • QAOA      │  • NLP       │  • Preprocessing          │
│  • QNN       │  • Reasoning │  • Quantum Execution      │
│  • QKernel   │  • Analysis  │  • Postprocessing         │
│  • VQE       │  • Memory    │  • Response Generation    │
├──────────────┴──────────────┴───────────────────────────┤
│              QUANTUM CORE (Qiskit + PennyLane)           │
│    • Variational Quantum Circuits                       │
│    • Statevector Simulation                             │
│    • Quantum Primitives (Sampler/Estimator)              │
└─────────────────────────────────────────────────────────┘
```

## 📦 Installation

### Prerequisites
- Python 3.9+
- pip package manager

### Step 1: Install Dependencies
```bash
pip install qiskit qiskit-machine-learning pennylane numpy scikit-learn torch transformers flask
```

### Step 2: Download the Code
```bash
# Download both files:
# 1. quantum_ai_agent.py - Core agent system
# 2. quantum_ai_web_app.py - Web interface
```

### Step 3: Run the Application

#### Option A: Command Line Demo
```bash
python quantum_ai_agent.py --demo
```

#### Option B: Interactive Mode
```bash
python quantum_ai_agent.py
```

#### Option C: Web Server
```bash
python quantum_ai_web_app.py
# Open http://localhost:5000 in your browser
```

## 🎯 Usage Examples

### 1. Chat Interface
```python
from quantum_ai_agent import QuantumAIAgent

agent = QuantumAIAgent(config={"n_qubits": 4, "n_layers": 3})

# Simple chat
response = agent.chat("What is quantum computing?")
print(response)

# Portfolio optimization query
response = agent.chat("Optimize my investment portfolio")
print(response)
```

### 2. Quantum Optimization
```python
import numpy as np

# Define cost matrix (e.g., for TSP or graph problems)
cost_matrix = np.array([
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
])

# Run QAOA optimization
result = agent.optimize(cost_matrix)
print(f"Solution: {result['solution']}")
print(f"Cost: {result['cost']}")
```

### 3. Quantum Neural Network Prediction
```python
# Prepare data
X = np.random.randn(10, 4)  # 10 samples, 4 features

# Quantum prediction
predictions = agent.predict(X)
print(predictions)
```

### 4. Portfolio Optimization
```python
# Asset returns and risks
returns = np.array([0.12, 0.08, 0.15, 0.10, 0.18])
risks = np.array([0.20, 0.12, 0.25, 0.15, 0.30])

# Quantum portfolio optimization
portfolio = agent.analyze_portfolio(returns, risks, budget=10000)

print(f"Allocation: {portfolio['allocation']}")
print(f"Expected Return: {portfolio['expected_return']:.2%}")
print(f"Sharpe Ratio: {portfolio['sharpe_ratio']:.2f}")
```

## 🔌 API Endpoints

### POST /api/chat
Chat with the Quantum AI Agent.
```json
{
  "message": "What is quantum entanglement?"
}
```

### POST /api/optimize
Run quantum optimization.
```json
{
  "cost_matrix": [[0, 10], [10, 0]]
}
```

### POST /api/predict
Quantum neural network prediction.
```json
{
  "data": [[1.0, 2.0, 3.0, 4.0], [2.0, 3.0, 4.0, 5.0]]
}
```

### POST /api/portfolio
Portfolio optimization.
```json
{
  "returns": [0.12, 0.08, 0.15],
  "risks": [0.20, 0.12, 0.25],
  "budget": 10000
}
```

### GET /api/status
Get agent status and metrics.

## 🧪 Quantum Algorithms Implemented

### 1. QAOA (Quantum Approximate Optimization Algorithm)
- For combinatorial optimization problems
- Variational quantum-classical hybrid algorithm
- Applications: Portfolio optimization, TSP, Max-Cut

### 2. VQC (Variational Quantum Classifier)
- Quantum neural network with parameterized circuits
- Data encoding via angle embedding
- Variational layers with RX, RZ rotations and CNOT entanglement

### 3. Quantum Feature Mapping
- Map classical data to quantum Hilbert space
- Uses sin/cos transformations for quantum-inspired features
- Enables quantum kernel methods

### 4. Quantum Kernel
- Compute quantum-inspired similarity between vectors
- Uses quantum feature space inner product
- Applications: Classification, clustering

## 🏗️ System Architecture

### Components

#### 1. QuantumCore
- **Qiskit Integration**: IBM quantum circuits, statevectors
- **PennyLane Integration**: Differentiable quantum programming
- **Fallback**: Numpy-based quantum simulation
- **Features**: Circuit creation, feature mapping, kernels, QAOA, QNN

#### 2. ClassicalAI
- **IntentClassifier**: Rule-based intent detection (13 categories)
- **ResponseGenerator**: Context-aware response generation
- **ConversationMemory**: Short-term and long-term memory
- **KnowledgeBase**: Quantum computing facts and concepts

#### 3. Multi-Agent Orchestration
- **QuantumAgent**: Specialized quantum task execution
- **ClassicalAgent**: Classical AI processing
- **HybridAgent**: Quantum-classical task splitting
- **AgentOrchestrator**: Task routing and coordination

#### 4. QuantumAIAgent (Main)
- **Chat Interface**: ChatGPT-like conversational AI
- **Optimization API**: QAOA for combinatorial problems
- **Prediction API**: Quantum neural networks
- **Portfolio API**: Quantum finance optimization
- **Metrics**: Performance tracking and monitoring

## 📊 Performance Metrics

The agent tracks:
- Queries processed
- Quantum tasks executed
- Classical tasks executed
- System uptime
- Quantum backend availability

## 🔮 Future Enhancements

- [ ] Integration with real quantum hardware (IBMQ, IonQ, Rigetti)
- [ ] Quantum error mitigation
- [ ] Advanced quantum NLP models
- [ ] Quantum reinforcement learning
- [ ] Distributed multi-agent quantum computing
- [ ] Quantum cryptography integration

## 📚 References

- Qiskit: https://qiskit.org/
- PennyLane: https://pennylane.ai/
- Quantum Approximate Optimization Algorithm (QAOA)
- Variational Quantum Eigensolver (VQE)
- Quantum Neural Networks (QNN)

## 🤝 Contributing

This is a fully functional prototype. Contributions welcome for:
- Real quantum hardware integration
- Advanced quantum algorithms
- UI/UX improvements
- Documentation

## 📄 License

MIT License - Open source quantum AI for everyone!

---

**Built with ❤️ using Qiskit, PennyLane, and Flask**
