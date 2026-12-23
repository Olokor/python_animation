import gradio as gr
import numpy as np
import keras

model = keras.models.load_model('dog_breeds.keras')
names = ['Chihuahua', 'German shepherd', 'Labrador', 'Rottweiler', 'Samoyed',
         'Siberian husky', 'beagle', 'golden retriever', 'malamute', 'pug']

def guess(photo):
    photo = photo.resize((160, 160))
    p = model.predict(np.array([np.array(photo)]), verbose=0)[0]
    if p.max() < 0.8:
        return {'I am not sure': 1.0}
    return {names[i]: float(p[i]) for i in range(10)}

page = gr.Interface(guess, gr.Image(type='pil'), gr.Label(num_top_classes=3))
if __name__ == '__main__':
    page.launch()
