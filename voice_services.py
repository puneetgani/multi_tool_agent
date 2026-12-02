import io
from google.cloud import speech_v1p1beta1 as speech
from google.cloud import texttospeech
from typing import Dict, Any, Optional


def transcribe_audio(audio_content: bytes, language_code: str = "en-US") -> Dict[str, Any]:
    """
    Transcribe audio using Google's Speech-to-Text API.
    
    Args:
        audio_content (bytes): The audio content to transcribe
        language_code (str): The language code for transcription (default: en-US)
        
    Returns:
        Dict[str, Any]: Transcription result with status and transcribed text
    """
    try:
        client = speech.SpeechClient()
        
        audio = speech.RecognitionAudio(content=audio_content)
        config = speech.RecognitionConfig(
            encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
            sample_rate_hertz=16000,
            language_code=language_code,
            enable_automatic_punctuation=True,
            model="medical_conversation",  # Using medical conversation model for better accuracy with medical terms
            use_enhanced=True,  # Using enhanced model for better accuracy
        )
        
        response = client.recognize(config=config, audio=audio)
        
        if not response.results:
            return {
                "status": "error",
                "error_message": "No speech detected"
            }
        
        transcription = ""
        for result in response.results:
            transcription += result.alternatives[0].transcript
        
        return {
            "status": "success",
            "transcription": transcription
        }
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Transcription error: {str(e)}"
        }


def text_to_audio(text: str, language_code: str = "en-US", 
                  voice_name: str = "en-US-Neural2-F", 
                  speaking_rate: float = 0.9) -> Dict[str, Any]:
    """
    Convert text to speech using Google's Text-to-Speech API.
    
    Args:
        text (str): The text to convert to speech
        language_code (str): The language code (default: en-US)
        voice_name (str): The voice name to use (default: en-US-Neural2-F)
        speaking_rate (float): The speaking rate (default: 0.9, slightly slower for clarity)
        
    Returns:
        Dict[str, Any]: Result with status and audio content
    """
    try:
        client = texttospeech.TextToSpeechClient()
        
        synthesis_input = texttospeech.SynthesisInput(text=text)
        
        voice = texttospeech.VoiceSelectionParams(
            language_code=language_code,
            name=voice_name,
            ssml_gender=texttospeech.SsmlVoiceGender.FEMALE
        )
        
        audio_config = texttospeech.AudioConfig(
            audio_encoding=texttospeech.AudioEncoding.MP3,
            speaking_rate=speaking_rate,
            pitch=0.0,  # Neutral pitch
            effects_profile_id=["telephony-class-application"]  # Optimized for telephony applications
        )
        
        response = client.synthesize_speech(
            input=synthesis_input, voice=voice, audio_config=audio_config
        )
        
        return {
            "status": "success",
            "audio_content": response.audio_content
        }
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Text-to-speech error: {str(e)}"
        }


def stream_audio_to_text(streaming_config: speech.StreamingRecognitionConfig, 
                         audio_generator) -> Dict[str, Any]:
    """
    Stream audio to Google's Speech-to-Text API for real-time transcription.
    
    Args:
        streaming_config: The streaming recognition configuration
        audio_generator: Generator yielding audio chunks
        
    Returns:
        Dict[str, Any]: Streaming transcription results
    """
    try:
        client = speech.SpeechClient()
        requests = (
            speech.StreamingRecognizeRequest(audio_content=content) 
            for content in audio_generator
        )
        
        responses = client.streaming_recognize(
            config=streaming_config,
            requests=requests
        )
        
        results = []
        for response in responses:
            if not response.results:
                continue
                
            result = response.results[0]
            if not result.alternatives:
                continue
                
            if not result.is_final:
                # Interim result
                results.append({
                    "is_final": False,
                    "transcript": result.alternatives[0].transcript
                })
            else:
                # Final result
                results.append({
                    "is_final": True,
                    "transcript": result.alternatives[0].transcript
                })
                
        return {
            "status": "success",
            "results": results
        }
    except Exception as e:
        return {
            "status": "error",
            "error_message": f"Streaming transcription error: {str(e)}"
        }


def get_streaming_config(language_code: str = "en-US") -> speech.StreamingRecognitionConfig:
    """
    Create a streaming recognition config for Google's Speech-to-Text API.
    
    Args:
        language_code (str): The language code (default: en-US)
        
    Returns:
        StreamingRecognitionConfig: Configuration for streaming recognition
    """
    config = speech.RecognitionConfig(
        encoding=speech.RecognitionConfig.AudioEncoding.LINEAR16,
        sample_rate_hertz=16000,
        language_code=language_code,
        enable_automatic_punctuation=True,
        model="medical_conversation",
        use_enhanced=True,
    )
    
    streaming_config = speech.StreamingRecognitionConfig(
        config=config,
        interim_results=True
    )
    
    return streaming_config
