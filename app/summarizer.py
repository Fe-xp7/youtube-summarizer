from groq import Groq
from youtube_transcript_api import YouTubeTranscriptApi
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
model = os.getenv("GROQ_MODEL", "llama3-8b-8192")

def get_transcript(video_id: str) -> str:
    ytt = YouTubeTranscriptApi()
    try:
        # Tenta PT primeiro, depois EN, depois qualquer idioma disponível
        transcript = ytt.fetch(video_id, languages=["pt", "pt-BR", "en", "en-US"])
    except Exception:
        # Se não achar nos idiomas preferidos, pega o primeiro disponível
        transcript_list = ytt.list(video_id)
        first = next(iter(transcript_list))
        transcript = first.fetch()
    return " ".join([t.text for t in transcript])

def summarize(text: str) -> str:
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "Você é um assistente que resume vídeos do YouTube de forma clara e objetiva em português. Estruture o resumo com: 1) Tema principal, 2) Pontos principais, 3) Conclusão."
            },
            {
                "role": "user",
                "content": f"Resuma o seguinte conteúdo de um vídeo do YouTube:\n\n{text[:6000]}"
            }
        ]
    )
    return response.choices[0].message.content