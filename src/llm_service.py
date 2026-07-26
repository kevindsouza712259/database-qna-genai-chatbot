import requests

from src.config import Config


class LLMService:
    """
    Handles communication with the Tiger AI Gateway.
    """

    def __init__(self):
        self.api_key = Config.API_KEY
        self.base_url = Config.BASE_URL
        self.model = Config.MODEL_NAME

    def generate_response(self, prompt):
        """
        Sends the prompt to the Tiger AI Gateway.
        Returns the assistant's reply.
        """

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            "temperature": 0,
        }

        try:

            response = requests.post(
                self.base_url,
                headers=headers,
                json=payload,
                timeout=60,
            )

            response.raise_for_status()

            data = response.json()

            if "error" in data:
                raise RuntimeError(data["error"])

            answer = data["choices"][0]["message"]["content"]

            return answer.strip()

        except requests.exceptions.RequestException as e:
            raise RuntimeError(f"Gateway Connection Error:\n{e}")

        except (KeyError, IndexError):
            raise RuntimeError(
                f"Unexpected Gateway Response:\n{data}"
            )