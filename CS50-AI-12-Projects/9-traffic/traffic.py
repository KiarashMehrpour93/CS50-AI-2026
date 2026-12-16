"""CNN for traffic sign classification (GTSRB-style directory dataset)."""
import os, sys, numpy as np
from PIL import Image
from sklearn.model_selection import train_test_split
import tensorflow as tf
from tensorflow.keras import layers, models
IMG_WIDTH, IMG_HEIGHT = 30, 30
NUM_CATEGORIES = 43
EPOCHS = 10
def load_data(data_dir):
    images, labels = [], []
    for label in range(NUM_CATEGORIES):
        folder=os.path.join(data_dir,str(label))
        if not os.path.isdir(folder): continue
        for name in os.listdir(folder):
            path=os.path.join(folder,name)
            try:
                img=Image.open(path).convert("RGB").resize((IMG_WIDTH,IMG_HEIGHT))
                images.append(np.asarray(img)); labels.append(label)
            except Exception: pass
    return np.array(images), np.array(labels)
def get_model():
    model=models.Sequential([
        layers.Input((IMG_WIDTH,IMG_HEIGHT,3)),
        layers.Rescaling(1./255),
        layers.Conv2D(32,(3,3),activation="relu"), layers.MaxPooling2D(),
        layers.Conv2D(64,(3,3),activation="relu"), layers.MaxPooling2D(),
        layers.Flatten(), layers.Dense(128,activation="relu"),
        layers.Dropout(0.3), layers.Dense(NUM_CATEGORIES,activation="softmax")
    ])
    model.compile(optimizer="adam",loss="sparse_categorical_crossentropy",metrics=["accuracy"])
    return model
def main():
    if len(sys.argv)!=2: sys.exit("Usage: python traffic.py data_directory")
    x,y=load_data(sys.argv[1])
    if not len(x): sys.exit("No images found. Expected folders 0..42.")
    x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.4,random_state=42,stratify=y)
    model=get_model(); model.fit(x_train,y_train,epochs=EPOCHS,validation_data=(x_test,y_test))
    print("Test:",model.evaluate(x_test,y_test))
    model.save("traffic_model.keras")
if __name__=="__main__": main()
