import wave
import numpy as np

def convert_8bit_to_16bit_fullrange(input_path, output_path):
    with wave.open(input_path, 'rb') as wf:
        params = wf.getparams()
        if params.sampwidth != 1:
            print("Not 8-bit WAV, skipping conversion")
            return input_path

        frames = np.frombuffer(wf.readframes(params.nframes), dtype=np.uint8)

        # Convert unsigned 8-bit (0-255) to signed 16-bit (-32768 to 32767)
        frames_16 = ((frames.astype(np.int16) - 128) << 8)

        with wave.open(output_path, 'wb') as out_wf:
            out_wf.setnchannels(params.nchannels)
            out_wf.setsampwidth(2)  # 16-bit
            out_wf.setframerate(params.framerate)
            out_wf.writeframes(frames_16.tobytes())

    return output_path

converted_path = convert_8bit_to_16bit_fullrange(
    r"C:\Users\ansle\Downloads\EE1301\EE1301_Final_Project\t1.wav",
    r"C:\Users\ansle\Downloads\EE1301\EE1301_Final_Project\t1_16bit.wav"
)