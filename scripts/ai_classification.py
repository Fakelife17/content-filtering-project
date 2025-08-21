import tensorflow as tf
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences

# Muat model yang telah dilatih untuk klasifikasi URL
model = tf.keras.models.load_model('models/url_classifier.h5')

def classify_url(url):
    tokenizer = Tokenizer(num_words=10000)
    tokenizer.fit_on_texts([url])
    sequence = tokenizer.texts_to_sequences([url])
    padded_sequence = pad_sequences(sequence, maxlen=100)
    
    prediction = model.predict(padded_sequence)
    
    if prediction > 0.5:
        return "Blocked"  # Konten negatif
    else:
        return "Allowed"  # Konten positif

# Menguji URL
result = classify_url("example.com")
print(result)
