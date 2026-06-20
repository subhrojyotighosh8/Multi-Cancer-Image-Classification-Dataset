import os
import pickle

from tensorflow.keras.models import load_model
from tensorflow.keras.callbacks import (
    EarlyStopping,
    ModelCheckpoint,
    ReduceLROnPlateau
)

from generators import (
    train_generator,
    validation_generator
)

os.makedirs("history", exist_ok=True)

model = load_model(
    "saved_model/initial_model.keras"
)

callbacks = [

    EarlyStopping(
        monitor="val_loss",
        patience=3,
        restore_best_weights=True
    ),

    ReduceLROnPlateau(
        monitor="val_loss",
        factor=0.5,
        patience=2
    ),

    ModelCheckpoint(
        "saved_model/cancer_model.keras",
        save_best_only=False,
        save_freq="epoch"
    )
]

history = model.fit(
    train_generator,
    validation_data=validation_generator,
    epochs=5,
    callbacks=callbacks
)

with open(
    "history/history.pkl",
    "wb"
) as f:

    pickle.dump(
        history.history,
        f
    )

print("Training Complete")