import pandas as pd;
import csv
import parselmouth
import numpy as np 
import matplotlib.pyplot as plt

def pitch_values(snd):
    # calculate the min,max,mean,std.dev and abs pitch
    pitch = snd.to_pitch()
    duration = snd.get_total_duration()
    mean_pitch = parselmouth.praat.call(pitch, "Get mean",0,duration,"Hertz")
    min_pitch = parselmouth.praat.call(pitch, "Get minimum",0,duration,"Hertz","Parabolic")
    max_pitch = parselmouth.praat.call(pitch, "Get maximum",0,duration,"Hertz","Parabolic")
    
    # print(mean_pitch,min_pitch,max_pitch)
    return duration,mean_pitch,min_pitch,max_pitch

def get_base_features(snd):
    power = snd.get_power()
    intensity = snd.get_intensity()
    return power,intensity

def get_spectrogram(snd, dynamic_range = 70):
    spectrogram = snd.to_spectrogram()  
    plt.figure()
    X, Y = spectrogram.x_grid(), spectrogram.y_grid()
    np.seterr(divide = 'ignore')
    sg_db = 10 * np.log10(spectrogram.values)
    plt.pcolormesh(X, Y, sg_db, vmin=sg_db.max() - dynamic_range, cmap='afmhot')
    plt.ylim([spectrogram.ymin, spectrogram.ymax])
    plt.xlabel("time [s]")
    plt.ylabel("frequency [Hz]")
    # print(spectrogram)
    return spectrogram

def convert_csv(filename):
    # 1 - Zero crossing rate
    # 2 - Energy
    # 3 - Entropy of Energy
    # 4 - Spectral Centroid
    # 5 - Spectral Spread
    # 6 - Spectral Entropy
    # 7 - Spectral Flux
    # 8 - Spectral Rolloff
    # 9-21 - MFCCs
    # 22-33 - Chroma vector 
    # 34 - Chroma Deviation

    # df = pd.read_csv("P1_wav_mt.csv", header=None)
    df = pd.read_csv(filename, header=None)
    rows = len(df)
    avg_values = df.sum(axis = 0, skipna = True)/rows
    feature_vector = avg_values.values.tolist()
    return feature_vector

def main():
    snd = parselmouth.Sound("/home/sunitha/Documents/8th_sem/major_project/dataset/P1.wav")
    power,intensity = get_base_features(snd)
    duration,mean_pitch,min_pitch,max_pitch = pitch_values(snd)
    spectrogram = get_spectrogram(snd)
    audio_analysis = convert_csv("/home/sunitha/Documents/8th_sem/major_project/code/pyAudioAnalysis/output/P1_wav_st.csv")
    
    feature_vector= ["P1",power,intensity,duration,mean_pitch,min_pitch,max_pitch]
    for value in audio_analysis:
        feature_vector.append(value)

    with open('audio_features.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(feature_vector)
    
    # print(feature_vector)
    # print(len(feature_vector))

if __name__ == "__main__":
    main()
