# core/wake_word.py
import pvporcupine
import pyaudio
import struct

def wake_word_listener():
    porcupine = pvporcupine.create(keywords=["hey pixel sky"])
    pa = pyaudio.PyAudio()
    stream = pa.open(format=pyaudio.paInt16,
                     channels=1,
                     rate=porcupine.sample_rate,
                     input=True,
                     frames_per_buffer=porcupine.frame_length)

    print("Listening for 'Hey PixelSky'...")

    while True:
        pcm = stream.read(porcupine.frame_length)
        pcm = struct.unpack_from("h" * porcupine.frame_length, pcm)
        result = porcupine.process(pcm)
        if result >= 0:
            print("Wake word detected!")
            return "Hey, how are you doing?"
