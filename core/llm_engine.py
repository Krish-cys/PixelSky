from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")

def generate_response(weather_data, prompt="Weather update"):
    context = (
        f"City: {prompt}. "
        f"Temperature: {weather_data.get('temp', 'N/A')}°C, "
        f"Condition: {weather_data.get('condition', 'N/A')}, "
        f"Wind: {weather_data.get('wind_speed', 'N/A')} m/s. "
        f"Suggest one short, user-friendly activity or mood."
    )
    result = generator(context, max_length=40, num_return_sequences=1)
    return result[0]["generated_text"].split("\n")[0]
