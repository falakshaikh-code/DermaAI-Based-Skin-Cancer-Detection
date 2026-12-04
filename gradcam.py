import tensorflow as tf
import numpy as np


def generate_gradcam(model, image_array):

    # Ensure the CNN model is built
    model(
        tf.zeros((1, 224, 224, 3)),
        training=False
    )

    # Find the last convolutional layer
    conv_layers = [
        layer for layer in model.layers
        if isinstance(layer, tf.keras.layers.Conv2D)
    ]

    if not conv_layers:
        raise ValueError(
            "No Conv2D layer found in the model."
        )

    conv_layer = conv_layers[-1]

    # Create a model that returns feature maps and prediction
    grad_model = tf.keras.Model(
        inputs=model.inputs,
        outputs=[
            conv_layer.output,
            model.outputs[0]
        ]
    )

    # Calculate gradients
    with tf.GradientTape() as tape:

        conv_outputs, predictions = grad_model(
            image_array,
            training=False
        )

        # Binary sigmoid output: index 0
        score = predictions[:, 0]

    gradients = tape.gradient(
        score,
        conv_outputs
    )

    if gradients is None:
        raise ValueError(
            "Could not calculate Grad-CAM gradients."
        )

    # Average gradients across spatial dimensions
    weights = tf.reduce_mean(
        gradients,
        axis=(1, 2),
        keepdims=True
    )

    # Weighted combination of feature maps
    heatmap = tf.reduce_sum(
        weights * conv_outputs,
        axis=-1
    )

    heatmap = tf.nn.relu(heatmap)

    heatmap = heatmap[0]

    heatmap = heatmap / (
        tf.reduce_max(heatmap) + 1e-8
    )

    return heatmap.numpy()