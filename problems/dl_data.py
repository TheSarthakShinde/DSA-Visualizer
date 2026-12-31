"""Single source of truth for the AlgoSketch Deep Learning Mastery Index."""

DL_MODULES = [
    {
        "num": "01",
        "id": "foundations",
        "title": "Neural Network Foundations",
        "subtitle": "Perceptrons, activations, and multi-layer networks",
        "topics": [
            {
                "key": "perceptron",
                "title": "Single Neuron (Perceptron)",
                "summary": "Adjust weights w₁, w₂ and bias b live to solve AND/OR — and see why a single neuron cannot solve XOR.",
                "difficulty": "Core",
                "slug": "perceptron",
            },
            {
                "key": "activations",
                "title": "Activation Functions",
                "summary": "Slide input z across ReLU, Leaky ReLU, Sigmoid, and Tanh to visualize non-linearity and derivatives.",
                "difficulty": "Core",
                "slug": "activations",
            },
            {
                "key": "mlp_xor",
                "title": "Multi-Layer Perceptron (Solving XOR)",
                "summary": "Combine two hidden neurons to warp space and watch a 2-layer network solve XOR interactively.",
                "difficulty": "Core",
                "slug": "mlp_xor",
            },
        ],
    },
    {
        "num": "02",
        "id": "training",
        "title": "Training & Backpropagation",
        "subtitle": "Chain rule, gradient flow, and initialization",
        "topics": [
            {
                "key": "backprop",
                "title": "Backpropagation & Chain Rule",
                "summary": "Step through forward values and backward chain-rule gradients across a live computation graph.",
                "difficulty": "Intermediate",
                "slug": "backprop",
            },
            {
                "key": "vanishing_gradients",
                "title": "Vanishing & Exploding Gradients",
                "summary": "Stack layers and switch activations to watch gradient magnitude shrink to zero or blow up across depth.",
                "difficulty": "Intermediate",
                "slug": "vanishing_gradients",
            },
            {
                "key": "weight_init",
                "title": "Weight Initialization (Xavier vs He)",
                "summary": "Compare Zero, Naive, Xavier, and He initialization to see activation variance across deep layers.",
                "difficulty": "Intermediate",
                "slug": "weight_init",
            },
        ],
    },
    {
        "num": "03",
        "id": "optimization",
        "title": "Optimizers & Regularization",
        "subtitle": "Faster convergence and better generalization",
        "topics": [
            {
                "key": "optimizers",
                "title": "SGD vs Momentum vs RMSProp vs Adam",
                "summary": "Race four optimizers on a narrow ravine loss surface and compare paths, oscillation, and speed.",
                "difficulty": "Core",
                "slug": "optimizers",
            },
            {
                "key": "dropout_batchnorm",
                "title": "Dropout & Batch Normalization",
                "summary": "Toggle dropout rate p and watch train vs eval scaling, plus live batch normalization to μ=0, σ=1.",
                "difficulty": "Intermediate",
                "slug": "dropout_batchnorm",
            },
            {
                "key": "lr_schedules",
                "title": "Learning Rate Schedules & Warmup",
                "summary": "Compare Constant, Step Decay, Cosine Annealing, and Warmup+Cosine schedules over training epochs.",
                "difficulty": "Intermediate",
                "slug": "lr_schedules",
            },
        ],
    },
    {
        "num": "04",
        "id": "cnn",
        "title": "Convolutional Neural Networks",
        "subtitle": "Kernels, stride, padding, pooling, and receptive fields",
        "topics": [
            {
                "key": "cnn",
                "title": "CNN Convolution Filter",
                "summary": "Watch Edge, Sharpen, and Blur 3×3 kernels slide over a 6×6 pixel grid computing exact dot products.",
                "difficulty": "Intermediate",
                "slug": "cnn",
            },
            {
                "key": "pooling_stride",
                "title": "Stride, Padding & Pooling",
                "summary": "Adjust input size, kernel K, padding P, stride S, and switch Max vs Avg pooling to see output shape live.",
                "difficulty": "Core",
                "slug": "pooling_stride",
            },
            {
                "key": "receptive_field",
                "title": "Receptive Field Across Layers",
                "summary": "Stack conv layers and watch how each deeper neuron sees a wider patch of the original input image.",
                "difficulty": "Advanced",
                "slug": "receptive_field",
            },
        ],
    },
    {
        "num": "05",
        "id": "sequence",
        "title": "Sequence Models (RNN & LSTM)",
        "subtitle": "Hidden state memory across time steps",
        "topics": [
            {
                "key": "rnn_unrolled",
                "title": "RNN Unrolled & BPTT",
                "summary": "Step through time t=1…T to see how hidden state hₜ carries memory forward — and fades backward.",
                "difficulty": "Intermediate",
                "slug": "rnn_unrolled",
            },
            {
                "key": "lstm_gates",
                "title": "LSTM Gates (Forget, Input, Output)",
                "summary": "Tune Forget, Input, and Output gates live to control what stays in cell state cₜ over long sequences.",
                "difficulty": "Advanced",
                "slug": "lstm_gates",
            },
        ],
    },
    {
        "num": "06",
        "id": "transformers",
        "title": "Transformers & Attention",
        "subtitle": "Self-attention, Q·K·V weights, and positional encoding",
        "topics": [
            {
                "key": "attention",
                "title": "Self-Attention (Transformers)",
                "summary": "Click any word in a sentence to see which other words it attends to via Softmax weights and heatmap.",
                "difficulty": "Advanced",
                "slug": "attention",
            },
            {
                "key": "positional_encoding",
                "title": "Positional Encoding (Sin / Cos)",
                "summary": "Explore sinusoidal position waves across dimensions and see why Transformers need position vectors.",
                "difficulty": "Advanced",
                "slug": "positional_encoding",
            },
        ],
    },
]
