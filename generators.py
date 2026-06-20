from tensorflow.keras.preprocessing.image import ImageDataGenerator

DATASET_PATH = r"E:\Cancer_8_Class"

IMG_SIZE = (224, 224)
BATCH_SIZE = 8

datagen = ImageDataGenerator(
    rescale=1.0 / 255,
    validation_split=0.20
)

train_generator = datagen.flow_from_directory(
    DATASET_PATH,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="training",
    shuffle=True,
    seed=42
)

validation_generator = datagen.flow_from_directory(
    DATASET_PATH,
    target_size=IMG_SIZE,
    batch_size=BATCH_SIZE,
    class_mode="categorical",
    subset="validation",
    shuffle=False,
    seed=42
)

# Class information
CLASS_NAMES = list(train_generator.class_indices.keys())

NUM_CLASSES = len(CLASS_NAMES)

print("\nClasses Found:")
print(CLASS_NAMES)

print("\nNumber of Classes:")
print(NUM_CLASSES)