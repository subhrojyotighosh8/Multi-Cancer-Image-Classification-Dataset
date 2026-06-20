from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import (
    Conv2D,
    MaxPooling2D,
    Flatten,
    Dense,
    Dropout,
    BatchNormalization
)
from tensorflow.keras.optimizers import Adam
import os

NUM_CLASSES = 8

model = Sequential([

    Conv2D(
        16,
        (3,3),
        activation="relu",
        input_shape=(224,224,3)
    ),

    BatchNormalization(),
    MaxPooling2D(),

    Conv2D(
        32,
        (3,3),
        activation="relu"
    ),

    BatchNormalization(),
    MaxPooling2D(),

    Conv2D(
        64,
        (3,3),
        activation="relu"
    ),

    BatchNormalization(),
    MaxPooling2D(),

    Flatten(),

    Dense(
        128,
        activation="relu"
    ),

    Dropout(0.5),

    Dense(
        NUM_CLASSES,
        activation="softmax"
    )
])

model.compile(
    optimizer=Adam(0.0001),
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

os.makedirs("saved_model", exist_ok=True)

model.save(
    "saved_model/initial_model.keras"
)

model.summary()