import time, openai

class OpenAIClient:
    def __init__(self, model, tps=2):
        self.client = openai.OpenAI()
        self.model = model
        self.sleep = 1.0 / max(tps,1)
    def complete(self, prompt):
        time.sleep(self.sleep)
        r = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role":"user","content":prompt}],
            temperature=0.2,
        )
        return r.choices[0].message.content
