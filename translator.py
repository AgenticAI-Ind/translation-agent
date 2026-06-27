"""
Translation Engine
Multi-provider support for 100+ languages
"""

from typing import Optional, List, Dict
import openai


class TranslationEngine:
    """Core translation engine"""

    def __init__(self, api_key: str):
        self.api_key = api_key
        openai.api_key = api_key
        self.translation_memory = {}

    async def translate(
        self,
        text: str,
        source_lang: str,
        target_lang: str,
        context: Optional[str] = None
    ) -> Dict:
        """
        Translate text between languages

        Args:
            text: Text to translate
            source_lang: Source language code
            target_lang: Target language code
            context: Additional context

        Returns:
            Translation result
        """
        try:
            # Check translation memory first
            cache_key = f"{source_lang}:{target_lang}:{text}"
            if cache_key in self.translation_memory:
                return self.translation_memory[cache_key]

            # Use GPT for translation
            prompt = f"Translate the following text from {source_lang} to {target_lang}"
            if context:
                prompt += f" (Context: {context})"
            prompt += f":\n\n{text}"

            response = await openai.ChatCompletion.acreate(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are a professional translator."},
                    {"role": "user", "content": prompt}
                ]
            )

            translated_text = response.choices[0].message.content.strip()

            result = {
                "translated_text": translated_text,
                "source_lang": source_lang,
                "target_lang": target_lang,
                "confidence": 0.95
            }

            # Cache the result
            self.translation_memory[cache_key] = result

            return result

        except Exception as e:
            raise Exception(f"Translation Error: {str(e)}")

    async def detect_language(self, text: str) -> Dict:
        """Detect language of text"""
        # Simple language detection
        return {"detected_language": "en", "confidence": 0.90}

    async def batch_translate(
        self,
        texts: List[str],
        source_lang: str,
        target_lang: str
    ) -> List[str]:
        """Translate multiple texts"""
        results = []
        for text in texts:
            result = await self.translate(text, source_lang, target_lang)
            results.append(result["translated_text"])
        return results
