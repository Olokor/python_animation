"""
DOG BREED PREDICTOR - the project from The Code Artist video. ASCII only.
Dataset: Stanford Dogs  http://vision.stanford.edu/aditya86/ImageNetDogs/
Needs:   pip install tensorflow scikit-learn matplotlib
Run this file from the folder that holds the unpacked "Images" folder.
"""
import os, random, shutil
import numpy as np
import keras
from keras import layers

# ---------------------------------------------------------------- STEP 1: pick ten breeds
BREEDS = ['n02085620-Chihuahua', 'n02110958-pug', 'n02088364-beagle',
          'n02099601-golden_retriever', 'n02099712-Labrador_retriever',
          'n02106662-German_shepherd', 'n02110185-Siberian_husky',
          'n02110063-malamute', 'n02106550-Rottweiler', 'n02111889-Samoyed']

# ---------------------------------------------------------------- STEP 2: three piles: train, val, test
def make_piles(source='Images', target='dogs'):
    random.seed(42)
    for breed in BREEDS:
        photos = sorted(os.listdir(os.path.join(source, breed)))
        random.shuffle(photos)
        a, b = int(0.70 * len(photos)), int(0.85 * len(photos))
        piles = {'train': photos[:a], 'val': photos[a:b], 'test': photos[b:]}
        name = breed.split('-', 1)[1]
        for pile, names in piles.items():
            folder = os.path.join(target, pile, name)
            os.makedirs(folder, exist_ok=True)
            for n in names:
                shutil.copy(os.path.join(source, breed, n), folder)

# ---------------------------------------------------------------- STEP 3: load the photos
SIZE = (160, 160)

def load(pile, shuffle=False):
    return keras.utils.image_dataset_from_directory(
        'dogs/' + pile, image_size=SIZE, batch_size=32, shuffle=shuffle, seed=42)

# ---------------------------------------------------------------- STEP 4: a small network from zero
def small_network(classes):
    model = keras.Sequential([
        keras.Input(SIZE + (3,)),
        layers.Rescaling(1 / 255),
        layers.Conv2D(16, 3, activation='relu'), layers.MaxPooling2D(),
        layers.Conv2D(32, 3, activation='relu'), layers.MaxPooling2D(),
        layers.Conv2D(64, 3, activation='relu'), layers.MaxPooling2D(),
        layers.Flatten(),
        layers.Dense(64, activation='relu'),
        layers.Dense(classes, activation='softmax')])
    model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
    return model

# ---------------------------------------------------------------- STEP 5: borrow trained eyes
def borrowed_network(classes):
    eyes = keras.applications.MobileNetV2(input_shape=SIZE + (3,), include_top=False, weights='imagenet')
    eyes.trainable = False
    model = keras.Sequential([
        keras.Input(SIZE + (3,)),
        layers.RandomFlip('horizontal'),
        layers.RandomRotation(0.1),
        layers.RandomZoom(0.1),
        layers.Rescaling(1 / 127.5, offset=-1),
        eyes,
        layers.GlobalAveragePooling2D(),
        layers.Dropout(0.2),
        layers.Dense(classes, activation='softmax')])
    model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
    return model

# ---------------------------------------------------------------- STEP 6: fine-tuning, wake up the last layers
def fine_tune(model, train, val):
    eyes = [l for l in model.layers if l.name.startswith('mobilenet')][0]
    eyes.trainable = True
    for layer in eyes.layers:
        late = layer.name.startswith(('block_14', 'block_15', 'block_16', 'Conv_1'))
        layer.trainable = late and not isinstance(layer, layers.BatchNormalization)
    model.compile(optimizer=keras.optimizers.Adam(0.00001),          # very small steps
                  loss='sparse_categorical_crossentropy', metrics=['accuracy'])
    model.fit(train, validation_data=val, epochs=8)

# ---------------------------------------------------------------- STEP 7: ask about a new photo
def predict(model, names, path):
    photo = keras.utils.load_img(path, target_size=SIZE)
    batch = np.array([keras.utils.img_to_array(photo)])
    p = model.predict(batch, verbose=0)[0]
    for i in p.argsort()[::-1][:3]:
        print('%-20s %5.1f%%' % (names[i], 100 * p[i]))
    if p.max() < 0.8: print('I am not sure. Show me another photo.')
    return p

if __name__ == '__main__':
    keras.utils.set_random_seed(42)
    if not os.path.isdir('dogs'): make_piles()
    train, val, test = load('train', shuffle=True), load('val'), load('test')
    names = train.class_names

    small = small_network(len(names)); small.summary()
    small.fit(train, validation_data=val, epochs=12)
    print('small network, test:', small.evaluate(test, verbose=0))

    model = borrowed_network(len(names)); model.summary()
    model.fit(train, validation_data=val, epochs=8)
    print('borrowed eyes, test:', model.evaluate(test, verbose=0))
    fine_tune(model, train, val)
    print('after fine-tuning, test:', model.evaluate(test, verbose=0))
    model.save('dog_breeds.keras')

    from sklearn.metrics import confusion_matrix
    truth = np.concatenate([y for _, y in test]); guess = model.predict(test, verbose=0).argmax(axis=1)
    print(names); print(confusion_matrix(truth, guess))
