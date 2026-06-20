import tensorflow as tf

print("Program Started")

dataset_path = r"C:\Users\subhr\Downloads\Cancer Project\Multi_Cancer\Multi Cancer\Multi Cancer"

train_ds = tf.keras.utils.image_dataset_from_directory(
    dataset_path,
    validation_split=0.2,
    subset="training",
    seed=42,
    image_size=(64,64),
    batch_size=32
)

val_ds = tf.keras.utils.image_dataset_from_directory(
    dataset_path,
    validation_split=0.2,
    subset="validation",
    seed=42,
    image_size=(64,64),
    batch_size=32
)

print("Dataset Loaded")

model = tf.keras.Sequential([
    tf.keras.layers.Rescaling(1./255),
    tf.keras.layers.Conv2D(16, 3, activation='relu'),
    tf.keras.layers.MaxPooling2D(),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(32, activation='relu'),
    tf.keras.layers.Dense(8, activation='softmax')
])

print("Model Built")

model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

print("Starting Training")

history = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=1
)

print("Training Complete")
history = model.fit(
    train_ds,
    validation_data=val_ds,
    epochs=10
)

print("Training Complete")


# Accuracy Plot
import matplotlib.pyplot as plt

plt.plot(history.history['accuracy'])
plt.plot(history.history['val_accuracy'])

plt.title('Model Accuracy')
plt.ylabel('Accuracy')
plt.xlabel('Epoch')

plt.legend(
    ['Train', 'Validation'],
    loc='upper left'
)

plt.show()


# Loss Plot
plt.plot(history.history['loss'])
plt.plot(history.history['val_loss'])

plt.title('Model Loss')
plt.ylabel('Loss')
plt.xlabel('Epoch')

plt.legend(
    ['Train', 'Validation'],
    loc='upper right'
)

plt.show()


# Save Model
model.save("multi_cancer_classifier.h5")

print("Model Saved Successfully")