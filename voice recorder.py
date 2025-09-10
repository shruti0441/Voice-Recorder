# import required libraries
import sounddevice as sd
from scipy.io.wavfile import write
import wavio as wv


freq = 44100 # Sampling frequency
duration = 5# Recording duration


recording = sd.rec(int(duration * freq), samplerate=freq, channels=2)# Start recorder with the given values # of duration and sample frequency
sd.wait() # Record audio for the given number of seconds


write("recording0.wav", freq, recording)# This will convert the NumPy array to an audio # file with the given sampling frequencyz 
wv.write("recording1.wav", recording, freq, sampwidth=2)# Convert the NumPy array to audio file
