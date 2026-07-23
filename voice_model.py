import librosa
import numpy as np

def load_audio(file):
    audio, sr = librosa.load(file, sr=16000)
    audio = librosa.util.normalize(audio)
    audio, _ = librosa.effects.trim(audio, top_db=20)
    return audio, sr

def extract_mfcc(audio, sr):
    mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=13)
    return mfcc.T

# ✅ Custom cosine similarity (no sklearn)
def cosine_sim(a, b):
    a = np.array(a)
    b = np.array(b)
    
    dot_product = np.dot(a, b)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    
    if norm_a == 0 or norm_b == 0:
        return 0
    
    return dot_product / (norm_a * norm_b)

def compare_voices(file1, file2):
    audio1, sr1 = load_audio(file1)
    audio2, sr2 = load_audio(file2)

    mfcc1 = extract_mfcc(audio1, sr1)
    mfcc2 = extract_mfcc(audio2, sr2)

    min_len = min(len(mfcc1), len(mfcc2))
    mfcc1 = mfcc1[:min_len]
    mfcc2 = mfcc2[:min_len]

    similarities = []
    for i in range(min_len):
        sim = cosine_sim(mfcc1[i], mfcc2[i])
        similarities.append(sim)

    return np.mean(similarities)