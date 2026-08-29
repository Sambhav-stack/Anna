from kokoro import KPipeline
import soundfile as sf

pipeline = KPipeline(lang_code="a")

text = "My name is Ana, And i was build by syphere for doing some tasks."

generator = pipeline(text, voice="af_heart")

for i, (gs, ps, audio) in enumerate(generator):
    sf.write(f"anna_{i}.wav", audio, 24000)

print("Done!")
